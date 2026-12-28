# ideia
## The name promises a body, and the public page delivers a selection
The first pass said that the DMBOK brings subjects to mind and lends words. It did not ask what kind of object it is. The letters stand for *Data Management Body of Knowledge*, and the word body suggests something complete, where each part has its place and nothing is left over. DAMA International, the professional association that publishes the book, describes something else: a chosen and organised subset of what is known, reflecting a consensus about what is generally accepted, and setting the scope of the profession [@damadmbok].

Three words in that description change how you use the guide. **Chosen** means that someone left things out. **Consensus** means that the way in was agreement among practitioners, and not proof that the practice works. **Scope of the profession** means that the text also marks a territory: this is ours, that belongs to the neighbours.

::: definicao Formal body of knowledge, in this lesson
A document, kept by an association, that selects and organises what its members accept as the common knowledge of an occupation. It serves four uses: an **index** of subjects, a **dictionary** of terms, an **exam base** for people and a **flag** for a profession. Saying that a document serves those uses says nothing yet about the effect of the practices it describes.
:::

The definition is this lesson's. It separates two things that ordinary language joins. The body of knowledge of a field, in lower case, is everything known in it, scattered across papers, trades and memories. The **formal** body of knowledge is a book with chapters, an owner and an edition. Miles Shepherd, in a doctoral thesis at Bournemouth University, keeps the same distinction so as not to confuse what an occupation knows with the artefact that an association publishes [@shepherd2024, p. 37].

::: limite What this lesson read and what it did not
The DAMA-DMBOK is a paid book, and this lesson did not open it. What is said about it here comes from the association's public pages and from work that has used it. So the lesson does not describe the content of the chapters, does not reproduce the wheel or the tables, and does not judge the quality of what is written inside. If you own the book, check in it any point that is going into a contract.
:::

## Four relatives that are not synonyms
In a meeting, guide, standard, maturity model and law tend to land in the same sentence, "what DAMA says". Each one binds in a different way, and the costliest mistake is to answer one as if it were another.

| Document | Who keeps it | What it can demand | What proof it asks for |
|---|---|---|---|
| Body of knowledge | A professional association | Nothing from the company; it supplies the material for exams people take | None |
| Certifiable technical standard | A standards body | Whatever is written, if the company decides to seek the certificate | A third-party audit |
| Maturity model | An association, consultancy or research group | That you compare yourself with a ladder | A self-assessment or a guided one |
| Law and regulator's rule | The state | Compliance, with penalties | Whatever the regulator asks for |

The DMBOK sits in the first row, by its own publisher's account. The public page says that it does not prescribe tools or methods, that it has no force of law, that it does not promote products, that it does not catalogue everything, that it is not itself a certification programme and that it does not fit everyone alike [@damadmbok]. A company can use the whole book and still be outside data protection law. It can also obey the law without ever having heard of the book.

There is an example close by for the fourth row: when [aula:lgpdpapeis] speaks of controller and processor, it speaks of law, and no guide replaces that conversation. The third row belongs to [aula:maturdados]. The question here is a different one: what is gained, and what is lost, when a list of subjects walks into a company.

## The model came from other professions, and so did the quarrel
Data people did not invent the format. Software engineering had its own, known as SWEBOK, and project management had several. In both fields, people who took part in the making later disagreed in public. The two stories are worth knowing, because the data one is younger and has less written criticism.

**Software.** The ACM, the largest computing society, worked with the IEEE Computer Society between 1993 and 2000 to make software engineering a profession. In 1999 a request from the body that licenses engineers in Texas changed the conversation: the body of knowledge might become the base for a compulsory exam. The ACM council came out against licensing, because it thought the time had not come and that it would not solve the quality problem. The following year it withdrew the society from the joint committee [@white2002].

In the middle of that process, three researchers assessed the efforts for the ACM. David Notkin, Michael Gorlick and Mary Shaw concluded that bodies of knowledge such as the software one were unlikely to reach their central goal, which was to improve software quality, and that staying in the project might draw energy from better work. They asked, as a precondition, for a clear principle to organise the content [@notkin2000]. We read only the abstract of that report.

**Projects.** The British project management association took a different road. Shepherd interviewed 28 people connected with it, in four groups, and read its board papers. The association obtained official recognition from the Crown in 2017, and the body of knowledge helped in a way that nobody had planned. It carefully left out everything that was specific to engineering, construction or defence. The other associations therefore did not feel invaded, and supported the application [@shepherd2024, p. 173-175].

Read that last sentence again, because it changes how you look at an index. A subject may be missing from a guide because it does not matter, because nobody thought of it, or because it belongs to the neighbour and peace was worth more. The index does not say which of the three it was.

## One guide serves groups that want different things
Shepherd found four groups using the same document: practitioners, academics, the people who wrote it and the people who run the association's policy. Practitioners and lecturers used it as a base for exams and courses. The policy team used it to position the association before the government. The needs do not always fit together, and the author notes that one group's commercial interest, such as training, can clash with another's priority. For some of those interviewed, the outcome was a complaint that the content had become thin and short on theory [@shepherd2024, p. 175-177].

::: limite How far that evidence goes
It is a study of a single guide, from another field, in one country, and the author says that he was not trying to generalise [@shepherd2024, p. 171]. Carrying it over to data is this lesson's step. What it offers is a question: whom does this chapter serve?
:::

With data, the association's page already shows the groups. The same text is presented as a reference for practitioners, as the base for an exam, as material for registered training providers and as support for organisations that want to align data with strategy [@damadmbok]. None of that is a flaw. It is why the guide is longer than any one of those groups would need.

## What changes when you say "reference"
The first pass turned down the "yes" on the customer's form and offered "we use it as a reference". The word is honest only if it comes with a use. Here are four, each with its own test.

| Use | Sentence that describes it | Honesty test |
|---|---|---|
| Index | "We go through the subjects to find what we forgot" | Which subject joined the list because of the guide? |
| Dictionary | "When we say metadata, this is what we mean" | Where is the definition we adopted, and what did we change in it? |
| Starting point | "Our policy began with this template" | What did we cut, and why? |
| Shield | "We do it this way because it is in the guide" | Has anyone here ever won an argument against the guide? |

The fourth use exists, and research has recorded it. Benyamin Kanat and Peter Borggaard interviewed ten Danish professionals in finance, manufacturing, energy, transport and services. One of them said frankly what pointing at the book is for: if the idea seemed to be his, colleagues would challenge it; since it is in the guide, the conversation goes straight to how to carry it out [@kanat2025, p. 84]. That can be a service, when it saves a meeting from debating for the tenth time what metadata is. It can be an abuse, when it silences the only person who knows why the thing will not work there.

::: exemplo The shield at the haulage company
Jonas writes in a proposal: "in line with the DMBOK, each dataset will have a business owner". Edna answers that four shifts touch the address list and that nobody on one shift will answer for it. If Marta closes with "but that is what the guide says", she loses the most useful information of the day. If she says "the guide made us ask; so how does it work with four shifts?", the guide has done its job. The case is fictional.
:::

# imagine
## The travel guide is right about the index and hides who wrote it
**Where it works.** The travel guide does not know why you came. It prints the hospital's address even though nobody asked, and that is the part worth most: the list remembers what desire forgets. At the haulage company, that is how security came back to the table.

**Where it misleads.** A city exists before the guide. If the museum has closed, you reach the door and find out. Data management has no door. The 11 areas are one way of dividing continuous work, and another team of authors would divide it differently. Nobody will ever walk up to "data architecture" and find it shut. A mistake in the map can last for years with nothing to give it away.

**What it hides.** Every travel guide was written for a kind of visitor. The backpacker's and the luxury one show two cities, both real. The comparison hides that question: for what size of company, in which country and with how many people was this list designed? One of the Danish interviewees gave his own answer. His approach was entirely home-made, because the best-known guides assume an enormous organisation [@kanat2025, p. 82].

There is a second silence. The travel guide lists places and does not list residents. An index of subjects lists functions and does not list people. Edna, who knew about the wrong address, appears in none of the 11 areas. The people who make data arrive right are usually off the page, and a team that starts with the book finds them only if it leaves the room.

# preveja
## We predict that the list is complete because it is well organised
The first pass asked for a prediction about four subjects. Hardly anyone asks how many subjects were **missing** from Marta's list. That silence was measured in the laboratory in the 1970s.

Baruch Fischhoff, Paul Slovic and Sarah Lichtenstein showed people diagrams that sort the possible causes of a failure into categories. They removed whole categories from some of the diagrams. The participants were remarkably insensitive to what had been taken out. And there was another effect: when a branch was shown split in two, it came to seem more important [@fischhoff1978]. We read the abstract of the study, which does not give the size of the effects.

Both results are a warning about any index.

- **What is not on the list is not missed.** A well-printed guide gives a feeling of coverage. Whoever walks through the 11 areas comes away with the impression of having looked at everything.
- **The number of slices carries weight.** A subject that appears in two chapters tends to look bigger than one squeezed into half a chapter. The division was made to organise a book, and not to measure your company.

The study used failure diagrams, and not data management guides. Applying it here is this lesson's inference. The defence is cheap: after going through the list, ask "what hurt us last year that does not fit under any of these names?".

::: exemplo What did not fit the haulage company's list
Marta asked that question late in the afternoon. Three answers came. The new driver cannot read the app in bright sunlight. The customer rings to ask about the load because they do not trust the tracking. Two members of staff correct addresses from memory, and one of them retires in March. The first is about a screen, the second about trust and the third about people. You could force each one under a subject in the guide. Forced, they lose the person who knows how to solve them. The case is made up.
:::

## We predict that "there was no case" means "there is no problem"
The answer to the prediction said that the two subjects without a case were postponed in plain sight. Many people read "no case" as "no problem", including whoever wrote the rule. The reasoning fails in a way that can be calculated, and the next part does the sum. In one sentence: silence reassures you only about subjects where somebody would complain.

A wrong address complains by itself: there is a lorry standing still and a customer on the phone. Access that should have ended never complains. The person who left the company and can still see addresses is not going to raise a ticket. Both subjects had the same "no case" before anyone looked, and the two "nones" were worth very different things.

## We predict that whoever uses the guide uses all of it
Irina Steenbeek, a Dutch consultant in the field, ran the same poll on a professional network for some years: which reference has your company used to set up data management? The DMBOK was ticked most often. She read the result as anyone would: companies apply the whole guide and change nothing. Then she talked to those who had answered. She found that they used the guide for a few capabilities and that, even there, they adapted it [@steenbeek2023].

It is an open poll, with respondents who chose themselves, and the page does not say how many there were. It cannot tell you how many companies use what. What it teaches lies in the correction its author made in public: the answer "we use the DMBOK" describes a preference, and only the next question describes a use.

The Danes confirm it by another route. One interviewee said that they started with the guide and had to soften it. Another said that nobody would have got anywhere by applying the text untranslated. A third explained that they preferred to start with one focus, so that people could keep up, and widen it later [@kanat2025, p. 82, 85-86]. None of the passages we read describes a complete roll-out.

## We predict that an average score describes the company
The last wrong prediction is the single score. A consultancy in Japan asked 506 companies, through 587 respondents, about the guide's 11 areas. Storage and operations averaged 3.5 and security 3.2. Governance, architecture and modelling averaged 1.8 each [@ey2021, p. 6, 8]. A typical company in that sample is not "level 2.3". It keeps its data safe and has not agreed who decides about it. The average rubs out the very sentence that helps.

Notice the order too. The highest areas are those that stop operations when they fail, or that have a regulator nearby. The report itself links the better result in finance to what the authorities demand [@ey2021, p. 9]. The alternative explanation, which the report does not test, is the one from earlier: companies look after what complains.

# rodar
## What a subject's silence is worth
The scene showed Marta checking the access list although nobody had complained. Why there and not under another subject? Her intuition can be written as a probability sum, the same one used to read a negative medical test.

For each subject, make two guesses. The first is $\pi$, the chance that a serious problem exists, before you look. The second is $d$, the chance that, if the problem exists, somebody has noticed it and spoken up in the past year. Assume that nobody reports a problem that does not exist. If the year went by in silence, the chance of a problem becomes:

$$ P(\text{problem} \mid \text{silence}) = \frac{\pi (1-d)}{\pi (1-d) + (1-\pi)} $$

::: teorema Silence informs to the extent that somebody would speak
With $0 < \pi < 1$, the chance after the silence is never greater than $\pi$, equals $\pi$ only when $d = 0$, and falls as $d$ grows.
:::

::: demonstracao
Divide numerator and denominator by $\pi$ and let $r = (1-\pi)/\pi$, which is positive. The expression becomes $f(d) = (1-d)/((1-d)+r)$. With $u = 1-d$, we have $f = u/(u+r) = 1 - r/(u+r)$. When $d$ grows, $u$ falls, $r/(u+r)$ rises and $f$ falls. At the extreme $d=0$, $u=1$ and $f = 1/(1+r) = \pi$. For any $d>0$, $f<\pi$.
:::

The program applies the formula to the haulage company's four subjects. The guesses are made up and deliberately equal at the start: a 50% chance of a problem in each subject. The only thing that changes is how readily somebody would complain.

```python rodar
def after_the_silence(pi, d):
    quiet = pi * (1 - d)
    return quiet / (quiet + (1 - pi))


subjects = [("integration", 0.90), ("governance", 0.50), ("security", 0.10), ("ethics", 0.05)]
for name, d in subjects:
    p = after_the_silence(0.50, d)
    print(f"{name:<11} somebody would say: {d:4.0%}   may still be a problem: {p:3.0%}")
```

```svg alt="Four bars. After a quiet year the chance of a problem falls from 50 to 9 per cent for integration, 33 for governance, 47 for security and 49 for ethics" legenda="The dashed line is the starting guess, 50%. The further a bar falls short of it, the more the silence told you. In security and ethics the silence told you almost nothing. Made-up inputs, from the lesson's model."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="12" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">chance of a problem after a quiet year</text><text x="12" y="62" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">integration</text><text x="388" y="62" font-size="15" text-anchor="end" fill="#a9b7c6">9 in 10 would complain</text><rect x="12" y="71" width="45" height="20" rx="5" fill="#34d399"/><text x="67" y="87" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">9%</text><path d="M262 67V95" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 4"/><text x="12" y="120" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">governance</text><text x="388" y="120" font-size="15" text-anchor="end" fill="#a9b7c6">5 in 10 would complain</text><rect x="12" y="129" width="165" height="20" rx="5" fill="#6aaeff"/><text x="187" y="145" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">33%</text><path d="M262 125V153" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 4"/><text x="12" y="178" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">security</text><text x="388" y="178" font-size="15" text-anchor="end" fill="#a9b7c6">1 in 10 would complain</text><rect x="12" y="187" width="235" height="20" rx="5" fill="#facc15"/><text x="272" y="203" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">47%</text><path d="M262 183V211" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 4"/><text x="12" y="236" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">ethics</text><text x="388" y="236" font-size="15" text-anchor="end" fill="#a9b7c6">1 in 20 would complain</text><rect x="12" y="245" width="245" height="20" rx="5" fill="#fb8b8b"/><text x="272" y="261" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">49%</text><path d="M262 241V269" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 4"/><text x="262" y="290" font-size="15" text-anchor="middle" fill="#e6edf3">before: 50%</text></svg>
```

A quiet year in integration is good news. A quiet year in security is almost the same as not having asked. The first-pass rule, "a subject with no case is written down, with a date to look again", still suits governance. For the silent subjects it needs a companion: **a subject where nobody would complain gets a small test now, and not a date**.

That is what Marta did without giving it a name. She took the access list and the list of people who had left, and compared them. It took an hour.

::: limite What this sum does not know
Both guesses are yours, and the model does not improve them. If you believe that there is no problem at all, $\pi$ is small and silence will look comfortable everywhere. The sum also assumes that there are no false alarms. The right use is to compare subjects with one another, with the same person doing the guessing, and to distrust most those with a low $d$.
:::

## How much testing a silent subject needs
Testing does not mean auditing everything. Suppose the haulage company has a few hundred live accounts and Marta draws some at random to check. If she checks 20 and finds none that should have been closed, what can she say?

If the share of improper accounts were $f$, the chance of 20 clean draws would be close to $(1-f)^{20}$. The largest share that still leaves that chance at 5% is $1 - 0.05^{1/20}$, or 13.9%. So 20 clean draws are compatible with up to about 14% of accounts being wrong. To say "at most 5%", with the same confidence, she needs 59 clean draws, because $0.95^{59} = 0.0485$, slightly under 5%.

::: experimento Do it in an hour with a silent subject at your company
Choose security, disposal or ethics. Write down what a bad case would be, in a sentence that can be checked: "a person who left more than 30 days ago with a live account". Draw 20 items and look at them one by one. If you find a case, the subject has one now and moves up the list. If you find none, write "0 in 20, compatible with up to 14%". Ask for permission first: the access list also holds people's data.
:::

## When the test pays for itself
Looking costs little, and it does not cost nothing. You can say when it is worth it. Let $p$ be the chance of a problem after the silence, $s$ the chance that the test finds the problem if it exists, $L$ the loss avoided by finding it now, and $c$ the cost of the test, in the same unit. The test pays for itself when:

$$ p \times s \times L > c $$

Use hours. In security, $p = 0.47$. If the draw finds the problem half the time and a leak would eat 300 hours of people's time, the left side comes to $0.47 \times 0.5 \times 300 \approx 71$ hours, against 2 for the test. In integration, $p = 0.09$. With the same sensitivity and a loss of 40 hours, it comes to 1.8 hours, less than the 2 for the test. Silence had already done the work there.

The figures are made up. The shape of the sum teaches three things. A poor test, with $s$ near zero, pays for itself nowhere. Severity can make up for a small chance. And the silent subject often wins twice: $p$ has hardly fallen, and the loss has grown while nobody was looking.

## The quick pass, from the book to the first action
The sum in the challenge compared 90 hours with 18. There is a third path, which is the one the scene showed, and it fits in a week and a half. The times are this lesson's suggestion.

1. **Sweep (5.5 hours).** Half an hour per area, for all 11. One question per area, in the house's own words, to one person who does the work. The next part has the questions ready.
2. **Two columns (30 minutes).** For each subject, write the last case and answer: if there were a problem here, would anyone have said so?
3. **Tests (4 hours).** The two most silent subjects get a two-hour test each.
4. **Depth (18 hours).** The two subjects with a case get the interviews from the challenge.
5. **What was left out (1 hour).** The question about what did not fit the list, put to three people from different areas.

That is 29 hours, against 90 for the path that assessed 10 subjects in depth. With 20 free hours a week, less than a week and a half. The gain does not come from looking at less. It comes from looking at everything for a short time and spending the long hours where it already hurts.

| | Everything in depth | Only what hurts | Quick pass |
|---|---|---|---|
| Hours | 90 | 18 | 29 |
| Would it have found the leftover access? | Yes, weeks later | No: nobody complained | Yes, in step 3 |
| Main risk | The lorries wait | Silent subjects stay silent | A badly chosen test gives false peace |

The second column deserves attention. The alternative that Jonas would turn down for being small has a flaw that the saving in hours hides. Whoever follows only the pain never finds what does not hurt. It is the best reason to keep a guide on the shelf.

## The list changes the score without changing the company
Many people measure progress by counting subjects that have a document. The number has a flaw that does not depend on cheating: it changes when the list changes.

::: teorema Cutting a finished subject improves the score of someone who has done nothing
A list has $n$ subjects and $k$ of them have a document, with $k < n$. If a documented subject is split in two, and the document serves both pieces, coverage rises from $k/n$ to $(k+1)/(n+1)$.
:::

::: demonstracao
Compare the fractions by cross-multiplying: $(k+1)n - k(n+1) = n - k$. Since $k < n$, the difference is positive, and $(k+1)/(n+1) > k/n$.
:::

```svg alt="Two wheels. The first has 11 slices, 3 of them ticked, 27 per cent. The second has 12 slices, 4 ticked, 33 per cent" legenda="Compare the ticked slices. The company is the same in both. Coverage went up because the list was sliced differently."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M104 122L104.0 48.0A74 74 0 0 1 144.0 59.7Z" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="118" y="80" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><path d="M104 122L144.0 59.7A74 74 0 0 1 171.3 91.3Z" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="142" y="95" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><path d="M104 122L171.3 91.3A74 74 0 0 1 177.2 132.5Z" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="153" y="121" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><path d="M104 122L177.2 132.5A74 74 0 0 1 159.9 170.5Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M104 122L159.9 170.5A74 74 0 0 1 124.8 193.0Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M104 122L124.8 193.0A74 74 0 0 1 83.2 193.0Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M104 122L83.2 193.0A74 74 0 0 1 48.1 170.5Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M104 122L48.1 170.5A74 74 0 0 1 30.8 132.5Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M104 122L30.8 132.5A74 74 0 0 1 36.7 91.3Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M104 122L36.7 91.3A74 74 0 0 1 64.0 59.7Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M104 122L64.0 59.7A74 74 0 0 1 104.0 48.0Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M296 122L296.0 48.0A74 74 0 0 1 333.0 57.9Z" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="309" y="80" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><path d="M296 122L333.0 57.9A74 74 0 0 1 360.1 85.0Z" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="331" y="93" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><path d="M296 122L360.1 85.0A74 74 0 0 1 370.0 122.0Z" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="344" y="115" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><path d="M296 122L370.0 122.0A74 74 0 0 1 360.1 159.0Z" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="344" y="141" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><path d="M296 122L360.1 159.0A74 74 0 0 1 333.0 186.1Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M296 122L333.0 186.1A74 74 0 0 1 296.0 196.0Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M296 122L296.0 196.0A74 74 0 0 1 259.0 186.1Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M296 122L259.0 186.1A74 74 0 0 1 231.9 159.0Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M296 122L231.9 159.0A74 74 0 0 1 222.0 122.0Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M296 122L222.0 122.0A74 74 0 0 1 231.9 85.0Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M296 122L231.9 85.0A74 74 0 0 1 259.0 57.9Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><path d="M296 122L259.0 57.9A74 74 0 0 1 296.0 48.0Z" fill="#17202c" stroke="#0f1419" stroke-width="3"/><text x="104" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">11 subjects</text><text x="296" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">12 subjects</text><text x="104" y="224" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">3 of 11 = 27%</text><text x="296" y="224" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">4 of 12 = 33%</text><path d="M186 122H206" stroke="#facc15" stroke-width="3"/><path d="M214 122l-11 -6v12z" fill="#facc15"/><text x="200" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">one documented subject was cut in two</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">nobody did any new work</text></svg>
```

By the same route, merging two undocumented subjects also raises the score: 3 of 11 becomes 3 of 10. The practical consequence appears when someone switches reference. A company that compared last year's score, taken with a list of 11, with this year's, taken with one of 34, has learned nothing about itself. Whoever needs a series over time freezes the list, with a date and a version, and accepts living with it. The other flaws of a measure that becomes a target are in [aula:goodhart].

# linhas
## Six denials, read one by one
The DMBOK's public page spends more space saying what it is not than many manuals spend defining themselves. Each denial protects someone from a misuse that has probably happened already. The middle column paraphrases the page [@damadmbok]; the right-hand one is this lesson's.

| The guide is not | What the association makes clear | The question that hands back to you |
|---|---|---|
| A prescriptive standard | It sets out principles and practices, without ordering a tool or method | Who, here, will choose the method? |
| A regulation | It helps with legal demands, and does not oblige | Which law does bind us, and who has read it? |
| A technology manual | It promotes no product or platform | Does this item in the proposal come from the guide or from the supplier? |
| A complete repository | It keeps to the essentials | What does our business have that no general guide would? |
| A certification programme | It is the base for exams people take, and is not the exam | What does this certificate prove about the person who holds it? |
| One-size-fits-all | Each organisation interprets it by its own problems, sector and maturity | What did we cut, and is the reason written down? |

The first pass used two of those rows to answer the customer. The fifth deserves care, because the word certification appears on both sides. There is an exam for **people**, the CDMP. There is no DMBOK seal for **companies**, according to the page. Anyone who writes "DAMA-certified company" in a proposal needs to explain what they meant.

## Four dates that tell you which edition is being discussed
The version matters because a quotation without an edition cannot be checked. The dates below come from the association's pages and from the use the Brazilian government makes of the work.

| Year | What happened | What to do with it |
|---|---|---|
| 2017 | The second edition, the one the Brazilian federal guide cites [@pgdados2026, p. 51] | Work and contracts of recent years nearly always refer to it |
| 2024 | A maintenance revision: terms, figures and tables corrected, with no material change to the areas or their definitions [@damarev2024] | It does not justify redoing what already worked |
| 2025 | The version 3.0 project begins [@dama30] | Follow it; do not wait for it before you act |
| To be set | Publication of 3.0 | Reread the list of subjects and the definitions you copied |

The 2024 revision looks small and has three changes of wording worth a conversation. What used to be called the governance programme became a **function**. A programme ends; a function stays, and needs a budget every year. Data came to be described as an **intangible** asset. And the data owner was explicitly defined as a **business** person who answers for decisions within a domain [@damarev2024]. If your policy was copied before that and says that the owner is the technology department, it departs from the source it cites. What that role decides is in [aula:papeldado].

## Whoever writes decides what is "generally accepted"
Version 3.0 has three groups, according to the association. An editorial board of 11 people, each in charge of a specialty, with a lead editor and support from a technical writer. A panel of seven reviewers who hold the exam's highest level. And the community, made up mainly of members of local chapters, who comment on drafts and answer surveys [@dama30].

It is an open process, with doors for anyone who wants to come in. Read also what the page does not mention. No step is described in which someone checks whether a practice **works**. The control is by expert and by consensus. That matches the guide's definition, which promises what is accepted, and calls for care with the phrase "best practice", which promises something else.

The bibliography gives a second clue. The association publishes the list of books cited in the second edition, arranged by chapter. There are 17 chapter headings, and not 11: besides the areas, there are ethics, big data and data science, maturity, organisation and roles, and organisational change [@damalivros]. We counted about 370 lines. Half were published by 2011.

```svg alt="Bars counting books in the reading list by five-year period: 14 before 1995, 14 from 1995, 59 from 2000, 78 from 2005, 164 from 2010 and 41 from 2015" legenda="Each label is the first year of the period. The tallest bar is 2010 to 2014. Count made by this lesson from the public list; lines that repeat a book in two chapters count twice."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="12" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">books cited, by five-year period</text><rect x="14" y="199" width="40" height="13" rx="4" fill="#6aaeff"/><text x="34" y="191.7" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">14</text><text x="34" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6"><95</text><rect x="72" y="199" width="40" height="13" rx="4" fill="#6aaeff"/><text x="92" y="191.7" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">14</text><text x="92" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">1995</text><rect x="130" y="156" width="40" height="56" rx="4" fill="#6aaeff"/><text x="150" y="148.95" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">59</text><text x="150" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2000</text><rect x="188" y="138" width="40" height="74" rx="4" fill="#6aaeff"/><text x="208" y="130.9" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">78</text><text x="208" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2005</text><rect x="246" y="56" width="40" height="156" rx="4" fill="#facc15"/><text x="266" y="49.20000000000002" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">164</text><text x="266" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2010</text><rect x="304" y="173" width="40" height="39" rx="4" fill="#6aaeff"/><text x="324" y="166.05" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">41</text><text x="324" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2015</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">half the list was published by 2011</text></svg>
```

A mature bibliography is not a problem in itself: the foundations of modelling change slowly. It does explain why the book helps more with vocabulary and structure than with matters that have changed since 2015. The association itself lists artificial intelligence, cloud and modern platforms among the things version 3.0 has to take in [@dama30]. The public list holds only books. Any papers and standards the text cites do not appear in it, so it cannot tell us how much research stands behind each chapter.

## Once the book is translated, the words still have to be
The association says that there is a Brazilian Portuguese edition, alongside six other languages [@damadmbok]. The exam remains in English only [@cdmpfaq]. Many teams live between the two texts, and three words tend to change meaning on the crossing.

- **Owner.** In Portuguese it becomes "proprietário" or "dono", and the word pulls towards possession. The 2024 revision speaks of answering for decisions [@damarev2024]. The owner does not possess the customer's data.
- **Steward.** It becomes "curador", "custodiante" or "gestor", depending on the translation and the company. In information security, a custodian is usually the one who stores, and not the one who looks after meaning.
- **Governance.** It becomes "governança" and, in conversation, "committee". A committee is one way of governing, and not always the best.

The list is this lesson's observation, about everyday conversations, and not an analysis of the Brazilian edition, which we did not open. The care applies to any translation: write the word you adopted, the original in brackets and a case. The difference between a glossary and a dictionary is in [aula:glossario3].

## A contract can turn the reference into an obligation
The guide binds nobody, and a contract does. If the haulage company signs "will carry out data management in accordance with the DAMA-DMBOK", a text that calls itself non-prescriptive gains force through the signature. And nobody knows for certain what was promised, because a book of principles does not say when it has been fulfilled.

Three wordings, from worst to best:

1. "In compliance with the DAMA-DMBOK." No edition, no scope and no test. In a dispute, each side quotes a chapter.
2. "Using the DAMA-DMBOK, second edition revised, as a reference in the subjects of security and quality." It gives the edition and the scope. The test is still missing.
3. "Will review access to addresses every 30 days and deliver the count of accounts closed. Terminology follows the DAMA-DMBOK, second edition revised." The obligation lies in what can be checked. The guide stays in its place, as a dictionary.

The third wording is the quickest to fulfil and the hardest to write, because someone had to decide what matters. Real clauses go through the legal team; the general reasoning is in [aula:clausulas].

## Eleven areas become eleven questions
The names of the areas are public and appear in third-party reports [@ey2021, p. 5]. The useful work is to turn each name into a question that someone in the yard can answer with a case. The questions are this lesson's, and they suit the haulage company. Yours will be different.

| Area | Question in the yard | Would anyone complain? |
|---|---|---|
| Governance | Who decides the freight rule, and where is the decision written? | Sometimes |
| Architecture | If we change the order system, who can say what stops? | Only on the day of the change |
| Modelling | Does "delivered" mean that the load left or that it arrived? | Yes, in every meeting |
| Storage and operations | If the day's data vanishes at 5 am, what time does the first lorry leave? | Yes, loudly |
| Security | Who has left the company and can still see addresses? | Hardly ever |
| Integration | Does the order arrive the same in both systems? | Yes |
| Documents | Where is the signed delivery note for a drop in March? | When there is a dispute |
| Reference and master data | How many records does the same customer have? | Sometimes |
| Data warehouse and reports | Who opened the delay report, and what changed afterwards? | Hardly ever |
| Metadata | Who can find out, without asking anyone, what the column "st2" is? | Whoever is new |
| Quality | Of 100 orders from yesterday, how many have a postcode that does not match the town? | Only the driver |

The third column is the part the guide does not supply. It applies the sum about silence. Three rows say "hardly ever" or "only the driver", and are candidates for the small test. A good row has a verb, an object you can pick up and a time: yesterday, March, 5 am.

**How to tell whether the translation is good.** Read the question to someone who does the work and count the seconds. If the person answers with a case, the question works. If they answer "that depends on what you call architecture", you translated halfway.

## Other lists divide the same work differently
The DMBOK is the best-known index, and not the only one. Comparing the divisions teaches more than choosing the best.

**Five domains.** Vijay Khatri and Carol Brown proposed principles, quality, metadata, access and lifecycle. The division is by **decision**, and not by technique. Rômulo Alvim used it in a dissertation at the University of Brasília to study the Court of Accounts of Brazil's Federal District, which audits public spending [@alvim2026, p. 12]. He processed 11,695 audit documents and interviewed 18 auditors. Access and quality stood out as the domains with most influence on audits, and the single dimension that weighed most was availability [@alvim2026, p. 5, 15]. No general index would tell you that beforehand. A domain weighs according to the work that depends on it.

**Thirty-four capabilities.** Jan Merkus, Remko Helms and Rob Kusters, of the Dutch Open Universiteit, gathered 34 governance capabilities from the literature and checked them with specialists from 19 large organisations. The list includes culture, training, communication, the value of data, the business case, data-sharing contracts and environmental response [@merkus2025, p. 100]. Much of that is not the name of an area in the DMBOK. Some of it appears in its chapters under another heading; the rest would take some searching.

| | DMBOK | Khatri and Brown | Merkus and others |
|---|---|---|---|
| How many parts | 11 areas, 17 chapters | 5 domains | 34 capabilities |
| What a part is | A function of work | A decision | An ability of the organisation |
| Good at recalling | Techniques and roles | Who decides | People, training and culture |
| Hides | Who decides first | The work of operating | The order among the parts |

The last two rows are this lesson's reading. If your pain is "nobody decides", start with the five domains; the conversation about roles goes on in [aula:quemdecide]. If the pain is "nobody was trained", the list of 34 names it. If it is "we do not know what we forgot", the 11 areas serve better.

## The federal government cites the guide and rejects the copy
Brazil's Digital Government Secretariat has published, in parts, a guide to help federal bodies set up their data governance programmes. It has three instruments: an internal policy, a strategy and an implementation plan [@pgdados2026, p. 5]. The DMBOK, second edition, is in the references [@pgdados2026, p. 51]. In its introduction, the text warns that the guidance and the examples must be adapted to each body's reality and are not a single formula [@pgdados2026, p. 5].

Two lessons follow for anyone who works with a public body or sells to one. The first: the federal guide's order starts with deciding who answers, and only then reaches the actions. The second: the legal basis was still moving. The text describes as a **draft** the decree that would create the data governance policy, put out to public consultation between July and August 2025 [@pgdados2026, p. 4]. Check where it stands before you write "the decree requires". Citing the DMBOK does not settle that doubt either way.

## A reference model is made to be taken apart
German-speaking academia has a tradition of its own for this, reference models: models made for others to adapt. Kristin Weber built one for the organisation of data quality, in a doctorate at the University of St. Gallen, with three case studies and three projects inside companies. She points to a conflict that applies to any guide. Whoever builds wants a general model, to have more readers. Whoever uses it wants a model close to their own company, to adapt less. The model pays off only if adapting costs less than starting from scratch [@weber2009, p. 37].

At the end of the work, she calls such models best **common** practice, a starting point for practical problems, and separates them from a method, which would give instructions for action [@weber2009, p. 207]. The word common tends to fall off when the phrase reaches the slides.

Her way out is to build in the options: the model shows the points where a choice is needed and which alternatives exist at each. One of the projects, at the German railway infrastructure company, shows what taking apart means. The team began with each department's technical stewards on the committee and saw that they lacked the power to take the decisions the committee asked for. So it created a role above them, usually filled by their managers [@weber2009, p. 189]. No index of subjects warns you of that. The model was sound; the company happened to have a hierarchy.

::: exemplo The adaptation card for one subject
**Subject in the guide:** security. **House question:** who has left and can still see addresses? **Last case:** December 2026. **Would anyone complain?** No. **What we adopted:** a monthly check of the access list against the list of leavers. **What we cut:** classifying all data into levels. **Why we cut it:** three people cannot keep it up; we will revisit it if a customer demands it. **Who answers:** Marta. **Edition consulted:** the one on the shelf, with its year. **Next reading:** June 2027.

The fields "what we cut" and "why we cut it" are the ones most often missing and the ones that protect most. A cut in writing is a decision. A cut without a record will one day be read as carelessness. The case is fictional.
:::

# quebre
## The stamp has two gaps, and the first-pass fix closes one
The fix swapped "is there a document?" for "what was the last case in which the rule was used?". The swap closes the better-known gap, between paper and practice, which [aula:cultura] explains from the side of sociology. There is a second gap, and it survives the new question.

Frank Wijen, of Erasmus University Rotterdam, writes about sustainability standards and separates the two failures. In the first, the organisation does not follow the rule it declared. In the second, it follows the rule to the letter and the aim is not reached. He adds an awkward point: in complex matters, the remedies for the first failure, which are clear rules, strong incentives and copying good practice, can create the rigidity that produces the second [@wijen2015]. The text is a theoretical argument, in reply to critics, and carries no measurement.

```svg alt="Three stacked boxes: the rule is written, the rule is used, the harm goes down. Between them, two gaps: paper without practice and practice without effect" legenda="Read downwards. The stamp from the first pass fails at gap 1. A rule in daily use can still fail at gap 2, and no question about documents or habits will show it."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><rect x="20" y="16" width="240" height="58" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="140" y="40" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">the rule is written</text><text x="140" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">folder, policy, minutes</text><rect x="20" y="118" width="240" height="58" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="140" y="142" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">the rule is used</text><text x="140" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">someone was refused access</text><rect x="20" y="220" width="240" height="58" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="140" y="244" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">the harm goes down</text><text x="140" y="265" font-size="15" text-anchor="middle" fill="#a9b7c6">fewer addresses exposed</text><path d="M140 76V106" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><path d="M140 116l-7 -12h14z" fill="#fb8b8b"/><text x="156" y="101" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">gap 1: paper, no practice</text><path d="M140 178V208" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><path d="M140 218l-7 -12h14z" fill="#fb8b8b"/><text x="156" y="203" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">gap 2: practice, no effect</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M140 74V116M140 176V218"/></circle><text x="200" y="306" font-size="15" text-anchor="middle" fill="#e6edf3">“is there a document?” stops at the first box</text></svg>
```

At the haulage company, the second gap would look like this. The access list is reviewed every month, with minutes. The question "when was the rule used?" gets an excellent answer. Meanwhile, customers' addresses travel in a spreadsheet sent by message, and nobody needs improper access to the system to see them. The rule is used, the case exists, and the harm goes on.

::: exemplo Three questions, one for each box
1. Where is it written? That closes the first box.
2. What was the last case in which the rule changed what somebody was about to do? That closes the second.
3. What was this care meant to prevent, and how many times did it happen this quarter, by any route? Only this one reaches the third.
:::

## Holding the certificate did not separate those who pollute from those who do not
Since the DMBOK does not certify companies, there is no study of companies certified in it. There are good studies of management standards that do certify, and they show what to expect from a stamp.

**Environment.** Deepa Aravind and Petra Christmann compared facilities with and without the ISO 14001 certificate, for environmental management. Taken together, environmental performance did not differ significantly. When they separated them by quality of implementation, the difference appeared: those that implemented well did better than comparable non-certified ones, and those that implemented badly did not [@aravind2011]. The paper looked the same in both groups.

**Engineering.** Kurt Sandholtz followed two divisions of the same company that obtained the same ISO 9000 certificate. One was left with cynicism and disorderly work. The other had standard practices followed by choice, often with enthusiasm. His explanation runs through each group's history and the meeting between the outside standard and what that community of engineers already saw as good work [@sandholtz2012].

**Hospitals.** James Westphal, Ranjay Gulati and Stephen Shortell studied the adoption of total quality management in more than 2,700 hospitals in the United States. Early adopters customised the method in search of efficiency. Late adopters took the standard form and gained legitimacy [@westphal1997].

We read the abstracts of all three. They deal with certifiable standards, in other sectors, and the bridge to a data guide is ours. Together they support a modest sentence: **declared adoption says little, and the way of adopting says a lot**. The third study adds a warning sign. If your company wants the guide because competitors already have it, it stands where the late adopters stood, and the temptation to copy the standard form is greater.

## When the compulsory list did not repeat the result of the voluntary one
People who defend guides like to cite the surgical safety checklist, which in observational studies came with striking improvements. David Urbach and colleagues took advantage of a larger experience: the province of Ontario, in Canada, encouraged adoption in every hospital. In 101 of them, they compared the three months before with the three months after, with more than 100,000 procedures in each period. The adjusted risk of death was 0.71% before and 0.65% after, with an odds ratio of 0.91 and a 95% interval from 0.80 to 1.03. Complications stood at 3.86% and 3.82% [@urbach2014].

The interval does not prove that the list is useless. It runs from a 20% fall to a 3% rise in the odds, and a small improvement fits inside it. What the study knocks down is the direct transfer: the large effect seen where a team wanted the list did not appear when everybody began to use it. The same sheet, another setting. We read the abstract, which does not measure how each hospital used the list.

For a data guide, the parallel is this. A success story usually comes from a team that chose, adapted and had a pain. Imposing the same text on 20 departments tests something else.

## Direct evidence about the DMBOK is thin, and worth reading closely
We looked for studies comparing companies that used the guide with similar companies that did not. **We found none in this search.** What exists are applications: someone uses the guide to design a structure or give a score, and the work ends with the design or the score. The search returned more than ten of those, many from Indonesia, and we did not read them. Three pieces of work that we did open show how the strength of the proof can be less than the abstract suggests.

**The pilot on the building.** Murat Aydin combined the guide with a construction information standard and tested the result on the design of a four-storey building. The abstract announces 28% greater document consistency, 77% fewer interoperability errors and security improved by 92% [@aydin2026]. Five cautions. It is a single project. There is no other building to compare it with. The person who created the method measured the effect. The version we read has not yet been peer reviewed. And the 92% changes meaning between pages: in the abstract it is an improvement in security compliance; in the discussion it is a fall in unauthorised access attempts, and compliance appears at 26% [@aydin2026, p. 12]. The author acknowledges the limits of a single case. The sentence "the DMBOK improves security by 92%" would not.

**The questionnaire in the banks.** Elvis Barreto, in a master's degree at the Catholic University of Brasília, surveyed 82 people from public banks, chosen for convenience. The abstract speaks of a medium level of maturity in the adoption of references such as the DMBOK. The full questionnaire is in the appendix, and none of the 20 statements mentions the guide by name [@barreto2025, p. 111-115]. They ask whether clear policies exist, whether responsibility is defined, whether there are audits. The guide helped to **write** the questions. The answers concern how policies are perceived, and about 70% agreed that they exist and are clear [@barreto2025, p. 73]. It is a useful fact about public banks. It is not a fact about adoption of the guide.

**The yardstick in Japan.** The survey of 506 companies used the 11 areas as a yardstick and concluded that governance and architecture need investment [@ey2021, p. 8]. The scores come from what the companies themselves answered. Whoever is asking sells that kind of project. And the survey does not show that companies with a higher score decide better. The portrait is still interesting. The recommendation that comes with it is the opinion of someone with an interest in it.

::: limite What can be said, then
That the guide is widely cited, that it helps to organise conversation and design, and that the people who use it adapt it: there are matching reports from different sources. That using it **causes** better data, fewer incidents or more profit: we found no study that allows us to say so. The lack of a study is not proof of a lack of effect.
:::

Kristin Weber had already warned why proof is hard, about her own model. The effect of a change in the organisation can take years to appear, and crediting it to one particular measure is laborious [@weber2009, p. 206]. The difficulty is real. It calls for better designs, and not for permission to assert.

## When the index becomes the organisation chart
One misuse of the guide shows up in no audit: turning each subject into a box with someone in charge. The list has 11 areas, so 11 workstreams appear, with 11 meetings and 11 dashboards. The arithmetic of borders explains the fatigue. With $n$ workstreams there are $n(n-1)/2$ pairs that may need to talk. With 2 workstreams, that is 1 pair. With 11, it is 55.

The trouble is that pain lives on the borders. The haulage company's wrong address passes through integration, because two systems disagree; through master data, because the customer has two records; through quality, because nobody checks the postcode; and through modelling, because "delivery address" and "billing address" share one column. Four people in charge can look at the case, each find their own part in order, and the lorry go back to the old address.

The way out is to organise the work around the case and keep the subject as a label. "Right address on the first delivery" has one person in charge, a number and an end. The labels "integration" and "master data" help you find, a year from now, everything that was done on the matter. This section is the lesson's reasoning, and not a finding from a study. The sign that you need it shows up early: the same pain appears in three sets of minutes, with three owners.

## The literature, too, defines more than it implements
The first pass cited Ibrahim Alhassan, David Sammon and Mary Daly: across 31 papers, much activity of defining and little of implementing and monitoring [@alhassan2016]. The same group widened the search two years later, to 61 publications, and separated the scientific ones from those written by practitioners. The practitioner texts spoke more of implementing and monitoring; the scientific ones concentrated on defining [@alhassan2018].

That complicates a comfortable story. It is not that practice thinks only of paper while research thinks of effect. Those who write from inside companies seem more alert to execution. The count is of activities mentioned in texts, and not of activities done. Even so, the portrait helps in reading a guide made by consensus among practitioners: it may be better than academia at "how it is done", and worse at "how we know it worked".

## The criticism that comes from inside
Larry Burns wrote material for the first edition of the DMBOK. In 2025 he published [his disagreements](https://www.dataversity.net/articles/thoughts-on-the-dama-dmbok/). He says that the book shows many trees and no forest: detail about each artefact and little explanation of how the company gains from them. He also says that the text deals more with data at rest than with data in motion, that it repeats what good books already teach, and that a printed edition ages before the next one arrives. It is the opinion of a practitioner with a 40-year career and books of his own to promote, and the article carries no measurement. When he repeats a colleague's claim that plenty of data shows several best practices do not work, he does not say which data.

The criticism is worth hearing because there is a possible and honest defence. An index has no duty to say why you are travelling. The guide would fail if it promised that. The question "which decision of the company gets better?" is yours, and it starts in [aula:diagnostico] and in [aula:patrocinio].

## The exam measures one thing, and the job advert reads another
The CDMP is the use of the guide that weighs most on anybody's life. See what it asks at the entry level, according to the association itself: an exam of 100 questions in 90 minutes, a pass mark of 60%, one book allowed on the desk, no prerequisites. The experience suggested for the first two levels is guidance and is not checked. The exam exists only in English, with 20 extra minutes for those with another mother tongue, and costs 300 dollars plus the proctoring fee [@cdmpfaq].

A certificate like that shows that the person has studied, knows the vocabulary and can find a matter in the book against the clock. It is an honest signal of that. It does not show that they have ever persuaded a board to fix a customer record. The association hides nothing; the mistake is born in whoever writes "CDMP required" in an advert and imagines that they have screened for experience.

The ACM drew the distinction clearly: certification is a statement by a recognised authority that someone is competent in an area; a licence is state regulation of who may practise [@white2002]. Nobody needs a CDMP to work with data. Requiring the certificate has a cost in inclusion. It shuts the door on people who do not read English fluently or do not have the dollars, in a Brazilian market where both are common. If what you want is vocabulary, pay for the exam after you hire. If you want experience, ask for a case.

## A figure with no owner, on the page of those who teach us to look after data
The association's page that explains what data management is states that poor data quality can cost organisations up to 30% of annual revenue. It says that research shows this, and does not say which research [@damaoque]. We did not find the source there.

The example is small and instructive. By the subject's own yardstick, that figure lacks an origin, a definition and a date. "Up to" 30% is compatible with 0.1%. Use the guide to learn to ask for those three things, and ask them of the guide as well. Whoever takes that 30% to the board gets the question Marta learned to ask: what was the case?

## Who disappears when the whole company becomes eleven subjects
Organising by the guide has a cost for three groups, and it is seldom mentioned.

**Small teams.** Another Danish interviewee remarked that DAMA brings enough roles to people an entire organisation, and that his company had no need of that [@kanat2025, p. 86]. A team of three that receives the complete list concludes that it is 90% wrong. The conclusion is false, and it is disheartening. Weber admits the same limit in her own work: her model is aimed at large groups, and small and medium-sized firms were left for future research [@weber2009, p. 207].

**Those who patch.** The two people who correct addresses from memory do quality, integration and master data at once, under none of those names. A survey by subject asks each person in charge and hears "we have no process". The process exists, is 58 years old and leaves in March.

**Those who are in the data.** The customer whose address travels in a spreadsheet is not a subject. Ethics is often the last chapter to be read, and the first that matters to that person. The sum about silence explains why: people harmed by data often do not even know that it exists.

::: debate Does a common guide help or hinder a young field?
**It helps.** It gives shared words, spares beginners from reinventing the index, lets people change jobs without changing language and gives teaching a base. Without it, each supplier defines the terms in its own favour.

**It hinders.** It freezes a division made by consensus, moves authority from those who know the case to those who know the book, and creates a market for selling compliance with something that calls itself optional.

**Where each is right.** Shared vocabulary pays most when outsiders join the conversation: hiring, auditing, suppliers. The division into subjects hinders most when it sets the organisation chart and the score. This lesson's choice is to use the guide's words facing outwards and the house's questions facing inwards.
:::

# agora
## Exercises, from translating a subject to a whole case

::: exercicio 1. What kind of document is this?
Classify each sentence as a body of knowledge, a certifiable standard, a maturity model or a law, and say what it can demand of the haulage company: (a) "the processing of personal data shall observe its purpose"; (b) "the organisation is at level 2 of 5 in metadata"; (c) "data management is divided into 11 areas"; (d) "the external audit renewed the seal for three years".
:::

::: solucao
(a) Law; it demands compliance, with penalties. (b) Maturity model; it demands nothing, it proposes a comparison. (c) Body of knowledge; it demands nothing of the company. (d) Certifiable standard; it demands what the company agreed to fulfil when it sought the seal.

Item (b) misleads most. Whoever hears "level 2 of 5" feels an obligation to reach 5. The model does not say that 5 pays off for you. Ask which decision changes if the score becomes 3.
:::

::: exercicio 2. Translate three areas
A state school wants to use the index. Write one question for each area, with a verb, an object and a time: master data, documents and security. Then say in which of them silence tells you least.
:::

::: solucao
One possible answer. **Master data:** how many pupils on yesterday's register appear with two enrolment numbers? **Documents:** how many minutes does the office take to find the medical report a family handed in last February? **Security:** who opened a pupil's health record in the past week, and did they need to?

Silence tells you least in security. A double enrolment shows up in the register, and a lost report brings the family back. Nobody complains about a record read without need, because the family never finds out. It is the candidate for the small test. Criterion: if your question accepts "all is well" as an answer, it lacks the object you can pick up.
:::

::: exercicio 3. The sum about silence, with different guesses
In quality, you think there is an 80% chance of a problem and that somebody would say so in 60% of cases. In disposing of old data, a 40% chance of a problem and 5% of somebody saying so. Both subjects have been silent for a year. Work out the chance of a problem in each after the silence and say which gets the test.
:::

::: solucao
Quality: $0.8 \times 0.4 = 0.32$; $0.32 / (0.32 + 0.2) \approx 0.615$. Disposal: $0.4 \times 0.95 = 0.38$; $0.38/(0.38 + 0.6) \approx 0.388$.

Quality is still more likely, even after falling from 80% to 62%. Disposal hardly moved, from 40% to 39%. Whoever decides by probability alone tests quality. Severity is missing: keeping personal data without a reason may be an offence. The sum orders guesses and does not replace the question "if I am wrong, who pays?". An answer that chooses disposal for that reason is worth as much as the other, provided it gives the reason.
:::

::: exercicio 4. Prove or knock down
(a) "If I merge two undocumented subjects into one, coverage rises." (b) "If I split an undocumented subject in two, coverage falls." (c) "There is a way of counting subjects that does not depend on how the list was cut."
:::

::: solucao
(a) True, if $k \ge 1$: $k/(n-1) > k/n$. With $k = 0$, it stays at zero. (b) True, if $k \ge 1$: $k/(n+1) < k/n$. (c) False for plain counts of subjects, as the theorem showed. You can reduce the problem by giving each subject a weight that is divided along with it: if the subject is worth 10 and is cut in two, each piece is worth 5. The sum then does not change. The problem becomes who sets the weight, and that never belonged to the guide: it is the company's decision. A complete answer notices that not even with weights does the number say whether the care works.
:::

::: exercicio 5. Read someone else's report
A supplier writes: "a recent study proves that adopting the DMBOK improves security by 92%". You have the paper. List, in order, the first five things you look for in it.
:::

::: solucao
1. **How many cases, and how many to compare.** One project without a pair does not separate the method from the team's diligence.
2. **What exactly was measured.** Blocked attempts, incidents, survey answers?
3. **Who measured.** The person who created the method has a reason to think that it works.
4. **Whether the number is the same in the abstract and the body.** It changes more often than you would think.
5. **What else changed at the same time.** In this lesson's example, the guide came mixed with another standard and with new tools.

Marking criterion: the word "proves" has to fall at the first item. A good answer ends with a sentence that you would agree to write: "in a pilot on one building, the author reported fewer errors after adopting a set of measures".
:::

## A qualifying case: the compliance that came with the tender
::: exercicio 6. The Vila Clara laboratories
Vila Clara, which is fictional, has 40 clinical laboratories and 6 data people. A health insurer accounts for 35% of its revenue and has opened a tender. The document asks for "proof of compliance with the DAMA-DMBOK, minimum level 3 in every area, attested by an independent company". The deadline is 60 days.

Facts on the table:

- A consultancy offers the attestation in 45 days, with interviews and document templates, for R\$ 180,000. The same consultancy sells the catalogue tool it will recommend.
- In the past year there were two incidents: 312 results sent to the wrong patients because of duplicate records, and a former employee who kept access to results for four months.
- The team estimates 700 hours to fix the patient records and R\$ 60,000 in outside support.
- The commercial director says that "everyone will attest" and that arguing with the tender means losing.
- The head of data holds the CDMP certificate and signs whatever the company states.

The budget is R\$ 200,000 and the team's hours are what they are. Make a recommendation in up to two pages. Cover: (1) what the tender asks for and what it may want; (2) what the attestation would prove; (3) how to spend money and time; (4) what to answer the insurer; (5) what the head of data should not sign; (6) when your recommendation would stop holding.
:::

::: solucao A defensible answer, with comments
**(1) The request and the intention.** The DMBOK does not define compliance for companies, nor an attestation, according to its own page. The tender joins three things: a guide to subjects, a maturity scale and an audit. The insurer probably wants safety against swapped results and leaks. That is a guess, and it is confirmed by asking: tenders usually have a period for clarifications. That is the first action, on the first day.

**(2) What the attestation would prove.** That documents exist and that interviewees said certain things. The same company assesses and sells the remedy, and that has to appear in any answer. "Level 3 in every area" treats modelling and a patient's result as equals.

**(3) Money and time.** The attestation plus the repair, 180 plus 60, comes to R\$ 240,000 and exceeds the budget. Both do not fit. My recommendation is to fix the patient records and carry out a full access review, which attack the two incidents, plus a short, independent assessment of those two subjects by someone who sells no tool. The 700 hours, split among 6 people over 8 weeks, come to nearly 15 hours per person per week. It is a lot and it is possible, if something stops. The recommendation has to say what stops.

**(4) The answer to the insurer.** "DAMA states that the guide is neither a standard nor a certification of companies. We use the guide as a reference. In 60 days we will deliver: corrected patient records, with the duplication rate before and after; access reviewed, with the count of accounts closed; an independent assessor's report on both subjects; and the list of what we have not covered." If the tender accepts no clarification and rules out anyone who does not tick "yes", the decision goes up to the board with that cost in writing: 35% of revenue.

**(5) The signature.** She should not sign "level 3 compliance in every area". The certificate belongs to the person and attests knowledge; it authorises nobody to certify the company. She should also check with the legal team whether the two incidents were handled as the law requires, because a test result is sensitive personal data. This point does not wait for the tender.

**(6) When it changes.** If the insurer explains that the attestation is a knock-out clause and accepts a partial scope with a plan, it is worth hiring a real assessment, without the sale of the tool. If the duplication rate turns out small and the swapped results had another cause, the repair money moves elsewhere.

**Marking criteria.** Excellent: notices the conflict of interest, does the sum that breaks the budget, separates a person's certificate from a company's, and faces the 35% without pretending that it is not there. Good: refuses the stamp and proposes the repair, without saying what the team stops doing. Insufficient: treats the tender as foolishness and does not write an answer that the insurer could accept. An answer that accepts the attestation can also be defensible, if it says what it proves, includes the account count in the scope and shows where the money for the records comes from.
:::

## A research project that fits in a term
**Question.** Does a list of subjects help a team find problems that it would not find alone, or does it only give names to those it already knew?

**Method.** An experiment with real teams. Twenty small teams list their data problems for 40 minutes. Then, by lot, half receive the names of the 11 areas and half receive only the request to go on for another 40 minutes. Two people who do not know who received the list classify each new item: is it a problem with a case that can be checked, or a generic phrase?

**Main data.** The number of new problems with a checkable case, per team. Secondary data: how many belonged to subjects where nobody would have complained.

**Threats to validity.** Twenty teams can detect only large differences. Teams that agree to take part already care about the matter. The group without the list may know the names of the areas; ask at the end. And finding a problem is not solving it.

**What would change this lesson's conclusion.** If the group with the list finds no more checkable cases, the defence of the guide as an index weakens, and what remains is the defence of the vocabulary.

# lembrar
## What is firm and what is a choice
| Statement | Where it comes from | How far to trust it |
|---|---|---|
| The DMBOK is not a standard, a law or a company seal | Its publisher's page | High; check whether the page changes |
| Those who use it usually choose parts and adapt | Ten interviews in Denmark and a poll with conversations | Fair; small sources that agree |
| A management certificate, on its own, separates little | Studies of other standards | Fair for those standards; the bridge to the guide is ours |
| Silence tells you less where nobody would complain | This lesson's proof | Certain within the model; the guesses are yours |
| Using the guide improves the company's results | We found no comparative study | Open |

Market habit sits almost entirely in the last row. It is common to hear that the guide holds the best practices and that mature companies follow it. The first half is a matter of definition: best according to the consensus of those who wrote it. The second still needs someone to measure it.

## Debates that go on
::: debate Is data management a profession?
**Yes, it is forming.** It has an international association, a body of knowledge, an exam, a code of ethics to sign on renewal, and courses. British project management went down that road and reached official recognition in 2017.

**No, and perhaps it should not be.** The work runs through every profession. A nurse who records a test well is managing data without changing profession. The ACM pointed out that a field does not need a licence to be a profession, and that declaring maturity before its time gives the public an assurance that nobody can honour [@white2002].

**What to watch.** Shepherd's test is useful here: whom does the guide need to stay clear of to avoid a quarrel? Archivists, statisticians, software engineers and information security people already look after parts of the 11 areas. If they support the guide, it will be a bridge. If they ignore it, it will be one group's vocabulary.
:::

::: debate Should the guide say what works?
One way is to keep the present arrangement: record what is accepted and leave proof to research. Another is to mark each practice with the strength of its evidence, as medical guidelines do. The second would leave many fields empty, and an honest empty field already teaches something. The price is high: someone has to review studies, and today there are few of them. Version 3.0 is an opportunity, and the project's page speaks of a benchmark survey with the community, focus groups and case examples, without mentioning grades of evidence [@dama30].
:::

## Open questions
::: aberto A governance model that other researchers can repeat
Merkus and colleagues say that they found, before their own, no comprehensive model of capabilities validated in practice. The test they ran involved 13 people in three organisations, with an average mark of 4.1 out of 5 for usefulness and 3.7 for ease. They asked for repetition by other groups, in other countries and sectors, and noted that someone experienced had to run it [@merkus2025, p. 105-106]. One of the authors was that person. **How to investigate:** apply the same list in Brazilian organisations with trained facilitators who did not create it, and measure whether two pairs reach the same portrait. **Threat:** perceived usefulness is not effect.
:::

::: aberto What suits small firms
Weber left small and medium-sized firms for later, in 2009, and the people interviewed in 2025 still describe the guides as too big. **How to investigate:** follow for a year teams of up to five people who start from cases and teams who start from the list, and count problems solved that stay solved. **Threat:** those who choose to start from the list may differ from those who start from cases; drawing lots solves that and is hard to arrange.
:::

::: aberto How much of the effect is the guide's and how much belongs to whoever carries it
The interviewee who uses the book as a shield suggests a mechanism: outside authority shortens the discussion. **How to investigate:** present the same proposed rule to groups drawn by lot, with and without the reference to the guide, and measure how many objections come up and whether they are good ones. **What would change the conclusion:** if the citation cuts the poor objections and keeps the good ones, the shield is a service. If it cuts the good ones, it is a risk.
:::

## For Monday morning
1. Write on a sheet of paper the subjects your team thinks it covers. Only then open the index. Whatever is new is what the guide gave you.
2. For each subject, answer: if there were a problem here, would anyone have said so? Mark the two that most deserve a no.
3. Run a one-hour test on one of them, with 20 items drawn at random and with permission.
4. Take the policy in force and look for the words "in accordance with". For each one, ask whether it is the guide, a law or a habit.
5. Write one line with what you will **not** do this year, the reason and the date to read it again.
6. Before you say "we are compliant", swap it for a sentence with a case, a date and a limit.

**When not to use the guide.** When there is an emergency with a name and an owner: solve that first. When a law or a regulator already says what to do: read the rule. When your team has two people and a clear pain: start with the pain, with the questions in [aula:diagnostico], and leave the index for the week when you have an afternoon to spare.
