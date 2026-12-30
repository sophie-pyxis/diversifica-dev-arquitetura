# ideia
## One word names three things, and the team has to choose one
Before asking whether components are worth drawing, you need to know what you would be drawing. The word has at least three owners, and each has a different box in mind.

In **C4**, a component is a grouping of related functionality hidden behind a well-defined interface. The author's text adds a restriction that many people skip: components are not deployed on their own. The container is what gets deployed, and all its components run in the same process [@c4component]. How the files are packaged is a separate matter.

In **UML**, the modelling language maintained by the Object Management Group, a component is a modular part of the system that encapsulates its own contents and can be **replaced** where it stands. It declares the services it offers and the ones it requires [@uml251, p. 209]. The stress falls on exchange: take one out, put in another with the same contract.

In the **company**, the meaning is usually local. The Danish manufacturer Grundfos, whose products contain embedded software, adopted C4 in 2021 and found that each team called something different a component. It had to write its own definition before drawing: a component is the unit of reuse, fits whole inside one executable and delivers a single product feature [@jongeling2025, p. 4]. Two years later, the authors of the report put that definition first among the lessons learned [@jongeling2025, p. 14-15].

| Question | C4 | UML | Grundfos |
|---|---|---|---|
| What joins the parts? | Related functionality | A contract of services | One product feature |
| Deployed on its own? | No | Can be exchanged in place | No, it goes in the executable |
| Who decides the size? | The team | Whoever models | The architecture team |
| What does the drawing explain? | Who does what inside the container | What can be exchanged | What goes into each product |

::: definicao Component, in this lesson
A part of a container with a name, a responsibility that fits in one sentence and a boundary the other parts respect. It is not deployed on its own. If nobody can say the sentence, the box is not a component yet: it is a piece of code with a border.
:::

The definition follows C4. The demand for the sentence belongs to this lesson, and it works as a first filter: a component diagram made of parts without a sentence answers no question, however accurate it is.

## The author of C4 does not recommend this level as a rule
People who learn C4 often leave with the idea that the four levels are four tasks. The documentation says otherwise. Each diagram's page has a line of recommendation, and the one for the component diagram is **no**: create it when you feel it adds value and, if it is to last, think about generating it with a tool [@c4componentdiagram]. The one for the code level is also no, with even more emphasis for long-lived documentation [@c4code].

The same documentation explains why. Each diagram ages at its own pace. The context diagram changes very slowly. The container diagram changes fairly slowly, except in systems with many microservices or functions. The component diagram may change often in any system under development, because the team adds, removes and rearranges parts. The code diagram goes out of date very quickly [@c4diagramfaq].

It helps to be clear about what that recommendation is. It is **advice from an experienced professional**, who has taught the method to more than ten thousand people in about 40 countries, according to the site itself [@c4faq]. It cites no experiment. That does not make it wrong: this lesson will show that much of it agrees with what other people have measured. Anyone who repeats it in a meeting, though, should say "the author recommends" and not "it has been proved".

::: debate Four levels, or only the ones that serve?
At Grundfos, the component view became mandatory for each product, and the company gained from it: because the definition was strict, part of it could be generated automatically [@jongeling2025, p. 6-7]. The author of C4 says the level is optional. Both are right, under different conditions. The mandatory rule works where there is a strict definition, many similar products and a tool that generates the figure. Without those three, a duty to draw is a duty to maintain by hand.
:::

## Four architectures fit inside the same container
People compare the component drawing with "the system" as if there were only one. There are four, and confusing them spoils nearly every argument about stale drawings.

- The **intended** one: what the team decided should exist.
- The **implemented** one: what exists in the code today.
- The **interpreted** one: what each person has in mind.
- The **drawn** one: what the figure shows.

David Benjaminsson and Edvin Bengtsson, at Chalmers University, studied two of them in the system of a Swedish maker of interfaces for vehicle networks. They rebuilt the implemented architecture by reading the code, asked four people on the team to draw theirs as C4 diagrams, and compared. Three of the four drawings could be compared. All of them had differences: forgotten parts, missing communication, responsibilities swapped [@benjaminsson2021, p. 29, 34-36].

**Architecture erosion** is another distance: the one between intended and implemented. The systematic mapping by Ruiyin Li and colleagues, covering 73 studies, defines it as the deviation between those two [@li2022, p. 1]. Notice that a drawing may be up to date with eroded code and wrong about the intention, or the other way round.

```svg alt="Four boxes: intended, implemented, interpreted and drawn architecture. Line 1 joins intended to implemented, line 2 joins implemented to drawn and line 3 joins implemented to interpreted" legenda="Each red line is a different distance, with a different repair. Before saying that the drawing is wrong, say which one you measured."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><rect x="14" y="14" width="162" height="62" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="95" y="40" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">intended</text><text x="95" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">what was agreed</text><rect x="224" y="14" width="162" height="62" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="305" y="40" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">implemented</text><text x="305" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">today's code</text><rect x="14" y="170" width="162" height="62" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="7 5"/><text x="95" y="196" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">interpreted</text><text x="95" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">in people's heads</text><rect x="224" y="170" width="162" height="62" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="305" y="196" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">drawn</text><text x="305" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">in the figure</text><path d="M176 45H224" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1</text><path d="M305 76V170" stroke="#fb8b8b" stroke-width="3"/><text x="320" y="128" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><path d="M160 170L240 76" stroke="#fb8b8b" stroke-width="3"/><text x="188" y="122" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">3</text><text x="24" y="262" font-size="15" text-anchor="start" fill="#fb8b8b">1  erosion</text><text x="24" y="286" font-size="15" text-anchor="start" fill="#e6edf3">2  stale drawing</text><text x="24" y="310" font-size="15" text-anchor="start" fill="#e6edf3">3  the team's own mistakes</text></svg>
```

That is why "the diagram is out of date" is an incomplete sentence. It does not say in relation to which of the other three. If the figure shows the intention and the code broke it, the repair may belong in the code. If the figure shows last year's code, the repair belongs in the figure. Deciding which of the two to change is work for people, and "Break it on purpose" returns to it.

## A good component hides a decision, and that explains what to draw
In 1972, David Parnas compared two ways of dividing the same program and argued that each module should hide a decision that is difficult or likely to change [@parnas1972]. The idea has its own lesson, [aula:ocultar]. One consequence matters here: if each component hides a decision, the component diagram is an **index of hidden decisions**. It says where each one lives, not how it works.

In the Review API, the decision "what counts as a repeated request" lives in Repeats. The person in customer service does not need the algorithm. She needs to know that there is a single place for that rule, and what it is called. A drawing that shows five boxes with technical names and no hidden decision is no use as an index.

This also settles a common doubt: what to do with helper functions, support classes and shared code. The example in the C4 documentation shows the way. It starts with every class of a veterinary clinic application, removes the ones that do not help a conversation about structure and groups the rest [@c4component]. What leaves the drawing stays in the code. It leaves because it hides no decision that anyone will come looking for.

## Four neighbours that are not this diagram
- **Container diagram.** It shows what runs and what stores. It belongs to [aula:c4cont], and a question it can answer does not justify going deeper.
- **Modules and layers.** They are ways of organising code. [aula:modular] and [aula:camadas] deal with creating and protecting the boundaries; the diagram only shows them.
- **A tested architecture rule.** "Rules does not talk straight to the Database" is a claim a machine can check. Its place is [aula:fitness]. The drawing helps explain the rule to newcomers.
- **A decision record.** The reason Repeats exists separately goes in the ADR, as in [aula:adr]. The drawing points to it.

## If the container needs ten boxes, the doubt may be about its size
There is one case in which the wish to go deeper is a symptom. When a container is too large, any question about it seems to need an internal drawing. The C4 documentation shows the other extreme: in a microservices architecture, each service becomes one or more containers, and much of what would have been a component now appears at the level above [@c4microservices].

The trade is not free. Splitting a container to simplify the drawing creates network, deployment and failure where there was an ordinary call. That price is the subject of [aula:micro]. The opposite also happens: in a small container with three clearly named parts, the component diagram repeats the list of folders. This lesson's rule is modest. If the cut for a question goes past seven or eight boxes, stop and ask whether it is a single question. It is nearly always two, and two small figures answer better. The number is a habit of people who draw, and not the result of an experiment.

# imagine
## The fridge diagram is right about the cut and misleading about time
**Where it is right.** The repairer opens the diagram of the faulty part and leaves the rest closed. That is this lesson's choice: one container, and inside it one path.

**Where it misleads.** The fridge that left the factory stays the same for fifteen years. The diagram printed on the first day still holds on the last. Software under development changes every week. If the factory swapped the motor remotely, at night, without telling anyone, the repairer would stop trusting the paper, and she would be right.

**What it hides.** The fridge diagram was paid for by the manufacturer and is used by thousands of repairers. The API diagram is paid for by Otávio and used by half a dozen people. The same sheet, with its cost shared by six instead of six thousand, needs a much stronger reason.

# preveja
## People who maintain software put the component diagram near the back of the queue
Someone who enjoys architecture will naturally predict that the team misses the component diagram. A Brazilian survey asked people who maintain systems, and the answer was cool.

Sergio Cozzetti de Souza, Nicolas Anquetil and Káthia de Oliveira, of the Catholic University of Brasília, heard from 76 maintenance professionals in the second half of 2004, nearly all of them in Brazil. Each person graded how important each document was for understanding a system [@souza2006, p. 36]. Among those who knew the Unified Process, this was the result:

| Document | No or little importance | Some | Very important | Answers |
|---|---|---|---|---|
| Source code | 0 | 3 | 50 | 53 |
| Comments in the code | 4 | 9 | 41 | 54 |
| Logical data model | 3 | 12 | 38 | 53 |
| Class diagram | 2 | 18 | 33 | 53 |
| Sequence diagram | 5 | 30 | 18 | 53 |
| Component diagram | 14 | 28 | 8 | 50 |

Only 8 out of 50 gave the component diagram top marks, against 50 out of 53 for the code [@souza2006, p. 39]. The architectural model also ended up in the bottom group, and the authors themselves said they were surprised [@souza2006, p. 40].

::: limite What this survey does not say
It measures opinion, not effect. People graded documents they knew, many of them probably poor or old. The question was about understanding a system in order to maintain it, and people who maintain systems already read code. The sample is 20 years old and leaves out customer service, product and newcomers. It knocks down the sentence "everybody wants this diagram". It does not prove the diagram is useless.
:::

## In one company, some want more levels and others say nine parts in ten need no drawing
Twenty years later, with C4 already known, the answer became divided rather than cool. At Grundfos, 48 people answered the questionnaire, about 30% of the embedded software team [@jongeling2025, p. 8]. They used the diagrams of the lower levels more than the upper ones, and a third never opened the context and container ones [@jongeling2025, p. 10]. Among the free answers, one person reckoned that only a tenth of the components deserved documentation, because the rest were too simple. Another wanted five, six, eight levels to explain everything [@jongeling2025, p. 14].

The two portraits seem to contradict each other. This lesson's reading is that they measure different audiences and different questions. The Brasília survey asked for a grade for a type of document in general. The Grundfos one looked at real use, in a company with a strict definition of component and embedded software in C. Neither asked what this lesson asks: **which** container, **which** path, for **which** question.

## The promise to update is the prediction that fails most
"We will keep it up to date" is said in every meeting where a diagram is born. Andrew Forward, at the University of Ottawa, asked 48 professionals how long documentation takes to follow a change in the system. For requirements, specification, detailed design and architecture, the most common answer was the same: rarely [@forward2002, p. 34, 66]. For architecture, 40% chose that option. The only document updated within days was the testing one.

The figure missing from the argument is on the next line of his table. Asked whether a document can be useful even when it is out of date, 37 of 46 people agreed [@forward2002, p. 47]. It is a result that troubles both sides. Those who defend perfect documentation hear that it does not exist. Those who think an old drawing is rubbish hear that almost everyone still gets something out of it.

The two fit together once you ask **which part** has aged. A two-year-old component drawing still teaches the vocabulary and the general division. It fails on questions of detail, such as "who sends the alert?". The same paper is good for one question and dangerous for another. The next part puts that into numbers.

## Most drawings are born to last a short time, and that is healthy
Sebastian Baltes and Stephan Diehl studied three companies and heard from 394 people about the last drawing they had made. A third lasted a day at most, a third up to a month and a third longer than that [@baltes2014, p. 7]. Several participants said they had thrown the drawing away because the code now said the same thing, or because they knew the software would move away from it [@baltes2014, p. 7].

So there are two objects with the same name. One is the **sketch**, which helps people think and dies with the conversation. The other is the **maintained diagram**, which makes a promise to a future reader. The sum in the first pass applies only to the second. Photographing the whiteboard and saving it in the documentation folder turns a sketch into a promise without anyone having decided it.

## People who work on the system also get its drawing wrong
Otávio thinks the trouble is that he is new. The Swedish study suggests otherwise. The system had a component called the router. Most people forgot it. The only one who drew it misunderstood what it did. Most of them believed that messages passed through it, when it only hands out an address the first time, and after that the parts talk directly [@benjaminsson2021, p. 34, 39-40].

One of them explained the mistake by the name: a router forwards things, so he pictured a crossroads where everything meets [@benjaminsson2021, p. 40]. The name had stood still while the function changed. A question that keeps coming back, then, does not always call for a drawing. Sometimes it calls for a new name, which costs less and reaches people who never open the documentation.

::: exemplo Three repeated questions, three remedies
**"What happens when a request arrives twice?"** The rule passes through three parts. A drawing helps, because the answer is a path.

**"What does Validator2 do?"** The problem is the name. A drawing with a "Validator2" box repeats the question somewhere else.

**"Why is the deadline 40 days?"** This asks for a reason. The answer lives in a decision record, and no arrow shows it.
:::

## Half an hour of conversation is not only a loss
The sum in the first pass treats each question as half an hour lost. People who study software teams describe a less tidy picture. Thomas LaToza, Gina Venolia and Robert DeLine ran two questionnaires and eleven interviews with developers. People spent great effort recovering knowledge that had not been written down, reading code and interrupting colleagues, and that knowledge went back to living only in memory. Design documents were not up to explaining the reasons. At the same time, talking face to face had many advantages, against what the authors expected [@latoza2006].

The two observations push the sum in opposite directions. An interruption costs more than the clock shows, because the person answering has to pick up again what they were doing. And the conversation delivers more than the answer: whoever asks finds out whom to turn to, hears the context and corrects something they did not know they had misunderstood.

One way out that respects both is to let the drawing answer the question that **keeps coming back** and leave conversation for the new one. The ninth person to ask about the repeated request does not gain a human bond. They get the same tired explanation. The first to ask why the deadline is 40 days may uncover a problem.

## Does the drawing help least those who need it most?
Otávio wants the diagram because he is new. One result complicates that hope. Neil Ernst and Martin Robillard gave architecture documentation to 65 people, in two randomly assigned formats, and asked them to answer questions about the system. The format made no clear difference. What weighed most was having had earlier contact with the code [@ernst2023, p. 1, 16].

For questions that required applying or creating something, using the code in the answer was also associated with better answers [@ernst2023, p. 1]. The authors remark that an architecture document may be too abstract for someone who has to start implementing [@ernst2023, p. 18].

The study did not compare documentation with none, so it does not say documentation is useless. It suggests an order for welcoming newcomers: first a small task in the code, with someone beside them; then the figure of the cut, which now has something to hold on to. Handing over the diagram on day one and the task on day thirty does the opposite. This order is the lesson's own reading, and the neighbouring lesson [aula:visoesconjunto] deals with choosing figures for each audience.

# rodar
## Between the proposal and the sum, the team changed its question
Read the conversation again. Otávio proposed a **delivery**: three drawings by Friday. Vera answered with a **memory**. The discussion moved only when someone opened the month's messages and swapped the question "should we document?" for "what do people ask?".

That swap has a name in another field. In 1966, Ronald Howard argued that the value of a piece of information comes not from itself but from the decisions it changes, combining the probabilities with the economic effect [@howard1966]. A component diagram is information bought in advance. If no decision or conversation changes because of it, it is worth nothing, even if it is accurate and handsome.

The team's sum used this without knowing. The 9 questions are the conversations the drawing changes. The portal, with one question, had little to change.

## The team's sum assumes a drawing that is never wrong
Write the first pass's sum with letters. Let $q$ be the questions per month, $s$ the hours saved on each, $\lambda$ the changes per month and $c$ the hours needed to redo the drawing after each change. The monthly balance is

$$ V = q\,s - \lambda\,c $$

With the API's numbers, $V = 9 \times 0.5 - 3 \times 1 = 1.5$ hours. The formula hides a premise: someone updates the figure **at the very moment** of each change. Vera has already said it was not like that. Last year, the worst part was trusting the drawing.

What is missing from the sum is what happens when the figure is wrong and someone believes it. Call $w$ the hours lost each time someone consults a wrong drawing: they look in the wrong place, reach a silly conclusion, come back, ask again. Call $p$ the chance that the drawing is right when it is consulted. Each consultation brings, on average, $p\,s - (1-p)\,w$.

::: teorema The least accuracy
Consulting the drawing pays only when
$$ p > \frac{w}{s + w} $$
:::

::: demonstracao
The average gain of a consultation is $p\,s - (1-p)\,w = p\,(s + w) - w$. Since $s + w > 0$, this quantity is positive exactly when $p\,(s+w) > w$, that is, when $p > w/(s+w)$.
:::

The result does not depend on how many questions there are. More consultations of a poor drawing only deepen the loss. See what it demands, with half an hour saved each time it is right:

| A mistake costs | Least accuracy | Reading |
|---|---|---|
| half an hour | 50% | Mistakes are cheap; a middling drawing still helps |
| 1 hour | 67% | Two right answers for each mistake |
| 2 hours | 80% | Four right answers for each mistake |
| 4 hours | 89% | Eight right answers for each mistake |

```svg alt="Four bars. The border between hindering and helping sits at 50%, 67%, 80% and 89% as a mistake costs half an hour, 1, 2 or 4 hours" legenda="Each bar runs from 0 to 100% accuracy. The yellow mark is the minimum. The dearer it is to believe a mistake, the more accurate the drawing must be."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">least accuracy worth consulting</text><text x="20" y="58" font-size="15" text-anchor="start" fill="#e6edf3">a half-hour mistake</text><rect x="20" y="66" width="360" height="16" rx="3" fill="#12302a" stroke="#34d399" stroke-width="1"/><rect x="20" y="66" width="180" height="16" rx="3" fill="#4a2529" stroke="#fb8b8b" stroke-width="1"/><path d="M200 61V87" stroke="#facc15" stroke-width="4"/><text x="380" y="58" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">50%</text><text x="20" y="108" font-size="15" text-anchor="start" fill="#e6edf3">a 1-hour mistake</text><rect x="20" y="116" width="360" height="16" rx="3" fill="#12302a" stroke="#34d399" stroke-width="1"/><rect x="20" y="116" width="240" height="16" rx="3" fill="#4a2529" stroke="#fb8b8b" stroke-width="1"/><path d="M260 111V137" stroke="#facc15" stroke-width="4"/><text x="380" y="108" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">67%</text><text x="20" y="158" font-size="15" text-anchor="start" fill="#e6edf3">a 2-hour mistake</text><rect x="20" y="166" width="360" height="16" rx="3" fill="#12302a" stroke="#34d399" stroke-width="1"/><rect x="20" y="166" width="288" height="16" rx="3" fill="#4a2529" stroke="#fb8b8b" stroke-width="1"/><path d="M308 161V187" stroke="#facc15" stroke-width="4"/><text x="380" y="158" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">80%</text><text x="20" y="208" font-size="15" text-anchor="start" fill="#e6edf3">a 4-hour mistake</text><rect x="20" y="216" width="360" height="16" rx="3" fill="#12302a" stroke="#34d399" stroke-width="1"/><rect x="20" y="216" width="320" height="16" rx="3" fill="#4a2529" stroke="#fb8b8b" stroke-width="1"/><path d="M340 211V237" stroke="#facc15" stroke-width="4"/><text x="380" y="208" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">89%</text><text x="20" y="264" font-size="15" text-anchor="start" fill="#fb8b8b">red: the drawing gets in the way</text><text x="20" y="286" font-size="15" text-anchor="start" fill="#34d399">green: the drawing helps</text></svg>
```

Here is the difference between the two uses of old paper that the previous part left open. For someone who wants to learn the vocabulary, a mistake costs little, and half right will do. For someone investigating a repeated alert at two in the morning, a mistake costs the night, and the same paper gets in the way. The state of the drawing is the same. What changes is the price of believing it.

## How quickly does accuracy fall?
It remains to find the value of $p$. A model from another problem helps. Junghoo Cho and Hector Garcia-Molina studied how fresh a copy of a web page stays when the original changes without warning. They treated the changes as a Poisson process, in which they arrive at random at a constant average rate, and showed that the model describes well the pages they measured [@cho2003]. A diagram is a copy of the system that nobody notifies when it changes. The application to drawings belongs to this lesson.

::: teorema Average accuracy between two checks
If the changes that affect the drawing follow a Poisson process with rate $\mu$ per month, and someone checks and corrects the figure every $\tau$ months, the average chance of finding it right in a consultation made at an arbitrary moment is
$$ \bar p = \frac{1 - e^{-\mu\tau}}{\mu\tau} $$
:::

::: demonstracao
Right after the check, the figure is correct. It is still correct $t$ months later if no change has arrived in that interval, and in a Poisson process this has probability $e^{-\mu t}$. The consultation falls at an arbitrary moment between $0$ and $\tau$, all equally likely. The average is
$$ \frac{1}{\tau} \int_0^{\tau} e^{-\mu t}\,dt = \frac{1}{\tau} \cdot \frac{1 - e^{-\mu\tau}}{\mu} = \frac{1 - e^{-\mu\tau}}{\mu\tau} $$
:::

The API changes 3 times a month. If every change affected the drawing and someone checked it once a month, average accuracy would be 32%. That is a long way from the 80% required when a mistake costs two hours. Two months of neglect, as in the case Vera described, and almost nothing is left.

## The cut ages more slowly than the whole container
Otávio's decision, "I want only the path of the repeated request", was presented as a saving of work. It does something more important. Of the month's three changes, only some touch that path. If a fraction $r$ of the changes touches the cut, the rate affecting it falls to $\mu = r\lambda$. In a Poisson process, separating the arrivals by independent draws gives another Poisson process, with its rate reduced in the same proportion.

The program below puts it all together: 9 questions, half an hour saved, two hours lost on each mistake, one hour to redo the figure and fifteen minutes to check it. The numbers belong to the invented case, and the two-hour loss is an assumption of this lesson. Change them.

```python rodar
from math import exp

PERIODS = (("week", 0.25), ("month", 1), ("quarter", 3))


def balance(touch, interval):
    m = 3 * touch * interval
    right = (1 - exp(-m)) / m
    gain = 9 * (right * 0.5 - (1 - right) * 2)
    redo = (1 - exp(-m)) / interval
    check = 0.25 / interval
    return right, gain - redo - check


for touch in (1, 1 / 3, 0.1):
    print(f"changes that touch the drawing: {touch:.0%}")
    for name, months in PERIODS:
        right, rest = balance(touch, months)
        print(f"  check every {name:9} right {right:4.0%}  balance {rest:6.1f} h")
```

Read the last column first. With the whole container drawn, no rhythm of checking saves the figure. With a cut touched by a third of the changes, a weekly check breaks even. With a cut touched by one change in ten, the figure pays for itself by the week and by the month, and goes back to losing if left alone for a quarter.

```svg alt="Three curves falling with the interval between checks. The whole container drops below 80% within days; a third of the changes crosses at about two weeks; one in ten at about a month and a half" legenda="Read where each curve crosses the yellow line: it is the longest checking interval that still pays when a mistake costs two hours."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><path d="M52 216H376" stroke="#334155" stroke-width="1"/><text x="46" y="221" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><path d="M52 126.0H376" stroke="#334155" stroke-width="1"/><text x="46" y="131.0" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><path d="M52 36H376" stroke="#334155" stroke-width="1"/><text x="46" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><path d="M52 72.0H376" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="374" y="65.0" font-size="15" text-anchor="end" fill="#facc15">minimum 80%</text><polyline points="52,36 57.3,48.8 62.6,60.5 67.9,71.1 73.2,80.6 78.5,89.4 83.8,97.3 89.1,104.6 94.4,111.2 99.7,117.2 105.0,122.8 110.3,127.9 115.6,132.5 120.9,136.8 126.2,140.8 131.5,144.4 136.8,147.8 142.1,150.9 147.4,153.8 152.7,156.5 158.0,159.0 163.3,161.3 168.6,163.5 173.9,165.5 179.2,167.4 184.5,169.1 189.8,170.8 195.1,172.3 200.4,173.8 205.7,175.2 211.0,176.4 216.3,177.7 221.6,178.8 226.9,179.9 232.2,180.9 237.5,181.9 242.8,182.8 248.1,183.7 253.4,184.5 258.7,185.3 264.0,186.1 269.3,186.8 274.6,187.5 279.9,188.1 285.2,188.8 290.5,189.4 295.8,189.9 301.1,190.5 306.4,191.0 311.7,191.5 317.0,192.0 322.3,192.5 327.6,192.9 332.9,193.4 338.2,193.8 343.5,194.2 348.8,194.6 354.1,195.0 359.4,195.3 364.7,195.7 370.0,196.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><polyline points="52,36 57.3,40.4 62.6,44.7 67.9,48.8 73.2,52.9 78.5,56.7 83.8,60.5 89.1,64.1 94.4,67.6 99.7,71.1 105.0,74.4 110.3,77.5 115.6,80.6 120.9,83.6 126.2,86.6 131.5,89.4 136.8,92.1 142.1,94.7 147.4,97.3 152.7,99.8 158.0,102.2 163.3,104.6 168.6,106.8 173.9,109.0 179.2,111.2 184.5,113.3 189.8,115.3 195.1,117.2 200.4,119.1 205.7,121.0 211.0,122.8 216.3,124.5 221.6,126.2 226.9,127.9 232.2,129.5 237.5,131.0 242.8,132.5 248.1,134.0 253.4,135.4 258.7,136.8 264.0,138.2 269.3,139.5 274.6,140.8 279.9,142.0 285.2,143.2 290.5,144.4 295.8,145.6 301.1,146.7 306.4,147.8 311.7,148.9 317.0,149.9 322.3,150.9 327.6,151.9 332.9,152.9 338.2,153.8 343.5,154.7 348.8,155.6 354.1,156.5 359.4,157.3 364.7,158.2 370.0,159.0" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="9 4"/><polyline points="52,36 57.3,37.3 62.6,38.7 67.9,40.0 73.2,41.3 78.5,42.6 83.8,43.9 89.1,45.1 94.4,46.4 99.7,47.6 105.0,48.8 110.3,50.1 115.6,51.3 120.9,52.5 126.2,53.6 131.5,54.8 136.8,56.0 142.1,57.1 147.4,58.3 152.7,59.4 158.0,60.5 163.3,61.6 168.6,62.7 173.9,63.8 179.2,64.8 184.5,65.9 189.8,66.9 195.1,68.0 200.4,69.0 205.7,70.0 211.0,71.1 216.3,72.1 221.6,73.0 226.9,74.0 232.2,75.0 237.5,76.0 242.8,76.9 248.1,77.9 253.4,78.8 258.7,79.7 264.0,80.6 269.3,81.6 274.6,82.5 279.9,83.3 285.2,84.2 290.5,85.1 295.8,86.0 301.1,86.8 306.4,87.7 311.7,88.5 317.0,89.4 322.3,90.2 327.6,91.0 332.9,91.8 338.2,92.6 343.5,93.4 348.8,94.2 354.1,95.0 359.4,95.8 364.7,96.6 370.0,97.3" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="2 4" stroke-linecap="round"/><text x="52" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="158" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="264" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="370" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="214" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">months between one check and the next</text><path d="M60 284H100" stroke="#fb8b8b" stroke-width="3.5"/><text x="110" y="289" font-size="15" text-anchor="start" fill="#fb8b8b">whole container</text><path d="M60 306H100" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="9 4"/><text x="110" y="311" font-size="15" text-anchor="start" fill="#6aaeff">a third of the changes</text><path d="M60 328H100" stroke="#34d399" stroke-width="3.5" stroke-dasharray="2 4" stroke-linecap="round"/><text x="110" y="333" font-size="15" text-anchor="start" fill="#34d399">one in ten</text></svg>
```

::: exemplo What the first sum got right
Let the interval between checks shrink to zero and let checking cost nothing. Accuracy goes to 100%, and the balance becomes $q\,s - r\lambda\,c$. With $r = 1$, it is Vera's sum. It describes the best possible case: the figure corrected together with the change. That is why so many people recommend keeping the drawing beside the code and altering it in the same review. At Grundfos, 13 of 32 answers named that closeness as a benefit. Even so, nothing checked the alignment by itself, and the team depended on someone noticing during review [@jongeling2025, p. 7, 11].
:::

## What the model leaves out
Every model is a drawing, and this one needs a key too.

- **Changes do not arrive at random.** They come in bursts, close to deliveries. After a week of reorganisation, accuracy collapses in one go. Checking by event, "at the end of each reorganisation", is better than checking by the calendar.
- **Wrong is not all or nothing.** The model treats the figure as right or wrong. In life, one arrow is wrong and another five are right. The loss depends on the question landing on the wrong arrow.
- **People learn.** After two disappointments, nobody consults it any more. The loss stops, and so does the gain. The folder fills with drawings that do neither harm nor good.
- **Questions change because of the drawing.** If the figure works, the 9 questions become 3, and next month's sum seems to say it does not pay. Whoever measures has to ask how many consultations it answered, not only how many questions remained.

The last item deserves attention. A team that deletes the drawing because "nobody asks any more" may be deleting the reason nobody asks. The cheap way out is to take the figure away for a month and see whether the questions come back.

::: experimento Measure it with your team's messages
Take last month's work messages. Mark the ones that ask where something happens, who does it or what comes next. Group them by container. Then open the history of changes and count, for the container with most questions, how many altered which parts talk to which. You will have $q$, $\lambda$ and an honest guess at $r$ in under two hours. If two people classify the messages separately, compare: the difference between them tells you how far to trust the number.
:::

# linhas
## Each number on the sheet is a guess dressed as a fact
The five lines of the case look measured. Each one hides a choice by whoever counted, and the decision depends on which choices are fragile.

- **"9 questions."** Counting only what was written misses the questions asked in the corridor and the ones nobody asked out of embarrassment. New people tend to stop asking before they stop wondering.
- **"3 changes."** A change in the code is not a change in the drawing. The right number is that of alterations to parts and links, and it comes from the history, not from memory.
- **"Half an hour of conversation."** There are two people, so it is an hour of paid work. The sheet counted the clock, not the people. If the team counts people, the saving doubles.
- **"1 hour to update."** That holds for someone who knows the tool and the component. The first time, add the hours spent finding out how the part works.
- **"The database raises no questions."** Perhaps nobody knows that they may ask.

To find out which of these uncertainties matter, change one at a time and see whether the decision turns.

```svg alt="Four horizontal bars crossing zero: changes from −1.5 to 3.5; saving from −0.75 to 3.75; updating from −1.5 to 3; questions from −0.5 to 3" legenda="Each bar changes one number and keeps the others. The red piece is where drawing stops being worth it. All of them have one."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">balance of the API drawing, hours a month</text><text x="140" y="66" font-size="15" text-anchor="end" fill="#e6edf3">changes</text><rect x="169" y="46" width="57" height="28" fill="#fb8b8b"/><rect x="226" y="46" width="133" height="28" fill="#34d399"/><text x="140" y="110" font-size="15" text-anchor="end" fill="#e6edf3">saving</text><rect x="198" y="90" width="28" height="28" fill="#fb8b8b"/><rect x="226" y="90" width="142" height="28" fill="#34d399"/><text x="140" y="154" font-size="15" text-anchor="end" fill="#e6edf3">updating</text><rect x="169" y="134" width="57" height="28" fill="#fb8b8b"/><rect x="226" y="134" width="114" height="28" fill="#34d399"/><text x="140" y="198" font-size="15" text-anchor="end" fill="#e6edf3">questions</text><rect x="207" y="178" width="19" height="28" fill="#fb8b8b"/><rect x="226" y="178" width="114" height="28" fill="#34d399"/><path d="M226 38V220" stroke="#e6edf3" stroke-width="2.5"/><path d="M283 38V220" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="188" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">−1</text><text x="226" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="264" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="302" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="340" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="200" y="268" font-size="15" text-anchor="middle" fill="#facc15">yellow: the team's estimate, 1.5</text></svg>
```

| What changes | From | To | Balance, worst case | Balance, best case |
|---|---|---|---|---|
| Questions per month | 12 | 5 | −0.5 h | +3 h |
| Hours saved per question | 0.75 | 0.25 | −0.75 h | +3.75 h |
| Changes per month | 1 | 6 | −1.5 h | +3.5 h |
| Hours per update | 0.5 | 2 | −1.5 h | +3 h |

All four bars cross zero. The team's choice was right with its numbers, and it was not robust. What truly supports it is the comparison with the other containers: for the portal to pay, the saving per question would have to pass 6 hours. No reasonable uncertainty knocks that conclusion down. A good presentation of the sum says both things: "certainly not the portal; probably the API; look again in three months".

## Comparing drawing and code is arithmetic with sets
The first pass showed that counting boxes misleads and comparing names settles it. The method has a history and a formal version. Gail Murphy, David Notkin and Kevin Sullivan proposed the **reflexion model** in 1995. A person writes down what they believe exists, with boxes and arrows, and also writes a map saying which box each file belongs to. The tool extracts the real links from the code and returns three groups [@murphy1995, p. 2-3]:

- **convergence**: the link is in the drawing and in the code;
- **divergence**: it is in the code and not in the drawing;
- **absence**: it is in the drawing and not in the code.

With $D$ for the set of drawn arrows and $S$ for the set of the system's arrows, the three are $D \cap S$, $S \setminus D$ and $D \setminus S$.

::: teorema Equal counts prove nothing; empty differences prove everything
Let $|D| = |S|$, with finite sets. Then $|S \setminus D| = |D \setminus S|$, and $D = S$ if and only if that quantity is zero.
:::

::: demonstracao
We have $|D| = |D \cap S| + |D \setminus S|$ and $|S| = |D \cap S| + |S \setminus D|$. Since $|D| = |S|$, subtracting gives $|D \setminus S| = |S \setminus D|$. Call this value $k$. If $D = S$, the differences are empty and $k = 0$. If $k = 0$, both differences are empty, which says $D \subseteq S$ and $S \subseteq D$, and therefore $D = S$.
:::

The practical consequence is uncomfortable. When the count matches, each box or arrow too many comes with one too few. The equal number is compatible with a drawing that is all right and with one that is all wrong. The program below checks arrows, and not only boxes:

```python rodar
drawing = {
    ("Entry", "Rules"),
    ("Entry", "Repeats"),
    ("Entry", "CSV Reader"),
    ("Rules", "Database"),
    ("Repeats", "Database"),
}
system = {
    ("Entry", "Rules"),
    ("Entry", "Repeats"),
    ("Rules", "Alerts"),
    ("Rules", "Database"),
    ("Repeats", "Database"),
}

groups = {
    "in both": drawing & system,
    "missing from the drawing": system - drawing,
    "extra in the drawing": drawing - system,
}

print("arrows:", len(drawing), "and", len(system))
for name, arrows in groups.items():
    print(name)
    for src, dst in sorted(arrows):
        print("  ", src, "->", dst)
common = len(drawing & system)
print("agreement:", f"{common}/{len(drawing | system)}")
```

Five arrows on each side, and an alert that nobody sees in the drawing. The **agreement**, four in six, is the ratio between what is in both and what is in at least one. It is useful for following the trend from one month to the next. It is no use for deciding whether the drawing is any good, because one wrong arrow on the path of the money weighs more than three on the path of the report.

```svg alt="Entry links to Repeats, Rules and, in dotted red, to CSV Reader. Rules links to Database and, in dashed yellow, to Alerts. Repeats links to Database" legenda="Green is what the drawing got right. Yellow is what is missing. Red is left over from an older system. There are five arrows on each side, and the count gives no warning."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><path d="M200 56L200.0 95.0" stroke="#34d399" stroke-width="2.5"/><path d="M200 104L204.8 94.1L195.2 94.1z" fill="#34d399"/><path d="M152 56L89.4 98.9" stroke="#34d399" stroke-width="2.5"/><path d="M82 104L92.9 102.3L87.5 94.5z" fill="#34d399"/><path d="M248 56L308.6 98.8" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="3 5"/><path d="M316 104L310.7 94.4L305.1 102.2z" fill="#fb8b8b"/><path d="M200 146L200.0 187.0" stroke="#34d399" stroke-width="2.5"/><path d="M200 196L204.8 186.1L195.2 186.1z" fill="#34d399"/><path d="M82 146L142.7 190.7" stroke="#34d399" stroke-width="2.5"/><path d="M150 196L144.9 186.3L139.2 194.0z" fill="#34d399"/><path d="M248 140L295.8 189.5" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M302 196L298.6 185.5L291.7 192.2z" fill="#facc15"/><rect x="144" y="14" width="112" height="42" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="41" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Entry</text><rect x="20" y="104" width="112" height="42" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="76" y="131" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Repeats</text><rect x="144" y="104" width="112" height="42" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="131" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Rules</text><rect x="274" y="104" width="112" height="42" rx="9" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="330" y="131" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">CSV Reader</text><rect x="120" y="196" width="112" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="176" y="223" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Database</text><rect x="274" y="196" width="112" height="42" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="330" y="223" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Alerts</text><path d="M24 264H64" stroke="#34d399" stroke-width="3"/><text x="76" y="269" font-size="15" text-anchor="start" fill="#34d399">in both</text><path d="M24 288H64" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="76" y="293" font-size="15" text-anchor="start" fill="#facc15">only in the system: nobody said</text><path d="M24 312H64" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="3 5"/><text x="76" y="317" font-size="15" text-anchor="start" fill="#fb8b8b">only in the drawing: long gone</text></svg>
```

The most underrated part of the method is the map. Saying that every file whose name contains a certain word belongs to a certain box forces the team to declare each component's boundary. In the 1995 paper, someone experienced in Unix systems mapped part of a system of about 250,000 lines in this way and, in a one-hour session, was already correcting his own idea of how it worked [@murphy1995, p. 2-3]. The map is also what most component diagrams lack: the figure shows "Rules", and nobody knows which files are Rules.

## From a list of files to the cut, in five steps
It remains to show how you arrive at the boxes. The Review API's folder, invented, has 31 files. This is the way to a figure with four components.

1. **List the entry points of the question.** The repeated request arrives through a single place, `receive_request`. Any file that cannot be reached from there is out. That leaves 17.
2. **Remove what only transports or formats.** Date conversion, reading configuration, data structures with no rule. That leaves 9.
3. **Group by reason to change.** Three files change when the distributor alters what counts as a repeat. Two change when the wording of the alert changes. The shared reason is the component's border.
4. **Write each group's sentence.** "Recognises a request that has already come, by the key of the meter and the month." If the sentence needs an "and also", the group is two.
5. **Add the arrows with a verb and a means.** "Asks whether it came before, direct call". The C4 documentation asks for a type and a short description on every element, for each component's technology to appear and for the arrow's label to say more than "uses" [@c4notation].

| Component | Sentence | Files | Changes when |
|---|---|---|---|
| Entry | Receives the request and decides whether it goes on | 2 | The format of the request changes |
| Repeats | Recognises a request that has already come | 3 | What counts as a repeat changes |
| Rules | Decides whether the reading will be reviewed | 2 | The regulator changes the criterion |
| Alerts | Tells the customer what was decided | 2 | The wording or the channel changes |

The last column is the one people most often forget, and it is the one that lets you predict ageing. If three of the four components change for rare reasons and one changes every week, draw the inside of everything except that one, or leave it as a closed box with a warning. Step 3 also shows why two people arrive at different figures: grouping by reason to change requires knowing the history of the code, and not only its text.

Compare this work with a tool's. Steps 1 and 2 can be automatic. Step 3 can be suggested, by looking at which files change together in the history. Step 4 requires understanding the business. That is where automatic generation tends to fail.

## The inner figure has to match the outer one
Going down a level creates a new duty. The container diagram shows the API with certain arrows going in and out. The component diagram opens the API. The arrows crossing the border must be **the same** in both.

Write that with sets. Let $F$ be the set of outside neighbours that the container drawing links to the API. Let $G$ be the set of outside neighbours linked to some component of it. The two figures are in balance when $F = G$, in the case where the inner drawing shows the whole container. When it shows only a cut, the requirement is weaker: $G \subseteq F$. The cut may leave neighbours out, and may never invent one.

Test it with the case. The Portal calls Entry, and the Database stores keys and decisions. That is in both levels. Now ask about Alerts: it tells the customer what was decided. By what route? If it is through another company's messaging service, then $G$ has a neighbour that the container drawing lacks. The cut has revealed a mistake at the level above, and an important one: an outside supplier receiving customer data did not appear anywhere.

This is a reason to go deeper that the sum of hours does not capture. Drawing the inside audits the outside drawing. It is also a reason not to go deeper in tools that only store loose boxes. The C4 documentation suggests asking whether the tool **draws** or **models** [@c4tooling]. If it draws, you have two figures, and the Database's name may change in one and stay old in the other. If it models, each element is stored once and several views are taken from it, and the machine can check the balance rule. For a single figure, a drawing in text beside the code will do. From three or four figures repeating the same names, the model begins to pay. The number is this lesson's estimate.

## Nuclear power stations solve the same problem with three corners, not two
A comparison between figure and code has two sides. Fields in which a wrong drawing can kill use three.

The International Atomic Energy Agency's guide to configuration management in power stations links three things: the design requirements, the physical facility and the information about the facility, which includes the as-built drawings. The facility should conform to the information, the information should reflect the other two, and every change in one corner has to reach the others [@iaea2003, p. 4]. The same guide reports that a significant number of recorded events came from errors in keeping that match, including discrepancies in documentation, and that repairing those errors takes more work than keeping control from the start [@iaea2003, p. 1].

The third corner changes the question. When figure and code disagree, there are three possible repairs:

1. The figure is behind: correct the figure.
2. The code departed from what was agreed: correct the code.
3. The agreement changed and nobody recorded it: correct the decision, and then the other two.

Tools that generate the drawing from the code see only the first case. They erase the difference, and with it the clue that something departed from the agreement. A power station would not accept a system that redraws the plan every night to match whatever pipes it finds.

::: limite How much of this discipline fits an API
A nuclear configuration management programme has dedicated staff, audits and written procedures. Copying it for the Review API would be absurd: the guide itself speaks of one of the most regulated industries in the world. What carries over is the three-cornered question, which fits in one line of a review: "is the drawing behind, did the code depart from the agreement, or did the agreement change?".
:::

## What the experiments say about profiting from the drawing
The team's sum assumes that the drawing saves time. The best experiments on the subject found something else.

Erik Arisholm, Lionel Briand, Siw Hove and Yvan Labiche ran two controlled experiments, in Oslo and in Ottawa, with trained students. Half received commented code and a description of the system. The other half also received UML diagrams, and had to update them [@arisholm2006, p. 8, 11]. Three results matter here.

- **Time.** Counting the hours spent updating the diagrams, there was no saving. In Ottawa's easier tasks, those with diagrams took significantly longer [@arisholm2006, p. 26, 30].
- **Correctness.** In the hardest task of each experiment, those with diagrams got more right. In Ottawa, about 41% of the solutions without diagrams touched something they should not have, and none of the solutions with diagrams did [@arisholm2006, p. 30].
- **Who uses them.** Eleven students in Ottawa did not hand in updated diagrams. In interviews, they said they had gone back to the old habit of reading only the code [@arisholm2006, p. 27]. They were removed from the analysis of the hard task, which may have favoured the result for diagrams.

Dzidek, Arisholm and Briand repeated the idea with professionals, a real system and more time. The UML group had 54% more functional correctness in its changes, with $p = 0.03$. It spent 14% more time because of the updating, a difference that was not statistically significant [@dzidek2008].

| Question | Students, 2006 | Professionals, 2008 |
|---|---|---|
| Does it save time, counting the updating? | No | Not shown; the average was 14% higher |
| Does it improve correctness? | Yes, in the hardest task | Yes, 54% on average |
| Does it help in undemanding tasks? | No, and it costs | The abstract does not separate them |

This changes Vera's argument. She justified the drawing by the hours saved. The evidence better supports another sentence: **it prevents mistakes in difficult changes**. They are different currencies. A wrong change to the repeated request rule produces a duplicated reading and a wrong electricity bill in someone's home, and that does not show up in the column of hours.

::: limite How far these experiments reach
The diagrams were use case, sequence and class diagrams, not C4 components. They were right at the start, because the researchers prepared them. The 2006 systems were small: a cash machine and a vending machine. Of the 2008 study, this lesson read the abstract. Neither measured what happens when the diagram arrives already out of date, which is the common case.
:::

# quebre
## The detailed 43-page design that nobody managed to read
The Swedish research on the vehicle network system began with another plan. The pair wanted to compare the documented architecture with the implemented one, and the company handed over a 43-page document. Much of it did not apply to the product in question. The text was so detailed that it gave no overview, and the comparison was abandoned [@benjaminsson2021, p. 48].

The four people interviewed described what they had done with the document. One had not read it. Another had worked there since before it existed. Another tried to read it on arrival and found it very hard. The fourth learned by working on the system and asking those who knew [@benjaminsson2021, p. 49].

One of them made the diagnosis this lesson is trying to quantify. Up-to-date documentation would help, but keeping it so would be too much work. A highly abstract summary would be better, because it ages less. And a document that is detailed and old is worse than none, because it gives false security: people consult it instead of looking at the code [@benjaminsson2021, p. 49]. It is the theorem of least accuracy, spoken by someone who lived it.

The case also shows a cost that the sum lacks. The company paid for 43 pages to be written, and the knowledge stayed in a few people's heads. When one of them left, stretches of code remained that the team treated as closed boxes: they worked, and nobody knew how any more [@benjaminsson2021, p. 42].

## When two levels of zoom disagree, the difference is the warning
In January 2013, a United States Navy minesweeper ran aground on Tubbataha Reef in the Philippines, a protected area. The ship was lost. The case matters here because the crew had **two maps of the same place, at different levels of detail**, and they disagreed.

The general chart, covering a large area, showed the route passing over the reef. The coastal chart, more detailed, showed a clearance of a few miles. The command knew of the difference, followed the detailed one and explained afterwards that general charts are imprecise, as everyone knows. It was the detailed one that was wrong. The ship ran aground almost exactly where the general chart said it would. The Navy's report points out that comparing the two was compulsory and was not done [@militarytimes2013].

The chart's mistake had come from a faulty satellite image, and it displaced the reef by about eight miles. The crew also paid no heed to the lighthouses on the reef [@nextgov2013].

The parallel with C4 belongs to this lesson, and has three parts.

- **More detail looks more true.** The component diagram has more boxes and real names, so it convinces more than the container one. Detail and accuracy are separate qualities.
- **The disagreement is the most valuable information the two maps hold.** If the container drawing says that only the API writes to the database, and the component one shows another write, someone has to look at the code before choosing a side.
- **The lighthouse exists.** In the system, it is the running code: the logs, the open connections, what the tests show.

The case proves nothing about software. A ship and a diagram have very different costs of error. It shows, with real consequences, the shape of the mistake: nobody there was without a map.

## A mistake in documentation makes no noise, and so it lasts for years
Wrong code breaks a test or brings a service down. A wrong drawing does nothing. Wen Siang Tan, Markus Wagner and Christoph Treude measured that silence in open projects. In introductory files and wiki pages, they looked for names of code elements that no longer existed in the code.

Among the most popular projects, 28.9% had at least one document with a dead reference on the day of measurement. Over their whole history, 82.3% went through that at some point. The dead references had been there for 4.7 years on average [@tan2023, p. 12-13].

That number is a **floor**. The method catches only the crudest case, that of a name that vanished. A reversed arrow, a responsibility that moved or a new component nobody drew all go unseen. A diagram has every one of those ways of being wrong.

There is one encouraging detail. Of the open projects that received the warning, some corrected their documentation [@tan2023, p. 1]. Part of the problem was that nobody knew. That agrees with the first pass's suggestion: comparing names at each release costs minutes and turns silence into a warning.

## The model that is born at the start and stops at the start
A pattern appears when you look at many projects over time. Regina Hebig, Michel Chaudron and colleagues examined a tenth of the projects on GitHub, 1.24 million, and found 21,316 UML diagrams in 3,295 of them. Creating and updating the models happened, most of the time, in a very short phase at the start of the project [@hebig2016].

The finding has two readings, and both are useful. The pessimistic one: the team drew, started programming and never came back. The generous one: the model helped people think, did its job and was dropped on purpose. What does harm is the third situation, in which it did its job and stayed in the main folder, undated, looking current.

The remedy is cheap and little used. When the drawing finishes its work, change the title to "How we pictured it in March 2024" and take it out of the index. It becomes history, and history does not need updating.

## Sometimes the drawing is right and the system is wrong
When figure and code diverge, the reflex is to update the figure. João Brunet, in a doctoral thesis at the Federal University of Campina Grande, followed more than 3,000 architecture violations in four open systems and saw why that reflex is risky.

The teams knew about the violations and repaired many. Even so, the total grew over time. A few parts held most of the problems. And a share of the repairs came undone: the violation returned in a later version [@brunet2014, p. 5]. That share varied a great deal, from 11% in ArgoUML to 94% in Ant [@brunet2014, p. 43]. Among the possible causes, he suggests the loss of architectural awareness and different mental models among people [@brunet2014, p. 45].

If the drawing is remade from the code every night, Tuesday's violation appears on Wednesday as official architecture. The clue is gone. For a generated drawing to help, it has to be compared with the intention, and the intention has to be written somewhere. Ricardo Terra's thesis, at the Federal University of Minas Gerais, goes a step further: it recommends how to repair each violation. In a telephone operator's customer care system of 728,000 lines, the architect judged correct the recommendations for 632 of 787 violations, about 80% [@terra2013]. One in five still needed human judgement.

::: debate Tolerate the difference or bring it to zero?
One school wants zero difference, with the release blocked if the code departs from the drawing. Another recalls that some violations are accepted exceptions. In Eclipse, Brunet found a version in which 226 of 229 recorded violations were not dealt with or were exceptions [@brunet2014, p. 64]. Blocking everything would have stopped the project over things the team had already accepted. This lesson's position: zero difference only in the cut that answers a costly question, and a list of exceptions with owner and deadline for the rest, as in [aula:dividaregistro].
:::

## Generating the drawing from the code returns the boxes and loses the subject
The author of C4 points to automatic generation as an answer to ageing, and for the component level suggests static analysis of the code [@c4diagramfaq]. The difficulty is deciding what a component is when the code does not say.

Research on architecture recovery has been trying for decades. Joshua Garcia, Igor Ivkovic and Nenad Medvidovic compared six techniques with eight architectures verified by specialists. Two did better than the others, and even the best had an accuracy the authors call surprisingly low [@garcia2013]. Thibaud Lutellier and colleagues redid the comparison with nine techniques and more precise dependencies. The quality of the input made a large difference, and the conclusion stayed the same: more accurate techniques are needed. One fact says it all about the difficulty: finding out the correct architecture of the Chromium browser took two years of work with its developers [@lutellier2018].

Language models have changed the look of the result more than its substance. Miryala Sathvika and colleagues generated 4,137 architecture views from 340 repositories. The diagrams came out valid. The constant defect was one of **granularity**: the models described the code instead of rising to the level of architecture. The best approach got the level of detail right in half the cases [@sathvika2026, p. 1]. Ahmad Hatahet, Christoph Knieke and Andreas Rausch used a model to choose the classes that matter and build the component diagram; for more complex behaviour, the result had flaws of logic, and examples from the domain itself helped a good deal [@hatahet2025, p. 7-9].

The study by Marco De Luca and colleagues shows how this reaches the people who use it. Twenty-two people assessed documentation generated for repositories they had worked on themselves. They found the whole useful and broadly correct. The defect mentioned most often, 32 times, was errors in the diagrams [@deluca2026, p. 1, 9]. Those people could spot the mistake, because they knew the code. Otávio, in his first week, could not.

The C4 site itself is wary of the fashion. It says that most diagrams generated by artificial intelligence repeat the defects of hand-drawn ones, and recommends having the machine write to a model with rules rather than draw loose boxes [@c4ai].

::: exemplo What the machine knows and does not know, in the Review API
**It knows:** that `Entry` calls `Repeats`; that `CSV Reader` no longer exists; that `Alerts` was born in March.

**It does not know:** that Repeats exists because of a bad week in which customers received two bills; that Alerts is provisional; that Ana's question is about a deadline, not about code.

**It may invent:** a well-written, wrong sentence about any of the three.
:::

## A generated figure earns credit that nobody checked
The final risk is human. **Automation bias** is the tendency to rely too much on what a machine proposes. The systematic review by Kate Goddard, Abdul Roudsari and Jeremy Wyatt selected 74 studies, with a focus on health care. Workload, complexity and time pressure raise the dependence. Training, a reminder that the responsibility is the person's and showing the system's degree of confidence reduce it [@goddard2012].

A diagram generated at three in the morning, with today's date in the footer, gathers the worst conditions: the reader is tired, the subject is complex and the date promises accuracy. The defence fits in two lines of the footer. The first says where the figure came from and what it does not see: "generated from the dependencies on 29/12; does not show calls through a queue or the reason for each part". The second says who checked the meaning, and when.

## Who loses when the sum decides
The sum in the first pass is useful and has a bias. It measures **recorded** questions. People who ask in public channels tend to feel safe enough to do so. Newcomers, contractors, those working in another time zone or those who have been mocked for asking appear less in the count. A container "with no questions" may be one that people have given up asking about.

It also decides without saying who pays. Looking after the figure for three hours a month fell to Otávio, the newest. It may be an excellent way to learn. It may be the invisible work nobody else wanted, which will not appear in his appraisal. The arrangement needs a time limit and recognition.

Finally, the component drawing can become an instrument of control. When the figure is required to approve a delivery, people learn to produce figures that pass. At Grundfos, someone called the method a white elephant and someone else said they made the two upper levels only because it was required [@jongeling2025, p. 14]. Gold, silver and bronze medals were used there to encourage coverage [@jongeling2025, p. 6]. An incentive of that kind raises quantity. Whether it raises use, the report does not say.

## "It is all in the code" can be a technical answer, or a request for reassurance
Drawing the inside of a container takes someone who knows it. Sometimes that is one person, and the request reaches her at a bad moment. The scene is a composite and fictional.

A boat insurer works out prices in a program called Quotation. Fabiano, new as technical lead, opens the history: in the last two years, 7 of the 9 components were changed only by Leocádia, who has been there for eleven. He writes to her, copying the team:

*"I need the component diagram for Quotation by Friday."*

*"It is all in the code"*, she replies.

On Friday, nothing. The following week she sends a figure with three boxes: Input, Calculation, Output. It is correct, and helps nobody.

### What Fabiano did not know
A fortnight earlier, the company had signed a project called "new Quotation" with a consultancy. The news came out in the internal bulletin. Nobody spoke to Leocádia. The new lead's request was the first time anyone had wanted to know how Quotation works. She put the two together.

There are at least three readings of her answer, and all three fit the facts.

- **She is technically right.** The author of C4 himself does not recommend keeping this level. Nine boxes that change every week make a drawing that is dead in a month.
- **She has no time.** She is the only person who mends what breaks.
- **She is protecting herself.** Handing over the map of what only you know, in the week they hired people to redo your work, feels like signing your own notice.

Catherine Connelly and colleagues gave the third a name, **knowledge hiding**: denying or getting around what someone asked for. They found three forms. Giving an evasive answer, explaining why it cannot be told, and pretending not to know. Distrust predicted all three [@connelly2011]. The three-box figure may be the first form. It may be only haste. **The study names a behaviour, and does not authorise anyone to stamp a colleague with it.**

A meta-analysis from 2025 brought together 248 studies. Knowledge hiding went along with destructive leadership (0.41) and, in the opposite direction, with leadership that inspires change (−0.34). For leadership focused on tasks and deadlines, the result was inconclusive [@shen2025, p. 11]. These are correlations: they do not say what caused what. For Fabiano, the clue is that pushing harder on Friday attacks the wrong point.

### Three ways to get the figure
Extracting the drawing from the code with a tool gives the nine boxes in an afternoon and involves nobody. It comes without the reasons, and Leocádia understands that she has been bypassed. Asking the management to order it gives a complete diagram, written by someone who wants to hand over the minimum. The third is slow: find out what the consultancy means, tell her, and only then talk about drawing.

Fabiano asks the director. The answer is honest and poor: "we have not decided what happens to the Quotation team". He goes to Leocádia, this time copying nobody.

"I got the request and the timing wrong. I did not know about the contract when I wrote. I asked what happens to you, and the answer is that it has not been decided. I asked for a date, and he gave me the 30th. I cannot guarantee the outcome. What I wanted from the diagram is for on-call work not to depend on you during holidays. I do not want the nine boxes. I want the path that wakes people most. Would you tell me about it, and I will draw?"

She agrees to part of it. She explains the path of the seasonal discount, in forty minutes, and Fabiano draws four boxes. At the end she says: "the rest, after the 30th". **He accepts.** The cost is real: for three weeks the company goes on depending on one person, and now knows it. In the record, the reasons carry her name, and she checks every sentence.

Should he have insisted? If Quotation held a serious risk, such as a sum that overcharges people, yes: that does not wait for the 30th, and the argument is the customer, not the diagram. What is owed to someone who concentrates knowledge, and what the organisation owes to itself, is in [aula:pessoachave].

::: exercicio Rewrite the request
A colleague is the only one who understands the commissions module. There are rumours that the area will be sold. You need someone else to be able to deal with a failure in it. Write the first message, in up to six sentences.
:::
::: solucao
One version: "Nando, could I take half an hour of your time this week? The reason: if commissions fail while you are off, nobody can deal with it today. I know about the rumours of a sale and have no information you do not have; I asked Cíntia and will tell you what she says, even if it is 'I do not know'. I am not asking for the whole module, only what to do in the two most common failures. I will write and you correct. If you would rather wait for Cíntia's answer, tell me what cannot wait."

**Marking, from 0 to 5.** Gives the true reason (1). Speaks of the rumour without denying or confirming what is not known (1). Asks for a slice, tied to a failure (1). Takes on the work of writing (1). Leaves room to refuse or postpone, with the risk in view (1). Praising to soften the person, or hinting that cooperating protects the job, brings the answer to zero.
:::

**One step up.** A principal does not measure the risk by Leocádia's answer. She measures it by the history, which had shown 7 out of 9 for two years, without anyone asking for anything. The director signed a contract with a deadline, a price and a penalty, and not one line about who knows the thing to be redone. The consultancy will need her in the first week. He created the silence that will delay his own project, and the report will probably call it resistance.

# agora
## Before drawing, try three cheaper remedies
A diagram is the dearest remedy on the shelf, because it charges every month. When a question keeps coming back, go through this order and stop at the first that works.

1. **Change the name.** If the question is "what does this do?", the name has failed. The router case shows that an expired name misleads even people who work there. The change reaches everyone who reads the code, and does not age.
2. **Write a sentence where people look.** "Repeated requests are recognised in `repeats`, by the key of the meter and the month", at the top of the file people open. It serves when the answer is an address.
3. **Tell the order once.** If the question is "what comes next?", what is missing is a sequence of steps. That is a dynamic diagram, in [aula:c4din], and it can stay at container level.
4. **Draw the components of the cut.** It serves when the answer is **how three or more parts share a responsibility**, and the question returns.

The order is this lesson's own. It follows the cost of upkeep: the name costs nothing a month, the sentence almost nothing, the sequence a little and the structural drawing more.

## Half an hour on Monday
1. **Ten minutes.** Open last month's messages and mark the questions about the inside of each container. If none repeats, stop here. You have saved yourself a diagram.
2. **Five minutes.** Write the most repeated question as a question, with a question mark. It will be the figure's working title.
3. **Five minutes.** List the parts that take part in the answer, with one sentence each. If you do not know the sentence, you have found whom to talk to.
4. **Five minutes.** Say what it costs someone to believe a wrong answer: minutes, a night, customers' money, somebody's safety. That sets the accuracy the figure needs.
5. **Five minutes.** Choose who checks, what triggers the check and the condition for deleting the figure.

Only then open the drawing tool.

## The sheet that goes with the figure, filled in
The sheet is worth more than neat boxes. It is what lets a stranger decide how far to trust the figure.

| Field | Review API, path of the repeated request |
|---|---|
| Question | What happens when a review request arrives twice? |
| Who asks | Customer service and people joining the team |
| Shows | Entry, Rules, Repeats, Alerts and the Readings Database |
| Does not show | Authentication, reports, administrative calls |
| Origin | Arrows taken from the code; sentences written by Otávio and read by Ana |
| A mistake costs | Up to a night of investigation and a duplicate alert to the customer |
| Checked by | Otávio, until June; then by rota |
| Triggers the check | Any change in the folders `entry`, `rules`, `repeats` and `alerts` |
| Checked on | 29 December 2026, against version 4.12 |
| Delete when | Two months pass without anyone citing the figure |
| Related decision | The record explaining why Repeats is separate |

"Triggers the check" is the most important field. It swaps Otávio's memory for an event. Many teams do this with an automatic line in code review: if a file in those folders changed and the figure did not, the question "is the figure still right?" appears. The answer may be yes. What matters is that someone answered. The owner and the date of each document are the subject of [aula:docviva].

## Exercises
::: exercicio Warm-up: sketch or promise?
Classify and justify: (a) a photo of the whiteboard sent to the group after the meeting; (b) the same photo on the company's "Architecture" page; (c) a diagram generated every night, with no owner; (d) a drawing attached to a decision record from 2024.
:::

::: solucao
(a) Sketch: it serves the conversation and dies with it. (b) It became a promise without anyone deciding. Either it gets an owner and a date, or it leaves the page. (c) A partial promise: the structure is up to date and nobody is responsible for the meaning. The footer should say so. (d) A dated portrait. It describes what was known in 2024 and should **not** be updated, because it would lose its value as a record. The test is what the reader is entitled to assume.
:::

::: exercicio Sum: when would the portal pay?
The portal has 1 question and 6 changes a month, with 1 hour per update. (a) How many hours would each question have to save for the drawing to break even, with no mistakes? (b) If the question saved half an hour, what fraction of the changes could touch the cut?
:::

::: solucao
(a) $1 \times s = 6 \times 1$, so $s = 6$ hours per question. (b) $1 \times 0.5 \ge r \times 6 \times 1$, so $r \le 1/12$, about 8%. One in every twelve changes. The portal does have such a cut, for example the sign-in flow, which hardly changes. The answer "the portal does not deserve it" holds for the whole portal.
:::

::: exercicio Least accuracy with three outcomes
Suppose the figure may be right (probability $p$, saves $s$), wrong and noticed (probability $d$, costs $u$, with $u < w$) or wrong and unnoticed (costs $w$). Find the condition for it to pay and explain the role of the date in the footer.
:::

::: solucao
The average gain is $p\,s - d\,u - (1-p-d)\,w$. It is positive when $p\,s + d\,(w-u) > (1-p)\,w$. Looking at it closely: raising $d$ with $p$ fixed improves the gain by $w-u$ per unit. The date, the origin and what the figure does not show do not make it more accurate. They raise $d$, the chance that the reader **notices** they should not trust it. That is why the footer has value even on a drawing nobody updates.
:::

::: exercicio Proof: removing a box never shortens the drawing's life
A figure has $n$ elements. Element $i$ becomes wrong after an exponential time with rate $\mu_i$, independently. Show that the mean time to the first mistake is $1/\sum_i \mu_i$ and that removing an element never reduces that time. When independence fails, what changes?
:::

::: solucao
The figure is entirely right at $t$ when no element has gone wrong, which has probability $\prod_i e^{-\mu_i t} = e^{-t\sum_i \mu_i}$. That is the tail of an exponential with rate $M = \sum_i \mu_i$, whose mean is $\int_0^\infty e^{-Mt}\,dt = 1/M$. Removing element $j$ swaps $M$ for $M - \mu_j \le M$, and the mean does not fall.

Without independence, elements that change together count as one. If three boxes are always altered in the same reorganisation, removing two hardly lengthens the life. The gain comes from removing what changes **for another reason**. It is Parnas's criterion applied to the drawing: put in the same figure what changes together.

At a rate of 2% a month per element, a figure of 12 elements lasts on average 4.2 months until the first mistake. One of 4 elements lasts 12.5 months.
:::

::: exercicio Criticism: read the experiment
A colleague presents: "it has been proved that diagrams raise correctness by 54%, so let us require a component diagram for every container". Point out four steps missing between the study and the conclusion.
:::

::: solucao
(1) The study used UML diagrams maintained during the task, not C4 component diagrams. (2) The effect is an average over maintenance tasks; the earlier experiments found gains in the hard task and costs in the others, so "every container" does not follow. (3) The participants received correct diagrams; the requirement will produce diagrams that age. (4) One experiment with professionals gives an estimate with wide uncertainty, and the value $p = 0.03$ does not say that the effect will be 54% in her company. A conclusion that fits the data: "it is worth testing maintained diagrams in the parts where we get difficult changes wrong".
:::

## A qualifying case: the tariff engine
All invented. Moorland Power has a container called Tariffs. It works out the bill for 800,000 homes. You receive four pieces of information.

1. In three months there were **2 questions** recorded about its inside. Both came from the same person.
2. Only **one person**, Célia, makes changes there. She retires in eight months.
3. There were **5 changes** in a year, all because of altered rules from the regulator. One went wrong and led to 11,000 bills being redone.
4. There is a component diagram from 2022, with 23 boxes. Célia says it is "almost right". An automatic comparison finds 19 names in common, 4 extra in the drawing and 6 missing.

The board asks for a one-page recommendation: update the diagram, generate another, delete it or do nothing?

::: solucao One defensible answer, with what it risks
**The count of questions says "do not draw", and here it is wrong.** Two questions in three months would save an hour. The count is low because nobody but Célia touches the container. The risk lies in a single person, not in today's questions. The key person is the subject of [aula:pessoachave].

**The 2022 drawing does not reach the least accuracy.** The agreement of names is $19/(19+4+6) = 19/29$, or 66%. A mistake in Tariffs cost 11,000 redone bills. If a mistake costs far more than a right answer saves, 66% is not enough. "Almost right" is the most dangerous state, because it convinces. The figure should leave its official place today, with a notice.

**Generating another helps with structure and does not capture what will leave with Célia.** What is missing is why each rule is where it is.

**Recommendation.** (a) Withdraw the old figure and mark it as historical. (b) Choose a cut: the path of a rule change from the regulator, which is the only change that happens. (c) A second person makes the next change, with Célia beside them, and draws the cut while doing it. (d) The drawing is checked by someone who did not make it, who tries to predict where to work in the following change. (e) Review in six months, before the retirement.

**What this answer risks.** If there is no rule change in eight months, the training does not happen. That is why it is wise to rehearse with a past change. And the cut leaves 23 boxes minus seven or eight unexplained.

**Another defensible answer** is to invest in tests that describe the rules, and in no drawing at all. It is stronger if the rules are many and alike, and weaker for teaching the overview to newcomers.

**Marking criteria.** Notices that the count of questions is misleading (3 marks). Uses the cost of error to judge the 66% (2). Separates structure from reason (2). Proposes a cut, not the container (2). Says what would change their mind (1). Lose a mark for recommending "update the diagram" without saying who, when and how it is checked.
:::

## A research project that fits in a semester
**Question.** Does an out-of-date component diagram make people err more than no diagram?

**Why it matters.** The experiments in this lesson compared a correct diagram with none. The common case is the third, and in this search we did not find an experiment measuring it at component level.

**Method.** A small open system, with four tasks of locating and altering. Four randomly assigned groups: no diagram, a correct diagram, a diagram with two wrong arrows, and the same wrong diagram with date and origin in the footer. Measure correctness, time and stated confidence. Register the planned analysis before collecting.

**Data.** With 25 people per group you can see large effects, and small ones will pass unseen. Say so in the text.

**Threats to validity.** Students are not the team that maintains. The wrong arrows are chosen by the researcher; draw them by lot. People given a diagram in an experiment assume it is right, more than they would at work.

**What would change the advice.** If the group with the wrong drawing ties with the group without one, Vera's fear is smaller than this lesson assumes, and the least accuracy should be worked out again with a smaller $w$.

# lembrar
## What is firm, what is reasonable and what is habit
| Claim | Where it comes from | How far to trust it |
|---|---|---|
| Diagrams help get difficult changes right | Two studies with controlled experiments, one of them with professionals | Good, for maintained UML; untested for C4 |
| Diagrams save time | The same studies | Not shown once updating is counted |
| Documentation stays out of date for years | Measured in more than 3,000 open projects | Good; the number is a floor |
| An old, partial drawing is still useful | Questionnaire with 48 people, 2002 | Opinion, consistent with this lesson's model |
| The component level is optional | Documentation by the author of C4 | Specialist advice |
| Generating from code solves it | Comparisons of techniques and studies from 2025 and 2026 | Solves structure; fails on level of detail and on reasons |
| Up to seven or eight boxes per figure | Habit | Weak; use it as a warning |

## What is still argued about
**Is the drawing documentation or conversation?** Those who see it as conversation accept that it dies within a week. Those who see it as documentation want automatic checks. Baltes and Diehl show that both uses exist and that the same drawing often passes from one to the other [@baltes2014, p. 6, 9]. The quarrel goes away when the team says, on each figure, which of the two it is.

**Is the code enough?** The Brasília survey puts the code at the top, by a distance. Many conclude that the rest is a luxury. Yet the code answers "what happens" and rarely "why it is separated like this". And people who do not read code ask questions too. In this lesson's case, half of the figure's audience is Ana.

**Who should bear the cost?** The benefit of the drawing falls on newcomers, and the cost on those who already know. As long as the sum is done by those who already know, it tends to come out negative. It is a problem of distribution, not of method.

## Three open questions
- **What does a wrong drawing cost?** The whole model depends on $w$, and almost nobody measures it. One way is a diary of investigations: people resolving incidents note when a document took them to the wrong place and how long they lost. Threat: they note only the mistakes they noticed.
- **Can the level of detail be learned?** The study by Sathvika and colleagues points to granularity as the persistent defect of generated views [@sathvika2026, p. 1]. It remains to be seen whether giving the machine the company's definition of a component, like the one at Grundfos, reduces it.
- **Does a drawing that answers well erase the evidence of its own value?** If the questions vanish, the measure falls. A study that withdraws the figure by lot, in different teams, would separate "no longer needed" from "working".

## What would make this lesson change its advice
If an experiment appears showing that an out-of-date drawing does no harm, the concern with accuracy weakens, and it is worth drawing more. If tools come to get the level of detail right and to keep reasons written by people, the cost of upkeep falls, and other containers become worth it. If your team does not change the container, the sum about ageing does not apply: draw it once and keep it.

## Four sentences to take away
1. The question comes before the drawing, and it has a question mark.
2. A small cut is not laziness: it lasts longer.
3. An almost right drawing is dangerous in proportion to the price of believing it.
4. When the figure and the system disagree, there are three suspects: the figure, the system and the agreement.
