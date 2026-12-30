# ideia
## To trace is to follow the life of a request, and that life begins before the task
In 1994 Orlena Gotel and Anthony Finkelstein, at Imperial College, wanted to know why traceability was still a problem in industry after so many tools. They listened to more than a hundred practitioners over a year, with five focus groups, two questionnaires and observation of workshops [@gotel1994, p. 1]. The definition they proposed is still the one most used: traceability is the ability to describe and follow the life of a requirement, forwards and backwards, from its origin to its use and through every later revision [@gotel1994, p. 4].

The word that makes the difference is *origin*. They split the problem in two. The first half runs from the need to the text of the requirement. The second runs from that text to the software and the release. And they found that most of the problems blamed on poor tracing sat in the first half, while the tools looked after the second [@gotel1994, p. 4].

Take that to the hardware shop. The number `SHOP-12` in a commit leads you to the task. It settles the second half. If the task says “one delivery per order” and nothing more, the journey ends there, halfway. Who complained? A customer who paid for two deliveries because there were two boxes, or somebody in finance who disliked the rule? The two origins lead to different tests, different exceptions and a different answer to “can we undo this?”.

::: definicao A change that is traceable for a question
Think of a set of records (complaints, tasks, commits, reviews, versions) and of **named links** between them: “asks for”, “implements”, “checked”, “contains”. A change is traceable for a question $q$ when there is a path of **correct** links that leaves the record where the question arises and reaches the record where the answer is written.
:::

The definition is this lesson's own, and it has three consequences. Traceability is not an absolute quality: the same change can be traceable for “which version did it go into?” and opaque for “why was it made?”. A wrong link counts against you, not for you. And the path has to end in an answer: arriving at an empty task is arriving nowhere.

The concern with origin was not new. The IEEE standard for specifications, from 1984, already asked for both things: that the origin of each requirement be clear and that later documents be able to refer to it [@gotel1994, p. 3-4]. What the study added was a diagnosis. The second half of the sentence had become a tool. The first had become a good intention.

## Four ways of defining lead to four different systems
Gotel and Finkelstein noticed that the people they interviewed used the same word for different things. The definitions came from four starting points [@gotel1994, p. 2].

| Starting point | The definition sounds like | The system it produces |
|---|---|---|
| Purpose | “Prove we delivered what was agreed” | A report for whoever is asking |
| Solution | “Connect one record to another through relations” | A database of links |
| Information | “Join functions, data and requirements” | A large catalogue, hard to maintain |
| Direction | “Go from the input of a phase to the output of another” | A chain that runs one way |

When two people in the same meeting start from different rows, one buys the tool and the other keeps the problem. Before choosing the means, ask for the question: “which doubt do we want to settle in five minutes that takes us a day now?”.

Food engineering went through the same confusion. Petter Olsen and Melania Borit reviewed 101 articles on tracing food and showed that there was no consensus on the term, and that all the most cited definitions had weaknesses [@olsen2013]. Two fields that hardly quote each other tripped over the same stone. This lesson's reading is that the stumble belongs to the idea and not to the industry: “to follow” without saying what, how far and for whom is always incomplete.

## The size of the thing you trace is a decision, and Brazil has already changed sides
Brazil's law on tracing medicines is a public example of that choice. It created a national system in 2009 and was rewritten twice. Each version traces a thing of a different size.

| Year | What the law orders to be followed | Who keeps the record |
|---|---|---|
| 2009 | Manufacturer, supplier, buyer, product, transport, patient, prescription and prescriber | A national system coordinated by the health regulator |
| 2016 | Each pack, with a unique serial number, plus registration, batch and expiry date | A central federal database; every link in the chain transmits |
| 2022 | The batch, with quantities and recipients of each shipment | The holder of the registration keeps its own distribution map |

The table summarises articles 3 to 5 of Law 11,903 in the original wording, in the 2016 wording and in the current one [@lei11903; @lei14338]. The 2022 version repealed the serial number and the central database, and put the map per batch in their place.

Do not judge too quickly. Following the pack answers “is this pack, in this person's hand, genuine?”. Following the batch answers “who received the faulty batch?”. The second question is the one asked in a recall, and it costs far less. The first is the one asked about forgery, and it no longer has an answer in the design of the law. The law does not explain the switch, and this lesson will not guess at the reason. What it shows is that **the grain of the trace decides which questions die**.

The choice is the same in software. Tracing by version (“2.4 brings the new delivery rule”) is following the batch. Tracing by commit is following the pack. Tracing by line is following the pill. Every step down answers more questions and asks more work of everyone, every day.

```svg alt="Three bands shrinking from top to bottom: batch or version, pack or commit, line of code, with an arrow that says more answers and more work" legenda="Each band is a size of thing being traced, with the question it answers. Moving down the arrow answers more questions and costs more every day."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="20" y="20" width="360" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="34" y="46" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Batch, or version</text><text x="34" y="68" font-size="15" fill="#e6edf3" text-anchor="start">who received 2.4?</text><rect x="20" y="102" width="280" height="62" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="34" y="128" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Pack, or commit</text><text x="34" y="150" font-size="15" fill="#e6edf3" text-anchor="start">which request led to this?</text><rect x="20" y="184" width="200" height="62" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="34" y="210" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">Line of code</text><text x="34" y="232" font-size="15" fill="#e6edf3" text-anchor="start">why does it exist?</text><text x="236" y="206" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">more answers,</text><text x="236" y="226" font-size="15" fill="#a9b7c6" text-anchor="start">more work</text><path d="M380 100V246" stroke="#facc15" stroke-width="2.5"/><path d="M380 254l-6 -11h12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M380 100V246"/></circle><text x="200" y="286" font-size="15" fill="#e6edf3" text-anchor="middle">Choose by the size of your question.</text></svg>
```

## Criminal law traces the passage from hand to hand
Since 2020 Brazil's Code of Criminal Procedure has defined the **chain of custody**: the procedures that maintain and document the chronological history of a piece of trace evidence, so as to track its possession and handling, from recognition to disposal. The law lists ten stages between those two points [@cpp158, art. 158-A and 158-B].

Two choices in that law are missing from software. The first: it describes **receipt** as an act of its own, with who handed over, who received, a tracking code and a signature. The danger lies in the change of hands, and that is where the law puts the record. The second: the chain begins at recognition, when somebody realises that this may matter, and not when the object reaches the laboratory. It is the upper half of Gotel and Finkelstein, as told by lawyers.

There is a difference the analogy must not hide. In forensic work, the evidence already exists and has to stay untouched. In software, the thing being traced is made to change. That is why the trace of a change needs a verb, and the trace of a piece of evidence needs a seal.

## Five neighbours that answer other questions
| Name | Question it answers | At the shop |
|---|---|---|
| Traceability | Which need led to this change, and where did it end up? | From the delivery line to the customer who paid twice |
| Provenance | Did this file really come from that code, built by that process? | Package 2.4 came from commit `d4e`; see [aula:sbom] and [aula:deondeveio] |
| Audit trail | Who did what, and when, in the live system? | Nara refunded a delivery at 14:10 |
| Decision record | Which alternatives existed, and why this one? | Charging per order and not by weight; see [aula:adr] |
| Data lineage | Which table did this number come from? | The delivery total on the dashboard; see [aula:catalogo] |

The borders matter because one is often sold in place of another. A perfect Git history gives you the author and date of every line, and no need at all. A flawless audit trail proves who pressed the button, and does not explain why the button exists. The path that climbs from the organisation's goal down to the technology, through capabilities and processes, belongs to [aula:archirastreio].

## Traceability has light users and heavy users, and the difference is intention
Balasubramaniam Ramesh and Matthias Jarke studied 26 software development organisations through focus groups and interviews. They found a wide range of practice with two distinct extremes, which they called low-end and high-end users, and built reference models with the most important kinds of link for each [@ramesh2001].

What a small team can take from it is a conscious choice. The low end connects task and commit, enough to say that nothing was forgotten. The high end also records the reason, the alternative that was turned down and who depends on it. That second description is this lesson's reading, based on the kinds of link, since we read only the abstract. High end everywhere is expensive. High end nowhere leaves the team without memory where it is needed most. The part on what happens step by step shows how to choose where to climb.

# imagine
## What the luggage tag teaches and what it hides
**Where it is right.** The same number sits in two places, on the ticket and on the case. The link is cheap at the desk and very expensive later, in the shed of lost luggage. That is the economics of the number in the commit.

**Where it misleads.** At the airport somebody attaches the tag, and the whole process stops if it is missing. A case with no tag does not board, or boards as an exception that somebody notices. In a repository, the commit with no number goes through in silence. Whoever forgets feels nothing, and the bill arrives months later, addressed to somebody else.

**What it hides.** The tag says whose case it is. It does not say what is inside or why the person travelled. Some cases hold clothes for three people, and the tag carries one name. And the number may be wrong: a wrong tag sends the case to another city with complete confidence. Those three defects, the missing reason, the mixed change and the false link, take up the rest of the lesson.

# preveja
## “Sixty per cent linked” changes when you ask whose average it is
The prediction in the first pass had four commits. Michael Rath and colleagues counted tens of thousands, in six open source projects that already had the habit of naming the task. The average share of linked commits was 60% [@rath2018, p. 1]. So how many commits had no link? The tempting answer is 40%.

Use the numbers in the paper's own table [@rath2018, p. 3]. The table below gives the commits with a link and without one, and the last column is this lesson's sum.

| Project | Commits with a link | Without one | Linked share |
|---|---|---|---|
| Derby | 3,182 | 553 | 85% |
| Drools | 1,892 | 2,947 | 39% |
| Groovy | 3,465 | 4,740 | 42% |
| Infinispan | 2,989 | 1,479 | 67% |
| Maven | 1,164 | 3,614 | 24% |
| Pig | 1,681 | 64 | 96% |
| **All together** | 14,373 | 13,397 | **52%** |

Two averages are possible, and both fit on paper. Add the six percentages and divide by six: $(85 + 39 + 42 + 67 + 24 + 96)/6 = 353/6$, or **59%**. Now add the commits: $14{,}373 / (14{,}373 + 13{,}397) = 14{,}373/27{,}770$, or **52%**.

The average of the six projects is 59%, which the paper rounds to 60%. Put all the commits together and the linked share drops to 52%, and the text itself says, a few pages on, that about 48% had no link [@rath2018, p. 3]. Both sums are right. The first gives every project the same weight. The second gives every commit the same weight, and the projects with more commits, such as Groovy, named fewer tasks.

The number that decides is the third one: the distance between 24% and 96%. Six projects with the same kind of tool and a similar habit, and results four times apart. Anyone who promises “our tool gives you 60% traceability” is describing a group, and not predicting your team.

## The missing link is not missing at random
The second common prediction is that commits with no task are an ordinary sample of the rest. Adrian Bachmann and colleagues tested it the hard way. A core developer of the Apache web server went one by one through the 493 commits of a six-week period and said what each one was [@bachmann2010, p. 2-3].

- Of the 82 commits that fixed defects, 39 were related to the bug tracker: 47.6%. Another 13 had a conversation on the mailing list, and 17 had no record anywhere [@bachmann2010, p. 6].
- The defects this developer considered **most important** were the ones discussed on the mailing list, and not in the tracker [@bachmann2010, p. 6].
- People linked in different ways. Among those who fixed the most, one linked 10 of 15 fixes, another 11 of 19, another 2 of 9. The difference between people had a p value close to 0.002 [@bachmann2010, p. 8].
- Every fix with no link touched a single file. That is a hint, and not proof: the sample is small, and the text warns that the explanations beyond the difference between people are suggestive [@bachmann2010, p. 8].

The consequence is practical. The list of linked tasks gives a crooked portrait: large changes, by careful people, on matters that fitted the system. The emergency settled by message at eleven at night is left out. If you use the linked share to say “we know 75% of what went live”, the correct sentence is “we know one kind of change well, and almost nothing about another”.

::: limite What that study allows you to say
One project, six weeks, one person classifying. The authors say that more annotators and a measure of agreement would have been better [@bachmann2010, p. 8]. The study shows that the bias **exists** there. Its size in your team can only be found by looking at your team.
:::

## We are bad at predicting how much we will need the reason
“If I need it, I'll ask.” Amy Ko, Robert DeLine and Gina Venolia followed the work of 17 people who developed software at Microsoft and noted 334 searches for information. The question “why was this code written this way?” went unanswered 44% of the time, the second worst rate on the list, and one of those searches took 21 minutes [@ko2007, p. 8]. Colleagues were the most used source, in 83 of the 334 searches, and work stood still because the person who knew was not available [@ko2007, p. 8].

One of the people observed described the reason exactly: in the long design meetings everyone speaks, a consensus is reached, and what never makes it into the document is why it was decided [@ko2007, p. 6]. The link from commit to task would not have saved that person. The task did not hold the reason either.

Notice the limit: 11 of the 17 were in teams in a bug-fixing phase, which pushes certain questions up [@ko2007, p. 8]. And it was 2007, in a single company. The order of magnitude helps; the exact percentage does not.

# rodar
## The way back depends on every link at once
The sheet in the first pass measures one link. The real question crosses four. To go from the defect in a version back to the customer who asked, the version must know its commits, the commit must know its task and the task must know the need. If one is missing, the way back stops there.

Suppose each link exists in a share $p_i$ of the changes. What share of the changes has the whole path? Almost everyone answers with the average. The right answer is a range.

::: teorema Bounds for the whole path
Let $p_i$ be the share of changes in which link $i$ exists, with $i = 1, \dots, k$, and $P$ the share in which they all exist. Then
$$ \max\Bigl(0,\ 1 - \sum_{i=1}^{k} (1 - p_i)\Bigr) \le P \le \min_i p_i $$
with no assumption about how the gaps combine.
:::

::: demonstracao
**Ceiling.** The changes with every link are among those that have link $i$. So $P \le p_i$ for each $i$, and therefore $P \le \min_i p_i$.

**Floor.** A change drops out when it lacks some link. The share that lacks link $i$ is $1 - p_i$. The share that lacks at least one is, at most, the sum of those shares, which is the case where no change loses two links. So $1 - P \le \sum_i (1 - p_i)$, and $P \ge 1 - \sum_i (1 - p_i)$. A share is never negative either.
:::

These are the Fréchet bounds, well known in probability. Apply them to a team with invented numbers, in the second column of the table.

| Link | Share of changes in which it exists | Whole path if only this link rises to 99% |
|---|---|---|
| Need to task | 80% | 83% |
| Task to commit | 90% | 74% |
| Commit to review | 95% | 70% |
| Commit to version | 98% | 68% |

With the numbers as they are, do three sums.

1. **Worst case.** Add what each link lacks: $20 + 10 + 5 + 2 = 37$. If no gaps coincide, $100 - 37 = 63$ are left, or 63%.
2. **Independent gaps.** Multiply: $0.80 \times 0.90 \times 0.95 \times 0.98 = 0.67$, or 67%.
3. **Best case.** The weakest link rules: 80%.

The last column repeats the second sum, with 0.99 in place of one of the four numbers.

No link is below 80%, the average is above 90%, and the whole path exists in somewhere between 63% and 80% of the changes. The last column shows where to invest: improving the weakest link, between need and task, takes you to 83%. Improving what is already good changes almost nothing. It is the same reasoning as the point that limits the whole, in [aula:restricao].

Gaps tend to travel together, as the Apache study showed: the emergency fix has no task, no review and no written need. That pushes the result towards the ceiling, which is good news for the share and bad news for you. The changes that lose everything are the same ones that will be investigated most.

```svg alt="Four blue bars at 80, 90, 95 and 98 per cent and, below, a yellow band from 63 to 80 per cent with a mark at 67" legenda="The blue bars are the links, one by one. The yellow band is the whole path, from worst to best case. The mark shows the value if gaps are independent. Invented numbers."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="160" y="39" font-size="15" fill="#e6edf3" text-anchor="end">request to task</text><rect x="170" y="20" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="170" y="20" width="160.0" height="26" rx="5" fill="#6aaeff"/><text x="322.0" y="39" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">80%</text><text x="160" y="75" font-size="15" fill="#e6edf3" text-anchor="end">task to commit</text><rect x="170" y="56" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="170" y="56" width="180.0" height="26" rx="5" fill="#6aaeff"/><text x="342.0" y="75" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">90%</text><text x="160" y="111" font-size="15" fill="#e6edf3" text-anchor="end">commit to review</text><rect x="170" y="92" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="170" y="92" width="190.0" height="26" rx="5" fill="#6aaeff"/><text x="352.0" y="111" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">95%</text><text x="160" y="147" font-size="15" fill="#e6edf3" text-anchor="end">commit to version</text><rect x="170" y="128" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="170" y="128" width="196.0" height="26" rx="5" fill="#6aaeff"/><text x="358.0" y="147" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">98%</text><text x="160" y="205" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">whole path</text><rect x="170" y="186" width="200" height="26" rx="5" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="296.0" y="186" width="34.0" height="26" fill="#facc15"/><path d="M304.0 182V216" stroke="#fb8b8b" stroke-width="3"/><text x="290.0" y="205" font-size="15" fill="#facc15" text-anchor="end">63%</text><text x="336.0" y="205" font-size="15" fill="#facc15" text-anchor="start">80%</text><text x="304.0" y="234" font-size="15" fill="#fb8b8b" text-anchor="middle">67%</text><text x="200" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">The yellow band never passes the worst link.</text></svg>
```

## When writing the link pays for itself
Writing costs a little, always. Searching costs a lot, sometimes. Call $c$ the time to write and check the link, $S$ the time saved when somebody needs it and $q$ the chance that somebody will. The link pays for itself when $q \cdot S > c$, that is, when $q > c / S$.

::: exemplo Thirty seconds against forty-five minutes
The numbers are invented. Writing the number and rereading the task takes 30 seconds. Rebuilding the reason without the link takes 45 minutes, which is 2,700 seconds. The break-even point is $30 / 2700 \approx 1.1\%$. If more than one change in 90 is investigated one day, the link is worth it.

Now change the kind of link. Connecting every line to a requirement, by hand, takes 20 minutes and saves the same 45. The break-even point rises to 44%. Almost no change is investigated that often.
:::

The sum explains why the link in the first pass is worth it for almost everything and the full matrix is worth it for almost nothing. It also says where to climb: in money, security, personal data and legal rules, $q$ and $S$ are larger. Matthias Heindl and Stefan Biffl tested the idea in a case study, tuning the detail of tracing to the value, risk and volatility of each requirement. The effort was around 35% of full tracing, and the riskier or more volatile requirements deserved more detail [@heindl2005]. It is one case. It shows that you can spend a third, and not that the rest was useless.

Two terms are left out of the formula and carry real weight. The **wrong** link has a negative value: it sends the investigation to the wrong place with confidence. And $S$ grows with time, because the person who knew moves to another team. A sum done in the week of the release always underestimates the link.

## Whoever writes is not whoever reads
If the sum works for the organisation, why is the link missing? Because it does not work for the person. Whoever writes pays $c$ today. Whoever saves $S$ is somebody else, eight months from now.

Gotel and Finkelstein described that conflict between those who establish the trace and those who use it. The person in a position to record sees an optional, low priority task, with an imbalance between the work and the benefit. The person who needs the record cannot say beforehand everything they will want. And they warn that technology alone will not solve it, because the problem is social [@gotel1994, p. 4-5].

Economics calls this an externality: the benefit escapes the person who pays. There are three known ways out, and each has a price.

1. **Lower the cost until it disappears.** The tool creates the branch with the task number already in it, and the link is born as a by-product of the work. This is the sturdiest way out. The price is that an automatic link inherits the mistake: a branch created on the wrong task means a wrong link in every commit.
2. **Give the benefit back to whoever writes.** The same link builds the release notes, closes the task by itself and spares people the question “how is it going?”. Vlad Stirbu and Tommi Mikkonen took that road in medical software: they added tracing to GitHub so that the team would work as usual and the required documentation would come out of the process itself [@stirbu2021, p. 1-2]. It is a proposal with a prototype, and not a measurement of effect.
3. **Make it compulsory.** A check refuses any delivery with no number. It works the same day and has a predictable effect: a task called “miscellaneous” appears, with 212 commits linked to it and no information. Make compulsory only what you also check for quality.

The most direct survey of the subject is by Marcela Ruiz, Jin Yang Hu and Fabiano Dalpiaz, with 55 responses and 14 interviews. Cost appears as a brake, and even so those who responded believe the expected benefit is larger. Tracing is done by hand in most cases, and nobody expects automation to replace people [@ruiz2023]. These are perceptions from those who agreed to answer about tracing, probably people who already care.

## How much the trace helps you find the guilty change
A defect appeared between version 2.3, which worked, and 2.4, which fails. Between them there are $n$ commits. If you have a test that shows the failure, you can test the commit in the middle, discard half and repeat. Git does this with `git bisect` [@gitbisect]. The number of tests is, at most, the logarithm of $n$ in base 2, rounded up.

| Commits between the versions | Tests | Lines to read at the end, with 6,400 changed lines |
|---|---|---|
| 64 small ones | 6 | about 100 |
| 8 medium ones | 3 | about 800 |
| 1 only, everything together | 0 | 6,400 |

Putting everything into one commit saves six automatic tests and charges you 6,300 more lines of reading. The sum uses invented numbers and commits of equal size. Its direction does not depend on that: the search costs little at each level, and the size of the last step is the size of your commit.

And when no test reproduces the failure? There is a family of programs, called SZZ, that looks at the lines that were repaired and goes back through the history to see who wrote them last. Giovanni Rosa and colleagues compared versions of it against cases in which the developers themselves had written, in the fix, which commit created the defect. The most precise version was right in 66% of what it pointed to. The one that found the most recovered 72% of the culprits, and only 9% of what it pointed to was correct [@rosa2021, p. 8]. Compare that with the cost of writing “fixes a mistake from commit `a1f`” on the day of the fix.

## The link vanishes at the join, and nobody deleted anything
There is a loss that does not depend on forgetting. Many teams merge the commits of a branch into one before taking them to the main line, with `git merge --squash`. The history stays short and clean. See what happens to a well written link. The example uses a **trailer**, a closing line in the format `key: value` that Git can read [@gittrailers].

| Where | Commit message | Closing line | Does the link exist? |
|---|---|---|---|
| On the working branch | “Charge one delivery per order” | `Task: SHOP-12` | Yes |
| On the main line, after the merge | “Delivery tweaks” | None | **No** |

We made this merge in a test repository, and Git gave back exactly that: `SHOP-12` on the branch and an empty field on the main line.

On the branch the link exists. On the main line, where the version comes from, it has gone. Whoever wrote the commit did everything right. The message that counts is the last one, written by whoever merged, and it says “Delivery tweaks”. If the branch is deleted afterwards, as it usually is, the original goes too.

The lesson is general: **check the link at the point where the version is born, and not at the point where the person works**. The check in the first pass has to look at the main line. And the message of the merge is the message that will last.

# linhas
## Five links, each with its own way of failing
The drawing in the first pass shows five records. Between them there are links that fail for different reasons, and so they need different remedies.

| Link | What it proves | How it fails in silence | Who notices first |
|---|---|---|---|
| Need to task | That somebody needed this | The task describes the solution, and the original request stayed in a conversation | Whoever has to decide whether it can be undone |
| Task to commit | That this change served this task | Swapped number, a “miscellaneous” task, a change hitching a ride | Whoever investigates the defect |
| Commit to review | That another person read it | Approval without reading, or a change made after approval | Almost nobody |
| Commit to version | That this went live | A package built outside the process, a tag that was moved | Whoever tries to reproduce the defect |
| Version to use | That the need was met | Nobody goes back to look | The customer, who still pays for two deliveries |

**The first link asks for a conversation.** No tool writes down why the customer complained. The task gets an origin line: who, when, in what words, and where the conversation is. The full model of a task belongs to [aula:ticket].

**The second asks for a habit and a check.** It is the one in this lesson.

**The third asks for a repository rule.** Version 1.2 of the SLSA specification, created by industry consensus for the security of the software supply chain, has a track devoted to source code, with four levels. At level 2, the history of the branch is continuous and cannot be rewritten, and the system issues attestations of when the change was made, by whom and under which controls. At level 4, two trusted people review every change to protected branches [@slsa]. The text defines levels of trust. It does not claim that whoever reaches them has fewer defects.

**The fourth asks for a machine.** The process that builds the package writes the identifier of the commit into it. That is the subject of [aula:deondeveio], and the cryptographic proof belongs to [aula:sbom].

**The fifth asks for a date.** The task closes when somebody checks that the double deliveries have stopped, and not when the change goes in. It is the only link that shows whether the work was good for anything, and it is the one that appears least in the tools.

## A message that outlives the task system
The link is a pointer, and a pointer points at something that may vanish. Companies change task systems. When they do, `SHOP-12` becomes a number with no owner.

Yingchen Tian and colleagues studied what makes a good commit message in five open source Java projects. The most common expectation, in articles, guides and among 30 experienced people consulted, is that the message says **what** changed and **why**. They classified 1,597 messages by hand, and about 44% needed improvement. The most common gap was the reason [@tian2022, p. 4 and 6].

The same text records a disagreement that strikes this lesson squarely. One school says that the link to the task is the best way to give the reason, because it leads to the whole discussion. Another says that links age and, when they break, take the reason with them. The study adopted the first view and counted a link as a reason [@tian2022, p. 4]. In other words: the 44% would be higher if the other school were measuring.

You do not have to choose. Put the reason in a sentence and the number on a line of its own:

```
Charge one delivery per order, and not per box

Orders with two boxes paid for delivery twice.
The rule by weight was left for SHOP-19.

Task: SHOP-12
Undo-by: turn off "single_delivery"
```

The first line says what changed. The second part survives a change of system. The last is for machines and for people in a hurry. The `Undo-by` key is an idea of this lesson: in an emergency, the information most sought after is how to go back. The general way to write the message belongs to [aula:mensagem].

## The name of the link says what you may conclude from it
“Linked to” is a weak link. Whoever finds `SHOP-12` in a commit does not know whether it fulfils the task, fixes a mistake in it, prepares the ground or undoes it all. Four names settle almost every case:

- **Implements.** The task may close when this commit goes live.
- **Fixes.** There is an earlier commit with a defect, and the message says which one.
- **Prepares.** It changes nothing for users. Closing the task here would be a lie.
- **Reverts.** The need is unmet again, and the task reopens.

The fourth is the most forgotten and the most dangerous. A report that counts links sees the original commit and the one that undid it, adds up to two and concludes that the task is very well served.

## Linux uses named links, and still loses the conversation
The Linux kernel is maintained by a community spread around the world, with no single task system. Its contribution rules show another solution to the same problem. Every change begins by describing the **problem**. A fix carries a `Fixes:` line, with the identifier of the commit that created the defect and its title. `Link:` points to the discussion. `Reported-by:` credits whoever raised it, and comes with `Closes:` and the address of the report [@kernelpatches].

Three details are worth copying.

- The title goes with the identifier. If the identifier fails, the text still identifies the commit.
- The rule asks for the link **and** an explanation that can be understood without external resources. It is the way out we proposed above for the quarrel between the two schools.
- To name a person on almost all those lines you need their permission [@kernelpatches]. Traces have manners too.

And still the conversation gets lost. Ralf Ramsauer, Daniel Lohmann and Wolfgang Mauerer studied what happens before a change enters the repository. The versions of a change travel by email, are criticised and redone, and at integration the connection between the message and the commit disappears. They rebuilt it through similarity of content, with high results against a reference set made by hand [@ramsauer2019, p. 1-3 and 10]. The motive of the work matters to any regulated industry: without that connection, there is no way to show that an open process meets what a safety standard demands [@ramsauer2019, p. 1].

It is the squash of the previous part on a planetary scale. What gets lost is the same: not the change, but the path that led to it.

## Those who deal with lives also choose where to stop
You might expect the American space agency to demand everything of everyone. NASA's software engineering rule asks for tracing in both directions and varies the demand with the **class** of the system [@nasaswe052].

| Link required in both directions | Classes A, B and C | Class D | Class F |
|---|---|---|---|
| Higher-level requirement to software requirement | yes | no | yes |
| Requirement to system hazard | yes | yes | no |
| Requirement to design | yes | no | no |
| Design to code | yes | no | no |
| Requirement to verification | yes | yes | yes |
| Requirement to failure found | yes | yes | yes |

Read the last two rows. What nobody is excused from is connecting the request to the test and the request to the failure. What goes first is the connection to the software. The order is almost the reverse of what repository tools offer, because in them the link to the commit is the cheapest. Cheap and necessary are different questions.

## One commit for three tasks undoes the link
The link assumes that a change has one subject. Kim Herzig and Andreas Zeller classified more than seven thousand changes by hand in five Java projects and called **tangled** those that mixed subjects. Up to 15% of the defect fixes were like that. It sounds small. The effect is larger than the cause: taking the tangled ones into account, they worked out that at least 16.6% of the files, on average, were associated with defects they had nothing to do with [@herzig2013, p. 1].

Nine years later, a large group led by Steffen Herbold looked line by line, with four people voting on each. In commits that fix defects, they estimated that only 17% to 32% of the changed lines repaired the defect. The rest was tests, documentation, tidying. Counting only the lines that go live, the share rises to between 66% and 87% [@herbold2022, p. 5].

The two studies support a modest conclusion: “this line was changed in the commit for SHOP-12” and “this line exists because of SHOP-12” are different sentences. The second requires commits with a single subject. A change that hitches a ride goes into a commit of its own, even a small one, and how to split it is in [aula:commit].

## The link can live inside the software, and then it shouts when it breaks
So far the link lives in the message. One school wants it inside the program. The most common way is the test: `test_single_delivery_per_order` connects the need to a proof that runs. If anyone undoes the rule, the test fails and says its name. It is the link that NASA does not waive for any of the classes in the table.

A proposal from 2026 goes further. Thorsten Schlathölter suggests generating, from the list of requirements, a name inside the software itself for each one. Functions and tests refer to that name. When the requirement is withdrawn, the program that still refers to it stops compiling [@schlatholter2026, p. 1-2]. The stale link becomes an error on the screen, and not a surprise in the audit. It is one person's proposal, illustrated with an example, with no evaluation in use; the text is worth reading for the idea.

| Where the link lives | When it breaks | Price |
|---|---|---|
| In a separate spreadsheet | In silence | Somebody updates both ends |
| In the commit message | It no longer changes; it stands as history | What it points to may vanish |
| In the name of a test | The test fails | It covers only what can be tested |
| Inside the software, generated from the requirement | It does not compile | It ties the software to the requirements system |

The rows do not compete. The message tells you why the change **was made**. The test says whether the need **is still met**. If you have only the message, you do not notice that another task undid the rule. If you have only the test, you do not know whom to ask whether it still makes sense.

## Four measures, and the one missing from almost every dashboard
The linked share is the first measure, and it is the easiest to fool. An honest set has four.

1. **Completeness.** Of the changes that went live, how many have a link? It is the sum in the first pass.
2. **Correctness.** Of the links that exist, how many point to the right place? It needs a person to read a sample.
3. **Reach.** In how many changes does the path run from use back to need, without stopping halfway?
4. **Response time.** With a real defect in hand, how many minutes until somebody reaches the original request?

The second is often missing because it takes work. It takes less than it seems, if the sample is drawn at random.

::: teorema The rule of three
If you check $n$ randomly drawn links and find none wrong, you may state, with 95% confidence, that the share of wrong links is below about $3/n$.
:::

::: demonstracao
If the wrong share is $e$, the chance of drawing $n$ links and finding none wrong is $(1 - e)^n$, with many links in total. We look for the largest $e$ that still leaves that chance at 5%: $(1 - e)^n = 0.05$. Taking logarithms, $n \ln(1 - e) = \ln 0.05 \approx -3.00$. For small $e$, $\ln(1 - e) \approx -e$, and therefore $e \approx 3/n$.
:::

Thirty links checked with no mistake guarantee less than 10% wrong; by the exact sum, 9.5%. A hundred guarantee less than 3%. If one mistake appears in the thirty, the limit rises to about 15%. Thirty links are an hour's work for two people, once a quarter. Draw them at random for real: checking the latest thirty measures the memory of those who still remember.

# quebre
## The link with a valid number can be the most misleading
In the first pass, the pattern that was too wide produced a visible error: `UTF-8` written down as a task. The expensive errors are the silent ones. The paper by Rath and colleagues opens with a real example: in 2012, in the Groovy project, somebody wrote `GROVY-5082`, one “O” short. A search for the correct number never finds that commit [@rath2018, p. 2]. It is a gap that looks normal. The opposite exists too and is worse: typing `SHOP-21` instead of `SHOP-12`, when both tasks exist. The automatic check accepts it, the review lets it through, and the delivery change becomes part of the history of the customer register.

| Defect | Does the automatic check see it? | What shows that it exists |
|---|---|---|
| No number | Yes | The count in the first pass |
| A number that does not exist | Yes | The lookup in the list of tasks |
| A number that exists and is the wrong one | No | Reading a sample |
| Right number, task with no reason | No | Trying to answer “why?” |
| Right number, change with two subjects | Hardly ever | Reading the commit |
| Right link on the branch, lost at the merge | Only if it looks at the main line | Checking when the version is built |

The automatic check covers two of the six rows. That does not make it useless. It makes the sentence “our tracing is at 98%” dangerous.

## An aircraft where the chat knew and the record did not
On 5 January 2024 an Alaska Airlines Boeing 737-9 lost in flight the panel that closes an unused exit in the fuselage. Seven passengers and one member of the crew had minor injuries. The American transport safety agency, the NTSB, published its investigation in 2025 [@ntsb2025, p. i]. The report is, among other things, a study of traceability.

The story begins four months earlier, in the factory. An inspection found five faulty rivets beside the panel. To replace them the panel had to be opened, and to open it four bolts had to come out. The company's rule said that disturbing an installation already accepted requires a **removal record**. The record cancels the earlier approval, lists the steps to restore the part and asks for new signatures [@ntsb2025, p. 43-45].

The record was never created [@ntsb2025, p. 46]. The panel was closed without the bolts, and no inspection of the closure took place [@ntsb2025, p. xi].

What makes the case precious is the other channel. The factory had a communication tool, separate from the records system, in which teams asked one another for help. The messages there **were not production records** [@ntsb2025, p. 44]. And the chat knew everything.

- On 17 September, one message says that the door will have to be opened or removed. Another, the same day, warns that if there is a removal it must be written up first [@ntsb2025, p. 47-48].
- On the 18th, a message reports that the door is being opened [@ntsb2025, p. 48].
- On the 19th, employees exchange texts about refitting the interior. A photograph shows the panel closed, with three of the four points visible and no bolt in any of them [@ntsb2025, p. 50-51].
- On the 20th, the inspector gives the final signature. She said that signing did not involve looking at the aircraft, but checking in the system that every step of the rivet repair had been signed [@ntsb2025, p. 53].

```svg alt="A timeline with two columns. In the record column, nothing on 17, 18 and 19 September and everything signed on the 20th. In the chat column, three messages about the door and the bolts" legenda="Read from top to bottom. On the right, what people were saying. On the left, what the official system held about opening the plug. The phrases are summaries of the report."
<svg viewBox="0 0 400 380" font-family="system-ui"><rect width="400" height="380" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">the record</text><text x="384" y="30" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">the chat</text><path d="M200 44V318" stroke="#475569" stroke-width="2"/><rect x="174" y="62" width="52" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">17/9</text><rect x="14" y="50" width="150" height="54" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="89" y="83" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nothing</text><rect x="236" y="50" width="150" height="54" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="311" y="73" font-size="15" fill="#e6edf3" text-anchor="middle">a removal must be</text><text x="311" y="93" font-size="15" fill="#a9b7c6" text-anchor="middle">written first</text><rect x="174" y="132" width="52" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">18/9</text><rect x="14" y="120" width="150" height="54" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="89" y="153" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nothing</text><rect x="236" y="120" width="150" height="54" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="311" y="143" font-size="15" fill="#e6edf3" text-anchor="middle">the door is being</text><text x="311" y="163" font-size="15" fill="#a9b7c6" text-anchor="middle">opened</text><rect x="174" y="202" width="52" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">19/9</text><rect x="14" y="190" width="150" height="54" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="89" y="223" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nothing</text><rect x="236" y="190" width="150" height="54" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="311" y="213" font-size="15" fill="#e6edf3" text-anchor="middle">photo of the plug</text><text x="311" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">with no bolts</text><rect x="174" y="272" width="52" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="292" font-size="15" fill="#e6edf3" text-anchor="middle">20/9</text><rect x="14" y="260" width="150" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="283" font-size="15" fill="#e6edf3" text-anchor="middle">all signed,</text><text x="89" y="303" font-size="15" fill="#a9b7c6" text-anchor="middle">all complete</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M200 44V318"/></circle><text x="200" y="346" font-size="15" fill="#e6edf3" text-anchor="middle">A record only checks what was opened in it.</text><text x="200" y="368" font-size="15" fill="#a9b7c6" text-anchor="middle">Dates in September 2023.</text></svg>
```

Read the last line again. The inspector did what the process asked, and checked the completeness of the links. Every link that existed was correct. **One was missing that nobody knew ought to exist**, and a records system does not report the absence of something that was never opened. The investigators could not find out who opened the panel or who closed it, even with emails, messages, photographs, timecards and interviews [@ntsb2025, p. 46 and 50-52].

Why was the record missing? The report does not stop at one person's slip. Opening that panel was rare. The person most experienced in it was on leave on both days, and the manager, by the account of a team lead, asked somebody who had never done it [@ntsb2025, p. 49-50]. The instruction on when to create the record was complex and already featured in 16 compliance issues with the aviation authority [@ntsb2025, p. 63]. The probable cause given is the company's failure to provide enough training, guidance and oversight for people to follow the removal process [@ntsb2025, p. xii].

::: exemplo The same scene in a software team
The task was to correct the rounding of the delivery charge. To test it, somebody turned off the stock check on the server. It is in the team chat, at 16:20: “turned the check off, will turn it back on later”. The fix goes in with a number, a review and a version, all green. The check is still off. No link is wrong. What is missing is the record of a change that did not go through the repository.
:::

The lesson for the team fits in a sentence: **preparatory work is a change too**. If doing A meant undoing B, B gets its own record there and then, with who restores it. And the last check looks at the thing, and not only at the paperwork about the thing.

## Without knowing what is live, the repair makes the damage worse
The link between commit and version looks like the dullest in the chain. The brokerage Knight Capital shows what it is worth. In 2012 a new program was installed on seven of eight servers. The eighth kept the old one, and abandoned code came back to life. There was no written procedure for the installation, no second person to check, and nobody noticed [@sec2013, p. 6 and 8]. Another lesson tells the story of the reused flag, in [aula:explicito]. What matters here is what came next.

With wrong orders going out by the million, the team acted: it removed the **new** program from the seven servers where it was right. Those seven started doing the same as the eighth, and the problem multiplied [@sec2013, p. 8]. The loss passed 460 million dollars [@sec2013, p. 6]. Before the market opened, an internal system had already sent 97 automatic messages naming the error. They had not been designed as alerts, and people generally did not read them [@sec2013, p. 6-7]. Once again, the chat knew.

Going back assumes you know where you came from and where you are. A list of eight lines, “server, version, commit”, answered the question that was missing: which of them is different from the others? The regulator's order does not say that such a list would have avoided the loss, and this is the lesson's own reading. What it documents is the missing procedure and the effect of acting blind.

## What the research supports about the benefit
The first pass quotes the best result available: 71 people, 24% faster and 50% more correct answers with the links [@mader2014]. It is worth knowing how much it can bear. It was a laboratory experiment, with two systems and maintenance tasks, and the links given to people existed and were correct. It measures the value of **using** good links. It does not measure the cost of keeping them, or what happens when one in ten is wrong.

The second pillar comes from real projects. Patrick Rempel and Patrick Mäder measured the completeness of tracing in 24 medium to large open source projects and compared it with the defect rate, in a multi-level Poisson regression. In three of the four activities studied, more completeness came with fewer defects. The abstract concludes that completeness decreases the expected rate [@rempel2017].

“Decreases” is more than the design of the study delivers. Projects were not drawn at random to trace more or less. A team with time, careful review and low turnover tends to link more **and** to make fewer mistakes. Regression removes the differences that were measured, and a team's calm is seldom measured. Treat the result as an association consistent with the benefit, from a careful study.

The overall picture is in the mapping study by Fangchao Tian and colleagues, with 63 studies from 2000 to 2020. In 51 of them, 81%, tracing had not been evaluated in an industrial setting. Only two reported adoption and measurement in real practice, and no paper was signed solely by practitioners [@tian2021, p. 9 and 24]. The authors ask for stronger industrial evidence.

| Sentence | What supports it | How to say it without exaggeration |
|---|---|---|
| “Tracing speeds up maintenance” | An experiment with 71 people | “In a laboratory, with correct links, it did” |
| “Tracing reduces defects” | An association in 24 projects | “Projects with more complete tracing had fewer defects” |
| “The return is so many times the cost” | We found none in this search | “In our team, we measured it like this” |

## Bad records have good reasons
Harold Garfinkel and Egon Bittner studied the records of a psychiatric clinic in California in the 1950s. Information was missing from most of the folders. The first guess is carelessness. Garfinkel reached another: people recorded according to what was, for them, the right way of working. The records were poor for anyone who wanted statistics. For those who worked in the clinic they were good enough, as long as the reader knew the people, the procedures and the shared history. The original text is from 1967; here we follow the reading by Rob Procter and colleagues [@procter2022, p. 6].

The idea turns the “tweaks” commit of the first pass inside out. On the day it was written it was adequate: the four people in the team knew what it was about. The record did not get worse later. Its reader changed. The message was written **for insiders**, with everyone's knowledge as part of the text, and was read from outside, by somebody without that knowledge.

That changes what you ask of the team. “Write better messages” sounds like a telling-off and does not say what to do. “Write for a person who joins the team in a year” supplies a reader. It is a matter of inclusion as well. The person who arrived last week, the one who works in another time zone, the one who was not at lunch, the one who would rather read than ask: all of them depend on what is written. A poor record preserves the power of those who already know.

There is an honest limit. Writing everything for every possible reader has no end, and anyone who tried would deliver nothing. The break-even point in the previous part says where to stop.

## When the machine suggests the link
If links are missing, why not ask a program to find them? The idea is old, and the numbers deserve a calm reading.

Rath's classifier used text and process: who did it, when, which files. In commits that **already had** a number, suggesting three tasks brought the right one 96% of the time, at the price of two wrong suggestions for every right one: a precision of 33% [@rath2018, p. 1 and 8]. The hard test was on commits with no number, judged by four people. Adding up the six sets in the table, the program suggested 168 pairs, and 29 were true: 17% [@rath2018, p. 9]. One of the reasons given is that many of those commits did not belong to any task. The program was looking for a link that did not exist.

Language models have improved the picture without completing it. In 2026 Nouf Alturayeif and colleagues tested eight models on four data sets. With good instructions, the method beat earlier ones in most comparisons. Their conclusion is restrained: the method finds around 60% to 70% of the true links, that is still not enough to do without human review, and the place of the tool is as support [@alturayeif2026, p. 38-39]. The links they tested connect requirements to design, tests and regulations, and not commits to tasks.

And the human review? Here is the most uncomfortable result. Alex Dekhtyar, Jane Huffman Hayes and colleagues gave people lists of suggested links, of varying quality. Those who received poor lists improved them a great deal. Those who received **good** lists tended to make them worse: they accepted false links and removed true ones. Later studies saw two warning signs, taking too long over a link and reversing a decision, with samples too small to settle the matter [@chitre2018, p. 2; @cuddeback2010].

One possible explanation is lack of context. Yalin Liu and colleagues showed the reason beside each suggested link and saw people who did not know the domain judge better. They were eight graduate students and 30 links, and the effect vanishes when each domain is examined separately [@liu2022, p. 8-9]. It is a hint, and not a rule.

::: exemplo A protocol that respects those numbers
1. The tool suggests at commit time, when whoever wrote the change still knows the answer. One question per change, with at most three options and the option “none”.
2. The suggestion shows its reason: “same file as SHOP-12, task opened two days ago”.
3. A link confirmed by a person and a link supposed by a machine are marked differently, for ever.
4. Bulk recovery of the past only with a goal and a checked sample. A supposed link does not go into evidence for an audit.
:::

The third item is the one most often forgotten. Once mixed, the two kinds look identical, and the doubt contaminates them all.

## A correct link ages too
A link that is right today may be wrong in two years without anyone touching it. The task is renamed, the system is replaced, the requirement changes and the software still points to the old version. Research describes the maintenance of links as cumbersome, error-prone and costly, and a stale link brings down the safety argument that leant on it [@antoniol2017, p. 33].

Put a number on it to feel the size. If 2% of the links stop being valid each month, at random, $0.98^{12} \approx 78\%$ are left after one year and $0.98^{24} \approx 62\%$ after two. The rate is invented. Measure yours with the same sample of thirty, read again a year later.

The sum changes the advice according to the kind of link. The one from commit to task is a **historical fact**: on that day, the change served that request. Such facts hardly age, if the destination is still legible. The one from requirement to the software **in force** is a statement about the present, and it rots with every change at either end. A small team that keeps the first kind well is better off than a large team that created the second kind in one big push and never looked again.

## The link becomes surveillance when the question changes
The same records that answer “why did this change?” answer “how many tasks did Nara close?”. Nothing in the tool separates the two questions. What separates them is a promise the team makes, and it is usually broken without notice, on a new dashboard.

When the link starts to earn points, three things change. Those who help others disappear, because review, conversation and investigation leave little trace. Those who solve the hard case look slow. And the record adapts: tasks are cut into slices to yield more, and the commit names the task that pays. This sequence is an argument of this lesson, consistent with what is known about measures that become targets; in this search we found no study that measures it in links between commit and task.

The Apache data gives one more reason to refuse the scoreboard. People linked in very different ways, and the study suggests influences such as the size of the change and experience [@bachmann2010, p. 8]. Comparing people by their linked share is comparing the kinds of work that happened to land on each of them.

There is an obligation too. The name in the commit is personal data. Using it to understand a change and using it to assess somebody are different purposes, and the second needs a legal basis, transparency and a conversation. The law is the subject of [aula:lgpd]; for your own case, speak to the data protection officer or a lawyer. The rule for living together fits on one line: **the dashboard shows the version, the system and the task, and never a ranked list of people**.

## The person who wrote the right link was the first to be found
A fictional chain of opticians delivered 212 pairs of glasses with the lens turned a few degrees out of place. Whoever wears them gets a headache and blames the new frame. At ten in the morning, a franchisee threatens to go to the press. At four minutes past ten, the team already has a commit: “LENS-88, rounds the lens axis, requested by the laboratory”. Author: Mirela.

The link did what it promises. In four minutes it led from the defect to the change, the request and the version. Adalgisa, the director, writes to the group: “who is Mirela?”.

The full answer took three days. The rounding on its own bent no lens at all. In the same week, somebody had adjusted the cutting machine, which began to round as well. That second adjustment had no task, no commit and no date. It was found because Josias, head of the laboratory, said on the Thursday: “I think that was me”.

Notice the unfairness built into the method. **The trace lights up those who recorded.** Those who did not record only appear if they speak. Between 10.04 on Monday and Thursday afternoon, one careful person carried alone an error in two parts. The whole team watched, and drew a conclusion about well-written commits.

Adalgisa had a reason too. By 6 p.m. she had to say something to 40 franchisees, and “we are looking into it” sounds like an excuse. A name closes the conversation. And she did not yet know that there was a second cause: nobody did. Josias, for his part, was afraid of losing his post, and it took him three days to overcome the fear. Calling that cowardice is comfortable for anyone who was not in his place.

**The order that came next.** The following week, the director demanded a link on 100% of changes, with a report on Fridays. The rate went from 61% to 98% in a month. Aurélio, the chain's principal, drew 40 changes at random and looked at the time when each link had been written. Twenty-six were from a Friday, between 4 and 6 p.m., days after the work. The number rose, and the memory it was meant to keep had already gone.

An experiment from another field shows how large that gap can be. Arthur Stone and colleagues asked people with chronic pain to note down their pain three times a day, at set times. Forty of them used a paper diary that, without their knowing it, recorded when it was opened. By the dates written in it, 90% of the entries were on time. By the sensor, 11%. On 32% of days the diary was never opened, and yet almost all the entries for those days were reported as made on time. With an electronic diary, which accepted entries only at the set time and prompted with a sound, 94% were on time [@stone2002]. Two cautions: part of the team worked for the company behind the electronic diary, and patients noting pain are not programmers noting tasks. What carries across is Aurélio's question: **was the record made when the thing happened, or when the demand arrived?**

**The decision.** Aurélio saw two defensible ways out.

Keep the report and tighten it: refuse a change with no link at the moment of delivery. Adalgisa gains a true number to show the franchisees. The laboratory, which does not go through that gate, stays invisible.

Drop the report and change the question: the dashboard now shows **defects whose cause was found within a day**, and machine adjustments get a line in a shared logbook. It measures what matters and includes Josias. But the director spends a quarter without the 98% she had already announced.

He recommended the second, with a condition only Adalgisa could meet. She wrote to the chain: “the cause was two adjustments added together. One was recorded, and that is why we found half the answer in four minutes. The other was not, because we never gave the laboratory a place to record it”. One franchisee replied that this was washing their hands of it. A name would have sounded better, for a week.

::: exercicio The message at four minutes past ten
The link has pointed to someone on your team, the cause is not settled yet, and the director asks “who was it?”. Write the reply to the director, to be read in two minutes, and the message to the person it points to. Then say where, in your company, a change can happen without leaving a trace.
:::
::: solucao
To the director: “At 10.04 we found a change linked to the defect, requested by the laboratory and reviewed by two people. It does not explain everything. At 5 p.m. I will tell you what we have ruled out. For the franchisees, you can already say this: cutting has stopped, and the 212 customers will receive new lenses.” To the person: “Your record saved us days. Your name is on the commit and is not going into the outside message. I'd like your help to find what is missing. How are you?” Places with no trace tend to be a machine's settings, a spreadsheet of parameters and the adjustment made over the phone.

**Marking, from 0 to 5.** Separates the change that was found from a proven cause (1). Gives the director something she can say today (1). Does not send the name outside, nor lie if asked (1). Speaks to the person before they hear it from others (1). Points to a real place with no trace, and who uses it (1).
:::

**One step up.** A principal designs the trace with the worst day in mind: if it only reaches those who program, the blame will live with those who program. A director rereads her own sentence from ten in the morning. With “who is Mirela?”, she taught the whole company the price of a clear commit, and the Friday links were the answer. The question that would have brought Josias forward on Monday was a different one: “what else changed that week, anywhere?”.

## In Brazil, the rule speaks of operations, and the research speaks of strategy
Banks hear that “the Central Bank demands traceability”. It does, of something else. Resolution CMN 4,893 deals with cyber security. Since the amendment of December 2025 it has said that traceability mechanisms must cover **transactions and operations**: audit trails of end-to-end processing, a defined retention period and secure storage of the trails. The same article orders the controls to be applied in the development of systems too [@cmn4893, art. 3]. The text mentions neither commit nor task. Connecting change and request is a good way to support those controls, and presenting it as the letter of the rule is a mistake that the first attentive auditor will take apart. The full treatment is in [aula:rastrear5274].

Brazilian research has looked less at the tool and more at the lack of intention. At PUC-Rio, Marcelo Coutinho started from teams that write business rules inside the database and hardly ever connect that code to the requirement. He proposed beginning with **usage goals**: what we will trace for, who uses it, in which task. A link that no goal asks for is superfluous and should go. He acknowledges that the whole process may not pay off in small projects or in those that change little [@coutinho2014, p. 5, 47 and 65]. At the University of São Paulo, Sávio Aleixo combined a systematic review and a case study and found, in the literature, many reported problems and few explicit benefits [@aleixo2021]. At the Federal University of Ceará, Vitor Lima tackled the final stretch, from build to deployment. He showed that events are scattered across the repository, the integration tool, the package registry and the environment controller, and treated tracing as a problem of structuring events [@lima2026]. Of the last two we read the abstract.

Together the three sketch the whole road: goals before, data in the middle, events at the end. None of them measures the effect over years of use. It is a good place for new research.

## When not to trace
- **A prototype with a date to die.** One line at the start, “this will be deleted in 30 days”, is worth more than a hundred links.
- **A one-person project with no external obligation.** Write the reason in the message. The task system is optional.
- **Typing slips, dependency versions, formatting.** A “maintenance” category, agreed beforehand, avoids the task invented to please the check.
- **When nobody has ever asked the question.** If in a year the way back was never used, cut the detail by half and see whether anyone misses it.

# agora
## For Monday: thirty minutes with a real defect
Before buying a tool or creating a rule, walk the way back once. Choose a real defect from recent weeks and two people, preferably one who did not work on it. Start the clock.

1. **Which version is it in?** Write down how you found out.
2. **Which commits went into it?** If the answer comes from memory, write “memory”.
3. **Which task does each suspect commit belong to?**
4. **Who needed this, and in what words did they ask?** Read the task aloud.
5. **What else was done so that this change could go in?** Look in the team's conversations, and not only in the repository. It is the aircraft panel question.
6. **How do we go back?**

Stop at thirty minutes, even if you have not reached the end. The place where you stopped is the link to repair first. Repeat in three months with another defect and compare where you stopped.

## A one-page agreement
The text below belongs to a fictional team. Each row answers a decision from this lesson.

| Item | What was agreed |
|---|---|
| Questions we want to answer | Why did it change? Who checked it? Which version did it go into? How do we go back? |
| Grain | A commit on the main line. We do not link lines or files |
| Compulsory link | `Task: SHOP-n` in the commit that enters the main line |
| Exemption | Typing slips, formatting and dependencies use `Task: maintenance` |
| Reason | One sentence in the message, even with the task number |
| More detail in | Money, security, personal data, legal rules: the task names the origin and the test that proves it |
| Change outside the repository | Becomes a task at once, with who restores it and by when |
| Who checks | A program, on the main line, when the version is built |
| Sample | 30 links drawn at random each quarter, read by two people |
| Forbidden use | Comparing people |
| Validity | Reviewed in six months. A link nobody used goes |

The “forbidden use” row has to be written down and signed by whoever could break it.

## Four objections that will come up, and what to answer
**“This is bureaucracy.”** It may be. Show the sum of $c$ and $S$ with the team's own numbers and offer the review date. If nobody uses the link in six months, it goes. Bureaucracy is a record without a reader.

**“The tool already does it.”** It makes the link between the branch and the task. Ask to see the message that reached the main line and the origin written in the task. If both are good, the person is right, and you have gained an hour.

**“It's all in the team chat.”** It was in the aircraft factory too. Chat is excellent for warning and terrible for proving absence: nobody searches it for something they do not know happened. The rule that works is short: if the chat changed the system, it becomes a task the same day.

**“We need 100%.”** Ask 100% of what. The last typing slip linked to an invented task raises the number and worsens the record. Offer the sentence that holds up: “every change to a rule, to data and to security has a written reason, and we check thirty a quarter”.

## Exercises
::: exercicio 1. Which question dies?
A dairy cooperative records which farm each lorry came from, and mixes the milk of eight lorries in each tank. A tank fails in the laboratory. (a) Which question can the cooperative answer? (b) Which can it not? (c) Give two changes that recover the lost question and the cost of each.
:::

::: solucao
(a) Which eight farms **may** have caused the problem. (b) Which of them did. Mixing ended the fine trace, and no later record brings it back.

(c) Keep a sealed sample from each lorry before mixing: it costs bottles, a fridge and organisation, and only leads to a test when there is a problem. Or do not mix, with smaller tanks: it costs equipment and time every day. The first keeps the possibility of an answer without paying for the answer each time. In software, the equivalent is keeping the commits of the branch even when everything is joined on the main line.
:::

::: exercicio 2. The whole path
A team measures: 70% of tasks have a written origin, 95% of commits have a task, 90% of commits have a recorded version. The manager announces “85% traceability”, which is the average. (a) Give the floor, the ceiling and the value under independence. (b) She has the money to take one link to 95%. Which one? (c) What data would show that the real value is close to the ceiling?
:::

::: solucao
(a) Floor: $1 - (0.30 + 0.05 + 0.10) = 0.55$. Ceiling: $0.70$. Independence: $0.70 \times 0.95 \times 0.90 \approx 0.60$. The average of 85% is outside the possible range, because it is above the ceiling.

(b) The origin. The product goes to $0.95 \times 0.95 \times 0.90 \approx 0.81$. Improving the version would take it to $0.70 \times 0.95 \times 0.95 \approx 0.63$.

(c) The list of changes that lose some link. If they are almost always the same ones, emergencies for example, the gaps travel together and the value is close to the ceiling.
:::

::: exercicio 3. When the matrix pays for itself
Writing the link between each requirement and each test takes 12 minutes. When an audit asks and the link does not exist, the team spends 3 hours rebuilding it. (a) How often does the audit have to ask for the link to be worth it? (b) The audit samples 5% of the requirements each year, and the system lives for 6 years. Is it worth it? (c) What does the sum forget?
:::

::: solucao
(a) $12 / 180 \approx 6.7\%$ of the requirements, over the life of the link.

(b) The chance of a requirement being sampled at least once in six years is $1 - 0.95^6 \approx 26.5\%$. It is above 6.7%: worth it.

(c) The cost of keeping the link when the requirement changes, which may double the 12 minutes. The cost of a wrong link in front of the audit, which is higher than that of a missing one. And the benefit outside the audit, such as knowing which tests to run after a change. The first two push against; the third, in favour. If the requirements change twice a year, redo the sum with $12 \times 13$ minutes: the first version and twelve updates. That is 156 minutes, and the break-even point rises to 87%.
:::

::: exercicio 4. Thirty with no mistake
Two people checked 30 links drawn at random and found no mistake. The team's report says: “our links are 100% correct”. (a) Rewrite the sentence. (b) How many links would you have to check, finding no mistake, to state “less than 2%”? (c) The 30 links came only from the commits of one very careful person. What changes?
:::

::: solucao
(a) “In 30 links drawn at random we found no mistake. With 95% confidence, less than 10% of the links are wrong.” (b) $3 / 0.02 = 150$. (c) The sum assumes a draw from all the links. With one person only, the sentence holds for that person's links. Apache showed that people link in different ways, and they probably make mistakes in different ways too.
:::

::: exercicio 5. The report that lies with correct numbers
A dashboard shows: “SHOP-31: 9 commits, 3 people, done”. When you open it, you find: 4 commits that implement, 2 that prepare, 1 that reverts the 4, and 2 of tidying that somebody hung there. What state is the need in? Which rule would change the dashboard?
:::

::: solucao
The need is **unmet**. What implemented it was undone. The dashboard counts links with no name and so adds up changes that cancel out.

The rule: a task is only “done” when there is a commit that implements it, present in the live version, with no later “reverts”. The tidying ones move to “maintenance”. A better dashboard would show “met in version 2.4” or “unmet since 12 March”, instead of counting commits.
:::

## A qualifying case: the pharmacy, the auditor and the deadline
::: exercicio 6. Twenty days to prove the past
Aurora Pharmacy is fictional, and so are the numbers. Its system works out the maximum dose of some medicines sold over the counter. A customer bought more than the permitted quantity. The health authority asks, within twenty days, for a demonstration of who approved the rule in force on that date and when it changed.

**Facts.**
- 1,240 commits in two years; 62% name a task.
- The commits in the dose module are 58; 31 name a task.
- The team joins commits with `--squash` and deletes the branch. The repository service keeps the reviews, with comments.
- The pharmacist in charge approved rules by message in a chat app. She left the company seven months ago.
- A supplier offers to recover every link with artificial intelligence in three days, “with 91% accuracy”.
- The board wants to deliver a “100% traced” report and, while at it, to know who in the team “does not record properly”.
- A developer mentions that, in the week of the sale, the dose lock was turned off for two hours for a test. It is in the team chat.

Write the twenty-day plan and the reply to the board. Deal with: (1) what to rebuild and what not to; (2) the supplier's offer; (3) the pharmacist's message; (4) the lock that was off; (5) the request about people; (6) what changes from now on.
:::

::: solucao A defensible answer, with comments
**(1) Scope.** The question has one module and one date. Rebuilding 1,240 commits spends the time in the wrong place. The target is the 58 in the dose module, and among them those in the version that was live on the day of the sale. Of the 27 with no task, a good part has a stored review with comments. Two people read the 27 separately and compare. Each link gets a mark: “recorded at the time”, “rebuilt in December 2026, based on”, or “not found”.

**(2) Supplier.** “91% accuracy” does not say accuracy in what. On commits that already had a link, or on those that did not? The 17% in Rath's study came from the second kind. With 27 commits, human reading takes two days. The tool may **suggest** candidates to the pair of readers, and none of its links goes into the report without the source beside it. There is an earlier question as well: which data would leave the company?

**(3) Message.** It is relevant and fragile evidence. Preserve the original, with date and context, without editing. The person has left; it is legitimate to ask her, politely and without pressure. The one who assesses the value of the message and how to present it is the company's lawyer, and not the team.

**(4) Lock.** It is the most important finding, and no link would have shown it. The sale may have happened within those two hours. Hiding it would be a serious wrong, and the decision on how to report it belongs to the management with legal support. The team records the fact today, with the time, the source and who knew. The developer who spoke up needs protection: if she suffers for it, the next one will not speak.

**(5) People.** Refuse, and give the reason. The linked share depends on the kind of work each person has. The history was gathered to answer the authority, and assessing people is another purpose. Offer instead the list of **points in the process** where the link gets lost: the merge that erases the message, the approval by chat.

**(6) From now on.** Approval of a dose rule lives in the task, with a name and a date. The check runs on the main line. Turning off a lock creates a task with a time to turn it back on. An honest report: “31 of 58 recorded at the time, 22 rebuilt with a source, 5 not found”, and never “100%”. The numbers 22 and 5 are an example of how the sentence would read.

**Another answer holds up too:** hiring the supplier for the 1,240 in parallel, as an investment and outside the report. It is defensible if the supposed links stay marked and if somebody has a question for them. Without the question, it is a warehouse of guesses.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Scope | “Rebuild everything” | Narrows it to the module | Narrows it to the version live on the date, and says why |
| Supposed link | Mixed with the recorded one | Kept in an annex | Origin, source and date marked on each link |
| Offer | Accepts or refuses on price | Asks how they measured | Distinguishes the two kinds of commit and asks about the data |
| Lock that was off | Does not appear | Appears as a risk | Treated as the central fact, with protection for whoever spoke up |
| People | Hands over the list | Refuses | Refuses and offers the map of the process |
| Language | “100% traced” | A percentage | Says what was not found |

## A research project that fits in a semester
**Question.** In teams that join commits before release, what share of the links written on branches is lost on the main line, and does a check at the merge reduce that loss?

**Method.** An interrupted time series with a comparison group. Choose 10 to 20 open source projects that keep their reviews. Measure, week by week, the share of links present in the review and absent from the main line. Half adopt a check on an agreed date; the other half carry on as they are.

**Data.** Public commits, reviews and tasks. A sample of 200 links read by two people, with an index of agreement.

**Analysis.** The difference between the groups before and after, with a confidence interval per project, and not per commit, because commits from the same project resemble one another.

**Threats to validity.** Those who agree to take part already care. The check may increase false links: that is why reading the sample is compulsory. An open source project differs from a company.

**Ethics.** Public data is still data about people. Publish by project, without names, and tell the maintainers beforehand.

# lembrar
## What is firm, what is shaky
| Statement | Strength | Where it comes from |
|---|---|---|
| Many links are missing, and unevenly between projects | Measured in six projects | [@rath2018] |
| The missing link is not missing at random | Measured in one project, with a small sample | [@bachmann2010] |
| Correct links help in maintenance tasks | A laboratory experiment | [@mader2014] |
| More complete tracing goes with fewer defects | An association in 24 projects | [@rempel2017] |
| People make good lists of suggested links worse | Repeated in a few studies, from the same group | [@cuddeback2010; @chitre2018] |
| The link pays for itself when $q > c/S$ | Can be shown, with numbers that are yours | A sum from this lesson |
| Using links to mark people spoils the links | A plausible argument, with no measurement that we found | This lesson's inference |

## The underlying debate: record it now or recover it later
::: debate A link by construction or a link by recovery
**By construction.** The link is born with the change, made by the person who knows. It is correct and cheap. It asks for constant discipline and does not cover the past.

**By recovery.** A program looks for the links when somebody needs them. It weighs on nobody day to day and covers the past. It delivers guesses, which need a review that people do badly.

**A third way** appears in the goal that the researchers themselves wrote down: ubiquitous traceability, so built into the process that you stop noticing it. The 2017 workshop that revisited the goal recorded progress and warned that research techniques had not yet really entered industry [@antoniol2017, p. 7-8].

**Where each is right.** The past only has recovery. The future deserves construction. The mistake is to use the promise of recovery as a licence not to record today: tomorrow's machine will have to guess what you know now.
:::

A second dispute runs underneath. Gotel and Finkelstein said in 1994 that the problem lives before the requirement. Almost all the automatic research we read for this lesson works after it, between artefacts that are already text. The motive is understandable, because that is where the data is. Yet improving what can already be measured does not solve the link between the customer and the task.

## Three open problems, and how to investigate them
::: aberto Does the benefit appear outside the laboratory?
**Why it is open:** 81% of the mapped studies had no industrial evaluation, and the authors ask for that evidence [@tian2021, p. 24 and 29].
**Method:** staggered adoption, in which teams in the same company start checking links on dates drawn at random.
**Data:** minutes from the defect to the original request, in real defects; defects that come back.
**Threat:** people who are observed change their behaviour, and teams talk to one another.
**What would change the conclusion:** if the time does not fall, the value of the link lies elsewhere, in accountability for example, and the argument has to change.
:::

::: aberto How should person and machine share the checking?
**Why it is open:** the best method with language models presents itself as support for whoever reviews [@alturayeif2026, p. 38-39], and reviewing good links is precisely where people go wrong [@chitre2018, p. 2].
**Method:** an experiment with three arms: the person alone, the person with the suggestion, the person with the suggestion and the reason.
**Data:** correct answers against a key made by whoever wrote the commits, and declared confidence.
**Threat:** a key made months later is wrong at times too.
**What would change the conclusion:** if the person steadily makes the machine worse, human review should be by sample, and not link by link.
:::

::: aberto Can the link to the need be born by itself?
**Why it is open:** it is the half that Gotel and Finkelstein named as the cause of most problems [@gotel1994, p. 4], and the 2023 survey still finds tracing done by hand [@ruiz2023].
**Method:** follow for a year teams that attach the original conversation to the task, with a summary written by the person who asked.
**Data:** how many times the original reason was consulted and changed a decision.
**Threat:** conversations hold personal data, and asking for permission changes who agrees to take part.
**What would change the conclusion:** if hardly anyone consults the reason, the short task was enough.
:::

## What to take from this lesson
Four questions fit on a card beside the screen:

1. Which question will this link answer, and for whom?
2. Does it still exist on the main line, where the version comes from?
3. Is the reason written in the message too, in case the task system vanishes?
4. What did we do to make room for this change, and where is that recorded?

The fourth is the shortest to ask, and the one that would have changed the story of the aircraft.
