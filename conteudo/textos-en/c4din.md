# ideia
## The same author recommends one of these views and advises against the other
The two views in this lesson live on the same shelf of C4, the one for views that supplement the main levels. The advice on each is the opposite.

About the **dynamic diagram**, the documentation answers "no" to the question "recommended?". It asks for sparing use, for recurring patterns or for operations with many interactions [@c4dynamic]. About the **deployment diagram**, the answer is "yes", without reservation [@c4deployment].

The difference makes sense once you look at quantity. A system has a few dozen places and hundreds of operations. Drawing every place in an environment is a task that ends. Drawing every operation is a task that never ends, and each drawing ages when a step changes. The reason is this lesson's reading. The documentation gives the advice, not the justification.

Not everyone has agreed with that economy. Philippe Kruchten, who in 1995 proposed describing architecture in four views plus one, said that **scenarios** are useful in all circumstances, and that it is the physical view that can be left out when there is only one processor [@kruchten1995, p. 13]. For him, a few well-chosen scenarios are what stitches the other views together and what first tests whether they work as a whole [@kruchten1995, p. 9].

::: debate Is a scenario the glue or the ornament?
Kruchten was writing about telephony and air traffic control systems, in which order and time are the product. C4 was born for teams that drew almost nothing, and for whom each extra figure was another chance to give up. Both positions fit in one rule: choose **three to five** operations which, if they fail, stop the business or confuse the customer, and draw only those. The range is this lesson's suggestion.
:::

## In 1995, a phone lifted off its hook already had numbered arrows
Both views are older than C4, and Kruchten's article has examples that still teach. The dynamic case is a local call. Someone called Joe lifts the phone; the controller notices and tells the terminal; the terminal orders the dial tone; the digits arrive; when they form a valid number, a conversation opens. The messages are numbered between the objects [@kruchten1995, p. 9-10]. It is a complete dynamic diagram, and it starts with the person.

The physical case is even better. The same telephony software appears on **two** maps: a small exchange, where nearly everything lives on the same computer, and a large one, with separate processors and backup nodes [@kruchten1995, p. 8-9]. Kruchten expected several configurations, some for developing and testing, others for each customer, and drew a requirement from that: changing the map should disturb the code as little as possible [@kruchten1995, p. 8].

That sentence explains why deployment deserves its own figure. If each part's place were tied into the code, the container diagram would already say everything. Because the same container may run differently in each environment, the "where" has to live on another sheet.

## Dynamic reuses the boxes and adds the order
A dynamic diagram does not invent parts. It takes boxes that already exist at another level, whether systems, containers or components, and shows how they work together in **one** operation. Its basis is the UML communication diagram, with numbered arrows. The documentation also shows the sequence style, with time running down the page, and says that both carry the same information [@c4dynamic].

The equivalence has a limit, and it is in the UML specification. The communication diagram corresponds to **simple** sequence diagrams, without the features that structure repetition, alternatives and reuse. It also assumes that one message does not overtake another on the way, or that this does not matter [@uml251, p. 599]. On a real network, messages do overtake each other. If your question is about overtaking, the communication style hides the answer.

```svg alt="The same three-step operation in two styles. At the top, three boxes joined by numbered arrows. Below, three columns with descending lines and the same arrows, one under another" legenda="The three arrows are the same. At the top you see who links to whom; below, what comes next."
<svg viewBox="0 0 400 386" font-family="system-ui"><rect width="400" height="386" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">communication: the links stand out</text><rect x="12" y="44" width="104" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="64" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">App</text><rect x="204" y="44" width="64" height="44" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="236" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">API</text><rect x="284" y="122" width="104" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="336" y="150" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Requests</text><path d="M116 58L195.0 58.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M204 58L194.1 53.2L194.1 62.8z" fill="#a9b7c6"/><circle cx="138" cy="58" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="138" y="63" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">1</text><path d="M262 88L302.7 116.8" stroke="#a9b7c6" stroke-width="2.5"/><path d="M310 122L304.7 112.4L299.2 120.2z" fill="#a9b7c6"/><circle cx="282" cy="108" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="282" y="113" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2</text><path d="M204 78L125.0 78.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M116 78L125.9 82.8L125.9 73.2z" fill="#a9b7c6"/><circle cx="184" cy="78" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="184" y="83" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">3</text><path d="M12 184H388" stroke="#334155" stroke-width="1.5"/><text x="200" y="210" font-size="15" text-anchor="middle" fill="#a9b7c6">sequence: time runs down</text><rect x="12" y="224" width="104" height="34" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="64" y="246" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">App</text><path d="M64 258V372" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 5"/><rect x="168" y="224" width="104" height="34" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="220" y="246" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">API</text><path d="M220 258V372" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 5"/><rect x="284" y="224" width="104" height="34" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="336" y="246" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Requests</text><path d="M336 258V372" stroke="#34d399" stroke-width="2" stroke-dasharray="5 5"/><path d="M64 286L211.0 286.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M220 286L210.1 281.2L210.1 290.8z" fill="#a9b7c6"/><circle cx="142" cy="286" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="142" y="291" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">1</text><path d="M220 320L327.0 320.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M336 320L326.1 315.2L326.1 324.8z" fill="#a9b7c6"/><circle cx="278" cy="320" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="278" y="325" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2</text><path d="M220 354L73.0 354.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M64 354L73.9 358.8L73.9 349.2z" fill="#a9b7c6"/><circle cx="142" cy="354" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="142" y="359" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">3</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M64 286H220V320H336M220 354H64"/></circle></svg>
```

The number has a grammar too. In UML, 3.1.3 comes before 3.1.4, inside call 3.1. But 3.1a and 3.1b are **concurrent**: they happen with no agreed order between them [@uml251, p. 600]. Hardly anyone uses the letter, and so many figures claim an order the system does not guarantee. "Watch it unfold" deals with the damage this does.

## The same operation fits at three heights, and only one answers the question
The dynamic diagram has no level of its own. The documentation leaves the choice to you: systems, containers or components [@c4dynamic]. Helena's account opening can be drawn at all three heights.

- **Between systems.** The bank receives the request, consults another company's credit service and answers. It serves the conversation with the supplier or with the legal team: who receives her data, and when?
- **Between containers.** This is the figure in the case: App, API, Requests, Core System. It serves whoever is on call, because each arrow crosses a network and each box can go down on its own.
- **Between components.** Inside the API, who checks the unique code before writing? It serves whoever will change the code. The arrows are calls inside the same process, and their time is nearly always negligible.

The common mistake is to mix heights in one figure, with an arrow going from a whole system to an inner part of another. The reader no longer knows what an arrow costs. A quick test settles it: point at any two arrows and ask whether both can fail for the same reason. If one can be lost on the network and the other is a call inside the program, they are at different heights. The full treatment of this defect is in [aula:diagramaruim].

## Deployment swaps the single box for copies inside places
In the container diagram, the API is one box. In the deployment diagram, there is an **instance** for each copy, inside a **node**. The node is the place where the copy runs: a machine, a virtual machine, a database server, a cloud service. Nodes may contain nodes. Each figure shows a single environment, such as production or testing [@c4deployment].

::: definicao Failure domain
A set of copies expected to fail together, because they share a source of trouble. Machines that use the same power cable or the same network equipment form a domain. The definition follows Google's study of distributed storage [@ford2010, p. 5].
:::

Here is the reading that gives the drawing its value: **each node is a candidate failure domain**. The border of a container box says "this is an application". The border of a node says "this goes down together". The nesting answers the question of reach at several sizes: what stops if the machine goes, the room, the building, the region?

The reading has a trap. Not every failure domain is a place. Two copies in different buildings that receive the same faulty version at ten at night go down together. The drawing of places does not show this, and "Break it on purpose" returns to the matter.

## Sequence, states, time: which figure for which question
We searched the course map for a lesson on sequence or state diagrams and there is **none**. What exists are lessons in which the subject appears along the way. The C4 documentation itself warns that it deals with static structure, and suggests supplementing it with UML state and timing diagrams when needed [@c4faq]. This table serves as a map.

| Question | Figure | Where it continues in the course |
|---|---|---|
| Who talks to whom, and in what order? | Dynamic, in either style | Here |
| What situations can a request be in, and how does it change? | State diagram | [aula:statusopen] |
| What happens if the answer does not arrive? | Dynamic, with the failed step | [aula:falhaparcial] |
| How do you undo steps already taken? | Dynamic, with the compensations | [aula:sagatempo] |
| Does the arrow wait for an answer or only notify? | Arrow convention | [aula:assincc4] |
| What stops together? | Deployment | Here, and [aula:regiao] for the cloud's names |
| What happened to **this** request, yesterday at 14:00? | A recorded trace, not a drawing | [aula:sinais] |

The difference between the first and second lines causes many poor figures. The dynamic diagram tells **one story**: one request, from start to finish. The state diagram tells **every possible story of one object**: pending may become open, refused or expired. If you catch yourself drawing five versions of the same dynamic diagram, one for each ending, the question was about states.

The drawing defects that affect any of these figures have lessons of their own: [aula:diagramaruim], [aula:umponto], [aula:cruzamentos] and [aula:notacao].

# imagine
## The coach's board tells of one move, and the kit room tells of something else
**Where it is right.** The coach does not draw the whole championship. She draws the goal conceded, with three numbers. And she knows the board does not say where the kit bags are. Those are two questions and two figures.

**Where it misleads.** In football there is only one ball. Pass 2 does not begin before pass 1 ends, and the numbering is honest. In a system there are many balls at once. Two steps may happen together, and writing 3 and 4 invents a queue that does not exist.

**What it hides.** The board shows a move that **happened**. Most dynamic diagrams show the **expected** move. The two look alike on paper. A team that investigates a failure with the drawing of the expected move is looking for the mistake in a match that was never played.

# preveja
## Sequence or communication? The experiments disagree, and that is an answer
The argument about the best style eats up meetings. Those who prefer sequence say it shows time. Those who prefer communication say it shows links. It has been tested several times.

Maria Kutar, Carol Britton, Trevor Barker and Jeni Swan, of the University of Hertfordshire, expected an advantage for sequence. They ran three studies with students. In the first, with 124 people and six everyday situations, the average was 3.16 for one type and 3.18 for the other. In the second, without ready-made questions, there was again no difference. In the third, with 133 people and the workings of a lift, nothing once more [@kutar2003, p. 4-5, 10-13]. What made a difference was the situation drawn and the person: those who did well with one type did well with the other [@kutar2003, p. 5, 10].

Chanan Glezer, Mark Last, Efrat Nahmani and Peretz Shoval, of Ben-Gurion University, did find a difference. In a management system, the two tied. In a real-time system for security monitoring, the communication style was better understood: 3.3 against 2.3 right answers out of five questions [@glezer2005, p. 8]. They themselves warn that this contradicts the earlier work of Otero and Dolado, who had found sequence better in real time [@glezer2005, p. 12].

| Study | People | Result |
|---|---|---|
| Kutar and colleagues, studies A and C | 124 and 133 students | No difference |
| Glezer and colleagues, management system | Students, in an exam | No difference |
| Glezer and colleagues, real time | Students, in an exam | Communication better |
| Otero and Dolado, as cited by Glezer | Students | Sequence better in real time |

There is a second finding that deserves more fame than the first. The mark people gave to how clear the diagram was **had no reliable relation** to how much they got right: the correlation was 0.21, not significant [@glezer2005, p. 11]. Asking "was that clear?" in a meeting measures comfort. To measure understanding, ask "what happens after step 3?".

::: limite What these studies do not cover
All used students, small situations and correct drawings. None tested someone investigating a failure at two in the morning. The prudent conclusion is that style weighs little, and that it is worth choosing by what you want to bring out: time, or links.
:::

## People who maintain systems value sequence, and deployment hardly at all
In the survey of 76 maintenance professionals in Brazil, from 2004, the three figures can be compared directly. Among those who knew the Unified Process, the question was how important each document was for understanding a system [@souza2006, p. 39].

| Document | None or little | Some | Very | Answers |
|---|---|---|---|---|
| Sequence diagram | 5 | 30 | 18 | 53 |
| Distribution (deployment) diagram | 20 | 26 | 3 | 49 |
| Collaboration diagram | 20 | 28 | 1 | 49 |

One person in 49 gave top marks to the collaboration diagram, which is the old name of the style adopted by the C4 dynamic diagram. In the experiments it ties or wins. In the preference of working people it loses badly. Habit weighs.

The article calls "distribution" what this lesson reads as deployment. Its position also says something about the period. In 2004, the typical system ran on one or two servers that everybody knew by name. Today the same application may have forty copies in three buildings, and nobody knows them. The question "where does this run?" has become harder, and the author of C4 placed it among the recommended ones. A new survey might give another result. We did not find one in this search.

## Intuition about failures assumes that they have never met
The team in the case counted two copies and felt safe. The mistake has a mathematical form that almost everybody commits: multiplying chances as if failures were independent.

Daniel Ford and colleagues measured what really happens over a year in Google's storage. About 37% of machine outages were part of a **burst**, in which at least two go down less than two minutes apart [@ford2010, p. 5]. In large bursts, of ten machines or more, only 3% had all their victims in different racks [@ford2010, p. 6]. Outages know each other, and they live close together.

The same measurement knocks down another intuition. In one of the installations analysed, most of the time out of service came from **planned** reboots, not from faults [@ford2010, p. 4]. Someone who reads the deployment diagram asking only "what if it breaks?" forgets the more frequent question: "what about when we ourselves switch this box off to update it?".

## "It failed" is read as "it did not happen"
The last prediction that fails is the screen's own. Helena read "error, try again" and concluded that there was no account. The conclusion is reasonable and wrong. The deadline ends the waiting, not the work. The theory of this is in [aula:falhaparcial].

What matters here is what the drawing can do. A dynamic diagram that ends at step 4 tells the bank's story. To tell Helena's, one arrow is missing: the answer that did not arrive. Hardly any figure draws the arrow that does **not** happen. Draw it, dashed and cut, with the sentence the person saw on the screen. It is the most important arrow in the figure.

# rodar
## Bruna did three things on the board, and only one was drawing
Look again at the last step of the case. Bruna wrote the four steps, added up the time beside them and marked 2,000 between 2 and 4. The drawing is what you notice. What changed the conversation was the **mark**: an instant from another clock, placed inside the bank's line.

Every investigation of a failure in a system with more than one part has this structure. There are several clocks, and each person tells the story of their own. The useful figure is the one that puts two of them on the same scale. A dynamic diagram without time shows the order inside the bank and leaves Helena outside.

## To number is to claim an order, and much order is invented
Suppose the bank adds a step: checking the photo of the identity document, which takes 800 ms. The photo does not depend on creating the account, nor does the creation depend on the photo. Both only have to come after "note pending" and before "mark open". Which number does the photo get?

If the figure uses 3 and 4, it claims that one comes before the other. In 1978, Leslie Lamport showed why that claim is stronger than it looks. In a system with several machines, the relation "happened before" is a **partial order**: for some pairs of events there is no answer, because neither influenced the other. He observed that problems often arise because people are not aware of this [@lamport1978, p. 558].

Ivan Beschastnikh and colleagues say the same about system logs: putting everything in a single queue misleads, even with perfect clocks, because it hides that the events could have happened the other way round [@beschastnikh2020, p. 2]. A diagram with 1, 2, 3, 4, 5 is exactly that queue.

::: definicao Order of an operation
A set of steps with a dependency relation: $a \prec b$ when $b$ can start only after $a$ ends. Two steps are **concurrent** when neither $a \prec b$ nor $b \prec a$. A diagram numbered as a queue chooses **one** of the orders compatible with the relation.
:::

The total time changes too. In a queue, you add them all up. With concurrent steps, another rule holds.

::: teorema The operation lasts as long as its longest path
If each step starts as soon as all the steps it depends on have ended, and there is no contention for resources, the total duration is the largest sum of times along a path of dependencies.
:::

::: demonstracao
Let $T(p)$ be the instant at which step $p$, with duration $d(p)$, ends. By hypothesis, $T(p) = d(p) + \max_{a \prec p} T(a)$, with the maximum equal to zero if $p$ depends on nobody. We show that $T(p)$ is the weight $L(p)$ of the heaviest path ending at $p$, by induction on the number of steps preceding $p$. With none, both equal $d(p)$. Otherwise, every path ending at $p$ is $p$ alone or a path ending at some $a \prec p$ followed by $p$. The heaviest weighs $d(p) + \max_a L(a)$, which by the induction hypothesis is $d(p) + \max_a T(a) = T(p)$. The operation ends at the largest $T(p)$.
:::

```python rodar
from functools import cache
from itertools import permutations

ms = {"ask": 100, "note": 50, "create account": 2500, "check photo": 800, "mark open": 50}
after = {
    "ask": [],
    "note": ["ask"],
    "create account": ["note"],
    "check photo": ["note"],
    "mark open": ["create account", "check photo"],
}


@cache
def end(s):
    return ms[s] + max((end(a) for a in after[s]), default=0)


def valid(order):
    return all(order.index(a) < order.index(s) for s in order for a in after[s])


print("one at a time:", sum(ms.values()), "ms")
print("longest path:", max(map(end, ms)), "ms")
print("possible orders:", sum(map(valid, permutations(ms))))
ms["check photo"] = 0
end.cache_clear()
print("instant photo:", max(map(end, ms)), "ms")
```

```svg alt="Bars over time. In red, ask, note, create account and mark open add up to 2,700 ms. In blue, check photo takes 800 ms in parallel and has 1,700 ms of slack. A yellow line marks 2,000 ms, when the screen gives up" legenda="Time in milliseconds, invented. Making the blue bar instant does not move the end of the operation."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="20" y="60" width="13" height="34" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="14" y="50" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">ask and note</text><rect x="33" y="60" width="7" height="34" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="0" y="60" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700"></text><rect x="40" y="60" width="333" height="34" rx="4" fill="#4a2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="172" y="83" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">create account, 2,500</text><rect x="373" y="60" width="7" height="34" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="392" y="50" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">mark open</text><rect x="40" y="122" width="107" height="34" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="40" y="176" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">check photo, 800</text><path d="M147 139H373" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 5"/><text x="215.951" y="132" font-size="15" text-anchor="middle" fill="#6aaeff">slack: 1,700 ms</text><path d="M373 98V152" stroke="#6aaeff" stroke-width="2"/><path d="M287 34V200" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="286.6" y="26" font-size="15" text-anchor="middle" fill="#facc15">the screen gives up: 2,000</text><path d="M20 206H384" stroke="#94a3b8" stroke-width="2"/><text x="24" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="153.3" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">1,000</text><text x="286.6" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">2,000</text><text x="379.91" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">2,700</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#fb8b8b">red: shortening here shortens the total</text></svg>
```

Read the last line of the output. Making the photo check **instant** does not remove a single millisecond from Helena's wait. The photo is not on the longest path. It has 1,700 ms of slack. A team looking at the figure as a queue sees five steps and chooses to speed up the second slowest. It is work thrown away.

The mistake is common in large companies. Zhizhou Zhang and colleagues built a tool at Uber for finding the critical path in traces from about 40,000 entry points. With it they found calls that waited for each other without reason and could run together [@zhang2022, p. 655, 657]. They sum up the rule: to speed up the service, you have to work on what is on the critical path [@zhang2022, p. 658].

::: limite Where the theorem does not hold
Steps that compete for the same processor, the same database or the same connection do not truly run in parallel. Times also vary: Tuesday's longest path may not be Wednesday's. So the figure should say where each time came from, "November median" or "one slow request from 12/11", and never mix the two.
:::

## The times of each step do not add up when they are percentiles
There is a strong temptation when filling in a figure: to take, for each step, the time that 95% of requests respect, and add them up. The result looks like the time that 95% of operations respect. It is not. In general, a sum of percentiles is not the percentile of the sum. The lesson [aula:cauda] proves this and shows the size of the error.

For the figure, the practical rule is short. On the steps, write the time of **one** real request, or the median, and say which. Write the high percentile only on the total, measured from end to end.

## A dynamic diagram written by a regulator
The best Brazilian example we found of an operation described with order and time is not in a software book. It is in the timing manual (Manual de Tempos) for Pix, the instant payment system run by the Central Bank of Brazil. Version 7.0 describes the cycle of a transfer with named instants, illustrates the cycle on a timeline and sets limits for stretches of it.

The total limit is 40 seconds on the main channel. The count begins when the payer's institution receives the order and ends when the money changes account in the Central Bank's system. Past that, the transaction is rejected [@pixtempos, p. 3].

```svg alt="Three columns: payer's side, central bank and payee's side. The order leaves the payer's side at t1, reaches the central bank at t1 prime, goes on at t2 to the payee's side, returns at t3 prime; at t4 the money changes account, at t5a the notice is available and at t6a the person is told" legenda="Time runs down. The prime marks the instant seen from the other side. Drawn for this lesson from the list of instants in the Pix timing manual, version 7.0."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="4" y="12" width="124" height="34" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="66" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">payer's side</text><path d="M66 46V330" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 5"/><rect x="138" y="12" width="124" height="34" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">central bank</text><path d="M200 46V330" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><rect x="272" y="12" width="124" height="34" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="334" y="34" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">payee's side</text><path d="M334 46V330" stroke="#34d399" stroke-width="2" stroke-dasharray="5 5"/><path d="M74 104L183.1 120.6" stroke="#a9b7c6" stroke-width="2.5"/><path d="M192 122L182.9 115.8L181.5 125.2z" fill="#a9b7c6"/><path d="M208 152L317.1 168.6" stroke="#a9b7c6" stroke-width="2.5"/><path d="M326 170L316.9 163.8L315.5 173.2z" fill="#a9b7c6"/><path d="M326 204L216.9 220.6" stroke="#a9b7c6" stroke-width="2.5"/><path d="M208 222L218.5 225.2L217.1 215.8z" fill="#a9b7c6"/><path d="M192 278L82.8 303.9" stroke="#a9b7c6" stroke-width="2.5"/><path d="M74 306L84.7 308.4L82.5 299.1z" fill="#a9b7c6"/><circle cx="66" cy="70" r="6" fill="#6aaeff"/><text x="54" y="75" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t0'</text><circle cx="66" cy="104" r="6" fill="#6aaeff"/><text x="54" y="109" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t1</text><circle cx="200" cy="122" r="6" fill="#facc15"/><text x="212" y="127" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t1'</text><circle cx="200" cy="152" r="6" fill="#facc15"/><text x="188" y="157" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t2</text><circle cx="334" cy="170" r="6" fill="#34d399"/><text x="346" y="175" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t2'</text><circle cx="334" cy="204" r="6" fill="#34d399"/><text x="346" y="209" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t3</text><circle cx="200" cy="222" r="6" fill="#facc15"/><text x="188" y="227" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t3'</text><circle cx="200" cy="250" r="6" fill="#facc15"/><text x="212" y="255" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t4</text><circle cx="200" cy="278" r="6" fill="#facc15"/><text x="212" y="283" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t5a</text><circle cx="66" cy="310" r="6" fill="#6aaeff"/><text x="54" y="315" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t6a</text><text x="200" y="356" font-size="15" text-anchor="middle" fill="#facc15">t4: the money changes account</text><text x="200" y="380" font-size="15" text-anchor="middle" fill="#e6edf3">limit from t0' to t4: 40 seconds</text></svg>
```

| Stretch | What it measures | Half the time, up to | High limit |
|---|---|---|---|
| t0' to t1 | The payer's institution prepares the order | 0.9 s | 1.5 s in 95% |
| t2 to t3' | The payee's institution accepts | 1.4 s | 2.3 s in 95% |
| t0' to t6a | What the person paying waits | 6.0 s | 10.0 s in 99% |

The values are those of version 7.0, read on 29 December 2026 [@pixtempos, p. 10-11]. Four choices in that document hold for any figure.

**Every instant has an owner.** The manual uses t2 for the moment seen by one side and t2' for the same event seen by the other. The difference between the two mixes the message's journey with the disagreement of the clocks [@pixtempos, p. 8].

**Clocks from different houses do not mix.** The text forbids using clocks from different institutions in the same sum, because a small difference would distort the result [@pixtempos, p. 8]. Look at the table: all three stretches begin and end at instants of **one and the same** clock, or at marks recorded by it. It is the regulatory version of Lamport's warning.

**The person's wait is a stretch of its own.** From t0' to t6a, you count what Helena lives through, not what the core system does.

**Half and nearly all are different numbers.** Six and ten seconds live on the same line, and nobody adds up the ones for the stretches to get the total.

## People who investigate air accidents start by setting the clocks
An aircraft carries two recorders: one for cockpit voices and one for flight data. They are independent and often have no common time scale. Before saying that the alarm sounded **before** the pilot's sentence, someone has to align the two. William Tuccio and Harold Townsend describe the method: find events that appear on both recorders, such as the pressing of the microphone button, and use them to fit one scale to the other [@tuccio2012]. The agency that investigates accidents in the United States also uses air traffic control recordings, which carry a time code, to fix the local time of one or more events [@ntsbcvr].

The microphone button is a good idea to take to the on-call desk. In a system, the common event is a message: it leaves one side and arrives at the other. The request's code, recorded by both parts, plays the role of the button. With a handful of messages in each direction, you find out whether the API's clock is ahead of the Core System's, and by roughly how much.

Two precautions come from the same comparison. The alignment needs **several** points in common, because a single one does not show whether one clock also runs faster. And the result should be written with its margin. "The alarm sounded about a second earlier, with half a second of uncertainty" is a forensic sentence. "It sounded at 14:03:07.412" feigns a certainty the method did not give. The theory of setting clocks is in [aula:relogio].

::: experimento Make your timeline with a single request
Choose an operation that led to a complaint in the last month. Find **one** request and note, from the logs, the instant at which each part received it and answered. Beside each instant, write which clock it came from. If two neighbouring instants come from different clocks and the difference is less than a few tenths of a second, write "order unknown" between them. Only then number them. A step that nobody in the room knew about nearly always turns up.
:::

## The team's decision calls for two stories, not one
The team decided to answer "received" after step 2 and let the app check the status. Many people try to draw this by adding arrows to the old figure. It becomes confusing, because there are now **two operations** running in parallel and meeting in a record.

The first story is "ask": Helena taps, the API notes "pending", the screen says "we have it". It takes 150 ms in the case, and it ends. The second is "create", and nobody waits for it: the API picks up the pending request, orders the account to be created, marks it "open". It takes 2,550 ms. A third, very short, repeats: the app asks for the status and receives "pending" or "open".

Draw each one separately and mark the meeting point, which is the record in Requests. The figure becomes honest about what changed: nothing got faster. The same 2,700 ms exist. What changed is **who waits for them**. The new duty also becomes visible. If the second story stops halfway, there is a pending request that nobody is watching. Someone has to look for old pending ones, and that someone is a fourth story, nearly always missing from the drawing and from the system.

## What was left out of the case, and why
The case has four steps in a queue on purpose. A real account opening consults registers, restriction lists and credit systems, and several of those steps run together. If you added it all, Bruna's mark would vanish in the middle. The cut of a dynamic figure is the **question**: the steps without which the question cannot be explained stay in. The rest becomes one box with one time.

# linhas
## Anatomy of a numbered arrow
The sheet in the case is a list of sentences. Each sentence has the parts an arrow needs, and it is worth separating them.

| Part | In step 3 | If it is missing |
|---|---|---|
| Number | 3 | You do not know what came before |
| Who starts | the API | Blame goes to the wrong box |
| Who receives | the Core System | You do not know who is working |
| Verb and subject | orders the account to be created | The arrow becomes "integrates" |
| Does it wait? | it waits | You do not know whether the time counts |
| Time, and its origin | 2,500 ms, invented | The deadline cannot be compared |
| What stays recorded | the account, in the Core System | You do not know what is left if it stops here |

The last three are the ones most often missing from real figures, and the ones that answer questions about failure. The final one deserves a habit: mark on the figure the points at which something **stays recorded**. They are the points of return. If everything stops between steps 2 and 3, there is a "pending" and no account. If it stops between 3 and 4, there is an account and a "pending". The second case is Helena's, and it is the one that demands a check between the two records.

C4 asks for the arrow's description to agree with its direction and to be specific, and recommends stating the technology on links between containers [@c4notation]. The time and the point of return are this lesson's additions.

## An example is not a rule
A dynamic diagram shows that a story **can** happen. Readers usually understand that it **always** happens. The difference seems philosophical until someone programs from the figure.

Werner Damm and David Harel attacked this problem in 2001. They extended a classic language of message charts so that each chart declares whether it is existential, a possible scenario, or universal, a requirement, and so that what is forbidden can be drawn as well [@damm2001].

You do not need their notation to use the idea. Write one of these three sentences in the title:

- **"Example:** opening an account when everything goes well." It shows one path.
- **"Always:** no account is created without a pending record written first." It is a rule, and deserves a test.
- **"Never:** the screen shows an error while the request is in progress." It is a prohibition, and deserves a test too.

The third is the Banco Alameda team's decision, told in one line. Notice that no example proves it. A hundred diagrams of happy stories do not show that the forbidden story does not exist.

::: exemplo The same figure, read in two ways
The figure shows: 1, ask; 2, note; 3, create; 4, mark open.

**Read as an example:** "I have seen this happen". True.

**Read as a rule:** "every request noted ends up open". False: the creation may be refused, and the pending record stays for ever if nobody looks after it.

Whoever wrote the customer service script read it the second way, and that is why Paulo had no answer for Helena.
:::

## The reach of a failure is a sum the drawing lets you do with a finger
The hint in the first pass was to cover a machine with your hand. That has an exact form. A deployment diagram is a **tree of places**, with copies at the leaves. Bringing down a node erases every copy inside it. An operation needs a set $R$ of containers. It survives if each one in $R$ still has at least one copy standing.

::: teorema When an operation withstands the loss of any place at one level
Consider the loss of a single place at level $\ell$ (for example, a room). The operation that needs the containers in $R$ survives **any** loss of that kind if and only if each container in $R$ has copies in at least two different places at level $\ell$. We assume that one standing copy can serve alone.
:::

::: demonstracao
If each container in $R$ has copies in two places at level $\ell$, losing one of them leaves the copy in the other, because different places at the same level have no copies in common. The operation survives. Conversely, if some container $c \in R$ has all its copies inside a single place $x$ at level $\ell$, losing $x$ erases them all. Then $c$ stops, and the operation stops with it.
:::

The "each" is what teams forget. Having two copies of the API in different buildings does not help if Requests lives in only one. The survival of the operation is that of its **worst distributed** container.

The program walks through every place in a deployment. The bank bought a second machine and copied everything onto it, in the same room:

```python rodar
copies = [
    ("API", "site 1/room 1/machine A"),
    ("Requests", "site 1/room 1/machine A"),
    ("API", "site 1/room 1/machine B"),
    ("Requests", "site 1/room 1/machine B"),
    ("Core System", "site 2/room 9/machine Z"),
]
needed = {"API", "Requests", "Core System"}


def places(copies):
    found = set()
    for _, where in copies:
        parts = where.split("/")
        for n in range(1, len(parts) + 1):
            found.add("/".join(parts[:n]))
    return sorted(found)


def brings_down(copies, place):
    alive = {who for who, where in copies if not (where + "/").startswith(place + "/")}
    return sorted(needed - alive)


for place in places(copies):
    missing = brings_down(copies, place)
    print(f"{place:25}", "stops: " + ", ".join(missing) if missing else "carries on")
```

```svg alt="Site 1 contains room 1, which contains machines A and B, each with API and Requests. Site 2 contains machine Z, with the Core System. Machines A and B are green; room 1, site 1, site 2 and machine Z are red" legenda="The second machine turned only the inner borders green. Buying more machines for room 1 changes no red border."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="8" y="10" width="268" height="196" rx="9" fill="#231619" stroke="#fb8b8b" stroke-width="2.5"/><text x="20" y="32" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">site 1</text><rect x="20" y="42" width="244" height="152" rx="9" fill="#2b1a1e" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="32" y="64" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">room 1</text><rect x="30" y="74" width="106" height="108" rx="9" fill="#12241f" stroke="#34d399" stroke-width="2.5"/><text x="83" y="94" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">machine A</text><rect x="40" y="102" width="86" height="30" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="83" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">API</text><rect x="40" y="142" width="86" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="83" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">Requests</text><rect x="148" y="74" width="106" height="108" rx="9" fill="#12241f" stroke="#34d399" stroke-width="2.5"/><text x="201" y="94" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">machine B</text><rect x="158" y="102" width="86" height="30" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="201" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">API</text><rect x="158" y="142" width="86" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="201" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">Requests</text><rect x="286" y="10" width="106" height="196" rx="9" fill="#231619" stroke="#fb8b8b" stroke-width="2.5"/><text x="339" y="32" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">site 2</text><rect x="294" y="74" width="90" height="108" rx="9" fill="#2b1a1e" stroke="#fb8b8b" stroke-width="2.5"/><text x="339" y="94" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">machine Z</text><rect x="302" y="118" width="74" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="339" y="141" font-size="15" text-anchor="middle" fill="#e6edf3">Core</text><rect x="24" y="222" width="18" height="16" rx="3" fill="none" stroke="#34d399" stroke-width="3"/><text x="52" y="235" font-size="15" text-anchor="start" fill="#34d399">lose one of these: carries on</text><rect x="24" y="248" width="18" height="16" rx="3" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="52" y="261" font-size="15" text-anchor="start" fill="#fb8b8b">lose one of these: all stops</text></svg>
```

The second machine dealt with the loss of a machine. It dealt with nothing above that. And the Core System, which belongs to another team, still has a single copy: the whole operation depends on machine Z, which does not even appear in the team's drawings. Include in the diagram, even as a closed box, everything the operation needs.

::: limite Two assumptions hidden in the theorem
"One standing copy can serve alone" is false if each copy already works at 70% of capacity: losing half brings down the rest. And the theorem deals with **one** loss at a time. Places that go down together for some other reason count as one, and that is the subject of a section below. Distributing copies in the best way when places form a tree is a studied problem, with algorithms of its own [@mills2017].
:::

## A standing copy serves only if it has room to spare
The first hidden assumption deserves its own sum, because the drawing can carry it. Suppose $n$ equal copies, each busy for a fraction $\rho$ of its capacity, with the load shared equally. A place holding $k$ of them goes down.

::: teorema The slack that a loss demands
The remaining copies can carry the same load if and only if
$$ \rho \le 1 - \frac{k}{n} $$
:::

::: demonstracao
The total load, measured in full copies, is $n\rho$. After the loss, $n-k$ copies remain, whose total capacity is $n-k$. The load fits when $n\rho \le n-k$, and dividing by $n$ gives the result.
:::

| Drawing | Lost | Highest occupation before the loss |
|---|---|---|
| 2 copies in 2 places | 1 of 2 | 50% |
| 3 copies in 3 places | 1 of 3 | 67% |
| 6 copies in 3 places | 2 of 6 | 67% |
| 6 copies in 2 places | 3 of 6 | 50% |

Compare the third line with the fourth. The number of copies is the same, and what changes the slack is the number of **places**. The sum is an optimistic limit: near 100% occupation, queues grow long before capacity runs out, as [aula:cauda] shows. In practice, write beside each node its occupation at the worst hour. A figure saying "two copies, 70%" tells a very different story from "two copies".

## A small common cause rules the result
Gervásio Teixeira's dissertation, at the Federal University of Pernambuco, gives numbers to play with. He modelled the availability of a Moodle teaching platform. With one server, 99.75%, or 21.89 hours down a year. With everything duplicated, the model reaches 99.9994%, or 0.055 hours, about three minutes [@teixeira2025, p. 80-81].

The leap is huge, and it is good to know where it comes from. The block model used for the duplicated version assumes that the blocks fail independently, as the author himself explains when discussing the technique's limitations [@teixeira2025, p. 54]. You can redo the sum in your head: the chance of one copy being down is 0.0025, and that of both being down, if they have never met, is its square.

Nuclear engineering learned to distrust that square. The oldest and simplest model for this, the **beta factor**, assumes that a fraction $\beta$ of failures comes from a cause that strikes all the copies at once [@nureg5485, p. A-5]. With $U$ for the unavailability of one copy and $n$ copies:

$$ U_n \approx \beta\,U + \big((1-\beta)\,U\big)^n $$

::: teorema Copies have a floor
For every $n$, $U_n > \beta\,U$ when $0 < \beta < 1$ and $U > 0$. Adding copies never takes unavailability below $\beta U$.
:::

::: demonstracao
The second term is a power of a positive number, so it is positive, and $U_n = \beta U + (\text{positive}) > \beta U$. Since $(1-\beta)U < 1$, that term goes to zero as $n$ grows, and $U_n$ approaches $\beta U$ without reaching it.
:::

Applied to the Moodle case, with fractions chosen by this lesson:

```python rodar
down = 1 - 0.997503
print("one copy:", f"{down * 8760:.1f} h a year")
for common in (0, 0.01, 0.05, 0.10):
    line = []
    for copies in (2, 3, 4):
        both = common * down + ((1 - common) * down) ** copies
        line.append(f"{both * 8760 * 60:6.1f}")
    print(f"common cause {common:4.0%}:", *line, "min")
```

```svg alt="Bars of minutes down per year for a common cause of 0, 1, 5 and 10%. With two copies: 3, 16, 69 and 134. With three: 0, 13, 66 and 131" legenda="Compare blue and green within each pair: the third copy hardly helps. Compare the pairs: the common cause rules. The starting point is a server down 21.9 hours a year."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">minutes down per year</text><text x="58" y="66" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">0%</text><rect x="68" y="40" width="7" height="16" rx="2" fill="#6aaeff"/><text x="80.93" y="53" font-size="15" text-anchor="start" fill="#6aaeff">3</text><rect x="68" y="59" width="2" height="16" rx="2" fill="#34d399"/><text x="76" y="72" font-size="15" text-anchor="start" fill="#34d399">0</text><text x="58" y="118" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">1%</text><rect x="68" y="92" width="34" height="16" rx="2" fill="#6aaeff"/><text x="108.23" y="105" font-size="15" text-anchor="start" fill="#6aaeff">16</text><rect x="68" y="111" width="28" height="16" rx="2" fill="#34d399"/><text x="101.51" y="124" font-size="15" text-anchor="start" fill="#34d399">13</text><text x="58" y="170" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">5%</text><rect x="68" y="144" width="144" height="16" rx="2" fill="#6aaeff"/><text x="218.06" y="157" font-size="15" text-anchor="start" fill="#6aaeff">69</text><rect x="68" y="163" width="138" height="16" rx="2" fill="#34d399"/><text x="211.76" y="176" font-size="15" text-anchor="start" fill="#34d399">66</text><text x="58" y="222" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">10%</text><rect x="68" y="196" width="281" height="16" rx="2" fill="#6aaeff"/><text x="355.19" y="209" font-size="15" text-anchor="start" fill="#6aaeff">134</text><rect x="68" y="215" width="276" height="16" rx="2" fill="#34d399"/><text x="349.52" y="228" font-size="15" text-anchor="start" fill="#34d399">131</text><rect x="68" y="256" width="16" height="14" fill="#6aaeff"/><text x="92" y="268" font-size="15" text-anchor="start" fill="#6aaeff">2 copies</text><rect x="196" y="256" width="16" height="14" fill="#34d399"/><text x="220" y="268" font-size="15" text-anchor="start" fill="#34d399">3 copies</text><text x="200" y="294" font-size="15" text-anchor="middle" fill="#a9b7c6">on the left: failures with a common cause</text></svg>
```

With only 5% of common cause, the three minutes become more than an hour. The third and fourth copies change almost nothing. Their money would yield more if spent on separating: another building, another network, another time for updates. That is the question the deployment diagram should provoke: **what do these two copies have in common?**

The United States nuclear commission's guide calls the answers **coupling factors** and organises them in three families: same physical characteristics, same operation and same environment [@nureg5485, p. 18]. Translated to software, on this lesson's account:

| Family | In the power station | In the system |
|---|---|---|
| Physical | Same design, same batch of parts | Same version, same library, same certificate |
| Operation | Same staff, same procedure | Same pipeline, same time, same administrator password |
| Environment | Same room, same humidity | Same building, same network, same cloud account |

Only the third appears by itself in a drawing of places. The first two have to be written, and a note beside the node will do: "same version, released together".

::: limite What not to do with this model
The values of $\beta$ used here are illustrative. The nuclear guide takes its own from decades of records on pumps and generators, and they do not hold for servers. The model also exaggerates when there are more than three or four copies, because it assumes that the common cause brings them all down [@nureg5485, p. A-6]. Use it to compare options, not to promise minutes to a customer.
:::

# quebre
## The drawing said two buildings, and both servers were in the same one
In March 2021, a fire destroyed the SBG2 building of the cloud company OVHcloud in Strasbourg, France. Two cases later tried in Lille show two ways for a deployment diagram to fail. The account comes from the trade press, which summarises the rulings. The company said it would appeal against both [@blocks2023].

**First case: nobody asked where.** A brokerage company paid for a server and for a backup option. The backups were in the same building as the server, and everything was lost. The contract, however, spoke of a backup **physically isolated** from the server, and nowhere said it would be local. The court ordered the supplier to pay 101,102 euros [@blocks2023].

**Second case: the drawing existed and was wrong.** A software company did everything right on paper. It kept production on a server in the SBG1 building and the backup on another, in SBG2. The customer data and the supplier's own diagrams confirmed it. After the fire, it learned that **both** were in SBG2. The supplier argued that the location was not a contractual obligation. The court decided that it was, and the award was 153,837 euros [@blocks2023].

```svg alt="On the left, the drawing: live server in building SBG1 and backup in SBG2, with fire only in SBG2. On the right, what existed: SBG1 empty and both servers in SBG2, on fire" legenda="The same fire, with the same contract. The difference is a piece of information that nobody had tested."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="100" y="26" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">in the drawing</text><text x="300" y="26" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">in the world</text><path d="M200 12V214" stroke="#334155" stroke-width="2"/><rect x="8" y="48" width="88" height="120" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="52" y="72" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">SBG1</text><rect x="14" y="96" width="76" height="42" rx="9" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="52" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">live</text><rect x="104" y="48" width="88" height="120" rx="9" fill="#2b1a1e" stroke="#fb8b8b" stroke-width="2.5"/><text x="148" y="72" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">SBG2</text><rect x="110" y="96" width="76" height="42" rx="9" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="148" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">backup</text><rect x="208" y="48" width="84" height="120" rx="9" fill="#17202c" stroke="#64748b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="250" y="72" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">SBG1</text><text x="250" y="122" font-size="15" text-anchor="middle" fill="#a9b7c6">empty</text><rect x="300" y="48" width="92" height="120" rx="9" fill="#2b1a1e" stroke="#fb8b8b" stroke-width="2.5"/><text x="346" y="72" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">SBG2</text><rect x="306" y="82" width="80" height="36" rx="9" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="346" y="105" font-size="15" text-anchor="middle" fill="#e6edf3">live</text><rect x="306" y="124" width="80" height="36" rx="9" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="346" y="147" font-size="15" text-anchor="middle" fill="#e6edf3">backup</text><path d="M148 172c-14 14 -10 24 0 32c10 -8 14 -18 0 -32z" fill="#fb923c"/><path d="M346 172c-14 14 -10 24 0 32c10 -8 14 -18 0 -32z" fill="#fb923c"/><text x="100" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">fire takes the backup</text><text x="300" y="236" font-size="15" text-anchor="middle" fill="#fb8b8b">fire takes everything</text></svg>
```

The first customer did not have the diagram. The second did, with two separate nodes, and the theorem in the previous part said that losing one building would leave the other standing. The sum was right, and the drawing did not match the world.

One final detail serves as a warning. The second customer's backup server was recovered from the burnt building. When it was switched on again, an automatic clean-up program deleted the data that remained [@blocks2023]. The backup survived the fire and did not survive the routine. The order of the recovery steps deserved a dynamic diagram too.

Three lessons, which are this lesson's reading:

- A node in a deployment diagram is a **claim about a third party**. Note where it came from: contract, screen, written answer, test.
- A backup is an instance too. Draw it, with its place. Many figures show the copies that serve and forget the ones that save.
- The strongest proof is to switch off. A rehearsed return from the backup, somewhere else, is worth more than any figure.

## Redundancy that exists in the drawing and fails on the day
Haryadi Gunawi and colleagues read 1,247 news items and public reports about 597 outages of 32 internet services, from 2009 to 2015. Their question is this lesson's: if there are copies everywhere, why does everything still stop? The answer is that having copies is only the beginning. The whole chain of recovery has to work: noticing the failure, switching to the backup without error, and the backup being truly ready [@gunawi2016, p. 1-2, 5].

They also describe failures that cross the copies, because all of them run the same logic. Certificates that expired together. The same memory leak on several servers. The same defect in the main equipment and in the spare [@gunawi2016, p. 6]. It is the previous part's common cause, in real cases. Among outages with a known cause, upgrades were the most frequent, with 54 cases, or 16% [@gunawi2016, p. 6].

None of this appears in an ordinary deployment diagram. Two equal boxes in two buildings look like the definition of safety. Three notes correct the figure:

1. **Who notices the loss, and how soon?** Put the checker in the drawing. It lives somewhere too, and may go down along with the rest.
2. **Who makes the switch?** A person awake at three in the morning is a valid answer, and has a time.
3. **When was the backup last used?** Write the date. "Never" is the most common answer and the most useful.

::: limite The portrait comes from the news
Gunawi and colleagues' sample contains only outages that became news or a public report, and 355 of the 597 had no known cause [@gunawi2016, p. 6]. The percentages describe what companies told, not the true frequency.
:::

## Investigating a failure with the drawing of the expected move
When something goes wrong, the first figure anyone opens is the design's dynamic diagram. It shows how the operation **should** run. The investigation starts looking for where reality left the rails, and misses what was never in the drawing: the automatic second attempt, the overnight process that touches the same table, the call someone added last month.

The technical remedy is the trace: each request carries a code, and each part records when it received it and answered. Google's Dapper system made the idea well known. It builds a tree of stretches of work, each with a start and an end, and uses a plain fact to deal with different clocks: the client always sends before the server receives [@dapper2010, p. 3-4]. It is Lamport's relation at work.

A trace answers the question about **one** request better than any drawing. But it brings deceptions of its own.

- **Sample.** In Dapper, keeping one request in every few thousand was enough for many uses [@dapper2010, p. 2]. For investigating Helena's case, either her request was kept or it was not. Whoever takes the available trace for her case is drawing another person's story.
- **Gap.** A part that does not record does not appear. The generated figure looks clean, and the silent part is suspected of nothing.
- **A single path.** A trace shows the route that request took. It does not say which others are possible.

Francisco Gomes, in a 2026 thesis at the Federal University of Ceará, catalogued 37 observability anti-patterns and mapped 84 studies. His starting point is that the practice is often poorly implemented for lack of standards [@gomes2026, p. 7-8]. It is worth remembering before promising that "the trace shows everything".

## Even with the trace in hand, seeing is hard
Generating the drawing from data seems to close the matter. People who use these screens disagree. Thomas Davidson, Emily Wall and Jonathan Mace interviewed six practitioners from two large internet companies, in two rounds. The conclusion is that visualisation has received little attention, and that operators struggle to make good use of the tools [@davidson2023].

There are signs that the right drawing helps a great deal. Beschastnikh and colleagues built a tool that shows partial order, with a timeline per machine, and tested it with 39 students. Those who used it answered many more questions about the system correctly, with a very large effect of 1.56 standard deviations [@beschastnikh2020, p. 3, 18]. Raja Sambasivan, in his thesis at Carnegie Mellon, took another direction: instead of showing one trace, compare those from before and after a slowdown. He tested three ways of showing the difference with 26 people, and the best way depended on the type of problem [@sambasivan2013, p. 4].

The joint reading, which is this lesson's own: in an investigation, the most useful figure is rarely "how it works". It is "what is **different** between the request that went well and the one that went wrong". Bruna would do better still if, beside Helena's four steps, she put the four steps of a customer who did not complain.

## Asking a language model for the figure returns the plausible story
Alessio Ferrari, Sallam Abualhaija and Chetan Arora asked a language model for sequence diagrams from 28 requirements documents. The figures came out understandable and within the standard. The trouble lay in completeness and correctness, and grew worse when the requirement was ambiguous or contradictory [@ferrari2024, p. 1-2]. The model tended to **summarise**, leaving out conditions and messages, and the contradiction in the text vanished inside a handsome drawing [@ferrari2024, p. 6-7].

Think what this does to Helena's case. The project text says "the app opens the account and shows the result". The model draws four arrows and an answer. The two-second deadline, which is not in the text, does not appear. The generated figure confirms the belief that caused the problem.

A cheap defence is to ask the machine for a list of what is **missing**, instead of the figure: "for each arrow, what happens if it does not arrive? For which ones does the text not say?". The unanswered questions are the product. The figure comes later, with someone from the team.

## Place is a legal obligation too
For a Brazilian bank, "where does this run?" is not only a technical question. Resolution CMN No. 4,893, from Brazil's National Monetary Council, requires banks to tell the Central Bank when they contract relevant processing and cloud services. If the service is provided abroad, the notice includes the **countries and the regions within each country** where the services may be provided and the data may be stored, processed and managed [@cmn4893, art. 15, § 1º, III]. The choice of those places has to be made before contracting, and the institution must plan how to continue if the contract ends [@cmn4893, art. 16, III and IV].

A deployment diagram with the region written on each node answers this in one page. One that says only "cloud" does not. The text of the rule changes, and the wording should be checked on the day it is used. What each contract requires is a matter for the legal team, not for the drawing.

## Production and the test environment are different drawings, and the difference is the news
Each deployment diagram shows one environment. The temptation is to draw only production and assume that the rest is "the same, smaller". Put the two side by side and read only what changes.

| What to look at | Production | Testing | What the test no longer proves |
|---|---|---|---|
| Copies of the API | 2 | 1 | That two copies do not fight over the same record |
| Core System | The real one | An imitation that answers in 20 ms | That the app can bear 2,500 ms |
| Network | Two buildings | One machine | That messages are delayed and overtake each other |
| Data | Millions of requests | A hundred | That the search stays fast |

The second line explains how Helena's defect got through every test. The imitation answered quickly. Nobody hid anything: the difference was never written down. One figure per environment, with the differences marked, turns "it worked in testing" into a list of things nobody tested. The table is invented, and the pattern is familiar to anyone who releases software. The ways of releasing gradually, which reduce the risk of these differences, are in [aula:canario].

## The two figures age at different rates
The dynamic diagram ages when a step changes order, owner or duration, and nothing in the code gives warning. The deployment diagram ages when someone adds a copy or changes region, and today that is usually written in a configuration file. The author of C4 suggests reading those files to generate the drawing [@c4diagramfaq].

The consequence is practical. Generate the deployment one and spend your time checking its origin. Write the dynamic one by hand and tie it to something that shouts: a test that runs the operation and fails if the agreed order changes. The sum of what an old drawing costs, with the least accuracy for it to be worth having, is in [aula:c4comp] and applies equally here. Only the price of a mistake is higher, because these are the figures people open during a failure.

## Who is left out of these two figures
The dynamic diagram usually starts at the app. Helena does not appear, nor does Paulo, nor the time she waited on the phone. The figure calls the instant at which the bank finished the end. For her, the end came three days later, when the second account was closed. One more line at the top, with the person and what she sees at each moment, costs little and changes the priority of the repair.

The deployment diagram has another absence. "Machine B" hides who is woken when it goes down. Sometimes it is a single person, a contractor, with no extra pay. If recovery depends on people, people are part of the deployment, and a figure that omits them makes the system look more automatic and cheaper than it is.

Both figures are also useful for finding culprits, and that spoils them. A dynamic diagram with step 3 in red and another team's name becomes an accusation. Next time, that team will not hand over its timings. Show the figure first to those who appear in it, and ask what is wrong. There is nearly always something.

## Step 3 was in red, and the clock belonged to another team
That last paragraph deserves a whole scene, because a figure with times in it seems unable to lie. Everything here is fictional and a composite.

Decide before you read the rest. A load of refrigerated medicines reached an airport and left late. Three boxes were lost. At 6 p.m. the management wrote: "who caused the delay?". Otília, from the cargo terminal, put the diagram together with what she had:

| Step | Who | Start | End | Minutes |
|---|---|---|---|---|
| 1. Delivers the manifest | Airline | 14:00 | 14:00 | 0 |
| 2. Prepares and sends to Inspection | Terminal | 14:00 | 14:06 | 6 |
| **3. Inspects** | **Inspection** | **14:06** | **14:47** | **41** |
| 4. Releases the load | Terminal | 14:47 | 14:50 | 3 |

Step 3 went on the screen in red. Whose delay is it? Write down one name.

Now open step 3 with the other team's record, which Jairo, from Inspection, had written down on paper:

| Inside step 3 | Minutes |
|---|---|
| In Inspection's queue | 2 |
| First look: a document is missing, requested from the Terminal | 1 |
| **Waiting for the Terminal's answer** | **34** |
| Final inspection | 4 |

The total is still 41. But 34 of them belong to the Terminal. Inspection worked for 5 minutes and had 2 of its own queue. Otília's figure was right in every number and wrong about the owner.

### Did she lie?
No. The Terminal's system records when the request goes out and when it comes back. Everything in between appears under the name of whoever received it. **Anyone who draws with one clock blames the neighbour for their own wait.** Otília had two hours, an impatient management and no access to Jairo's record.

Jairo, for his part, kept quiet in the meeting. He had heard on another occasion that Inspection "always has an excuse". He preferred to show the paper to a colleague in the car park, and it was she who told Otília.

And the 34 minutes? The request landed in a general mailbox. In May the Terminal went from six people to four, and the mailbox began to be read every half hour. Swapping "Inspection" for "Terminal" in the red would be the same mistake with another target.

### What to do with a figure that has already gone round
Otília finds this out on Thursday morning. The management has already replied to everyone with "thank you, we will speak to Inspection". She can correct the file in silence, and the red stays in people's memory. She can wait for Jairo to complain, and he will not. She can write to the same group, before lunch:

*"Yesterday's figure was incomplete, and the mistake was mine. Of the 41 minutes in step 3, 34 were spent waiting for an answer from us, the Terminal. Inspection worked for 5. The request sat in a mailbox we have read every half hour since May. Please do not hold the conversation with Inspection on the basis of that version. I will send the new one by 3 p.m., checked with Jairo."*

She sends it, and knows what she is buying. Her manager asks why she did not speak to him first, and he has a point: he learned from the group that his area was at fault. Otília could have rung five minutes earlier, and did not. Repairing the harm to Jairo cost a smaller harm to another relationship, which she will have to look after too.

The new figure has one colour for work, another for waiting, and on each wait the words "waiting **for** whom". Nobody appears in red.

### Why the name comes before the cause
In a review, Maurizio Catino compared two ways of investigating an accident. One looks for the guilty person; the other, for the conditions in the organisation that favoured the event. The second is preferred by researchers and, in real life, usually loses to the first [@catino2008]. Raoni Rocha Simões, Francisco Lima and Francisco Duarte rebuilt the sequence of an accident in a process industry from the work as it happened, with documents, interviews and observation. The reconstruction pointed to conditions of organisation and design that the official investigation had not highlighted [@rocha2026]. We read both abstracts. One is a review, and the other a single case. They do not say that nobody ever answers for anything: negligence and fraud have their own route. They say that stopping at the name is cheap and teaches little.

::: exercicio Change the title and the column
A dashboard shows: "Credit approval: 3 days on average (Risk)". You find out that, on average, 2 days are spent waiting for a document the shop forgot to ask the customer for. Write the new title, the rows of the opened step and the message to the shop team, who do not know yet, in up to four sentences.
:::
::: solucao
Title: "From request to credit answer: 3 days, 2 of them waiting for a document". Rows: "Risk analyses: 1 day"; "waiting for the document missing from the request: 2 days". Message: "We opened up the 3 days of credit approval and saw that 2 are spent waiting for a document. Before publishing, I would like to understand this with you: does the screen say which documents to ask for? If it does not, the repair belongs in the screen. Could you show me one case at the counter tomorrow?"

**Marking, from 0 to 5.** The title shows work and waiting separately (1). The rows add up to 3 (1). The wait says for whom or for what, without assigning guilt (1). The shop is heard before publication (1). The message looks for the cause in the process, with a question that could bring a different answer (1).
:::

**One step up.** A principal demands the records from both ends before putting a time beside a name. The manager did something she did not notice: at 6 p.m. she asked "who?", and got a who. Had she asked "where did the load stand still?", the same Otília, in the same hurry, would have gone after the 41 minutes. And the May cut, which she signed, would have come up on the first day.

# agora
## Choose the operations in twenty minutes
A system has hundreds of operations, and this lesson argues for drawing three to five. This filter helps you choose.

1. **List ten** that hurt when they fail: money, health, legal deadlines, phones ringing.
2. **Give one point** for each true item: it passes through three or more containers; it includes a wait for another team or company; it has already led to an investigation of more than an hour; it writes in more than one place.
3. **Draw those with three or four points.** Those with two get a sentence. Those with one or none, nothing.
4. **Set a date for review.** An operation that has not hurt for a year loses its drawing.

The weights are this lesson's own. Discuss them with the people who answer the phone, not only with those who program.

## Helena's dynamic figure, in text and complete
A good figure fits in a list. If the list is clear, the drawing is the lesser part.

| No. | Who | Does what, to whom | Total | Stays recorded | If it does not arrive |
|---|---|---|---|---|---|
| 0 | Helena | taps "open account" in the App | 0 | nothing | she taps again |
| 1 | App | sends the request to the API and waits | 100 | nothing | error screen; nothing was done |
| 2 | API | notes "pending" in Requests | 150 | pending | nothing was done |
| 3 | API | orders the Core System to create the account and waits | 2,650 | account | **nobody knows** |
| 3½ | App | gives up and shows "error" | **2,000** | nothing | this is the mistake |
| 4 | API | marks "open" in Requests | 2,700 | open | the account exists, and Requests says pending |

Title: "Example: opening an account when the Core System takes 2.5 s. Invented times, in milliseconds". The last column is what turns the figure into a tool for whoever is on call. It shows two steps where a missing answer leaves doubt, and those are where checking the status comes in.

## Ten minutes with both figures during a failure
Someone on call has no time to admire diagrams. This script uses both figures in the order in which doubts appear. It is the lesson's suggestion, and needs rehearsing on a quiet day.

1. **What did the person see?** Write the sentence on the screen and the time, at the top of the dynamic figure.
2. **What was the last recorded point?** Go through the "stays recorded" column from bottom to top and check each record. The first one that exists tells you how far the operation got.
3. **Which arrow holds the doubt?** It is the one after the last recorded point. If it is a wait for another system, do not repeat anything yet.
4. **What else lives in the place that failed?** Open the deployment figure and cover the suspect node. Other operations may be broken without anyone having rung.
5. **What changed recently in that place?** Version, configuration, certificate. Look in the node's notes.
6. **Cross out on the figure whatever did not match.** Each difference between drawing and reality becomes a repair later, and this is the best moment to find them.

Step 6 pays for the others. A team that corrects the figure after each failure has, within a year, two drawings it trusts. How to lead the conversation that follows is in [aula:aposincidente].

## The deployment, with the questions the figure has to answer
| Place | What runs | Version and update time | How I know it is there | If this place goes down |
|---|---|---|---|---|
| Site 1, room 1, machine A | API, Requests | 4.12, together with B | Dashboard, 29/12 | Carries on |
| Site 1, room 1, machine B | API, Requests | 4.12, together with A | Dashboard, 29/12 | Carries on |
| All of site 1 | everything above | | Contract, clause 7 | **Stops** |
| Site 2, another team | Core System | we do not know | Conversation with the team | **Stops** |
| Site 1, room 3 | backup of Requests | nightly | **Not checked** | The backup is lost along with the original |

The invented table shows three problems a clean drawing would hide. The two machines are updated together, and one bad version brings both down. The backup is in the same building. And nobody knows the Core System's version or timetable. Each "we do not know" is a task.

The "how I know" column has a hierarchy. From weakest to strongest: someone said so; it is in the contract; it is on the dashboard; it was read from the configuration that creates the environment; it was tested by switching off. The author of C4 suggests extracting the deployment diagram from that configuration [@c4diagramfaq]. It is an excellent source for **what we asked for**. The Strasbourg case is a reminder that asking and receiving are different things.

## Exercises
::: exercicio Warm-up: which figure?
For each request, say whether the answer is a dynamic, state or deployment diagram, or none. (a) "What can the customer do with a request that is under review?" (b) "If we lose room 2, do we still sell?" (c) "Why was yesterday's report slow?" (d) "In what order do we notify stock and billing?"
:::

::: solucao
(a) States: the question is what is allowed in each situation. (b) Deployment, read together with the list of containers the sale needs. (c) None: it is about one event, and the answer is in the record of that run. A dynamic diagram may help organise what was found. (d) Dynamic, and the first thing to find out is whether there is an order. If the two notices are independent, write 2a and 2b.
:::

::: exercicio Sum: where to invest a 500 ms improvement?
An operation has the steps P (200 ms), then Q (600 ms) and R (900 ms) in parallel, then S (300 ms), which waits for both. (a) How long does it take? (b) One team offers to remove 500 ms from Q or 500 ms from R. What does each option yield? (c) And removing 500 ms from R and, afterwards, 500 ms from Q?
:::

::: solucao
(a) $200 + \max(600, 900) + 300 = 1400$ ms. (b) In Q: $200 + \max(100, 900) + 300 = 1400$, nothing. In R: $200 + \max(600, 400) + 300 = 1100$, a gain of 300, not 500, because the longest path is now Q's. (c) After R's improvement, removing 500 from Q gives $200 + \max(100, 400) + 300 = 900$, another 200. The same improvement in Q was worth zero before and is worth 200 after. The value of speeding up a step depends on the state of the others, and so the critical path has to be redone after each change.
:::

::: exercicio Proof: how many orders does the queue figure hide?
An operation has one initial step, $k$ steps concurrent with one another and a final step that waits for all. How many total orders are compatible? What does this say about testing "the order in the diagram"?
:::

::: solucao
The initial one comes first and the final one last in any compatible order. The $k$ in the middle may appear in any permutation, and each permutation respects the dependencies. There are $k!$ orders. With $k = 5$, that is 120. A test that always runs in the drawn order covers one of them. A defect that appears only when the fifth ends before the first passes the test and reaches the customer. The figure with letters, 2a to 2e, warns that other orders exist. The figure with 2, 3, 4, 5, 6 does not.
:::

::: exercicio Reach: the purchase that solves nothing
A service needs A, B and C. A has copies in buildings 1 and 2. B has copies in buildings 1 and 2. C has two copies in building 1. The board approves **one** new copy. (a) Where should it go to withstand the loss of any building? (b) Someone proposes a third copy of A in building 3, "to be safe". What does that change? (c) What else would you ask before promising the result?
:::

::: solucao
(a) C in building 2. By the theorem, each of the three needs to be in two buildings, and only C is not. (b) For the loss of one building, nothing: the operation still stops with building 1, because of C. (c) Whether one copy alone can bear the load; whether the switch is automatic and has been tested; whether C's data in building 2 is up to date at the moment of the loss; whether the copies are updated together; and whether A, B and C need something that is not on the list, such as the password service or the name service.
:::

::: exercicio Common cause: how much is separation worth?
A copy is down 0.5% of the time. Two copies share 4% of the causes of failure. (a) What is the estimated unavailability of the pair? (b) Compare two proposals: a third identical copy, or separating the two so that the common cause falls to 1%.
:::

::: solucao
(a) $U = 0.005$. The pair: $0.04 \times 0.005 + (0.96 \times 0.005)^2 = 0.0002 + 0.000023 = 0.000223$, about 1.95 hours a year. (b) Third copy: $0.0002 + (0.0048)^3 \approx 0.0002001$, about 1.75 hours. Separating: $0.00005 + (0.00495)^2 = 0.0000745$, about 0.65 hours. Separating yields far more. The answer holds for the model. In life, the 4% and the 1% are guesses, and the decision should be tested with other values. It turns only if the separation hardly reduces the common cause.
:::

## A qualifying case: the clinic and the two truths
All invented. A network of clinics books examinations through an app. On Monday, 212 people received confirmation of an examination that was not in the diary. You receive four items.

1. The project's **dynamic diagram**, with 6 steps in a queue: receive, reserve the slot, charge, write to the diary, send confirmation, answer the app. The title is "Book an examination".
2. A **trace** of one of those requests. It shows the confirmation sent at 09:00:04.120, by the messaging service's clock, and the write to the diary **failing** at 09:00:04.310, by the diary's clock.
3. The **deployment diagram**: the diary with two copies, "in different zones". The note on its origin says "according to commercial proposal, 2023".
4. A message from the messaging team: "our service is right, we only send when we are asked".

The manager asks: what happened, and what should change first?

::: solucao One defensible answer, with what it risks
**What can be claimed.** The confirmation went out in a request whose write failed. So the confirmation does not depend on the write having succeeded. The queue diagram said it did. Either the code changed, or the two steps were always concurrent and the number invented the order.

**What cannot be claimed.** That the message went out 190 ms **before** the failure. The instants come from different clocks. The difference is small, and may be clock error. Fortunately the conclusion does not need it: whichever came first, the defect is that there is no dependency.

**What the trace does not prove.** That the 212 cases had the same cause. It is one request. It is wise to read a few more, chosen by lot, and one that went well.

**The deployment is a separate clue.** Why did the write fail if there are two copies in different zones? The origin of that information is a three-year-old commercial proposal. Someone has to check where the copies are, and whether the switch to the backup took place.

**What to change first.** Make the confirmation depend on the write, and write that as a rule: "Never: confirm an examination that is not in the diary". Turn it into a test. Then tell the 212 people, which should not wait for the analysis to finish. Only then investigate the diary.

**The other team's message** is right and solves nothing. The service did what it was asked. The question is who asked, and when.

**What this answer risks.** Creating the dependency increases the response time. If the diary is slow, the person waits. The way out is the same as Helena's: say "we have it, we will confirm", which is true.

**Another defensible answer** is to switch off automatic confirmations until the matter is understood. It is safer and costs the clinics dearly. It is best defended if the 212 cases keep growing.

**Marking criteria.** Notices that the clocks are not comparable (2 marks). Concludes that a dependency is missing, not speed (3). Separates what a trace proves from what it does not (2). Questions the origin of "different zones" (1). Looks after the 212 people before the full analysis (2).
:::

## A research project that fits in a semester
**Question.** Does numbering concurrent steps as a queue make people conclude that there is a guaranteed order?

**Why it matters.** The experiments compare styles of diagram. In this search we did not find one comparing **queue numbering** with **numbering that shows concurrency**, within the same style.

**Method.** Two versions of the same figure, randomly assigned: one with 1 to 6 and the other with 1, 2, 3a, 3b, 4, 5. Four prediction questions, such as "can step 4 happen without 3 having ended?". Include professionals and students, and separate the results.

**Data.** A hundred answers per version allow you to estimate the difference in proportions with a margin of about 14 percentage points. State the margin in the chart's title.

**Threats to validity.** The letters may look strange to those who have never seen them, and the errors would come from the strangeness, not from the order. Put a key on both versions. The operation's context matters too: use two.

**What would change the advice.** If people err equally on both versions, the letter does not communicate, and the way out is to write it in words: "these two steps may happen in any order".

# lembrar
## What is firm, what is reasonable and what is habit
| Claim | Where it comes from | How far to trust it |
|---|---|---|
| Between machines, not every pair of events has an order | Lamport's proof, 1978 | Firm |
| The operation lasts as long as its longest path | Proof, with stated hypotheses | Firm within the hypotheses |
| Two copies in one place go down together | Logic; Google's measurements | Firm |
| Copies have a floor set by the common cause | Beta model | The form is good; the value of beta needs data of your own |
| Sequence is better than communication, or the reverse | Experiments that disagree | Weak; choose by what you want to bring out |
| Use few dynamic diagrams | Advice from the author of C4 | Specialist advice; Kruchten gave scenarios more weight |
| Three to five operations | This lesson's suggestion | A starting point |

## What is still argued about
**Draw before or measure after?** One line says that hand-made dynamic diagrams have lost their purpose, because the trace shows the truth. Another answers that the trace shows what happened, not what was **agreed**. Without the agreement, there is no way to say that what happened is wrong. Both figures are needed, and the value lies in comparing them. It is the same reasoning as the three corners, in [aula:c4comp].

**What counts as a place?** In a cloud service with no visible server, the team does not choose the machine and sometimes not even the building. AWS describes its zones as separate data centres, with independent power and networking and a meaningful distance between them [@awsaz]. It is a supplier's promise, consistent with practice, and it is still a promise. The more another company chooses the place, the more the diagram becomes a record of promises.

**Is separation worth paying for?** Putting copies far apart costs money and response time. For a hair salon's diary, an afternoon's outage may be acceptable. The decision belongs to whoever answers for the loss, with the figure in hand, and not to whoever draws it.

## Three open questions
- **How do you draw concurrency for people who do not program?** The experiments we read used computing students. Customer service, legal and operations staff remain to be tested. Method: prediction tasks with two notations. Threat: those who agree to take part already like the subject.
- **How much of the common cause is organisation?** Same version, same time, same team. The study by Gunawi and colleagues points to upgrades as the most frequent known cause [@gunawi2016, p. 6]. A public estimate of beta for software systems, separated by building, version and team, is missing. Data: incident reports. Threat: only the large outages get told.
- **Which trace visualisation suits which investigation?** Davidson and colleagues end with a list of open problems [@davidson2023]. Comparing "one trace" with "the difference between two" in real investigations would be a step.

## What would make this lesson change its advice
If an experiment with professionals in a failure situation shows a clear advantage for one style, the indifference between sequence and communication falls. If suppliers come to prove where each copy is, with evidence the customer can check, the "how I know" column loses weight. If your operation fits in one container and one place, neither figure pays for itself.

## Five sentences to take away
1. Put two clocks in the same figure: the system's and that of the person waiting.
2. If two steps can swap order, do not number them as if they could not.
3. Draw the answer that did not arrive.
4. What protects you is different places, with different versions and timetables.
5. Every node has an origin: they said so, we contracted it, I saw it or I tested it.
