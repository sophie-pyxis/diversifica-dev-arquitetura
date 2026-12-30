# ideia
## An anti-pattern is a bad solution that looks good
Everyone recognises an empty record. The hard work is with the record that is full, well written and useless. For that one there is a more precise word than "mistake".

Andrew Koenig coined "antipattern" in a 1995 article. Martin Fowler has kept the definition: it is like a pattern, except that instead of a solution it gives something that **looks like** a solution and is not one [@fowler2015]. Fowler defends that meaning against the loose use, in which the word becomes a synonym for anything bad. The danger lies in the appearance. Sensible people take that path, and find out only after a great deal of work.

::: definicao Record anti-pattern
A recurring way of filling in a decision record that satisfies the writer, gets through a quick check and does not allow anyone else to understand, challenge or review the choice.
:::

The definition belongs to this lesson and has three conditions. Without the first, *satisfies the writer*, nobody would repeat the habit. Without the second, it would be caught at once. The third says who suffers: another person, later.

Fowler adds a caution worth keeping. The same solution can be a pattern in one context and an anti-pattern in another [@fowler2015]. A one-line record is a flaw when you are replacing the database and quite right when you are choosing a date library.

## What each one offers the writer
Saying "don't do it" has little effect on habits that solve a problem. Before correcting an anti-pattern, find out what it was buying.

| anti-pattern | what it buys | who pays, and when |
|---|---|---|
| no alternatives | time, today | whoever proposes the obvious option a year from now |
| straw man | approval without discussion | whoever finds out that the serious rival was never looked at |
| advantages only | enthusiasm, a budget | whoever runs it and gets the bad part without warning |
| no owner | avoids an awkward conversation | whoever needs an answer during an incident |
| no review condition | the feeling of a closed matter | whoever inherits a rule that has expired |
| written afterwards, without saying so | a tidy folder for the audit | whoever trusts the date |
| wrong level | the queue avoided, or the blame shared out | the team that finds the change already made, or the one that waits for nothing |

The table is this lesson's reading. It changes the conversation about repairs. Instead of "the alternative is missing", the question becomes: "were you worried that the discussion would reopen?". Sometimes the answer is yes, and with good reason.

## A catalogue with names that stick
In 2023 Olaf Zimmermann gathered eleven ADR anti-patterns, with memorable names [@zimmermann2023]. In 2026, after reviewing a large number of real records, he published a list of ten frequent mistakes [@zimmermann2026]. Both lists are the organised experience of a specialist, not a count. Grouped by **where the flaw lives**, they make four families:

| family | what happens | examples in his lists |
|---|---|---|
| missing | the information is not there | options not recorded; thin context; no bad consequence |
| hollow | the field has text, and the text says nothing | dummy alternative; decision that repeats the title; tautology |
| misleading | the text leads to a wrong conclusion | criteria taken from the preferred option; invented urgency; scores with false precision |
| misplaced | the information is good and belongs in another document | giant record; detailed design or policy disguised as a decision |

```svg alt="Four stacked cards: missing, a machine finds it; hollow, a careful reader finds it; misleading, only someone who knows the case finds it; misplaced, someone who knows the other documents finds it" legenda="From the first card to the third, the flaw gets more expensive to find. An automatic check covers only the first."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="12" y="12" width="376" height="68" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="28" y="24" width="32" height="42" rx="4" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><text x="84" y="35" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Missing</text><text x="84" y="55" font-size="15" text-anchor="start" fill="#e6edf3">the field is empty</text><text x="84" y="73" font-size="15" text-anchor="start" fill="#b9c5d2">a machine finds it</text><rect x="12" y="92" width="376" height="68" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="28" y="104" width="32" height="42" rx="4" fill="none" stroke="#facc15" stroke-width="3"/><path d="M35 117H53M35 126H53M35 135H53" stroke="#facc15" stroke-width="2.5" stroke-dasharray="3 3"/><text x="84" y="115" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Hollow</text><text x="84" y="135" font-size="15" text-anchor="start" fill="#e6edf3">there is text, and it says nothing</text><text x="84" y="153" font-size="15" text-anchor="start" fill="#b9c5d2">a careful reader finds it</text><rect x="12" y="172" width="376" height="68" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="28" y="184" width="32" height="42" rx="4" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M36 205H52M46 198l7 7-7 7" transform="rotate(180 44 205)" stroke="#fb8b8b" stroke-width="3" fill="none"/><text x="84" y="195" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Misleading</text><text x="84" y="215" font-size="15" text-anchor="start" fill="#e6edf3">the text points the wrong way</text><text x="84" y="233" font-size="15" text-anchor="start" fill="#b9c5d2">someone who knows the case finds it</text><rect x="12" y="252" width="376" height="68" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="24" y="268" width="26" height="36" rx="4" fill="none" stroke="#c084fc" stroke-width="3"/><path d="M52 286H70M64 280l7 6-7 6" stroke="#c084fc" stroke-width="3" fill="none"/><text x="84" y="275" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Misplaced</text><text x="84" y="295" font-size="15" text-anchor="start" fill="#e6edf3">it belongs in another document</text><text x="84" y="313" font-size="15" text-anchor="start" fill="#b9c5d2">someone who knows the others finds it</text></svg>
```

The grouping is the lesson's and serves one practical purpose. **Each family calls for a different kind of review.** A program finds what is missing. An attentive person finds what is hollow. The misleading shows itself only to someone who knows the case or leaves the text to check. The university in this lesson chose to combine the first two. The section "Watch it unfold" works out what that lets through.

## A Brazilian law has already written a catalogue
In 2015, Brazil's code of civil procedure did something rare. Instead of only telling judges to give reasons for their decisions, it listed the ways of **seeming** to have given them. Four of these are record anti-patterns under another name [@cpc2015, art. 489, § 1]:

| the law does not regard as reasoned a decision that... | in an ADR, it sounds like |
|---|---|
| reproduces a rule without explaining how it relates to the case | "we follow the company standard", without saying why it applies |
| uses vague concepts without giving the concrete reason for them | "for scalability and robustness" |
| invokes reasons that would serve for any other decision | "it adds complexity but brings flexibility" |
| does not face the arguments capable of changing the conclusion | the support team's objection, which everyone heard, does not appear |

The third item deserves to become a habit. It is a five-second test, and the lesson calls it the **swap test**: copy the sentence into the record of another decision. If it still fits, it justifies neither. "It is modern, fast and widely used" fits any technology of the year.

The fourth is the most demanding. The law does not ask for a reply to everything. It asks the decision to face what **could overturn** the conclusion. For a record, that means looking for the best objection, not the one that is most convenient to rebut.

The comparison has limits. A judge decides on someone's rights, against the will of one of the parties, and a lack of reasons can annul the decision. A team has no such duty. What we borrow is the method: describing a flaw by the appearance it takes.

## What is not an anti-pattern
- **A bad decision, well recorded.** The record did its job: you can see where the reasoning failed.
- **A decision that turned out badly.** The outcome also depends on luck. The lesson [aula:adrmodelo] shows that even unbiased choices disappoint on average.
- **Ugly text.** Bullet points, short sentences and spelling mistakes stop nobody from challenging the choice.
- **A record that says "we don't know".** Admitting a gap is the opposite of an anti-pattern, because the information about the gap is there.
- **A constraint presented as a constraint.** "The supplier was set by contract" needs no invented alternatives.

The fourth line deserves a defence. A rigid check punishes the person who writes "not assessed" and approves the one who makes something up. If your rule does that, it is **manufacturing** straw men.

## Neighbours
The lesson [aula:adr] explains why we record and shows what research found in the records of open projects. [aula:adrmodelo] builds a whole record. [aula:adrvivo] looks after the record that has expired. The forum that receives records and sends them back is the subject of [aula:board]. Here the object is the **flaw**: how it is born, how it is found, how it is repaired and what the search costs.

# imagine
## What the label teaches
"Lucia's beans, cooked on Sunday, throw away on Thursday" answers three questions for whoever opens the fridge: what it is, whose it is and how long it is good for. They are the same questions a record answers. And the label carries a piece of bad news, *throw away*, that the cook would rather not write.

## Where it misleads
**Beans that have gone off smell.** An expired record gives no warning. It stays there in the same neat handwriting.

**Whoever writes "food" knows they wrote little.** Whoever writes a hollow record usually thinks they have explained, because the full explanation is in their head as they read. The label looks clear to the person who stuck it on.

**Lucia lives in the house.** If the label fails, someone asks. The owner of the record may have left two years ago.

There is one more thing the analogy hides. Nobody gains from a bad label. A record that only praises the choice, on the other hand, may bring its author a budget, a promotion or some peace. Readers need to bear that in mind without assuming bad faith.

# preveja
## Six readers, one document
The Apache James project, an open source mail server, publishes its decision records. Number 37, from 2020, adopts an event bus. It describes the solution in detail. In the consequences section there are two sentences: one version must be made for a single server and another for several [@james2020]. No rejected option appears.

Olaf Zimmermann and Ronny Seiger asked six language models to assess it, with the same prompt and five criteria, and published the answers [@zimmermannseiger2026]. Make your prediction: how many of the six noticed that there are no alternatives?

We read all six reviews and compared them with the document:

| model, by the name in the file | score | "there are no alternatives" | "bad effects are missing" |
|---|---|---|---|
| Claude Sonnet 4.6 | ok | yes | yes |
| ChatGPT 5.5 | ok | yes | yes |
| Gemini 3 Flash | ok | yes | yes |
| Qwen 3.5, 9 billion | ok | yes | yes |
| DeepSeek R1, 14 billion | ok | yes | **no**: says there are good and bad ones |
| Llama 3, 8 billion | **good** | **no**: says there are options with pros and cons | **no**: says there are good and bad ones |

Five out of six got the most serious flaw right. The sixth gave the best score and stated that the text presented "options with pros and cons". That phrase does not come from the document. It comes from the **prompt**, which asked the model to check for exactly that.

```svg alt="Grid of six models by two questions, with ticks and crosses: on alternatives, five right and one wrong; on bad effects, four right and two wrong" legenda="Each row is a model that assessed the same record. A tick means the review saw what was missing. A cross means it claimed the information was there."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="248" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">options</text><text x="344" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">bad effects</text><text x="16" y="61" font-size="15" text-anchor="start" fill="#e6edf3">Claude Sonnet 4.6</text><circle cx="248" cy="56" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 56l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="344" cy="56" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M338 56l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><path d="M16 76H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="101" font-size="15" text-anchor="start" fill="#e6edf3">ChatGPT 5.5</text><circle cx="248" cy="96" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 96l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="344" cy="96" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M338 96l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><path d="M16 116H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="141" font-size="15" text-anchor="start" fill="#e6edf3">Gemini 3 Flash</text><circle cx="248" cy="136" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 136l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="344" cy="136" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M338 136l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><path d="M16 156H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="181" font-size="15" text-anchor="start" fill="#e6edf3">Qwen 3.5 9B</text><circle cx="248" cy="176" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 176l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="344" cy="176" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M338 176l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><path d="M16 196H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="221" font-size="15" text-anchor="start" fill="#e6edf3">DeepSeek R1 14B</text><circle cx="248" cy="216" r="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M242 216l5 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><rect x="330" y="202" width="28" height="28" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M338 210l12 12M350 210l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M16 236H384" stroke="#2a3644" stroke-width="1"/><text x="16" y="261" font-size="15" text-anchor="start" fill="#e6edf3">Llama 3 8B</text><rect x="234" y="242" width="28" height="28" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M242 250l12 12M254 250l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect x="330" y="242" width="28" height="28" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M338 250l12 12M350 250l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="300" font-size="15" text-anchor="middle" fill="#b9c5d2">saw the gap (tick) or said it was there (cross)</text></svg>
```

This is one document, one answer per model, and the comparison was made by us. It is no use for ranking products, which change every month. It is useful for showing a kind of failure: **the reader who finds what they were asked to look for**. People in a hurry do the same. Give someone a checklist with "are there alternatives?" and a text with the heading "Alternatives", and the answer writes itself.

## Seeing what is there comes more naturally than seeing what is missing
In his guide to reviewing, Zimmermann makes a remark that comes from long practice: commenting on what is missing is much harder than commenting on what is written. First you have to find the hole, then know what would fit in it [@zimmermann2023b].

Medicine has measured the size of a similar hole. Su Golder and colleagues gathered 28 studies comparing the published version of treatment trials with unpublished documents. Among the published versions, the median share with information on adverse effects was 46%. Among the corresponding unpublished documents, it was 95%. Anyone looking only at what was published would miss between 43% and 100% of the adverse events, with a median of 64% [@golder2016].

One detail makes the result useful for this lesson. **The published article does not look incomplete.** It carries no notice saying "we have left out the bad effects". It has the treatment, the benefit and a silence that can be mistaken for the absence of a problem. Nearly all the studies gathered were about drugs, and most were restricted to a single drug or class [@golder2016]. Extending this to architecture records is our analogy.

A piece of advice about reading order follows. Before opening the record, **write down what you would expect to find**: which rival, which cost, who would suffer. Then compare. A list made after reading contains what the text has already given you.

# rodar
## What the automatic checker lets through
The university chose a program that checks fields and a person who reads the alternatives. What is the first half worth? We know of no published measurement for ADRs. There is one for a close relative.

Henning Femmer and colleagues built a checker for "smells" in written requirements: subjective terms, loopholes, vague comparisons. They ran it on texts from three companies and from students. On average, 59% of the warnings were right, and the program found 82% of the flaws it was looking for [@femmer2017, p. 27]. The average hides a lot. For subjective language, 96% of the warnings were right. For vague pronouns, only one in four [@femmer2017, p. 25].

The sum below borrows the 82% and assumes, without measurement, that 30% of good records are flagged for nothing. The question is what remains among the **approved** ones.

Do the sum for a folder of 100 records in which 30 are flawed. The checker points out 82% of the 30, about 25, and lets 5 slip by. Among the 70 good ones, it flags 30% for nothing, 21. That leaves 100 − 25 − 21 = 54 approved, and 5 of them are flawed: about 10%. The same sum with other folders:

| flawed records, in 100 | flagged rightly | flagged for nothing | flaws that slip by | flawed share among the approved |
|---|---|---|---|---|
| 10 | 8 | 27 | 2 | 3% |
| 30 | 25 | 21 | 5 | 10% |
| 50 | 41 | 15 | 9 | 20% |
| 80 | 66 | 6 | 14 | 51% |

The percentages were worked out before the records were rounded.

Read the last column of the table. With few bad records in the folder, "approved" means something: only 3% are flawed. With 80% bad records, half of the approved ones are flawed, **with the same checker**. It has not got worse. What changed was the folder.

The consequence runs against custom. Many teams install the automatic check when things are at their worst, and that is when the approval stamp misleads most. At that stage it pays to read everything, or a sample. The checker gains value **after** the practice has improved, as a guard against relapse.

There is a cost on the other side. In the first row, 27 of the 35 warnings are false. Someone who gets three false warnings for every true one learns to close the window. The authors of the study point out that a false warning is tolerable when checking it takes seconds [@femmer2017, p. 27]. "The owner is missing" can be checked in seconds. "The alternative looks weak" takes half an hour. Only the first kind should be automatic.

## A real folder, counted by this lesson
To move from sums to a folder, we downloaded the 78 public records of the Apache James project, the same one as record 37, in the version of 2 October 2026 [@jamesadrs2026]. We asked a program one thing only: is there a heading for alternatives or options?

The answer by year of decision:

| year | records | with an alternatives section |
|---|---|---|
| 2019 | 20 | 0 |
| 2020 | 28 | 7 |
| 2021 | 6 | 5 |
| 2022 | 13 | 6 |
| 2023 | 7 | 7 |
| 2024 to 2026 | 4 | 1 |

```svg alt="Bars by year: 2019, none of 20 records with alternatives; 2020, 7 of 28; 2021, 5 of 6; 2022, 6 of 13; 2023, 7 of 7; 2024 to 2026, 1 of 4" legenda="The height is the number of records in the year. The filled part is those with a heading for alternatives or options. Counted by this lesson."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">■ with alternatives</text><text x="16" y="48" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">□ without alternatives</text><rect x="22" y="124" width="44" height="112" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><text x="44" y="116.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0/20</text><text x="44" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2019</text><rect x="84" y="79" width="44" height="157" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="84" y="197" width="44" height="39" fill="#34d399"/><text x="106" y="71.20000000000002" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">7/28</text><text x="106" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2020</text><rect x="146" y="202" width="44" height="34" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="146" y="208" width="44" height="28" fill="#34d399"/><text x="168" y="194.4" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5/6</text><text x="168" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2021</text><rect x="208" y="163" width="44" height="73" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="208" y="202" width="44" height="34" fill="#34d399"/><text x="230" y="155.2" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6/13</text><text x="230" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2022</text><rect x="270" y="197" width="44" height="39" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="270" y="197" width="44" height="39" fill="#34d399"/><text x="292" y="188.8" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">7/7</text><text x="292" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2023</text><rect x="332" y="214" width="44" height="22" fill="#1b2430" stroke="#94a3b8" stroke-width="2"/><rect x="332" y="230" width="44" height="6" fill="#34d399"/><text x="354" y="205.6" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1/4</text><text x="354" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2024+</text><text x="200" y="278" font-size="15" text-anchor="middle" fill="#b9c5d2">records by year of decision</text></svg>
```

Two readings follow. Record 37 is a portrait of the **beginning**. From 2019 to 2020, 7 out of 48 had the section. From 2021 to 2023, 18 out of 26. The headings follow Nygard's format, which does not ask for alternatives, and they appeared all the same. Judging a team by an old record is like judging a person by a school photograph.

The second reading is about the checker, which went wrong in three ways on a task that looked trivial:

- **It found too much.** The first version looked for "option" in any heading and counted two extra records. The word is inside "ad**option**".
- **It found an empty space.** One of the 2023 records has the heading "Alternatives" and not one line beneath it. The program approved it.
- **It found too little.** One record discusses alternatives in the middle of the text, with no heading. The program failed it.

We corrected the first error. The other two showed up only when we opened the files. It is a count of a single project, with a short program and a reading of some of the files. Take it as an example of what you can do with your own folder, not as a portrait of every project.

## How many flaws did nobody see?
Ana and Ben review the same record without talking to each other. Ana points out 8 flaws. Ben points out 6. Four are the same. Between them they found 10. How many are still there?

It seems impossible to answer, and there is an old trick from ecology. To estimate the fish in a lake, you catch some, mark each one, let them go and fish again. The proportion of marked fish in the second catch tells you the size of the lake. Reviewers are two fishing trips.

::: teorema Estimate by recapture
If a record has $N$ flaws, if Ben finds each one with the same chance and if Ben's findings do not depend on Ana's, then, with $a$ found by Ana, $b$ by Ben and $m$ in common, a natural estimate is
$$ \hat N = \frac{a\,b}{m} $$
:::

::: demonstracao
Let $q$ be the chance that Ben finds any given flaw. Among all $N$, he is expected to find $qN$, so $b \approx qN$. By independence, among the $a$ that Ana had already found he finds the same proportion, so $m \approx q\,a$. Dividing the two, $b/m \approx N/a$, and therefore $N \approx ab/m$.
:::

With the numbers in the case, 8 × 6 ÷ 4 = 12. Two would remain. What remains is to use a version corrected for small samples and to test the most fragile assumption, that every flaw is equally visible.

The corrected version, Chapman's, adds 1 to each count: (8 + 1) × (6 + 1) ÷ (4 + 1) − 1 = 11.6, still close to 12. It does not break when the two people have nothing in common.

Now take two invented records, each with 12 flaws. A plain flaw is seen by each person with a 90% chance; a hard one, with 30%. The chance that at least one of the two sees a hard flaw is 1 − 0.7 × 0.7 = 51%. For a plain one, 1 − 0.1 × 0.1 = 99%. That gives what they see together: 12 × 0.51 = 6.1 in the first record, and 6 × 0.99 + 6 × 0.51 = 9.0 in the second. The estimated total is the average of Chapman's sum over 20,000 random draws.

| record with 12 flaws | seen by someone | total the sum estimates | really missing | the sum says are missing |
|---|---|---|---|---|
| 12 hard | 6.1 | 9.9 | 5.9 | 3.8 |
| 6 plain and 6 hard | 9.0 | 9.5 | 3.0 | 0.5 |

In the first row, Ana and Ben together see half, and the sum warns that plenty is missing: 9.9 in all. In the second, the two see 9, agree a great deal, and the sum says 9.5. **It assures you that almost nothing is left, when three are.**

Plain flaws fool the estimate. Ana and Ben agree about the missing owner and about the date, and the agreement looks like coverage. Lionel Briand and colleagues tested models of this family on data from real inspections. With few reviewers none was accurate enough, and the tendency was to underestimate [@briand2000].

```svg alt="Two overlapping circles: Ana found 8, Ben found 6, 4 in common; outside the circles, two dots with question marks" legenda="The numbers in the circles are the flaws that were seen. The overlap measures how far the two readings repeat each other. What lies outside can only be estimated."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><circle cx="150" cy="132" r="88" fill="#6aaeff" fill-opacity=".18" stroke="#6aaeff" stroke-width="3"/><circle cx="238" cy="132" r="76" fill="#facc15" fill-opacity=".15" stroke="#facc15" stroke-width="3" stroke-dasharray="10 5"/><text x="98" y="28" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Ana: 8</text><text x="282" y="38" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Ben: 6</text><text x="108" y="142" font-size="30" text-anchor="middle" fill="#6aaeff" font-weight="700">4</text><text x="200" y="142" font-size="30" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><text x="276" y="142" font-size="30" text-anchor="middle" fill="#facc15" font-weight="700">2</text><text x="200" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">both</text><circle cx="346" cy="196" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="346" y="201" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="372" cy="166" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="372" y="171" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="384" y="236" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">nobody saw</text><text x="16" y="258" font-size="15" text-anchor="start" fill="#b9c5d2">seen: 10; estimated: 12</text></svg>
```

The lesson holds without doing any sums:

- **Little in common** between two reviewers is a sign that there is much more to find.
- **A lot in common** may be a sign that both read in the same way.
- To find what is missing, the second person needs to be **different** from the first. Someone who runs systems, someone who deals with the public, someone from outside.

## Planted flaws: another way of measuring a reading
There is a way round the fragile assumption in recapture. Instead of comparing two reviewers, compare one reviewer with what you **already know**. Plant flaws on purpose in a copy of the record and see how many are found.

If you planted 5 flaws and the person found 3 of them, they find about 60% of things of that kind. If they also found 6 that you had not planted, the true total should be close to 6 ÷ 0.6 = 10, and about 4 remain.

The reasoning is the same as for the lake, with one advantage: you choose the fish. Plant **absences**, which are what you want to measure. Delete the owner. Take out the best objection. Swap a real loss for a compliment wearing the hat of a cost.

Three precautions make this acceptable in a team. Say beforehand that there will be training records, without saying which. Show the result only to the person, and the total to the group. And never leave a tampered copy in the real folder. An exercise that embarrasses someone teaches people to comment less.

With 5 planted flaws, the proportion is crude. Finding 3 out of 5 is compatible with a reader who finds 25% or 90%. Pool several records before concluding anything about anyone. Better still, use the number to compare **ways of reading**, not people.

## Why threats do not improve records
A common reaction to a bad folder is to tighten up: hollow records go back, and they go back noisily. Game theory has a warning about that, and it is a surprising one.

Think of two people. The writer can take care, which costs $c$ extra hours, or hand in a hollow text. The reviewer can read properly, which costs $k$ hours, or approve without reading. If a hollow text is read, it goes back, and that costs the writer $d$. If it passes unread, it does damage $L$, which falls on the reviewer and the team.

::: teorema The frequency of hollow records does not depend on the threat
If $0 < c < d$ and $0 < k < L$, the game has a single equilibrium. In it, the reviewer reads with probability $p = c/d$, and the writer hands in hollow records with probability $q = k/L$.
:::

::: demonstracao
No fixed choice can hold. If the reviewer always reads, nobody hands in hollow texts, because $c < d$. Reading then becomes a waste, and the reviewer stops. If the reviewer never reads, everyone hands in hollow texts, and then reading pays, because $k < L$. Both have to vary.

The writer varies only if the two options cost the same: $c = p\,d$, so $p = c/d$. The reviewer varies only if reading and not reading cost the same: $k = q\,L$, so $q = k/L$. The value $d$ does not appear in $q$.
:::

Put in invented numbers. Writing with care costs 1 extra hour. Reading properly costs half an hour. An accepted hollow record does 4 hours of damage. First, only being sent back gets more expensive:

| cost of having the record sent back | proper readings, $c/d$ | hollow records, $k/L$ |
|---|---|---|
| 2 hours | 1 ÷ 2 = 50% | 0.5 ÷ 4 = 12.5% |
| 5 hours | 1 ÷ 5 = 20% | 0.5 ÷ 4 = 12.5% |
| 10 hours | 1 ÷ 10 = 10% | 0.5 ÷ 4 = 12.5% |

Then being sent back stays at 5 hours and only the price of reading changes:

| cost of reading properly | proper readings, $c/d$ | hollow records, $k/L$ |
|---|---|---|
| 1 hour | 1 ÷ 5 = 20% | 1 ÷ 4 = 25% |
| 30 minutes | 1 ÷ 5 = 20% | 0.5 ÷ 4 = 12.5% |
| 12 minutes | 1 ÷ 5 = 20% | 0.2 ÷ 4 = 5% |

In the first table, being sent back becomes five times more painful. Readings fall from 50% to 10%, because the threat seems to do the job on its own. Hollow records stay **the same**. In the second, reading becomes cheaper, and that is where they decline. George Tsebelis set out this reasoning in 1989, with examples from regulation and organisations: changing the penalty changes the behaviour of those who inspect [@tsebelis1989].

The model is too tidy, and an experiment shows where. Heiko Rauhut had 196 people play, some able to take money from one another, others able to pay to inspect. With a higher penalty, inspection fell, as predicted. Offences fell **as well**, which the equilibrium does not predict [@rauhut2009]. Threats have some effect on real people. And a team does not play for hours alone: there is pride, friendship and the wish to do things well.

What remains is the direction of the investment. Before making a return harsher, make **reading cheaper**: one page, the question at the top, the losses in plain sight, half an hour of paid time in the diary. And make the reviewer feel the damage $L$. Choose as your reader the person who will have to run the decision.

## What the search costs
The university pays for half an hour of reading per record. Is it worth it? The sum has the same shape as the one the lesson [aula:adr] did for writing. A reading by another team pays off when *chance of finding a serious flaw × damage avoided* exceeds the cost of reading.

With 30 minutes of reading and a 1 in 10 chance of finding something serious, the damage avoided has to be at least 5 hours. A decision that is costly to undo passes with room to spare. A small choice does not, and the reading becomes a ceremony.

Hence the advice not to read everything through the same magnifying glass. An automatic check for all. A reading by another team for what is costly to undo. A meeting for the little that goes up to the forum. **An identical review for every record is itself a flaw**: it spends attention where it is not needed and saves it where it is.

# linhas
## No alternative: the decision that presents itself as fact
ADR 4 says that the new database is modern, fast and widely used. All of that may be true. What is missing is the rest of the sentence: fast **compared with what**?

Zimmermann is blunt: a record that does not identify options and choose one of them does not record a decision [@zimmermann2026]. And the flaw is common. In 4,316 records from open projects, the options section was the most problematic. It was absent or misplaced in most of them and, when present, often failed to do its job [@miccio2026, p. 13]. The authors compare against a template that requires that section, and many projects used another.

**How it is born.** The person already knows what they want. The options they discarded in their head, in two seconds, do not feel like options, and so they answer sincerely that "there was no other".

**How to find it.** Look for a word of comparison: "instead of", "against", "unlike". If there is none, no choice was written down.

**How to repair it.** Do not ask for "alternatives, please". Ask: *what would you do if this option were forbidden tomorrow?* The answer is the serious alternative, and it comes out in ten seconds.

## Straw man: the alternative built to lose
"Rewrite everything from scratch" and "have no database" are there for decoration. Zimmermann calls this a dummy alternative and gives an example: choosing a well-known database after comparing it with writing one of your own, without mentioning any competitor [@zimmermann2023].

There is a belief that the straw man **works** as a decoy, making the chosen option look better. The history of research on this is a good lesson in caution.

In 1982, Joel Huber, John Payne and Christopher Puto showed that adding an option clearly worse than one of the contenders, and not than the other, can increase the choice of the one that beats it [@huber1982]. The result became a marketing lecture. In 2014, two teams put the effect to the test. Shane Frederick and colleagues found that it appears when options are tables of scores and tends to vanish when people try the product or see it in a photograph [@frederick2014]. Sybil Yang and Michael Lynn made 91 attempts to produce it and obtained 11 reliable results, fewer than would be expected [@yanglynn2014].

What does that say about records? Two things, and the second matters more.

The classic decoy is an option that is **similar and slightly worse**. The straw man in an ADR is absurd, and nobody is seduced by a comparison with an absurdity. Do not rely on shop-window psychology to explain the damage.

The real damage is different: **the straw man takes up the vacancy**. The check counts two alternatives. The hurried reader sees a list. The serious rival, which is not there, makes no noise. The reader leaves believing that a comparison took place.

The finest disguise of the straw man is the **earlier version of the chosen option**. Karen Guimarães found it in impact studies of transmission lines: the first "alternative" was the preliminary route, and the others were improvements on it. The author links this to a known deficiency, that of presenting options recognisably inferior to the one selected [@guimaraes2024, p. 77]. In software it sounds like this: "Alternative 1: the service without a cache. Alternative 2: the service with a cache. We chose 2". That is a draft and its correction.

**How to repair it.** Require the gain, as the short part teaches, and add a question: *who, in this building, would defend this option?* Write the name. If nobody would, take it out. A list of two honest options is worth more than three with a dummy.

## Advantages only: silence dressed as good news
ADR 4 does not say what gets worse. Zimmermann calls the family a "free lunch coupon": the consequences are missing, or only the harmless ones appear, and the difficult ones are ignored by accident or hidden on purpose [@zimmermann2023].

The research on drugs, in the section "Predict", shows that silence does not report itself. There is also a reason in the language. "Consequence" sounds like a desired result. Whoever reads the field's name writes what they hope to gain.

**How to find it.** Read only the consequences and ask: *who will complain about this, and on which day?* A change that nobody will regret is usually a change in which somebody was not heard.

**How to repair it.** Ask for **three losses with different owners**: one belonging to whoever builds it, one to whoever runs it, one to whoever uses it. Zimmermann notes that many lists stop at the technical consequences and forget the other people affected [@zimmermann2026]. In the case of the new database: the team spends two weeks migrating data; whoever runs it has to learn another backup routine; whoever uses it goes three days without the old report.

Beware of the false loss. "It will demand commitment from the team" and "we shall have to get used to something much better" are compliments wearing the hat of a cost. A real loss has somebody who feels it.

## No owner: responsibility that dissolves
ADR 5 has a good analysis, and nobody answers for it. "The team decided" is the polite version of the same problem.

Mark Bovens gave accountability a definition that helps in writing this line. It is a **relationship**. A person has an obligation to explain and justify their conduct to a forum. The forum can ask questions and pass judgement. And there may be consequences [@bovens2007]. A name on its own covers only the first end. What is missing is *to whom* and *what happens if the answer will not do*.

Why does "everyone" not work? A meta-analysis of studies with more than 7,700 participants found that the presence of other people lowers the chance that someone helps, with an average effect of −0.35. It is smaller in dangerous emergencies, which are recognised as such more quickly [@fischer2011]. A record expiring in a folder is the opposite of an emergency: nobody notices, and each person assumes that someone else has seen it. The lesson [aula:segpsico] discusses when people speak up.

And does having an owner improve the result? In code, where flaws can be counted, the answer is divided. In Microsoft products, more concentrated ownership goes together with fewer flaws, and a repeat of the study confirmed it [@greiler2015, p. 1]. In seven open Java projects, the relationship was weak, and the size of the module explained more [@foucault2014, p. 1]. The contexts differ: in a company the owner is appointed; in an open project people come and go. Neither studied decision records.

What can be sustained is modest. An owner does not guarantee a better decision. An owner guarantees **somebody to ask**, and that is half of what the record promises.

**How to repair it.** A role and a name: "Owner: exam co-ordination, currently Marta". When Marta leaves, the role stays. And one person only. Two owners are half an owner each.

**The reverse: the refusal nobody signed.** "Architecture would not let us" is the same flaw, seen from the other side. Someone said no, and the record does not tell who or why. Suppose the university's technology board had returned ADR 4. The useful line would be: "returned on 20 August by Celina, for the board; the restore test is missing". In the author's own practice, whoever approves or refuses signs alongside whoever proposed. Noah knows whom to talk to, and the conversation turns to the test. Signing does not create a second owner: one person alone still answers for what comes next.

## No review condition: the rule nobody chose
With neither date nor trigger, the decision stays in force through inertia. One day someone obeys it without knowing why, and someone else ignores it for the same reason.

The lazy repair is "review in 12 months" on every record. The date arrives, nobody has time, and the field starts to lie. Tie the condition to the accepted cost, as in the lesson [aula:adrmodelo]: "review if marks take more than ten minutes on an exam day". The rest of the subject is in [aula:adrvivo].

## Criteria in reverse: the made-to-measure yardstick
This is the hardest to see, because the page looks perfect. There are options, scores, criteria, a total. Only the criteria were written **after** it was known who should win. Zimmermann describes it as criteria reverse engineered from the properties of the preferred option, and admits that the impulse is human [@zimmermann2026].

Science has a name for its relative. Norbert Kerr gave the name HARKing to the practice of presenting as a prior hypothesis one that was formed after seeing the results [@kerr1998]. The final text looks like a test and is a description.

**How to find it.** Three clues. Every criterion favours the same option. One of them makes sense only for the chosen product, such as "has a native queue monitoring panel". No criterion cost the winner anything.

**How to repair it.** Write the criteria before the options and note the time. When it is too late for that, turn the test round: ask someone to write criteria **from the problem**, without seeing the list, and compare. The lesson [aula:tradeoff] deals with the table put together after the choice.

## Written afterwards: useful, provided it confesses
A record made after delivery is not an anti-pattern for that reason. It becomes one when it **hides the date**. The reader credits the text with the honest doubt of someone who did not yet know, and it was written by someone who already knew the ending.

The wrong order has an effect on the writer, not only on the reader. Once you know what happened, it becomes difficult to remember how uncertain it was. The alternatives look worse than they looked at the time. That is why a late record tends to be surer of itself than the decision was.

The correction fits on one line: "written on 8 September, three months after delivery; there was no formal comparison". The lesson [aula:adr] gives the full method for reconstructing an old reason.

## Fashion: "everyone uses it"
"Widely used in the market" is one of the three reasons in ADR 4. Zimmermann opens his 2026 list with a similar example, invented by him: a record that adopts microservices because they are popular. His comment is that the content has zero value, although it follows a well-known template [@zimmermann2026].

Popularity is not irrelevant. It suggests that there are people to hire, documentation and answers to common errors. The flaw is to stop there. "Popular" has to turn into "three people on the team have already run this".

There is also a reason that hardly anyone writes down. Jonas Fritzsch and colleagues heard from 591 people in the field, 90% of them in Germany, using a convenience sample. Among those in technical roles, 82% believed that working with trending technologies makes them more attractive to future employers [@fritzsch2021, p. 1]. The authors study this as a phenomenon in which both sides take part: 60% of those who hire said that trends influence their job offers.

It is a legitimate interest, and it weighs on the choice. The record need not accuse anyone. It needs to ask: *if this technology appeared on nobody's CV, would we still choose it?* And it can even declare the benefit honestly: "the team wants to learn this, and we accept three extra weeks". Put like that, it becomes a cost and a gain that someone can discuss.

## Manufactured consensus: the disagreement that vanished
"The team decided unanimously" is sometimes true. When it is not, the record loses the most valuable information it had: **where the doubt was**.

The flaw is born of kindness. The writer does not want to expose the colleague who was against it. The one who was against it does not want to look as if she hopes for failure. Two years later the problem she foresaw appears, and nobody remembers that it had been foreseen, or what she suggested.

**How to find it.** Ask each person named: *what almost made you say no?* If the answer is not in the text, a line is missing.

**How to repair it.** Record the objection, not the person, unless she wishes it: "the strongest objection was the cost of restoring the database at night; we accept the risk until the test in October". The lesson [aula:discordar] shows how to keep a losing vote without turning it into resentment. [aula:adrmodelo] tells of a famous decision in which the text spoke of agreement and there was opposition.

### Three people, one at a time, at Noah's door
Manufactured consensus is seldom the writer's invention. See how Noah almost signed one, at the same university.

The technology board discussed replacing the enrolment system before February. There are nine of them. The pro-vice-chancellor, Anselmo, opened by saying that he was excited, and closed like this: "are we all agreed?". Nobody spoke. Noah wrote: "approved unanimously".

On Thursday, Ilma, from the registry, drops into his office: "I was afraid of February, but I saw I was the only one". On Friday, it's Otávio, from the library: "I didn't want to get in the way. Everyone looked so calm". On Monday, Marta: "don't put my name to anything, but nobody has tested this with a full queue".

Now Noah knows something that none of the three knows. **They are not alone.** And all three asked him to keep it secret.

### Each person's silence misleads the others
James Westphal and Michael Bednar studied this on the boards of medium-sized companies in the United States that were doing badly. Directors tended to underestimate how far their colleagues shared the same concern, and so they didn't voice it. The board took longer to change course. The technical name is **pluralistic ignorance**: each reads the silence of others as confidence, and their own as caution [@westphal2005]. We read the abstract. These are surveys of outside directors, and they show association. A university meeting is another world. What we borrow is the question: how many people at that table think they are the only one?

Nobody there was a coward. Ilma didn't want to look as if she were against progress. Otávio uses the system twice a year and thought it wasn't his turn. Anselmo asked in good faith and got nine nods. He has to announce the change to the university council in ten days.

### What Noah can write
**Leave "unanimously".** It keeps the three secrets and leaves a false record.

**Write "three people voiced doubts afterwards".** It is true, and in a group of nine everyone will try to guess who they were. He would have used what he heard without permission.

**Go back to the three.** "There are more people with the same doubt. May I tell the board so, with no number and no names?" All three agree. So he doesn't report what he heard: he **asks again**, everyone, in writing and unsigned, with the question we already know: "what almost made you say no?".

He chooses the third, and goes to Anselmo first. "Your question got nine nods. I'd like to ask another, in writing, before the council. If it comes back empty, your announcement is all the stronger."

Nine slips come back. Six say the same thing: nobody has seen the system with a full enrolment queue. The line in the record becomes: "approved, with an objection from six of the nine: the load test is missing. The change waits for the test on 20 November".

**What Noah paid.** Anselmo postponed the announcement and was short with Noah for two weeks. Ilma's handwriting was recognised on her slip, and she wasn't pleased; next time it will be an online form. And if the test fails, February keeps the old system and its outages.

::: exercicio What do you do with a secret?
After a meeting in which you wrote "everyone agreed", a colleague tells you, in private, that she thinks the deadline is impossible, and asks you to say nothing. Write (a) what you reply to her, in up to three sentences, and (b) what you do with the record.
:::
::: solucao
(a) "I won't say it was you. I also can't leave 'everyone agreed' in writing now that I know this. May I ask everyone, with no names, what worries them about the deadline?" (b) Replace the sentence with something you can stand behind, such as "nobody objected in the meeting; written consultation until Friday", and record whatever comes back.

**Marking, from 0 to 5.** Keeps the secret and states its limit there and then (2). Doesn't use the information without permission, not even indirectly (1). Creates a path by which the doubt can appear without her (1). Replaces the false sentence with a true one, even if it is weaker (1). If the concern were danger to someone, secrecy wouldn't apply: tell her so and take it to the right channel.
:::

**One step up.** A principal distrusts "unanimous" in proportion to the enthusiasm of whoever opened the meeting, and asks for the objection before the vote. A director, or a pro-vice-chancellor, changes their own sentence. "Are we all agreed?" has only one polite answer. "What would make this go wrong in February?" has nine. Anselmo announced his own opinion in the first minute and spent the next hour thinking that he was hearing other people's.

## Out of place: the record that wants to be everything
Zimmermann describes the excesses of size: the mega-record, which holds the entire specification, and the blueprint or policy in disguise, written like a law or a recipe [@zimmermann2023]. The information is good. The problem is that it changes at different speeds. The decision holds for years. The configuration detail changes on Tuesday. Put together, the detail ages and takes the decision with it.

The reverse exists too: recording everything. A folder with an ADR for every library hides the five that matter.

And there is the decision that never reached the folder: it lives in an email. Richards and Ford list it among the anti-patterns. People lose the message, forget it or never heard about it, and the discussion starts again. Their rule has two parts. The message names the subject and carries the link, while the decision stays in one place. And it goes to those affected, not to the whole company [@richardsford2020, p. 283-284]. Copying the decision into the body of the email creates a second version, which nobody corrects when the first one changes. For ADR 5, Noah would write: "Marta, we have decided how to keep exams before marking, and it changes your exam day. Here it is: link". Had he written it, Marta would have known the document. It is the authors' experience, with no count behind it. The test fits into a minute: where would a new colleague find your last three decisions?

**The test.** For each paragraph, ask: *if this changes, does the decision change?* If not, it belongs in the design document, the subject of [aula:docdesenho], or next to the system itself.

## Wrong level: the decision on the desk of someone who should not decide
The course places each decision on one of five levels, from operational to principle, by how many people change together. The model is the author's own, and [aula:adr] presents it. The level says who signs and what the page has to contain. When it is wrong, everything else may be right, and the decision ends up on the wrong desk.

**Everything at 5.** The writer asks for the signatures of the board and the legal team to replace a library. It looks like care. Often it is fear of answering alone. With twelve signatures nobody feels like the owner, and the decisions that really were about principle wait in the same queue.

**Everything to architecture.** Every choice becomes level 3 "to be safe". Architecture spends the week approving table names, and teams learn to decide first and record later. Here the flaw usually belongs to the receiving side: an architecture group that likes to be consulted on everything hands nothing back.

**A low level to escape approval.** ADR 4 reached the review with a line nobody had commented on: "level 1, operational". Celina asked:

- "Who goes without the old report for three days in October?"
- "The registry," said Noah.
- "And who else consults the history?"
- "Enrolment. But if I put level 3, this won't move until September."

Noah was not hiding anything. He was saying that the queue was long, and he was right. Two repairs came out of it: the record went to level 3, and the board began to answer level 3 records in writing, within five working days. **A lowered level says something about the writer and something about the queue.** Repair both.

There is evidence that people fit the request to the limit. In Brazilian public purchasing, there were 17 times more purchases slightly below the value that waived competition than slightly above it [@fazio2023, p. 14]. In the Czech Republic, by one thesis's estimate, 11% of the contracts made by the freer route had been adjusted to fit it [@palguta2016, p. 65]. These are purchases, not records. The second number brings the balance: most people used the rule as it was meant. The lesson [aula:alcada] tells both cases in full.

**How to find it.** Count the records per level. A folder with nearly everything on one level, whichever it is, has a yardstick that separates nothing. Then draw five from level 1 and ask two neighbouring teams: "did this change your work?".

**How to repair it.** The level comes with its reason on the same line: "level 3, because the registry and enrolment change together". Whoever proposes states it, and someone else confirms. Confirming works in both directions: **lowering a level is good reviewing too**. In the author's published project, [adr_hub](https://github.com/sophie-pyxis/adr_hub), the program demands the fields of the level that was written. If the level is wrong, it demands the wrong fields, with perfect correctness.

## A table to take to the review
| family | quick sign | question that repairs it | who finds it |
|---|---|---|---|
| no alternative | no word of comparison | what if this option were forbidden? | machine |
| straw man | nobody would defend it | who would defend it, by name? | careful reader |
| advantages only | nobody worse off | who complains, and on which day? | affected reader |
| no owner | "the team decided" | whom do I ring at three in the morning? | machine |
| no review | no date, number or trigger | what fact would make us turn back? | machine |
| criteria in reverse | the winner wins on everything | which criterion did it lose? | someone who knows the case |
| fashion | "everyone uses it" | would the sentence fit another decision? | careful reader |
| manufactured consensus | "unanimously" | what almost made someone say no? | someone who was there |
| written afterwards | text too sure of itself | on what day was this written? | the file's history |
| out of place | more than three pages | if this changes, does the decision change? | careful reader |
| wrong level | a level with no written reason | who changes together, and did that person sign? | someone who knows the neighbouring teams |

The right-hand column is the one that helps most with planning. Only three of the eleven rows belong to the machine.

# quebre
## The title said the opposite of the last line
In January 2003, a piece of foam struck the wing of the space shuttle Columbia at launch. With the craft in orbit, engineers assessed the risk and presented slides to those who had to decide. The shuttle broke up on its return, and seven people died.

The board that investigated the accident devoted a page to **one slide**. The title said that the review of the test data indicated conservatism, a word that, in that setting, sounds like "there is room to spare". It referred to the choice of test models, not to the damage. Only at the bottom of the slide was the decisive information: one estimate of the piece of foam was 640 times larger than the data used to calibrate the model. A later analysis brought that down to 400 [@caib2003, p. 191].

The report cites Edward Tufte's criticism of the language. The word "significant" and its variants appear five times, with meanings that range from "detectable in a largely irrelevant case" to "enough damage for everyone to die" [@caib2003, p. 191]. The board concludes that a manager reading it might not realise that it dealt with a threat to life.

Look at the slide as if it were a record. No field is missing. There is no lie. The flaws are of **position and of wording**:

- the reassuring sentence is in the title, and the alarming one at the bottom;
- an adjective sits where a number should be;
- the assumption that brings everything down, *our model was not made for this size*, is not called an assumption.

```svg alt="Two slides side by side: in the first, the title reassures and the figure 640 times larger is on the last line; in the second, the figure sits right under a title saying the model does not fit the case" legenda="A version condensed by the lesson, not a copy of the slide. The grey lines are the text in between. Compare where the number that changes everything sits."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="34" width="182" height="188" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="103" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">as it was</text><text x="24" y="62" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Test data indicates</text><text x="24" y="84" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">conservatism</text><path d="M26 111H166" stroke="#475569" stroke-width="6"/><path d="M26 133H136" stroke="#475569" stroke-width="6"/><path d="M26 155H166" stroke="#475569" stroke-width="6"/><path d="M26 177H136" stroke="#475569" stroke-width="6"/><text x="24" y="206" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">640 times larger</text><rect x="206" y="34" width="182" height="188" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">what would help</text><text x="218" y="62" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">The model does not</text><text x="218" y="84" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">fit this case:</text><text x="218" y="116" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">640 times larger</text><path d="M220 133H330" stroke="#475569" stroke-width="6"/><path d="M220 155H360" stroke="#475569" stroke-width="6"/><path d="M220 177H330" stroke="#475569" stroke-width="6"/><path d="M220 201H360" stroke="#475569" stroke-width="6"/><text x="200" y="248" font-size="15" text-anchor="middle" fill="#b9c5d2">the same information, in another place</text></svg>
```

The slide did not cause the accident on its own. The report examines the whole organisation, and the people who made that material had the right concern. We also know the ending, which makes the last line shout at us as it did not at them. With those provisos, a rule remains that costs nothing: **the worst news moves up to the first sentence of the consequences**.

## Talking to suppliers is not comparing
In its procurement manual, Brazil's federal audit court, the TCU, gathers cases in which the study behind a contract failed. They look a lot like bad ADRs.

**Meetings instead of comparison.** A ministry wanted to track water tankers. The team met providers of the service. The court found the initiative positive and insufficient: the study contained no detailed comparison of the solutions, with the advantages, drawbacks, costs and difficulties of each. The specifications came out very particular, and only two companies made a bid [@tcu2024, Ruling 1956/2018].

**An assumption about people instead of a reason.** In the same case, an option was set aside with the statement that the users would lack the skill to handle the devices, because of their socio-economic characteristics. The court replied that this does not justify the lack of analysis [@tcu2024, Ruling 1956/2018]. Keep that example. "The user won't manage it" is one of the commonest rejections in records, and it hardly ever comes with a test. Besides being weak, it may be prejudice with a technical appearance.

**Standardisation as a magic word.** In another ruling, about storage equipment, the court did not accept standardisation as a reason to stay with a single manufacturer without a study comparing alternatives and costs [@tcu2024, Ruling 248/2017].

**"It's only a formality."** A university hospital made a deficient survey, without comparing total costs or justifying the choice. The reporting judge's opinion says that the steps in the rule do not strike him as merely formal: they serve to define the need and to reduce risk [@tcu2024, Ruling 3244/2020].

These are public purchases, with legal duties that a private company does not have. The flaws, though, are the university's same four, with a stamp and consequences.

## Thirteen years to get beyond the form
The most instructive story we found about repairing records comes from the government of Brazil's Federal District. In a dissertation, Renata Negrêdo compared three procurements of the same service, the cleaning of public buildings, between 2011 and 2024 [@negredo2025].

| cycle | what the dissertation found about alternatives |
|---|---|
| 2011 | no other solutions were assessed; outsourcing was the premise [@negredo2025, p. 73] |
| 2018 and 2019 | outsourcing was tacitly taken to be the only possibility, even with new and fuller documents [@negredo2025, p. 90] |
| 2024 | models compared: by area, by staff post, with and without materials; the analysis still confined to the financial side [@negredo2025, p. 104] |

Read the middle row with care. The requirement for the study had already arrived. The document had become longer and better organised. **And the main question was still not being asked.** A comparison appeared only in the third cycle.

The author started from the hypothesis that the study was a mere formality and concludes that it was, for the most part, refuted by the most recent cycle [@negredo2025, p. 111]. It is rare and welcome to see research say so. This is one case, based on documents, and those who study and those who govern may see progress differently. Even so, it suggests two things to anyone frustrated with their own folder. Better form comes before better content. And the second may take years, and does arrive.

## When the check becomes the goal
The university's rule carries a risk written into itself: people will start filling things in only to pass. Organisational sociology has studied the mechanism, and the lesson [aula:cultura] names the authors: the formal structure provides legitimacy, and the work goes on by another route. The document exists, and nobody finds it odd that it is of no use.

The symptoms in a folder of records can be measured:

- texts with the same paragraph copied;
- "to be defined" in a mandatory field of an accepted record;
- records accepted on the day they were created;
- none sent back in six months;
- all of a project's records created in the week of the audit.

None of them proves bad faith. Two or three together say that the rule is producing paper. The response that does not work is adding a field. The one that usually does is **requiring fewer records and reading them all**. The lesson [aula:agil] tells what happened when checklists in surgery went from voluntary to mandatory.

## Reviewing has its anti-patterns too
Zimmermann made the list for the other side of the table [@zimmermann2023b]. See which are yours:

| reviewer's anti-pattern | how it shows | what to do |
|---|---|---|
| passing it through | "ok, approved", two minutes later | ask for one question per reading |
| copy-editing | seven comments, all about commas | answer the options and the losses first |
| pulling it your way | every suggestion leads to the reviewer's tool | declare the interest |
| power game | "in my twenty years of experience" | ask for the fact |
| repeating the same comment | the same sentence on every page | write it once, at the top |

The right-hand column is the lesson's. The second row deserves a note: commenting on commas gives a feeling of having helped and spares you the discomfort of saying "I think the choice is wrong". It is the favourite anti-pattern of kind people.

One reviewing flaw is not on the list: **the reviewer with no paid time**. If the half hour per record appears in nobody's plan, it comes out of lunch, and the comment will be "ok".

## The word "anti-pattern" as a weapon
Naming a flaw helps people see it and gives power to whoever points it out. Three uses do harm.

**Against the person.** "This is a straw man" can be heard as "you tried to deceive us". Nearly always the person knew of no better option. Talk about the text and ask the question that repairs it. The table in the section "Line by line" exists for that.

**Against those who write differently.** People working in a second language, people who find long texts difficult and people from another field produce records that look like drafts. Judge what the text **makes possible**, not how professional it sounds. A flawless, hollow record gets through a committee; a halting, honest one solves the incident.

**Against the decision.** It is tempting to use a flaw of form to bring down a choice you dislike. "The review date is missing, so it doesn't count." Keep the two apart: *the record needs repair* and *I disagree with the choice* are different sentences. Say the one you mean.

## Repairs that make things worse
Hasty corrections create new flaws, of the misleading family, which are the most expensive to find.

- **Inventing the missing alternative.** If nobody assessed it, write "not assessed". A fabricated assessment is worse than the gap.
- **Drawing lots for an owner.** A name that does not know it is the owner is a field filled in and a person surprised at three in the morning.
- **Copying the loss from the record next door.** "Learning curve" fits everything and says nothing.
- **Editing an accepted record in silence.** If it has been accepted, add a dated note or make another that supersedes it.
- **Asking a language model to complete the fields.** It will complete them. A plausible reason written by someone who was not there is the most convincing flaw of all.

::: limite What the evidence allows us to say
We did not find, in this search, a study linking record anti-patterns to measured damage in systems. What exists is this: counts of absent sections in open projects; the organised experience of specialists; and analogies with requirements, public procurement, medicine and spaceflight. The analogies give plausible mechanisms. They do not give the frequency or the cost in your team. For that, count in your own folder: the section "Your turn" shows how.
:::

# agora
## Twenty minutes to read someone else's record
Keep to the order. It was designed so that the text does not decide for you what to look for.

1. **Read only the title and the question. Close it.** Write three things you expect to find: the obvious rival, the largest cost, who comes out worse. Two minutes.
2. **Read the options before the decision.** For each rejected one, say aloud what it had going for it. If you cannot, mark it.
3. **Read the consequences looking for people.** Count how many different people or departments lose something. Zero is a warning.
4. **Look for the number behind each adjective.** Underline "fast", "significant", "robust", "lightweight". Each of them owes you a number.
5. **Compare with your three lines.** What you expected and is not there is your best comment.
6. **Look at owner, date and condition last.** They take least effort, and people who start with them tend to stop there.
7. **Write three comments at most**, each with the question that repairs. Begin with something that worked.

Step 1 is the one most people skip. Without it, you review what the person wrote. With it, you review what they decided.

## How to comment without closing the door
| instead of | write |
|---|---|
| "this is a straw man" | "would anyone on the team defend this option? If not, which rival were you worried about?" |
| "consequences are missing" | "what will the support team receive in the first week?" |
| "who owns this?" | "if this fails in March, whom do I ring? A role will do" |
| "biased criteria" | "on which criterion was the chosen one worse?" |
| "it's far too long" | "if I could read only ten lines, which would they be?" |
| "I disagree" | "I would choose B because of X. What did you see that I haven't?" |

The second column asks for information the person **has**. The first asks them to defend themselves.

## ADR 4, before and after
**Before.** ADR 4: adopt the new database. Owner: Noah. Reason: it is modern, fast and widely used in the market. Review in January 2027.

**The conversation.** Celina, the lecturer, read it and asked what they would do if the new database were forbidden. Noah answered at once: "we'd stay on the current one and add an index". Nobody had thought of that as an option. They tested the index in an afternoon.

**After.**

**ADR 4: move the history of marks to a managed database**

**Status.** Level 3, platform: the registry and enrolment change together. Proposed on 12 August 2026. Owner: the academic systems team, currently Noah. Approval belongs to the technology board, which plays the part of architecture there.

**Context.** Consulting the full history of a class takes 40 seconds during enrolment hours. There are about 300 such queries a day in the two peak weeks. The current database sits on a machine that only Noah knows how to restore.

**Options.** *Keep the current database with a new index*: no migration; in the test of 6 August, the query fell to 6 seconds; still depends on one person. *A database managed by a supplier*: backups and updates done by them; costs £1,100 a month; needs two weeks of migration. *A monthly file for consultation*: almost no cost; the current month's marks are left out.

**Decision.** We adopt the managed database, because the greater risk is depending on one person, and the index does not solve it.

**Consequences.** Whoever runs it no longer restores backups by hand. The registry goes without the old report for three days in October; its head was told on 10 August and agreed. The team comes to depend on the supplier's price. We bear £1,100 a month.

**Review if** the cost goes over £1,800 a month, or if a backup cannot be restored in each semester's test.

Notice what the repair revealed. The original reason was speed, and an index solved nearly all of that in an afternoon. The **real** reason was another, and nobody had written it down: only one person knew how to restore the database. Filling in the alternative did not decorate the decision. It replaced the reason for it. The numbers are invented.

## ADR 5, repaired with three lines
Not every record that comes back has to be redone. The one about the exam queue had a good analysis. It lacked someone to answer for it and a fact to watch.

**What came back from the review:** "I liked the comparison with overnight marking. If the queue falls behind on an exam day, whom do I ring? And how late would be too late?"

**What was added:**

- *Owner:* exam co-ordination, currently Marta. The systems team keeps the queue running and answers to her.
- *Strongest objection:* students think their exam has been lost when no mark appears. So the screen shows "received at 10.42, being marked".
- *Review if* marks take more than ten minutes for more than 5% of people on an exam day. Marta receives the figure at the end of each exam week.

Nobody had asked for the second line. It appeared when Marta was chosen as owner and read the record **as its owner**. It is an effect worth looking for. Naming who answers changes what that person sees in the text, and so it is better to choose the owner before closing the consequences, not after.

Notice the division as well. Co-ordination owns the **decision**. The systems team owns the **machine**. When the two get mixed up, the decision ends up with whoever knows how to restart the server, the person least able to change it.

## A portrait of your folder in an afternoon
Before creating a rule, measure. You need a spreadsheet and one other person.

1. Draw twenty accepted records by lot. Really draw them: the ones you remember are the best.
2. The two of you answer six questions separately, yes or no: is there a rival someone would defend? Is there a loss with someone who feels it? Is there an owner who knows they are the owner? Is there a review condition that can be measured? Can you tell when it was written? Has it ever been sent back or challenged?
3. Count how often you disagreed. If it is more than one time in five, the question is vague: rewrite it before going on.
4. Choose **one** flaw, the commonest among the records that are costly to undo. Repair that one for two months.
5. Repeat the measurement with another twenty.

Twenty records give an idea, not a statistic. If 10 of the 20 fail, the true proportion may lie between about 30% and 70%. That is enough to choose where to start.

## Exercises
::: exercicio Basic: which family?
Name the family of the flaw (missing, hollow, misleading, misplaced) and who would find it. (a) "We chose the load balancer because it balances the load." (b) A record accepted in March describes a test run in May. (c) The record has twelve pages, with the layout of every table. (d) The status says "accepted", and there is no name at all. (e) "Criterion 1: has a ready-made integration with our tool", which only the chosen supplier sells.
:::
::: solucao
(a) Hollow: it is a tautology, almost the example Zimmermann uses. A careful reader finds it. (b) Misleading: the text was altered or written afterwards, without saying so. The file's history shows it. (c) Misplaced: the layout changes without the decision changing. (d) Missing: a machine finds it. (e) Misleading: a criterion taken from the preferred option. Only someone who knows the market notices, unless somebody asks on which criterion the chosen one lost.
:::

::: exercicio Basic: the false loss
Which of these are real losses? (a) "The team will need to commit itself." (b) "People who use a screen reader lose the current shortcut until November." (c) "The initial cost is recovered in six months." (d) "Whoever is on call starts receiving alerts on Sundays too."
:::
::: solucao
(b) and (d): there is someone who feels it, and a when. (a) fits any project and says nothing about this one. (c) is a gain that looks like a cost; the loss would be "£40,000 comes out of the first semester's budget, which is the one for repairs".

(b) calls for more than a record. A loss that falls on disabled people may be a barrier to access, with rules of its own. The right thing is to avoid it or to offer an equivalent route on the same day, not to list it and carry on.
:::

::: exercicio Intermediate: how much is missing?
Two people reviewed a folder. Joana found 15 flaws, Caio found 12, and 9 were the same. (a) Estimate the total with the plain formula. (b) How many did nobody see? (c) All 9 in common are "no owner" or "no date". What does that do to your answer? (d) What would you do with one more hour of review?
:::
::: solucao
(a) 15 × 12 ÷ 9 = 20. (b) They saw 15 + 12 − 9 = 18. Two would remain. (c) The agreement lies in the plain flaws. Take them out and redo the sum with the hard ones: Joana 6, Caio 3, none in common. The plain formula does not work with zero. The corrected version gives (7 × 4) ÷ 1 − 1 = 27 hard flaws, of which they saw 9. With numbers this small, 27 is not a measurement. It is a warning that the answer "two remain" does not hold.

(d) Do not ask the same pair to read again. Call in someone with different experience, in operations or in dealing with the public, and give that person only the question about options and the one about losses. Full marks go to anyone who separated the flaws by how visible they are before trusting the sum.
:::

::: exercicio Intermediate: tighten or make cheaper?
In one team, writing with care costs 45 extra minutes. Reading properly costs 40 minutes. A record sent back costs its writer 3 hours. An accepted hollow record costs the team 5 hours on average. (a) By the model in the section "Watch it unfold", what share of records comes out hollow, and how often are they read? (b) The head proposes exposing the returned ones in a meeting, which would double the cost of being sent back. What does the model predict? (c) What change would bring hollow records below 5%? (d) Give one reason not to trust the model.
:::
::: solucao
(a) $q = k/L = 40/300 = 13\%$ of hollow records; $p = c/d = 45/180 = 25\%$ of proper readings. (b) Reading falls to 45/360 = 12.5%, and hollow records stay at 13%. (c) It needs $k/300 < 5\%$, that is, reading in under 15 minutes. One page with the question at the top and the losses in plain sight comes close. Choosing a reader for whom the damage is greater, the person who will operate it, would also serve.

(d) Several will do. Rauhut's experiment found that a higher penalty also reduces offences, which the model denies. Exposing someone in a meeting has a cost the sum does not see: people start hiding their doubts, and the flaw changes family, from hollow to misleading. And the model assumes that the writer knows the text is hollow. Often they do not.
:::

::: exercicio Advanced: the rule that manufactures straw men
A company began to require "at least three alternatives" in every ADR. In six months the average rose from 0.8 to 3.1 alternatives. The number of reversed decisions did not change. The board celebrates the first measure, and one team asks for the rule to be scrapped because of the second. Write the analysis in half a page.
:::
::: solucao
**The first measure tells us almost nothing.** The rule demands the number, and the number went up. That is what would happen if everyone wrote straw men. We do not know how many have a written gain and someone to defend them.

**The second tells us little as well.** Six months is early for a bad decision to be reversed. Reversals may rise for a good reason: more attention. And if the number of decisions is small, the difference is lost in chance.

**What to look at.** A sample of thirty records, fifteen from before and fifteen from after, read without knowing the date. Count alternatives with a gain and a defender. Ask the writers whether any option changed the choice, or was added at the end.

**What to propose.** Replace "three alternatives" with "the current situation and the rival you were worried about". Accept "not assessed" as an answer. Require it only for decisions that are costly to undo. Keep it for another six months, and repeat the sample.

Two positions are defensible: adjusting the rule, or suspending it while measuring. It is not defensible to conclude from these data that it works or that it has failed. Half the marks go to noticing that **both** sides are using poor measures.
:::

::: exercicio Qualifying: the folder for the audit
**The case, fictional.** A payments institution faces an audit in five weeks. The folder has 64 records. You have been given:

1. The automatic checker approves 61.
2. The history shows that 38 were created in the last ten days, with decision dates between 2023 and 2025.
3. In 29 of the 38, the consequence sentence is identical: "increased operational complexity".
4. A manager says: "we asked a writing assistant to complete what was missing. The decisions are real".
5. An engineer tells you that, in two of them, the written reason "wasn't that one, but it's in there now".
6. The external auditor has asked for "evidence of the decision process".

The director of technology asks: "are we ready?". Write the answer, with the five-week plan. Say what you would **not** do.
:::
::: solucao
**The honest answer is no**, and the problem has changed in nature. Incomplete records are a common weakness, to be declared. Records with an old decision date, created now, with reasons written by a tool and at least two known to be false, may be read as an attempt to deceive the auditor. The checker approved 61 because it checks fields.

**Day one.** Stop production. Preserve the history as it is: deleting or rewriting now would destroy the evidence of what happened. Talk to the legal and compliance departments before talking to the auditor. This is not a decision for engineering.

**Weeks 1 and 2.** Separate the 64 into three groups: made at the time; made later, with a source; made later, without one. On the 38, put at the top the real date of writing and where the text came from. For the two the engineer pointed out, write the true reason in a new record, signed by someone who knows, and mark the old one as incorrect.

**Weeks 3 and 4.** Choose the ten decisions that are costliest to undo or most tied to the regulator's requirements. For those, gather evidence from the time: messages, minutes, tests. Where there is none, write "not found".

**Week 5.** Present the full picture to the auditor: what there is, what is missing, what was written afterwards, and what changes from now on. A declared gap with a plan is more defensible than a perfect folder that does not survive its own history.

**What not to do.** Change the dates. Replace the repeated sentence with 29 variations, which would erase the signal and keep the flaw. Blame the manager: audit pressure with no earlier process produced what one would expect. Ask the engineer "not to mention it".

**Marking, from 0 to 10.** Two points for recognising that the risk has moved from incomplete to misleading. Two for preserving the history. One for involving legal and compliance before acting. Two for separating the date of the decision from the date of writing. One for prioritising instead of repairing 64. One for protecting the person who spoke up. One for a change of process that outlasts the audit. Anyone who proposes only to improve the texts stays at three. Rules on keeping documents and on communicating with the auditor depend on the regulator and the contract: consult a qualified person.
:::

## A research project that fits into a semester
**Question.** Does writing down your expectation before reading make you find more omissions?

**Method.** Prepare four records with eight planted flaws each: four absences and four visible errors. Assign 60 practitioners at random to two groups. One group reads and comments. The other first writes three things it expects to find. Both have the same total time. Two people who do not know the groups count the hits.

**Measure.** Absences found per person. The visible errors serve as a comparison: if the second group improves on both, the effect is one of general attention, not of expectation.

**Threats.** A planted flaw is tidier than a real one. Whoever plants it knows the trick and may make it too visible. Short records may not call for the technique. Publish the plan and the texts before collecting data.

**What would change practice.** With no difference, step 1 in this lesson's reading guide loses its support and should go, because it costs two minutes per reading.

# lembrar
## Require fields or trust people?
::: debate A mandatory template, with a check
**More structure.** Nicolás Miccio and colleagues found sections missing on a large scale and suggest systematic review, for example when a code change is approved, and tools that point out missing sections [@miccio2026, p. 14]. Zimmermann recommends choosing one template and staying with it, because inconsistency slows the reader down [@zimmermann2026].

**Less structure.** Michael Nygard asks for one or two pages, like a conversation with whoever comes later, in full sentences [@nygard2011]. The fields help you remember, and none of them writes the conversation.

**When each side is right.** A template helps people who write little and people who read a lot. Beyond a certain point, each extra field buys a hollow text. The family of the flaw decides: against the **missing**, structure works; against the **hollow** and the **misleading**, it gets in the way, because it offers more places to fill in. If your folder has holes, require fields. If it has empty paragraphs, cut fields and read more.
:::

## Should a machine review?
::: debate A language model as a reader
**Yes, as a first reading.** Of the six models that assessed the same record, four pointed out both main flaws [@zimmermannseiger2026]. For a team with nobody from outside, that is already a second pair of eyes.

**No, as a stamp.** One of the six gave the best score and claimed that something was there when it was not. Anyone who receives such a review, nicely laid out, tends to stop looking.

**When each side is right.** The question decides. "Are there alternatives with pros and cons?" invites the machine to agree. "Copy the sentence that presents each rejected alternative" forces it to show the evidence, and an absence appears as an empty answer. Ask for a **quotation**, not an opinion. Then check that the quoted sentence exists. And leave the judgement of the misleading family to someone who knows the case. This recommendation is the lesson's. The published reviews did not test that way of asking.
:::

## When the reader is a machine that obeys
So far the reader could be suspicious. That is changing. In 2026, Pham The Phong and Phan Duy Hung proposed taking ADRs out of the role of documentation and using them to **control** an agent that writes code. The accepted record becomes a list of obligations and prohibitions, and what was rejected becomes an alert: if the agent brings back a rejected option, a verifier points it out [@phong2026, p. 302 and 304].

The published test is a small pilot, with five tasks from a single project. An automatic reviewer received the records as running text or in structured form, and had to find violations. The structured form did slightly better on average, 0.746 against 0.675 on a scale up to 1, with wide variation between tasks and between repetitions [@phong2026, p. 301]. The authors themselves warn that they did not measure whether the final code improves.

What matters here is what happens to each family of flaw when the reader obeys:

- **Missing.** With no rejected alternatives, there is nothing to raise an alert about. The agent may propose again, quite naturally, what the team discarded.
- **Hollow.** "Prioritise simplicity" becomes an obligation that nobody can check, not even the machine.
- **Misleading.** A false reason is followed with the same discipline as a true one. A person would find it odd.
- **Expired.** With no review condition, a prohibition from 2023 goes on prohibiting.

This list is the lesson's inference, and the pilot did not test it. It changes the value of a repair. A bad record, read by people, causes delay. Turned into an automatic rule, it **gives orders**. Before connecting a folder to an agent, take the portrait described in the section "Your turn" of the records it will receive.

## Is it worth repairing old records?
Hardly ever all of them. A flawed record of a decision that has been superseded belongs in the archive. The criterion is use: repair it when someone **trips over it**. The person who came to the folder with a question and left without an answer is the best reviewer you will have, and at that moment they know exactly what was missing. Ask them to add a dated note with what they found out.

This turns the clean-up campaign round. Instead of setting aside a week to tidy eighty records that nobody reads, tidy the eight that somebody read.

There is one exception: records that guide high-risk decisions or that someone will audit. Those deserve a planned review, before anyone trips.

## Good storage is no cure either
A good text that nobody finds has the same effect as a bad one. In action research at a Brazilian software company, Wesley de Souza found decisions scattered across several channels and gathered them in a portal the company already had. Those who answered the questionnaire reported time saved and better exchange between teams [@souza2025, p. 9]. This is the perception of people who took part, with the researcher working at the company itself, and with no measure of the quality of the records. The lesson [aula:repositorio] looks after the place.

The order matters. Centralising a hollow folder distributes the emptiness more efficiently. Repair some of the records people look for, and then improve the search.

## What is still open
::: aberto Which flaw costs the most?
**Question.** Among missing, hollow, misleading and misplaced, which delays the people who need the record the most?

**How to investigate.** Give developers a change task and four versions of the same record, each with one flaw. Measure time, errors and confidence. The lesson's hypothesis is that the misleading costs most, because the person acts confidently in the wrong direction, while the missing makes them ask. **Threat.** In a laboratory nobody can ring the former owner. **It would change the conclusion** to see the missing cost as much as the misleading: in that case, the automatic check would be worth far more than this lesson supposes.
:::

::: aberto Do people agree on what a bad record is?
**Question.** Do two experienced reviewers point out the same flaws? In requirements, Femmer's study shows part of the problem: in one of the cases, the practitioners considered 65% of the warnings discussed with them to be relevant [@femmer2017, p. 30].

**How to investigate.** Gather a hundred public records and three reviewers per record, with written criteria. Report the agreement for each family of flaw. **Threat.** Public records come from open projects, and what is plain to the community looks like an omission to an outsider. **It would change the conclusion** to find low agreement even for the missing family: the very concept of a flaw would then depend too much on the reader to support a rule.
:::

::: aberto Does a review improve the decision or only the text?
**Question.** When a record comes back for repair, how often does the **choice** change? In this lesson's case the reason changed, and the choice did not.

**How to investigate.** Keep the version submitted and the version accepted for a year, in several teams, and classify each change: of form, of reason, of choice. **Threat.** Teams that keep versions are already more careful. **It would change the conclusion** to find almost nothing but changes of form. The half hour per record would be difficult to defend, and the effort should move to before the writing, in the conversation about the options.
:::

## What to take away
An anti-pattern gets through because it looks good. So the useful question in front of a record is not "is it complete?" but **"what did I expect to find here and did not?"**.

Three habits cover most cases. Write down your expectation **before** reading. Look for **the person who loses**, because that is the one the text tends to forget. And when you comment, ask the question that repairs instead of naming the flaw.

And when the flaw is in your own record, the shortest way out is usually the truth in one line. "We did not assess it." "Written three months later." "Nobody owns this yet." They are uncomfortable sentences. **Each of them turns something misleading into a gap, and a gap is something someone can fill.**
