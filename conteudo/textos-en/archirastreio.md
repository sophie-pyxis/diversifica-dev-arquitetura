# ideia
## A path is a statement about what would happen
"There is a path from Server A to the licence" looks like an observation about a drawing. It interests somebody only because it says something about the world: *if Server A stops, the licence may be late*. The path is the short form. The conditional sentence is the content.

::: definicao A trace of a promise, in this lesson
Three things written down together:
1. the **promise**, with who promises, to whom, what, and by when;
2. the **pieces** it needs, whether people, decisions, information or machines;
3. the **links**, each with its meaning, who confirmed it and when.

The trace is **right** if, for each piece, the answer the drawing gives to the question "what happens if this stops?" is the one the people at that point would give.
:::

By this definition, a beautiful drawing may be wrong, and a sheet with six lines may be right. It also says how to check: remove a piece on paper and ask someone who works there.

[aula:archimate] dealt with the sentences, one by one. Here the interest is in what is gained and lost when they are chained together. The link between the task and the code, inside a team, is in [aula:rastrearmudanca]; what happens when a requirement changes halfway, in [aula:requisitos].

## "Supports" means at least three things
The Vale do Ipê sheet put every relationship into one word. It was a good decision for a Friday. To use the sheet again, separate the meanings:

- **Needs.** Without the Single Register, the address look-up does not happen.
- **Is helped by.** Without the text message, the inspection happens all the same, with more people out when the inspector calls.
- **Can use instead.** Server C covers for A.

Three equal arrows on paper, three different answers when the piece stops: *stops*, *gets worse*, *carries on*. Most mistakes in reading a trace are born here, and the "Watch it unfold" section shows the size of the difference with the council's numbers.

## The promise has small print too
"Licence in 2 days" fits on a poster. A trace needs more. Two days counted from when? Working days? For every request or for the low-risk ones? What counts as an answer: a "yes", a "no", a "document missing"?

In Brazil, many of these questions have an address in the law. Law 13.460, of 2017, tells public bodies to publish a **Service Charter**. For each service, it has to give, among other things, the documents required, the **main stages** of the processing and the expected **maximum time** [@lei13460, art. 7, § 2]. Read that again. The law asks for the promise and the skeleton of the trace on the same sheet. Someone who works in a public body may already have half the job done and published, under another name.

The deadline may carry another weight. Decree 10.178, of 2019, deals with authorising economic activities in the federal government: once the time has run out with no conclusive answer, the request is approved by silence, with exceptions [@dec10178, art. 10]. The clock starts when all the necessary elements have been presented [@dec10178, art. 12]. For municipalities, the rule holds only under certain conditions, such as the municipality itself choosing to be bound by it [@dec10178, art. 1, § 1]. If Vale do Ipê has done so, a stopped piece does not delay the licence: it **grants** it without Ivone having looked. The promise breaks on the other side. Whether the rule applies is for the council's legal department to say. Architecture's part is to ask before drawing.

## Where the idea of linking the goal to the machine came from
The ArchiMate language was born describing products, services, processes and applications. The **why** stayed outside. In 2009, Dick Quartel, Wilco Engelsman and colleagues proposed a language for goals and requirements, aligned with it, arguing that there was little support for recording the motivation behind an architecture [@quartel2009]. The goal boxes that now sit at the top of the board come from that line of work.

Adina Aldea and colleagues took the idea into planning: from the goal to the capability, from the capability to the pieces that realise it, from the pieces to the projects. The authors themselves warn that the proposal needed more validation [@aldea2015, p. 358]. Fotis Kitsios and colleagues modelled the strategy of a small company and concluded that the drawing helped its managers to decide. The material came from interviews with the company's chief executive, and the article admits that the other layers were not drawn [@kitsios2022]. These are demonstrations that it can be done. Neither of them measures whether those who did it decided better than those who did not.

There is an older gap, at the other end. Julia Mucha and colleagues reviewed 77 articles on the link between a requirement and its **origin**: the conversation, the minutes, the law. That half has been studied much less than the one that runs from the requirement to the code [@mucha2024]. For the council, the origin is the question: who promised two days, at which meeting, and looking at which number? Without that, nobody knows whether the promise may change.

## A trace is an argument, and arguments have two kinds of step
Another community has worked for decades with chains that climb to a statement: the people who have to convince a regulator that an aircraft or a pacemaker is safe. They call the document an *assurance case*. At the top, the claim. At the bottom, the evidence. In the middle, the steps.

John Rushby, of SRI International, makes a distinction that serves the council's sheet entirely. There are **evidential** steps, which link an idea to something observed in the world, and which are weighed: is the evidence good enough? And there are **reasoning** steps, which link statements to another statement, and which are checked by logic: if all those below are true, does the one above **have** to be? [@rushby2015, p. 7]

Look at the sheet through those glasses. "The Single Register runs on Server A" is evidence: somebody went to see. "If the address and the inspection are ready, the assessment happens in five hours" is reasoning, and it has a hole: what if Ivone is on holiday? The ordinary trace draws both kinds with the same arrow. The result: people argue about whether it really is that server, which takes a minute to settle, and nobody argues about whether the pieces below are **enough**.

From this comes the best question for a review, and it fits any point where arrows meet: *"suppose everything underneath has worked. What could still prevent what is on top?"*. Each answer is a missing piece.

Rushby also recalls why this needs people from outside: we tend to look for whatever confirms our idea, and the best counterweight he knows is to submit the argument to several readers with different points of view [@rushby2015, p. 7]. The person who drew the sheet is the last one who will find what it lacks.

## What belongs to the neighbours
| Question | Lesson |
|---|---|
| Which gaps between today and the goal deserve money? | [aula:lacuna] |
| How do you open a number into parts that add up? | [aula:arvore] |
| Who is waiting for whom, without having agreed it? | [aula:dependencia] |
| How does a failure spread and feed itself? | [aula:cascata] |
| How long can the organisation go without each thing? | [aula:bia] |

This lesson keeps one promise and the path to it: what the arrows allow us to conclude, how strongly, and what happens when somebody notices that an arrow is worth money.

# imagine
## The electric wire is right about the path and misleads about certainty
**Where the image is right.** The same wire answers two questions. From the bulb to the breaker: *why did it go out?* From the breaker to the bulb: *what will I put out if I switch this off?* They are different investigations of the same drawing, and almost every useful trace serves both.

**Where it misleads.** Electricity does not lie. If the bulb lights, the wire is whole. In an organisation, the light sometimes comes on because somebody ran in with a candle. The licence goes out on time, and nobody notices that Ivone called the registry office on her own initiative. The good result does not prove that the path on paper worked.

**What it hides.** The neighbour's fridge is on the same line, and the neighbour does not know. Whoever switches off the breaker does not tell her, because they cannot see her. In every trace there is somebody who depends on the point and took no part in the drawing. The cheapest question in this lesson is: **who would notice this missing before we did?**

And the house has one more secret: behind the wall, two circuits that look separate run through the same pipe. The exercise about the reserve, in the first pass, had two servers that covered for each other. If both are in the same pipe, the cover is a drawing.

# preveja
## "Each step is reliable, so the path is reliable"
Ask five people whether their part works. All will say yes, and rightly: each gets it right 95 times in 100. The whole path gets it right $0.95^5 \approx 77$ in 100. With twenty steps, 36.

Jeffrey Pressman and Aaron Wildavsky became known for using this sum to explain why government programmes with everyone's support never left the page. The idea became a classic and drew two replies that are worth more than the sum.

Elinor Bowen showed that the model changes when other rules of probability are allowed in: trying again, gathering several approvals into one package, using the fact that one yes pulls the next. With those, the chance of success rises a good deal [@bowen1982]. Ernest Alexander was harsher. The "proof" depends on the assumptions chosen, there was no empirical basis for the probabilities used, and the model describes one special kind of process [@alexander1989]. We read both abstracts, and not the original book.

The lesson is better with all three voices. Multiplying shows that good steps can make a bad path. It does not say that your path is bad. For that, you have to know which steps are tried again, which fail together and which have somebody watching.

## "The closer to the goal, the more important"
Assess request is one step from the promise; Server A is four. Intuition says to protect what is close. But distance is a property of the **drawing**. If somebody divides "Look up address" into three boxes, the server ends up six steps away, and nothing has changed at the council.

What gives weight to a piece is something else: what happens when it disappears, how often it disappears and how long it takes to return. The first pass used "four steps" to convince Otília, and it worked, because the contrast was between four and none. Between four and two, the number of steps decides nothing.

## "If the average fits the deadline, the promise fits"
The averages of the steps add up to 14.5 working hours. The deadline is 16. It looks like room to spare. The "Watch it unfold" section shows that, with these same steps, one request in every four is late.

## "Whatever has no path to the goal can be cut"
This is the most dangerous prediction, because the drawing seems to prove it. The absence of a path has three explanations: the piece can be dispensed with; the link exists and nobody wrote it down; or the piece serves a promise that is not on the sheet. The sheet covers only three of the council's promises. The scene in "Your turn" begins when somebody forgets this with the budget in their hand.

# rodar
## The same drawing gives five critical points or one
Go back to the six lines of the sheet. Remove one piece at a time and ask whether the licence still goes out in two days. The answer depends on how you read the meeting of two arrows at "Assess request".

| Piece removed | If the assessment needs the address **and** the inspection | If one **or** the other is enough |
|---|---|---|
| Server A | stops | carries on |
| Single Register | stops | carries on |
| Look up address | stops | carries on |
| Inspection queue | stops | carries on |
| Assess request | stops | stops |
| **single points** | **5** | **1** |

Five or one, with the same boxes and the same arrows. Ivone had said that she needs both things; so the first column is the right one. The drawing did not know. If the sheet does not record her sentence, six months from now somebody will read the second.

::: teorema What "there is a path" guarantees, and what it does not
In a drawing with no circles, call *base* the pieces at which nothing arrives. A piece works if it has not been removed and if those that arrive at it satisfy its rule: **all** work, under the "and" rule, or **some** one works, under the "or" rule.

1. If every rule is "and", every piece with a path to the promise is a single point: removing it brings down the promise.
2. If every rule is "or", a piece is a single point if, and only if, **every** path from the base to the promise goes through it.
:::
::: demonstracao
**1.** Remove piece $x$ and follow a path from it to the promise. The next piece has $x$ among those that arrive at it, and its rule asks for all of them; so it does not work. The one after falls for the same reason. Step by step, the fall reaches the promise.

**2.** With "or", a piece outside the base works exactly when some one of those arriving at it works. Going down one at a time, this happens exactly when there is a path from some piece of the base to it with only pieces that are present. Removing $x$ brings down the promise when no path without $x$ is left, that is, when all of them went through $x$.
:::

The first pass, in the exercise about the reserve, taught you to cover a piece with your finger and look for a path. The theorem says when that gesture is valid: it answers the "or" reading. Under the "and" reading, the gesture finds paths that are good for nothing. **Before the finger, write an "and" or an "or" beside each meeting of arrows.** There are few of them. On the council's sheet, there is only one.

```svg alt="Two identical drawings with the Address box crossed out: on the left the arrows meet in AND, and the licence stops; on the right they meet in OR, and the licence carries on" legenda="Compare only the circle. It is the sentence Ivone said at the meeting and the sheet did not keep."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="10" y="14" width="180" height="40" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="100.0" y="39.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Licence: stops</text><path d="M100 76L100.0 63.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M100 54L105.0 63.0L95.0 63.0z" fill="#a9bdd3"/><rect x="10" y="78" width="180" height="40" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="100.0" y="103.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Assess request</text><circle cx="100" cy="140" r="19" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="100" y="145" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">AND</text><path d="M54 176L80.3 159.7" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M88 155L83.0 164.0L77.7 155.5z" fill="#a9bdd3"/><path d="M146 176L119.7 159.7" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M112 155L122.3 155.5L117.0 164.0z" fill="#a9bdd3"/><rect x="8" y="178" width="90" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="53.0" y="206.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Address</text><rect x="104" y="178" width="90" height="46" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="149.0" y="206.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Inspection</text><path d="M36 188l34 26M70 188l-34 26" stroke="#fb8b8b" stroke-width="3" opacity=".8"/><rect x="210" y="14" width="180" height="40" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="300.0" y="39.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Licence: carries on</text><path d="M300 76L300.0 63.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M300 54L305.0 63.0L295.0 63.0z" fill="#a9bdd3"/><rect x="210" y="78" width="180" height="40" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="300.0" y="103.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Assess request</text><circle cx="300" cy="140" r="19" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="300" y="145" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">OR</text><path d="M254 176L280.3 159.7" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M288 155L283.0 164.0L277.7 155.5z" fill="#a9bdd3"/><path d="M346 176L319.7 159.7" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M312 155L322.3 155.5L317.0 164.0z" fill="#a9bdd3"/><rect x="208" y="178" width="90" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="253.0" y="206.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Address</text><rect x="304" y="178" width="90" height="46" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="349.0" y="206.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Inspection</text><path d="M236 188l34 26M270 188l-34 26" stroke="#fb8b8b" stroke-width="3" opacity=".8"/><path d="M200 12V228" stroke="#475569" stroke-width="2"/><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">the same boxes, without the address</text></svg>
```

## The smallest damages that bring the promise down
With the reserve installed, the list of single points shrinks, and becomes incomplete: it does not say that A and C may fall together. Safety engineers solve this with a different question. Instead of "which piece brings it down?", they ask: **"which sets of pieces bring it down, with none to spare?"**. Enno Ruijters and Mariëlle Stoelinga, in a review of more than 150 articles on fault trees, call these sets *minimal cut sets*: take any element out of one of them, and what remains no longer brings the system down. A set with few elements points to a weakness [@ruijters2015, p. 6].

For the council with a reserve, there are five minimal cut sets:

$$ \{\text{Register}\},\ \{\text{Look-up}\},\ \{\text{Queue}\},\ \{\text{Assessment}\},\ \{\text{A}, \text{C}\} $$

Read the list as a portrait. Four cut sets of size one: buying Server C left four single points untouched. Two of them are people, the queue and the assessment. The money went to the only place that already appeared in an equipment report.

## How much is it worth to work on each piece?
Suppose each piece fails to do its part in a small fraction of the requests. The numbers are invented, and the failures, independent.

| Piece | Delivers | The whole promise, if this piece **never** failed | Gain |
|---|---|---|---|
| Server A | 98% | 90.3% | 1.8 points |
| Single Register | 99% | 89.4% | 0.9 |
| Look up address | 99% | 89.4% | 0.9 |
| Inspection queue | 95% | 93.2% | **4.7** |
| Assess request | 97% | 91.2% | 2.7 |
| **as it is today** | | **88.5%** | |

The 88.5% is the product of the five fractions: $0.98 \times 0.99 \times 0.99 \times 0.95 \times 0.97$. The right-hand column shows the ceiling of what can be gained in each place. A perfect server, never failing until the end of time, would bring less than two points. The queue, almost five.

This does not contradict the decision in the first pass. Friday's question was **which server to watch on Saturday**, and the answer was A. The question now is where to invest the year, and the answer is the queue. The same trace serves both, and whoever carries the first answer to the second question buys the wrong equipment.

::: limite What this table supposes
Independent failures, and a stable fraction. It also supposes that somebody measured. In most organisations, the numbers for the machines exist and those for the inspection queue do not. The table tends to pull the money towards wherever there is a measurement. If you have to guess the queue, guess aloud, with a range, and see whether the order changes.
:::

## From the bottom up: who should know before you switch it off
Going down from the promise answers "what do we depend on?". Going up from a piece answers another question, which always arrives in a hurry: "I am going to switch this off; whom do I tell?". The sheet gives both lists, and they are not the same size.

| Piece that will stop | Who is above it | Who feels it first |
|---|---|---|
| Server A | register, look-up, assessment, licence | Ivone, at the first look-up |
| Single Register | look-up, assessment, licence | Ivone |
| Inspection queue | assessment, licence | the shopkeeper waiting for the visit |
| Server B | portal | people who read the news, and Otília |

The last column does not come out of the drawing. Somebody has to ask. It changes the warning: telling "everybody above" produces a message nobody reads; telling whoever feels it **first** produces a conversation. And the person who feels it first tends to be the one who best knows how to work around the loss. Ivone can bring Monday's look-ups forward to Friday. No server would do that for her.

Notice what going up from Server A leaves out. The Single Register may also serve the health centre and the school. The sheet has only the licence, and so the list says "licence". Before switching off a piece at the base, the question "who else uses it?" cannot be answered by a trace of three promises. That is what the inventory in [aula:catalogos] is for, or a message to the whole organisation.

## Two days, added by the average and by reality
A path also spends time. Suppose three stages, in working hours, with invented chances.

| Stage | Usually takes | Sometimes | Rarely | Average |
|---|---|---|---|---|
| waiting for the inspection | 6 h (70%) | 10 h (20%) | 20 h (10%) | 8.2 h |
| assessing | 3 h (60%) | 6 h (30%) | 9 h (10%) | 4.5 h |
| checking the address | 1 h (80%) | 5 h (20%) | | 1.8 h |
| **total** | | | | **14.5 h** |

The deadline is 16 working hours. The average fits, with an hour and a half to spare. Now combine all the possibilities, one stage after another: the total is within 16 hours in **74%** of the cases. One request in four breaks the promise.

The average is not wrong. It answers another question. Whoever promises "in 2 days" is held to it on **each** request, and not on the average request. Two practical consequences. An honest promise carries the fraction: "in 2 days, for 9 requests in every 10". And the trace of the deadline needs one more column: how much time each piece may spend. If the inspection has 10 hours, the assessment 5 and the address 1, the sum is 16, and each team knows when it is eating into another's time.

## Following the arrows without looking at the head
A tool from 2026 keeps ArchiMate models in text files and answers "what does this change affect?". Vahid Tavakkoli and colleagues describe frankly how it does so: it starts from the changed piece and gathers everything that is linked, **in both directions**, whatever the relationship. The authors themselves name, as future work, respecting direction, filtering by type of relationship and limiting the distance [@tavakkoli2026, p. 12].

Apply that to the sheet with the "same room" line. A change to Server B, following only "supports" and in the direction of the arrow, affects one thing: the portal. In both directions and with any relationship, it affects **everything**: the room links B to A, and A links to the rest. Both answers are right for different questions. The second says "what B has anything to do with". The first says "what may stop".

The tool got right the ten scenarios of the test in which it was compared with another program that did the same search [@tavakkoli2026, p. 1]. The success proves that it does what it set out to do. Whether what it set out to do is what you need, only you know. Before trusting an "impact analysis" button, ask three questions: does it respect the arrow? Which relationships does it follow? Does it treat "and" and "or" differently?

# linhas
## Line 1: from server to register, the link most often recorded and least discussed
"The server supports the register." This is the line that tools fill in on their own, because there is a record of which program runs on which machine. So it tends to be the most accurate in the trace, and the one that creates the most undeserved confidence in the rest. A map with 200 machine links and three of human work looks 99% complete. The three that matter for the deadline were the ones nobody discovered automatically.

It is worth asking this line what it does not say: *if the server comes back, does the register come back on its own?* In the second option of the decision in the first pass, A restarted on Saturday and nobody checked. The "supports" link speaks of the fall. The return is another link, with another person.

## Line 2: what the register offers is not the register
"The register supports the look-up." The box "Look up address" exists to separate what is used from whoever supplies it. If tomorrow the address comes from another database, Ivone's assessment does not change, as long as the answer comes in the same format and in the same time. Changing the piece underneath without touching the one above is what that extra box buys.

The division has a practical use in a crisis. When the register goes down, the question stops being "when will it be back?" and becomes "in what other way can I get **the address**?". A tax bill in the shopkeeper's hand may be enough. Whoever drew only the system looks for the system. Whoever drew the service looks for the service.

## Line 3: the crossing into people's work
"The look-up supports the assessment." This is where most traces made by technology departments end, one step before what matters. Line 3 demands a conversation with the person who assesses, and the conversation brings surprises: does Ivone check the address on **every** request, or only on those from new streets? If it is one in ten, the link is still true and weighs a tenth.

Record the frequency beside the arrow. "On every request", "one in ten", "only in December". With it, the weekend's question gets a better answer than yes or no: *if A is out on Monday, about four requests will be late*.

## Line 4: people are single points too
"The inspection queue also supports the assessment." Jurema almost rubbed that line out. Rubbing it out is the most expensive mistake in tracing, and the most understandable: nobody wants to turn a colleague into a box.

There is a respectful way. The box is the **role**, and the question is about the work, and not about performance: "how many inspections fit in a week?" and "who does it when somebody is on holiday?". The person's name does not go in. What goes in is the fact, if it is one, that only one person can do that. The fact protects whoever carries it: it shows those who direct that the lack of cover is a choice of the organisation, and not a detail of somebody's diary.

## Line 5: the last step is a decision
"The assessment supports the promise." Between the assessment and the licence there is a "yes" that somebody signs. If the person who signs comes to the town hall on Tuesdays and Thursdays, a request ready on Tuesday afternoon waits two days standing still, and no piece has failed.

Decision steps tend to be missing because they have no system and no visible queue, and sometimes because they have seniority. Look for them with a question: *between the finished work and the person being told, who has to say yes, and when is that person there?*

## Line 6: the absence of a path needs a signature
"Server B supports the portal." The first pass called the absence of a path an answer. It becomes an answer only when somebody looked. A missing link may mean *we asked and there is none*, or *we did not ask*. On paper, both appear as nothing.

Write the nothing down. "Portal to licence: no link. Ivone and Otília asked, 6 March." A line like that looks like red tape on the day. It is what lets you know, in August, whether the portal has started to receive requests or whether it always did and nobody said.

## The complete link fits in seven fields
| Field | Example for line 3 |
|---|---|
| From | Look up address |
| To | Assess request |
| Meaning | needs |
| Meeting | "and", with the inspection queue |
| Frequency | one request in ten |
| If it stops | manual request, with a tax bill, one more day |
| Confirmed by, on | licence assessment, 6 March |

The sixth field is what turns a drawing into a plan. "If it stops" asks for what happens **and** what is done. When the answer is "we do not know", the trace has already paid for itself: you have found the next rehearsal.

Are seven fields on every link a lot? For the whole council, they would be unworkable. For three promises, with about five links each, they are fifteen cards. That is why the decision in the first pass, to trace only the public promises, comes **before** the card.

## How far down to go
Server A depends on electricity. The electricity, on a supplier. The supplier, on rain. The trace can go down for ever, and the sheet cannot. Three criteria for stopping, and the first to appear wins:

1. **Nobody in the room can act from there down.** The council does not change the rain. It may have a generator, and then the piece is "power in the building", with the generator beside it and an "or".
2. **There is a promise by somebody outside.** If the provider promises to reconnect within four hours, stop there and write down the promise. Their sheet is their problem, until the first time they break it.
3. **The answer would not change the decision.** To choose which server to watch on Saturday, four steps were enough. Knowing the make of the disk would not move anyone.

The wrong criterion, and the one most used, is to stop where the systems the team knows run out. It leaves out precisely the borders, which is where the bakery in the next part lost its Friday.

## The test the past offers for free
There is a way to assess the trace without waiting for the next scare. Take the last twelve incidents that delayed the promise and try to follow each one on the sheet **as it was before the incident**. Note four things:

| The incident | What to do with the sheet |
|---|---|
| followed a path that was drawn | nothing; it foresaw it |
| went through a piece that is missing | add the piece and ask whom else it affects |
| went through pieces that exist, with no link between them | add the link, confirmed by whoever suffered |
| brought down two things that covered for each other | look for what they have in common |

The first row divided by the total is a mark for the sheet. With seven in twelve, it explains 58% of what happened. The margin is wide with so few cases: the same sheet could score anything between 30% and 85% in another year. Do not use the mark to compare teams. Use the list of what was missing.

The test has a blind spot. It only knows what has **already** failed. The reserve that was never used, the person who was never ill and the contract that runs out in September do not appear in twelve incidents. For those, there is only the question "suppose everything underneath has worked".

## The return has its own path, and it is slower
So far the whole trace has spoken of the fall. The return follows the same arrows in another order, and spends time on each. If Server A takes 1 hour to restart, the register can only begin afterwards, and takes 2 to check its data, and the look-up another half hour to be tested. That is 3 and a half hours in a row, because each step needs the one before.

The inspection, which had also stopped for lack of its booking system, comes back in 2 hours **at the same time**. At the "and" meeting, the assessment waits for the slowest: 3 and a half hours, and not 5 and a half. In a row, you add; side by side, the largest counts. Whoever adds everything frightens the directors for no reason. Whoever looks only at the server promises 1 hour and delivers in 3 and a half.

And the licence? Requests arrived during the stoppage. When everything returns, there is a queue to empty, and the 16-hour promise was already counting for each one. The service is "up" at 11:30, and the morning's requests are still late on Wednesday. So the question "when will it be back?" has two answers, and it is best to give both: when the piece works again, and when the **promise** is being kept again. [aula:littleproc] teaches how to work out the second.

Whoever writes on the card only what happens when the piece stops discovers the order of the return on the worst possible day. Add one line to the field "if it stops": *what has to be standing first, and who checks*.

## Two reserves in the same room
The "same room" line was moved off the licence's path, rightly, and kept for another question. It returns now.

Server C was bought to cover for A. Suppose each one fails on 2% of days. If the failures are independent, both go down on the same day on $0.02 \times 0.02 = 0.04\%$ of days: one every seven years. That is the number on the purchase request.

Now put the two in the same room, with the same socket and the same cooling, and suppose the room fails on 0.5% of days. The chance of having neither becomes

$$ 0.005 + 0.995 \times 0.0004 \approx 0.54\% $$

More than thirteen times the figure on the purchase request, or about two days a year.

::: teorema A common cause sets a floor
If two pieces that cover for each other share something that fails with chance $c$, the chance of losing both is at least $c$, however good they are.
:::
::: demonstracao
When the shared part fails, both go down. So the event "both out" contains the event "the common part failed", and the chance of a set is never smaller than that of a piece of it.
:::

Replacing the servers with others ten times better does not move the 0.5% floor. Moving one of them to another room does. The review by Ruijters and Stoelinga gives the equivalent example of the part and its spare made by the same manufacturer, with the same defect, and observes that these common causes are often **not in the tree** [@ruijters2015, p. 8]. They are precisely the lines that somebody took off the drawing for not meaning "supports".

The room is not the only shared pipe. Look as well for: the same access account, the same contract, the same person who knows how to restart, the same update applied to both on the same night. The last case is the most frequent in systems that were duplicated with care.

```svg alt="Servers A and C support the Single Register and sit inside the same dashed outline, the room; below, the chance of losing both: 0.04% on the purchase request and 0.54% with the room in the sum" legenda="The arrows show the reserve. The outline shows what it does not cover. Invented numbers."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="120" y="12" width="160" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="39.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Single Register</text><path d="M110 96L153.0 61.6" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M160 56L156.1 65.5L149.8 57.7z" fill="#a9bdd3"/><path d="M290 96L247.0 61.6" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M240 56L250.2 57.7L243.9 65.5z" fill="#a9bdd3"/><rect x="20" y="78" width="360" height="136" rx="14" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="8 6"/><rect x="44" y="98" width="132" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="110.0" y="121.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Server A</text><text x="110.0" y="141.0" font-size="15" text-anchor="middle" fill="#b9c5d2">fails 2%</text><rect x="224" y="98" width="132" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="290.0" y="121.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Server C</text><text x="290.0" y="141.0" font-size="15" text-anchor="middle" fill="#b9c5d2">fails 2%</text><text x="200" y="130" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">or</text><text x="200" y="184" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">same room, fails 0.5%</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#b9c5d2">same socket, same cooling</text><text x="20" y="242" font-size="15" text-anchor="start" fill="#a9b7c6">on the purchase request</text><text x="380" y="242" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">0.04%</text><text x="20" y="266" font-size="15" text-anchor="start" fill="#a9b7c6">with the room in the sum</text><text x="380" y="266" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">0.54%</text></svg>
```

## What estimates can be made with a trace and half a week?
An honest doubt: can one go from the drawing to the number without turning it into a research project? Per Närman and colleagues tested a method that combines a fault tree and ArchiMate elements, with data collected in interviews, at banks and energy companies. In the five cases with reliable records to compare, the estimate of downtime per year was within eight hours of the real value, and no study took more than twenty hours of work [@narman2012].

They are five cases, chosen because they had good records, and we read the abstract. Eight hours may be a lot or a little, depending on the promise. Even so, it is a good sign for someone with three promises and little time: asking the right people comes close.

At the other end, Hector Florez and colleagues gathered the automated analysis methods published for enterprise models and organised them into sixteen kinds, from performance to cost. One of them is that of our finger: remove an element and list those that would be affected, with the ones in between [@florez2016]. The article itself recalls the condition: the method works only if the model has the information it needs. Almost always, what is missing is not the method.

# quebre
## The operator where everything went through the same place
In the early hours of 8 July 2022, an update to the core of the network of Rogers, one of Canada's largest operators, went wrong and brought down the rest. Mobile phones **and** fixed internet stopped. Outside the company, means of payment, government services and access to the emergency number were out for much of the day [@cbc2022b].

In August, the company told the regulator that it would spend 261 million Canadian dollars to separate the wireless network physically from the wired one [@cbc2022a]. The sentence is a trace read after the fact. To someone who subscribed to both services, one looked like the reserve for the other. Both had the same pipe behind the wall.

Read it from the bottom up. A cashier at a bakery in another city could not take cards that Friday. She is not a customer of the operator. In the bakery's drawing, if there were one, it would say "card machine". In that of the card machine company, "connection". Each drawing would be right up to its own border. What was missing fitted in none of them.

And there is a second lesson in the same letter. Asked about the damage caused to the economy, the company answered that it did not have the data needed to work it out [@cbc2022a]. Whoever is at the bottom of the chain rarely knows what they are holding up. That is why the trace has to begin at the promise, with whoever makes it. From below, the view is short.

::: limite What we did not verify
We used the Canadian press. The independent technical report, commissioned by the regulator, did not open for us to read, and so we state nothing about the chain of decisions inside the company.
:::

## Where tracing is compulsory, it is incomplete too
Somebody may think that the problem is a lack of pressure. Patrick Rempel and colleagues looked at the place with the most pressure: seven safety-critical systems, in sectors where guidelines demand traceability to show that the product may be used. They compared what each guideline asked for with what each project had. **None** of the seven fully met its guideline. Paths were missing, and repeated or contradictory data were left over [@rempel2014].

The sample is small, and we read the abstract. It works as a measure of humility. If projects with audits and legal consequences have holes, the council's will too. The useful question stops being "is it complete?". It becomes "do we know **where** it is not?".

What research says on the other side, that of the benefit, calls for the same caution. A mapping of 63 studies on traceability in software maintenance classified the strength of the evidence. More than half, 57%, rested on demonstrations and small examples. Only 3% came from everyday use in industry [@tian2021, p. 14]. Easing the effort of changes was the benefit most often cited; creating and keeping the links, the main cost [@tian2021, p. 1]. This is software, and not a council. The imbalance is probably similar: many people have shown that it can be done, and few have measured whether it was worth it.

## Fifteen links today, ten of them true next year
A trace goes off without anybody touching it. Suppose that, each month, a link has a 3% chance of ceasing to be true: a supplier changes, or a rule, or a person. The number is invented. After 14 months, the chance of a link still being right is $0.97^{14} \approx 65\%$. Of fifteen, about ten.

The larger problem is in the path. A path of four links is whole only if all four are: $0.65^4 \approx 18\%$. The sheet with two thirds of its lines right has fewer than a fifth of its long paths right. That is why an "almost fully updated" map disappoints so much when it is needed.

The sum suggests where to spend the two hours a month that the first pass set aside. Reviewing a little of everything is the worst use. Check **one** path at a time in full, from the top to the bottom, starting with the promise that hurts most to break. And tie the review to what changes the world: a new contract, a person leaving, a system replaced. [aula:catalogos] works out what to check first in longer lists.

An old link may be worse than none. With no link, somebody asks. With a false link, somebody acts.

## The box that changed size halfway
A trace may have every link and lose the thread. Wilco Engelsman and colleagues observed this when professionals went from a business model to an architecture model: the company, in the first, became its departments, in the second [@engelsman2020, p. 5]. Each drawing made sense. The bridge between the two did not connect the same thing.

At the council, the risk lives in the word "Licence". At the top of the board, it means *all licences*. In Ivone's office, *those that arrive complete*. In the Single Register, *those for properties with a number*. A person may go down from the top to the server, with no mistake at all, and have changed subject twice. The antidote is to read the whole path in a single sentence: "to answer a **complete** request, for a property **with a number**, in two days, Ivone needs...". The adjectives that appear in the sentence are the part of the promise that was left out.

## Targets that go down become something else
Tracing is also done in reverse: the goal at the top is shared out and goes down, and each department receives a piece. It looks like the same path with the arrow turned. It is not.

Gwyn Bevan and Christopher Hood examined the period in which the public health service in England was run by targets with a threat. To govern like that, they write, assumes that the part represents the whole and that problems of measurement and of gaming do not matter. The article puts both assumptions to the test [@bevan2006]. We read the abstract.

If the inspection receives "10 hours" as a target, instead of "the licence goes out in 2 days with the inspection well done", it may meet the part and break the whole: inspection booked, a ten-minute visit, and a restaurant open with its emergency exit locked. A well-read trace prevents this, if whoever receives the piece also receives **the path to the top**. Wendy Boswell calls *line of sight* the understanding a person has of the organisation's objectives and of how they contribute to them. In a field study, that understanding varied among people and was associated with attitudes at work and with people leaving [@boswell2006]. We read only the abstract here too, and association is not cause.

[aula:goodhart] deals with the whole subject. For this lesson, one precaution remains: the same sheet may be a map that a person consults or a leash that somebody pulls. The sheet does not change. What changes is who has it in hand when the reckoning comes.

## Each arrow has an owner, and the path has nobody
Ask at the council who answers for Server A. Jurema. For the Single Register, the Treasury. For the inspection, the Works Department. For the assessment, Ivone. Now ask who answers for the **two days**. Silence, or five voices at once.

This is the commonest defect of promises that cross departments, and it does not show on the sheet, because every box has a name. Each department does its part and the deadline breaks in the gaps: the request was ready at 10:00, the next department only looks at its inbox at 15:00, and nobody did anything wrong. Three crossings like that spend 15 working hours, almost the entire two days, without a single piece having failed.

The temptation is to name a person "owner of the promise" and get on with life. It works if three things come with it. She has to **see** the whole path, with the time at each crossing. She has to be able to **call** the departments to a conversation without asking leave. And she needs somebody above who will **decide** when two departments disagree about whose gap it is. Without the three, what has been created is a person to receive complaints.

An option with less ceremony is to agree the crossings. On each arrow that crosses departments, one sentence from both ends: *"we deliver complete by 11:00; we look at the inbox at 11:30"*. The council has three arrows like that. That makes three sentences, signed by those who carry them out, and not by those who drew them. If one of the departments does not want to sign, the sheet has found the most expensive gap.

## When not to trace
- **Nobody will decide anything with it.** A trace with no question grows old without having been used.
- **The promise changes every month.** Link the pieces to a steadier need, or wait.
- **Everyone who matters fits round a table.** Ten minutes of talk beat the sheet. Take a photo of the board.
- **The path has become evidence against somebody.** If the first question about the sheet is "whose fault is it?", stop and agree what it is for. [aula:rastrearmudanca] shows what happens when the link turns into surveillance.
- **The system learns and changes on its own.** In a service whose parts come and go every hour, a handwritten link is false before lunch. Observe the traffic, and use the sheet only from the service upwards.

# agora
## Fourteen new arrows in one week
**From:** Valdomiro, Treasury. **To:** all departments. **Subject:** Budget, technical criterion.

*"Davi's sheet is excellent and we are going to use it. Contracts with no path to one of the three public promises will be cut by 15%. Anyone who disagrees, show the path by Friday."*

On Monday, the sheet had 11 links. On Friday, it has 25.

Davi reads the new ones. "News portal supports Licence: shopkeepers find information on the portal." "Central Library supports Vaccination: there are posters in the lobby." "Garden maintenance supports Licence: the square in front receives people who are waiting." Benedita, from the library, telephones: "I know what I wrote. In 2019, they cut 15% from those who did not answer". Otília, who changed her vote in the first pass because of the trace, now defends the portal's arrow with the same energy. Nobody drew an arrow for the night cleaning or for the front gate. The teams there are contracted out and did not receive the message.

Davi's instinct is to delete everything. The arrows are poor, and he can explain why. But notice what each person read in the message. The sheet had become the door of the safe, and only those with an arrow get in. **People did not spoil the trace. They answered the question they were asked.**

Valdomiro has a case too. He has to cut 4 million by the end of the month, receives every year forty justifications that say "essential", and saw for the first time a sheet in which the word had a meaning. He wanted to be fair: one criterion for all, in place of whoever shouts loudest. It is the criterion that does not serve. The sheet covers **3 of the 41** promises in the Service Charter. To use it for cutting is to look for the key only under the lamp post.

Hanne Nørreklit and colleagues criticised something similar in strategy maps: the insistence on cause and effect leads those who take part to draw arrows in every direction, arbitrarily [@norreklit2012]. [aula:arvore] discusses that criticism. The scene adds a reason that has nothing to do with method. When the arrow is worth 15%, drawing it is a rational act.

### What Davi can do by Friday night
He puts together a question for each arrow, in three parts: *if this stops tomorrow, is the promise late? By how much? Who, at the place where the delay appears, confirms it?* The third part is the one that makes the difference: the person who confirms the arrow from the portal to the licence is **Ivone**, and not Otília.

**Apply the test and return the sheet clean.** Of the 14, three stand: one of them is the transport for the inspection team, which nobody had remembered. The sheet becomes correct, and the library loses 15% for having been sincere. The trace becomes an instrument for cutting with a good appearance, and Davi, its author.

**Refuse the use.** "The sheet was not made for this." It is true, and it leaves Valdomiro with nothing three days before the deadline. He will cut by the size of the contract, and for the next sheet nobody will answer Davi frankly.

**Apply the test and change the question behind the cut.** Davi brings three lists. *With a path*: what delays one of the three promises, and by how much. *No path, with another promise*: library, portal, gardens, each with the line of the Service Charter it serves. *With nobody to say what it is for*: the only one in which the conversation about cuts may begin. And a sentence he did not want to write: "the sheet does not say which promise is worth more; that is the mayor's decision".

```svg alt="On the left, fourteen new arrows, three of them solid and the rest dashed; on the right, three boxes: three delay the promise, nine serve another and two nobody could say" legenda="The fourteen arrows were born in the same week. The question separates them into three destinations, and only one is a candidate for cutting."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="100" y="24" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">14 new arrows</text><path d="M34 40H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 40l-12-5v10z" fill="#fb8b8b"/><path d="M34 53H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 53l-12-5v10z" fill="#fb8b8b"/><path d="M34 66H156" stroke="#34d399" stroke-width="3.5"/><path d="M168 66l-12-5v10z" fill="#34d399"/><path d="M34 79H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 79l-12-5v10z" fill="#fb8b8b"/><path d="M34 92H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 92l-12-5v10z" fill="#fb8b8b"/><path d="M34 105H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 105l-12-5v10z" fill="#fb8b8b"/><path d="M34 118H156" stroke="#34d399" stroke-width="3.5"/><path d="M168 118l-12-5v10z" fill="#34d399"/><path d="M34 131H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 131l-12-5v10z" fill="#fb8b8b"/><path d="M34 144H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 144l-12-5v10z" fill="#fb8b8b"/><path d="M34 157H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 157l-12-5v10z" fill="#fb8b8b"/><path d="M34 170H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 170l-12-5v10z" fill="#fb8b8b"/><path d="M34 183H156" stroke="#34d399" stroke-width="3.5"/><path d="M168 183l-12-5v10z" fill="#34d399"/><path d="M34 196H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 196l-12-5v10z" fill="#fb8b8b"/><path d="M34 209H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 209l-12-5v10z" fill="#fb8b8b"/><text x="200" y="136" font-size="24" text-anchor="middle" fill="#a9b7c6" font-weight="700">?</text><rect x="222" y="44" width="172" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="308" y="64" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">3</text><text x="308" y="85" font-size="15" text-anchor="middle" fill="#e6edf3">delay the promise</text><rect x="222" y="106" width="172" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="308" y="126" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">9</text><text x="308" y="147" font-size="15" text-anchor="middle" fill="#e6edf3">serve another</text><rect x="222" y="168" width="172" height="50" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="308" y="188" font-size="18" text-anchor="middle" fill="#94a3b8" font-weight="700">2</text><text x="308" y="209" font-size="15" text-anchor="middle" fill="#e6edf3">nobody could say</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">who confirms? whoever feels the loss</text></svg>
```

This lesson takes the third. The price: Davi works the weekend, Valdomiro still has to find part of the 4 million somewhere else, and the decision goes up to somebody who would rather not take it. A risk remains too. "With nobody to say what it is for" punishes those who were not asked. Before handing it in, Davi telephones the front gate and the night cleaning. The front gate receives the documents of shopkeepers who arrive after 5 pm.

::: exercicio The note to Valdomiro
Write, in up to 130 words, the note that goes with the three lists. It has to thank without flattering, say what the sheet can and cannot do, with a number, point to where the cut may begin and ask for a decision. Do not use "alignment", "essential" or "unfortunately".
:::
::: solucao
"Valdomiro, one criterion for all is better than forty letters, and I want it to work. The sheet covers 3 of the 41 promises in the Charter. If we cut by it, the library loses money because we did not look at its promise, and not because it serves nobody.

I have sent three lists. In the first, seven contracts that delay one of the three promises if they stop, with the time for each. In the second, eleven that serve others. In the third, five for which nobody could give a reason: 600,000. I would start there, with a visit first.

That leaves 3.4 million, and the sheet does not help to find it: it is a choice between promises. Can we take the first two lists to the mayor on Wednesday? I need to know by Monday noon."

**Marking, one point each.** Does it recognise what he meant to do? Does it state the limit with a number? Does it give him something he can use today? Does it name the decision that is not technical, and whose it is? Are the deadline and the request clear? Take a point off if the note defends itself more than it helps.
:::

**One step up.** Someone at principal level starts to ask, before publishing any map: *what would somebody with haste and power do with this?* And writes the answer on the sheet itself: "covers 3 of 41; not to be used for cutting". Someone who directs can look at Monday's message. It had fewer than forty words, a deadline and a threat, and it turned 14 honest people into authors of arrows. The 2019 cut, made at the expense of those who did not answer, is what taught them. A technical criterion does not take the politics out of the budget. It changes the place of the dispute: out of the conversation and into the drawing.

## Ninety minutes to trace a promise
1. **10 min. The promise in full.** For whom, what, counted from when, in how many of every ten cases. If there is a service charter, start from it.
2. **25 min. Go down with those who work.** "What do you need for this?" One question, repeated at each point. Stop with each person when they say "below that I do not know", and write down who does.
3. **10 min. "And" or "or".** At each meeting of arrows.
4. **15 min. Remove one piece at a time.** Aloud. Write what stops, what gets worse and what carries on.
5. **10 min. The pipe behind the wall.** What the pieces that cover for each other have in common: room, contract, password, person.
6. **10 min. The clock.** How many hours each piece may spend.
7. **10 min. The borders.** What we did not ask, what this sheet is not for, how long it is valid.

Bring six people at most. One of them has to be whoever hears the complaint when the promise breaks.

## The sheet, filled in
| Item | Vale do Ipê |
|---|---|
| Promise | answer to a complete request for a low-risk licence, in 16 working hours, for 9 in every 10 |
| Today, measured | for 74 in every 100 |
| Single points | register, look-up, inspection queue, assessment, signature |
| Reserves, and what they share | Servers A and C: same room and same restart password |
| Clock | inspection 10 h, assessment 5 h, address 1 h |
| Least certain link | frequency of the address look-up |
| No link, asked | portal, 6 March |
| Not for | choosing what to cut; assessing people |
| Review | at each change of system, and on 6 June |

## What to tell the board, in four sentences
A whole trace on the screen loses the room within a minute. The interview question in the first pass asked for this. A model:

*"We promised licences in two days and keep the promise for 74 in every 100. The largest delay is in the inspection queue, and not in the systems. The second server protects against a rare failure, and it is in the same room as the first. I ask to move one of them to another room, which costs little, and to try a second pair of inspectors for two months."*

One promise, one number, one surprise, one request. The drawing stays in your pocket, for when somebody asks "how do you know?".

## Exercises
::: exercicio 1. Needs, helps or covers?
For a school's lunch, classify each link: (a) the cooker and the preparation of the food; (b) the coloured menu on the noticeboard; (c) the spare gas bottle; (d) the cook; (e) the text message to the supplier, who also takes phone calls.
:::
::: solucao
(a) Needs, unless there is an agreed cold menu; in that case, the cold menu covers for the cooker. (b) Helps. (c) Covers for the bottle in use. (d) Needs, and ask who covers for her. (e) The message helps; **placing the order** with the supplier is what is needed, and message and phone call cover for each other. Case (e) shows that the right box is often the action, and not the means.
:::

::: exercicio 2. Minimal cut sets
Promise P needs X and Y. X can be done by X1 or X2. Y needs Y1 and Y2. X2 and Y1 depend on the same access account, K. List the minimal cut sets, with K among the pieces.
:::
::: solucao
Y1 and Y2 are cut sets of size one. So is K: it brings down Y1, which brings down Y, which brings down P. The pair X1 and X2 is a cut set. X1 with K is not **minimal**, because K alone is already enough. Answer: $\{Y1\}$, $\{Y2\}$, $\{K\}$, $\{X1, X2\}$. Whoever drew it without K would say that there are two single points. There are three, and the third does not appear on the chart of systems.
:::

::: exercicio 3. Where to put the next pound
A path in which everything is needed has three pieces, which deliver 99%, 90% and 97% of the time. (a) How often does the whole deliver? (b) There is money to take **one** piece to 99.9%. Which? (c) And if the second can only reach 92%?
:::
::: solucao
(a) $0.99 \times 0.90 \times 0.97 = 86.4\%$. (b) The second: $0.99 \times 0.999 \times 0.97 = 95.9\%$. The first would give 87.2%, and the third, 89.0%. (c) The second at 92% gives 88.3%, less than the 89.0% of the third taken to 99.9%. The worst point is the best place to invest only when it can improve a good deal. Ask about what is possible, and not only about what is bad.
:::

::: exercicio 4. The floor
Two call centres cover for each other. Each is out for 1% of the hours. They use the same telephone provider, out for 0.3% of the hours. What is the chance that neither answers? How much better is it if each centre falls to 0.1%? And with two independent providers, one for each centre?
:::
::: solucao
With one provider: $0.003 + 0.997 \times 0.01^2 \approx 0.31\%$. With centres ten times better: $0.003 + 0.997 \times 0.001^2 \approx 0.30\%$. Almost nothing. With two providers and the same centres as before, each side fails with chance $1 - 0.99 \times 0.997 \approx 1.3\%$, and both together, about $0.017\%$. Eighteen times better, without touching the centres. It remains to check whether the two providers use the same cable in the street.
:::

::: exercicio 5. Read the silence
A trace shows the "Monthly works report" with no link to any goal. Write three questions, in the order in which you would ask them, and what you would do if nobody answered.
:::
::: solucao
A good order: "who receives it?", "what did that person do the last time they read it?", "is there a law, a contract or a funder that requires it?". Whoever produces it tends to know the first and not the second. If nobody answers, announce that the next one will come out a week late, and wait. It is a cheap test that can be undone. Exception: if the third question is left with no answer, look in the contract first. Some reports are missed only when the auditors arrive.
:::

## A qualifying case: the water that returns within 24 hours
The water company of Cedro Alto, which is fictional, promises to reconnect the supply within 24 hours of payment. A recent incident left 300 homes without water for three days. You are asked for an opinion of two pages. The material:

- **The official trace**, made 14 months ago: Bank reports payment → Billing system clears the debt → Work order → Field crew → Reconnection. Every arrow says "supports". Beside "Field crew", a note: "2 crews, one covers for the other".
- **The record of 12 failures** in the last year: 4 from delays in the bank's report; 3 because the billing system stopped; 5 in which the order went out and nobody came. Of those five, four were on days when a water main burst.
- **What the head of field work, Marluce, says**: "when a main bursts, both crews go. Reconnection waits. It has always been like that, and I warned them".
- **The contract** with the regulator: a fine per home above 24 hours; interruption by emergency is handled apart.
- The directors have already decided to buy a second server for the billing system, for 400,000.

Write: what the official trace hides, how much of the recent history it explains, whether the purchase solves it, what you recommend and what you ask first.

::: solucao
**What it hides.** First, the reserve is false: both crews are called out by the same event, the burst main. It is a common cause, and it is off the drawing. Second, there is a decision with no box: somebody chooses the main over the reconnection. It may be the right choice. It is not written down. Third, "supports" does not say whether there is another way: could the customer's receipt replace the bank's report?

**How much it explains.** Of the 12 failures, 7 are in pieces on the drawing. The last 5 go through "Field crew", which is there, with a note that guarantees the opposite of what happened. To say "the model explains 7 of 12" is defensible; "it explains all 12, and the note is wrong" is too. What does not stand is saying that the model is right.

**The purchase.** The second server deals with at most 3 of the 12 failures. It would not have prevented the incident, if that was on a day with a burst main; it is the first thing to confirm. And nobody has asked why the system stopped: if it was an update, the second would stop along with it.

**Recommendation.** One that can be defended: suspend the purchase for 30 days; agree with a contractor on a crew for days with burst mains; accept the customer's receipt when the bank is late; write down the rule of priority and who applies it. Another: keep the purchase, if the system stopping also affects promises that are not on this sheet, and do the rest all the same.

**Questions first.** Was the day of the incident one with a burst main? How many such days are there in a year? Does the contract count the lack of a crew for reconnection as an emergency? That one is for the lawyers. And to Marluce: whom did you warn, and what did they answer?

**Marking, from 0 to 10.** Identifies the common cause (3). Treats the choice of the main as a decision that needs an owner, without accusing Marluce (2). Shows that the purchase reaches at most 3 of 12 (2). Offers a way round the bank that does not depend on the bank (1). Sets apart what is for the lawyers (1). Notices that Marluce gave warning, and that this too is a missing link: the one from the field to the board (1).
:::

## A study that fits in a semester
**Question.** Among a year's incidents in a public service, what fraction followed a path that was on the trace, and what kind of link was missing in the others?

**Method.** Two services with a written trace and a record of incidents. For each incident, two people, without talking to each other, try to follow the path on the drawing. They classify what was missing: piece, link, wrong "and" or "or", common cause, human decision. They measure the agreement between the two.

**Threats to validity.** Once the end is known, everything seems to have a path: use the trace from **before** the incident, with no touching up. The record of incidents has holes too, and favours whatever brings systems down. Two services illustrate; they do not estimate.

**What would change this lesson.** If common causes are rare and ordinary links are almost always what is missing, the card with seven fields is a luxury, and the effort should go into asking more people.

# lembrar
## What is proved, what was measured and what is a choice
**Proved.** If everything is needed, every point with a path to the promise is a single one; if alternatives are enough, only those on every path are. Whatever two reserves share sets a floor under the chance of losing both.

**Measured, with limits.** In five cases with good records, estimates made by interview and fault tree came close to the real downtime. In seven critical projects, none had the traceability its guideline asked for. In 63 studies, more than half rested on small examples.

**Documented.** A failure in the core of an operator brought down services that looked separate, and physical separation was the remedy announced. Brazilian law asks for the service charter with a time limit and stages.

**Invented for the lesson.** The fractions, the hours, the Vale do Ipê budget and the water case.

**Chosen by this lesson.** The seven fields of a link, the "and" and the "or" beside the arrows, Davi's three lists, the ninety minutes.

**How far we read.** Of the 21 works, 9 were read only in abstract: Quartel and colleagues; Mucha and colleagues; Bowen; Alexander; Närman and colleagues; Rempel and colleagues; Bevan and Hood; Boswell; Nørreklit and colleagues. The others were read in part or in full. The law and the decree, in the updated version of the Brazilian Chamber of Deputies, on 30 December 2026.

## The underlying debate: draw the path or observe the path?
**Those who draw** ask people and write. They capture intention, human work, decisions and reserves that were never used. The drawing starts to age the next day.

**Those who observe** connect the systems' records and let the machine show who talks to whom. It is current, and complete in what it sees. It does not see the inspection, the signature, the room, or the promise.

The two go wrong in different places, and that is what makes them useful together. Compare them once a quarter. A link observed that is not on the sheet is a surprise to investigate. A link on the sheet that was never observed is an unrehearsed reserve, a dead path or work done by people. All three answers matter.

If you can do only one, the choice depends on where the promise usually breaks. At the council, the inspection queue is the largest delay, and no system record would show it.

## Open questions
::: aberto How much is a trace worth that nobody used?
The benefit appears when the question arrives. The cost comes every month. We did not find, in this search, a study that measures both sides in enterprise architecture. The mapping by Tian and colleagues, on software, already recorded the lack of evidence from practice [@tian2021, p. 1]. **How to investigate:** note, for a year, each time the sheet is consulted, the decision it changed and the hours of upkeep. **Threat:** those who agree to take notes already value the sheet.
:::
::: aberto How do you say "and", "or" and "helps" without driving the reader away?
Fault trees have precise symbols for this, and a community trained to read them. The council's sheet has Otília. **How to investigate:** give three groups the same sheet, with symbols, with words and with sentences, and ask "if this stops, what happens?". **Threat:** getting the exercise right does not guarantee getting it right on a Friday in a crisis.
:::
::: aberto Can a criterion that is worth money stay honest?
The scene of the fourteen arrows is invented. The criticism by Nørreklit and colleagues and the study by Bevan and Hood point the same way, in other settings. **How to investigate:** in organisations that use maps in their budget, compare the number of links before and after the use is announced, and how many stand up to the question "who confirms it?". **Threat:** new links may be links that really were missing.
:::

## What would make this lesson change its advice
- If the pieces of your promise change every week, observe instead of drawing, and write down only what the machine does not see.
- If the promise is made by many organisations, a single sheet will have no owner. Agree the border: what each promises to the next, and what it says when it fails.
- If the budget uses the sheet, with or without your consent, treat it as a public document: version, date, limits and who confirmed each line.

## Four sentences to take away
1. A path is a conditional sentence: if this stops, that is late.
2. Write "and" or "or" where the arrows meet. The drawing does not know.
3. Ask what the two reserves have in common.
4. When the arrow is worth money, arrows are born. Ask for confirmation from whoever feels the loss, and not from whoever needs the arrow.
