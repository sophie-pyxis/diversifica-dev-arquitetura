# ideia
## "Enterprise architecture" names at least five things
When two people disagree about the value of enterprise architecture, they are often talking about different objects. A Brazilian study of the federal government's forums on the subject found this mixture in practice: participants defined the same expression in several ways, and the research concluded that the concept lacked standardisation [@vilelacury2023]. The problem is not only Brazilian. A review of 1,075 international publications also starts from the complaint that the field has no clear outline [@kotusev2017, p. 1-3].

The table separates five definitions found in works that studied the subject. The last column is the most useful one: it shows what each definition fails to see. That column is this lesson's own reading.

| Who defines it | What enterprise architecture is | How you notice that it works | What stays out of sight |
|---|---|---|---|
| Ross and Weill [@rossweill2005, p. 1] | The logic that organises processes and technology, with the desired level of integration and standardisation | The company operates the way it chose to operate | Who loses freedom because of the choice |
| Foorthuis and colleagues [@foorthuis2016, p. 4] | The set of high-level views and norms that guides processes, structures, information and technology | Projects use the norms correctly | Whether the norm was any good |
| Kotusev and colleagues [@kotusev2023, p. 1] | A collection of documents describing the organisation from the business and technology sides | People from different areas understand one another through that document | Decisions taken without a document |
| Beese and colleagues [@beese2022, p. 93] | A control function that brings local projects closer to the organisation's objectives | Local behaviour changes | The knowledge that only the local area has |
| A United States government audit [@gao2012, p. 3] | A blueprint of the current state, the desired state and the path between them | There is a measured and reported result | What changes halfway along |

All five live together in the same company. The person who looks after the repository defends the third, the finance director asks for the first, and the product team feels the fourth. This lesson adopts a narrower cut that fits inside all of them.

::: definicao Enterprise architecture decision
A choice that brings three conditions together: **reach**, because its consequences fall on more than one area; **cost of undoing**, because reversing it takes time, money or the loss of data the organisation needs; and **divergence**, because the best option for each area, seen alone, may not be the best for the whole. Enterprise architecture, in this lesson, is the practice of recognising these choices, making them with the areas affected and following up what happened next.
:::

The short text used the first two conditions. The third explains why they matter. A choice that affects every area, is expensive to undo and pleases everyone for the same reason needs no table: it happens by itself. The table exists for the case in which each area, acting sensibly, takes the whole to a worse place.

## The idea is older than the name
Many people start the story in 1987, with John Zachman's framework. Kotusev, who carried out a historical review of the literature, starts earlier, with the planning method called Business Systems Planning, created by IBM in the 1960s. In his view, the top-down planning, the formal steps and the matrices linking processes to data were already there. He divides the journey into three periods: before the name, up to the 1980s; early, with the PRISM framework of 1986 and Zachman's of 1987; and modern, from the 1990s onwards, when the United States federal framework and TOGAF appear [@kotusev2016].

Two facts in that history help to explain the present.

- **The law came in early.** In the United States, a law of 1996, the Clinger-Cohen Act, began to require the head of technology of each federal agency to develop and maintain an architecture. From then on, some people produced architecture in order to meet an obligation [@gao2012, p. 4]. The part *Break it on purpose* tells what was measured later.
- **The recipe arrived before the proof.** In the 2017 review, 45.1% of publications were prescriptive, meaning that they said what to do. Of those, 70.1% had no empirical basis [@kotusev2017, p. 12]. The same author found, across the 1,075 works, no account of Zachman's framework being applied in practice in a real organisation [@kotusev2017, p. 13].

::: debate Management fad or discipline in the making?
Kotusev holds the hardest position: the famous frameworks would be consultancy fads, because three generations of method repeated the same script and suffered the same problems, such as high cost, documents nobody reads and shelved plans [@kotusev2016]. Foorthuis and colleagues reach another conclusion by looking at another object. They do not ask whether the framework works. They ask which **practices** are associated with perceived benefit, and find an association for some of them [@foorthuis2016, p. 17-19].

The two positions fit together. A step-by-step script may be poor while reviewing projects and exchanging knowledge between teams still helps. The mistake lies in using the evidence about practices to sell the script, or the criticism of the script to throw away the practices.
:::

## The object grew three times without changing its method
The name changed little, and what it claims to cover changed a great deal. It is worth following the size of the promise at each step.

| Moment | What people wanted to plan | Where the authority came from |
|---|---|---|
| Business Systems Planning, IBM, 1960s | The company's information systems, starting from its processes | The computer supplier [@kotusev2016] |
| Zachman, 1987 | The descriptions of a system, one for each person involved in building it | The analogy with other disciplines that build complex things [@zachman1987] |
| Spewak, 1990s | Data, applications and technology for the whole company, in a step-by-step plan | IBM's own method, in which he declared his to have its roots [@kotusev2016] |
| United States federal framework, 1999 | All the agencies of a government | The law [@gao2012, p. 4] |

Zachman's article calls for some care. He looked in disciplines outside computing for a way of organising **descriptions**. The result is an arrangement of points of view: those who commission, those who design and those who build look at the same work and need different documents. Lapalme observes that this is a classification, neither a method nor a school [@lapalme2012, p. 6]. Much of the criticism of the framework demands from it a recipe it does not contain. Much of the enthusiasm sells as a recipe what is an index. Of the 1987 article we read only the abstract.

The second step in the table explains a problem that lasts to this day. A method born to plan systems began to promise the whole company, and the people who applied it stayed in the technology departments. The promise grew, and the mandate remained where it was.

## Three rival theories, and a fourth that looks at them from outside
The definitions in the first table describe the object. Behind them lie theories about **how organisations work**, and that is where people really disagree. James Lapalme separated the literature into three schools. They are ideal types, and each author leans towards one of them [@lapalme2012, p. 1-5].

| School | What architecture does | The role of those who look after it | Where it tends to fail |
|---|---|---|---|
| Technology engineering | Aligns systems with a strategy received ready-made | Designing with rigour | Correct designs that nobody accepts |
| Enterprise integration | Removes contradictions between structure, pay, work and technology | Facilitating group inquiry | Perfect coherence for a poor strategy |
| Adaptation to the environment | Helps the organisation to learn and to change with what surrounds it | Cultivating conversation and meaning | Asks for a company willing to question itself |

Lapalme places in the first school the books by Spewak and by Ross, Weill and Robertson [@lapalme2012, p. 6-7]. The authors of the second book would refuse the place: for them, enterprise architecture is a business matter and not a technology one [@ross2006, p. viii]. The ratings that support the book, however, were given by heads of technology [@ross2006, p. 102]. Kotusev's study of documents, cited above, looks at another point: architecture as a **language** between communities that do not understand each other.

The fourth theory does not ask what architecture should do. It asks what happens when architecture arrives. Kristian Hjort-Madsen, in a doctoral thesis with cases in Denmark, the Netherlands and the United States, concludes that adoption is a social production, shaped by culture, norms and competition for money and staff as much as by technical reasons. The most likely outcome, he says, is to **reinforce** the administrative arrangements that already exist [@hjortmadsen2009, p. 1]. Seen this way, architecture is also an instrument of power: whoever defines what is shared defines who has to ask permission.

The theories make different predictions about the same fact. Imagine that the hospital's areas sign the decision on the identifier and, six months later, two of them carry on with their own.

- The engineering school will say that specification or training was missing.
- The integration school will look for a contradiction, such as a target that rewards speed at the desk.
- The adaptation school will ask what those two areas know that the table did not.
- The institutional reading will ask who would lose budget or autonomy if the decision took hold.

None of the four questions is foolish, and someone with a single theory asks only one of them. Use all four as a list before concluding that the problem is "resistance to change".

## The underlying problem is a cost that lands on somebody else's desk
Economics has a name for what happened with the hospital identifiers: an **externality**, the consequence of a choice that falls on someone who took no part in it. The area that creates its own identifier pays 3 days. Another area translates the test result later.

A few symbols are enough to write this down. There are $n$ areas. Each spends $a$ days if it makes its own, or $b$ days if it adopts the shared one, with $a < b$. There are $m$ pairs of areas that exchange data, and each pair without a shared identifier costs $t$ days of translation. The total costs are:

$$ C_{\text{separate}} = n\,a + m\,t \qquad\qquad C_{\text{shared}} = n\,b $$

::: teorema When the sum of good choices is a bad choice
If $a < b$ and $m\,t > n\,(b-a)$, every area that looks only at its own spending prefers separate identifiers, and the organisation spends less with the shared one.
:::

::: demonstracao
Each area compares $a$ with $b$. Since $a < b$, it picks its own, whatever the others choose, because the translation does not enter its sum. For the organisation, the shared option costs less when $n\,b < n\,a + m\,t$. Subtracting $n\,a$ from both sides, the condition becomes $n\,(b-a) < m\,t$, which is the hypothesis. Both statements hold at the same time.
:::

With the hospital's numbers, $n = 4$, $a = 3$, $b = 6$ and $t = 5$. The shared option wins when $5m > 12$, that is, from 3 pairs exchanging data upwards. With 1 or 2 pairs, staying separate is the right decision. This is the point most often lost in practice: the model does **not** say that standardising is good. It says which fact has to be checked first, namely the number of pairs that really talk to each other.

```svg alt="Chart: the separate cost rises from 12 to 42 days as pairs increase; the shared cost stays at 24; the lines cross between 2 and 3 pairs" legenda="The dashed line is the cost of each area having its own. The solid line is the cost of one for all. They cross between 2 and 3 pairs: that is where the right decision changes."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="52" y="28" width="124.80000000000001" height="184" fill="#1b2f4a"/><rect x="176.8" y="28" width="187.2" height="184" fill="#173a30"/><path d="M52 24V212H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M52 116H364" stroke="#34d399" stroke-width="4"/><path d="M52 164L364 44" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><text x="52" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><circle cx="52" cy="164" r="5" fill="#facc15"/><text x="104" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><circle cx="104" cy="144" r="5" fill="#facc15"/><text x="156" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><circle cx="156" cy="124" r="5" fill="#facc15"/><text x="208" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><circle cx="208" cy="104" r="5" fill="#facc15"/><text x="260" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><circle cx="260" cy="84" r="5" fill="#facc15"/><text x="312" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><circle cx="312" cy="64" r="5" fill="#facc15"/><text x="364" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><circle cx="364" cy="44" r="5" fill="#facc15"/><text x="44" y="169" font-size="15" fill="#a9b7c6" text-anchor="end">12</text><text x="44" y="121" font-size="15" fill="#a9b7c6" text-anchor="end">24</text><text x="44" y="49" font-size="15" fill="#a9b7c6" text-anchor="end">42</text><text x="20" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">days</text><text x="208" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">pairs of areas exchanging data</text><text x="358.8" y="74" font-size="15" fill="#e6edf3" text-anchor="start"></text><text x="273.0" y="56" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">separate</text><text x="361.40000000000003" y="138" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">shared</text><text x="114.4" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">separate wins</text><text x="270.4" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">shared wins</text></svg>
```

The model also shows a third option that the table tends to forget. Each area can keep its own identifier and translate once, into an agreed format. The cost becomes $n\,(a+t)$, or 32 days in the hospital: worse than the shared one, at 24, and better than separate identifiers with all six pairs, at 42. The lesson [aula:canonico] deals with this way out and its price.

::: limite What this sum leaves out
It assumes that costs are known, equal across areas and paid once. In real life, a large area may spend twenty times more than a small one to adopt the shared option, and translation is paid for every month. When costs are unequal, the whole may gain while one area loses. Somebody has to decide whether that area will be compensated. A decision that hides the loss tends to come back as resistance.
:::

## What should be shared depends on how the organisation wants to operate
The question "should this be the same everywhere?" has two questions inside it. One is about **data**: do the units need to see the same person, the same product, the same order? The other is about the **way of working**: do they need to carry out the steps in the same way? Weill and Ross call the first integration and the second standardisation, and cross the two to reach four operating models. Their study, with more than 1,500 companies, found all four in similar proportions [@weillross2008, p. 1].

| | Low standardisation | High standardisation |
|---|---|---|
| **High integration** | Coordination: each unit works in its own way and shares the data | Unification: same data and same steps |
| **Low integration** | Diversification: units that are almost independent | Replication: same steps, separate data |

The hospital in this lesson needs coordination. The pharmacy and the wards do not work in the same way, and both need to know that the person is the same. A chain of franchised launderettes leans towards replication: the shop in one town follows the other's manual and has no need to know its customers.

The table helps to avoid a frequent mistake, that of standardising steps when the problem was about data. A table that forces the pharmacy to use the wards' screen, in order to solve the lack of a shared identifier, charges a high price for something nobody asked for. The lesson [aula:capacidade] helps to separate what the organisation does from how it does it.

The book the two wrote with David Robertson adds three cautions that the short report does not bring.

- **To choose a model is also to refuse.** It helps the initiatives that fit its assumptions and hinders the others [@ross2006, p. 26]. A haulage company in the United States, highly standardised, wanted to sell made-to-measure logistics. The foundation that served the lorries did not serve the new business, and it built another one, with separate management and systems [@ross2006, p. 42-43].
- **The model has a level.** A company can have one for the whole and another in each division [@ross2006, p. 30, 40]. The hospital can coordinate pharmacy and wards and, at the same time, replicate the same steps across its blood collection points. "What is our model?" only has an answer after "which part are we talking about?".
- **The name is kept for the top.** The authors call the general logic enterprise architecture, and place beneath it the detailed architectures of process, data, applications and technology, which the book leaves out [@ross2006, p. 48-49]. Anyone citing it to defend a repository of diagrams is using the name for something else.

## Deciding together does not mean deciding at the centre
In 1945 Hayek described the other side of the problem. There is a knowledge of particular circumstances, of time and place, that only the person on the spot has, and that is lost when it is summarised for a distant planner. That is why the decision should stay with that person. In the same text he adds that this person cannot decide only on the basis of what is visible nearby, because the choice has to be fitted to the rest of the system [@hayek1945]. Hayek was discussing whole economies, not companies. The dilemma is the same: information is scattered and consequences are shared.

It is worth separating three roles that the phrase "architecture decides" tends to mix:

1. **Who informs.** The people who know the local circumstances.
2. **Who decides.** Whoever answers for the choice and may choose against somebody's opinion.
3. **Who checks.** Whoever looks, months later, at whether the decision was followed and whether the reason still stands.

Weill and Ross gave names to the possible arrangements after studying almost 300 enterprises. They run from the most central, the business monarchy, in which senior management decides, to anarchy, in which each person or small group decides alone. In between are the IT monarchy, the federal arrangement, the duopoly between technology and one area, and the feudal one. The observation that matters here is that a single company uses different arrangements for different decisions, and that no single best formula appeared [@weillross2004, p. 1, 4-5].

The hospital's table is a federal arrangement, used for a few decisions. The rest of the hospital is feudal, on purpose.

## What it is confused with
- **IT governance** defines who has the right to decide and who is accountable. Enterprise architecture uses those rights and brings content to the decision. The lesson [aula:cobit] separates governance from management.
- **Solution architecture** decides how a system meets what was asked of it. It becomes an enterprise matter when the solution creates an obligation for another area, such as a format, an identifier or a retention period.
- **Strategy** chooses where the organisation wants to be. Enterprise architecture shows what that choice requires and what it rules out.
- **A systems inventory** answers "what exists?". It becomes architecture only when somebody uses it to choose something. The lesson [aula:catalogos] goes from the decision to the artefact.

The second confusion is the most stubborn, because both jobs often belong to the same person. Five questions separate them. The table is the author's practice, not a research result, filled in for the hospital.

| | Solutions | Enterprise |
|---|---|---|
| Question | How does the pharmacy's new system succeed? | What makes every project take less work? |
| Where the scope comes from | The project | The risk that crosses the areas |
| What it delivers | The system in use at the counter | The identifier that all four areas use |
| Time span | One or two quarters | One to three years |
| Where the authority comes from | Technical knowledge, on that project | What she writes and the use others make of it |

In a smaller organisation, one person does both. It works if she says which one is speaking: "as solutions, I want the pharmacy ready in March; as enterprise, I ask who will translate its number afterwards". The name of the post matters less than agreeing what the person does.

## One Tuesday in both jobs, hour by hour
The table states the difference. A day shows it. At Santa Aurora, Jussara looks after enterprise architecture: she prepares the table, keeps the decisions and writes down what applies to all four areas. Caetano is the solution architect for the pharmacy's new system. The story is fictional, and the shape of the day comes from the author's practice.

| Time | Jussara, enterprise | Caetano, solutions |
|---|---|---|
| 8.30 | Reads the week's purchase requests. A label reader for the pharmacy will store a patient number of its own, and nobody has brought that to the table | Spends half an hour at the pharmacy counter, watching the queue |
| 9.30 | Rings Noa: "who else will read that number?". Noa does not know. Neither does Jussara | Agrees with Noa what "delivered" means: set aside on the shelf or in the person's hand |
| 10.30 | Protected time. Finishes the page that explains how to use the shared identifier, with an example filled in | Draws three options for the reader, with cost and time |
| 13.30 | Listens to Lúcia, from the wards, who retypes the number at every discharge | Talks to the supplier and to whoever looks after security. One of the options falls |
| 15.00 | Meets Caetano for twenty minutes | Meets Jussara for twenty minutes |
| 16.00 | Sends out the agenda for the next table, a week ahead, and updates the risk list | Writes the record of the choice and asks the team to read it |

At three o'clock, the two jobs touch.

"The supplier wants an extra week to use the shared identifier", says Caetano. "For my project, a number of its own is better."

"For your project, it is", Jussara replies. "And Lúcia starts typing one more number at each discharge. Who tells Noa that, you or me?"

Caetano takes both sums to the pharmacy. Jussara puts a question on the agenda: will the common budget pay for that week? She gave nobody an order. She made a cost visible before the purchase, when it would otherwise have surfaced later in another area. Which decisions go up, and who signs them with her, belongs to the five levels in [aula:adr].

A good day is different for each of them too. Caetano's ends with the team knowing what to build and why. Jussara's ends with a message from the laboratory: they used the identifier page in a new form, and nobody had asked them to.

Notice how much of the day was listening, writing and going back to a conversation. The studies we read find the same kind of work. In 18 interviews with people who do or manage enterprise architecture, Sherah Kurnia and colleagues found eight areas of activity, from the capability map to project review. Three did not depend on any particular document: coordinating people, advising, and examining a company before buying it. Coordination rested more on speech than on paper [@kurnia2020, p. 5587-5590]. In Brazil, Mayara Figueiredo and colleagues interviewed 22 people from nine companies. Each type of architect did technical and non-technical work, and the second was mostly communication and coordination [@figueiredo2014, p. 1244]. What changed was who sat at the other end of the conversation. As one interviewee described it, the enterprise architect talks to the chief executive and the head of technology, the solution architect to the client's directors and architects, and the technical architect to developers [@figueiredo2014, p. 1241].

::: limite How many hours go to each thing?
These studies asked what people do. None measured hours. We looked for a field study that followed an architect's week with a clock or a diary, and did not find one in this search. The abstract of a Swedish paper from 2015, covering ten large organisations, already warned that few studies look at this profession in its everyday work [@besker2015]. Be wary of anyone who brings you an exact percentage.
:::

### The week has a rhythm, and emergencies break it
Jussara's week follows one of the author's models.

| Day | What she protects | What comes out of it |
|---|---|---|
| Monday | The stalled drafts, before the meetings | A text that starts circulating again |
| Tuesday | A conversation with one area | The draft that grew out of the conversation |
| Wednesday | Map, roadmap and risks; one open hour for anyone who wants to drop in | A dependency nobody had written down |
| Thursday | The table, every fortnight; in the other week, a ready-made path for the areas to use | Decisions with a name and a date |
| Friday | Three lines to the director: what I saw, the risk, the next step | The agenda for the following week |

Cost and risks come back every month, the roadmap and the map every quarter, the principles once a year. On Friday she asks herself one question: "what did I do in reaction that I could have seen coming?".

The author aims for about 60% of her time on her own agenda and 40% on conversations and requests for advice. It is a rule of thumb, with no study behind it. It works as an alarm: two weeks in a row with less than 40% on her own agenda call for a conversation about priorities. A system failure knocks the whole table over, and that is fine. What matters is going back to it the following Monday.

And Caetano? His week obeys the project. Close to delivery, the protected time disappears. Once the pharmacy is up and running, he starts another project, and Jussara stays with the same identifier.

# imagine
## Where the building helps and where it misleads
The picture of the building is right on three points. The wall that holds everyone up exists before any discussion about it. Whoever touches it alone harms people who were not in the conversation. And most choices still belong to each household.

It misleads on three others.

- **A building's wall is visible.** In an organisation, the shared wall is often discovered when somebody knocks it down. Almost nobody drew the fact that the pharmacy depends on the laboratory's retention period. A good part of the work is making visible a dependency that already exists.
- **The building stands still.** A company buys another, sells a unit, changes a rule. A local choice can become a shared wall without anyone touching it, on the day the second area starts to use the data.
- **Households have equal votes.** In organisations, one area brings in the revenue, another has the director who speaks loudest, and another is not even invited. The picture of the residents' meeting hides power. Weill and Ross tell of a transport company whose head of technology was told to cut spending and began to charge the areas for the service. The areas hired technicians of their own. The central budget fell, total spending rose, and the local services harmed the integrity of the data and the service to shared customers [@weillross2004, p. 2]. Nobody there was unaware of where the wall was. Each person responded to the incentive they had been given.

So, after asking "whose wall is it?", ask a second question: "what happens to those who respect the wall and pay for it?".

# preveja
## The forecast changes with the forecaster
The hospital exercise asks for a prediction with the numbers given. In practice, the numbers come from somebody's opinion, and that person's position changes the answer.

Foorthuis and colleagues asked the same things of those who **create** the architecture and those who **use** it in projects, in organisations in the Netherlands. They left out people who did both. The groups disagreed on several questions, and always in the same direction: creators give better marks [@foorthuis2010, p. 11-12].

| Statement | Creators | Users | P-value |
|---|---|---|---|
| Architecture is, in general, a good instrument | 71.0% | 53.3% | 0.009 |
| It gives a clear image of the desired future | 81.0% | 66.3% | 0.017 |
| It is a frame of reference that helps people communicate | 53.5% | 35.6% | 0.011 |
| Projects that follow it deliver the desired quality more often | 75.4% | 42.3% | below 0.001 |
| The norms are open to several interpretations, always or frequently | 20.8% | 39.8% | 0.004 |

```svg alt="Five rows with two points each. Creators are to the right of users in four of them; for the ambiguous norm the order is reversed" legenda="Each row is a question. The circle is those who create the architecture and the square those who use it. The longer the bar between them, the wider the gap. In the last row the order is reversed."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><circle cx="30" cy="18" r="7" fill="#6aaeff"/><text x="44" y="23" font-size="15" fill="#e6edf3" text-anchor="start">creators</text><rect x="203" y="11" width="14" height="14" fill="#facc15"/><text x="224" y="23" font-size="15" fill="#e6edf3" text-anchor="start">users</text><text x="24" y="56" font-size="15" fill="#d3dde8" text-anchor="start">Good instrument</text><path d="M24 72H374" stroke="#2a3139" stroke-width="2"/><path d="M210.5 72H272.5" stroke="#a9b7c6" stroke-width="4"/><circle cx="272.5" cy="72" r="7" fill="#6aaeff"/><rect x="203.5" y="65" width="14" height="14" fill="#facc15"/><text x="198.5" y="78" font-size="15" fill="#facc15" text-anchor="end">53.3%</text><text x="284.5" y="78" font-size="15" fill="#6aaeff" text-anchor="start">71%</text><text x="24" y="104" font-size="15" fill="#d3dde8" text-anchor="start">Picture of the future</text><path d="M24 120H374" stroke="#2a3139" stroke-width="2"/><path d="M256.0 120H307.5" stroke="#a9b7c6" stroke-width="4"/><circle cx="307.5" cy="120" r="7" fill="#6aaeff"/><rect x="249.0" y="113" width="14" height="14" fill="#facc15"/><text x="244.0" y="126" font-size="15" fill="#facc15" text-anchor="end">66.3%</text><text x="319.5" y="126" font-size="15" fill="#6aaeff" text-anchor="start">81%</text><text x="24" y="152" font-size="15" fill="#d3dde8" text-anchor="start">Helps people talk</text><path d="M24 168H374" stroke="#2a3139" stroke-width="2"/><path d="M148.6 168H211.2" stroke="#a9b7c6" stroke-width="4"/><circle cx="211.2" cy="168" r="7" fill="#6aaeff"/><rect x="141.6" y="161" width="14" height="14" fill="#facc15"/><text x="136.6" y="174" font-size="15" fill="#facc15" text-anchor="end">35.6%</text><text x="223.2" y="174" font-size="15" fill="#6aaeff" text-anchor="start">53.5%</text><text x="24" y="200" font-size="15" fill="#d3dde8" text-anchor="start">Projects with quality</text><path d="M24 216H374" stroke="#2a3139" stroke-width="2"/><path d="M172.0 216H287.9" stroke="#a9b7c6" stroke-width="4"/><circle cx="287.9" cy="216" r="7" fill="#6aaeff"/><rect x="165.0" y="209" width="14" height="14" fill="#facc15"/><text x="160.0" y="222" font-size="15" fill="#facc15" text-anchor="end">42.3%</text><text x="299.9" y="222" font-size="15" fill="#6aaeff" text-anchor="start">75.4%</text><text x="24" y="248" font-size="15" fill="#d3dde8" text-anchor="start">Ambiguous norm</text><path d="M24 264H374" stroke="#2a3139" stroke-width="2"/><path d="M96.8 264H163.3" stroke="#a9b7c6" stroke-width="4"/><circle cx="96.8" cy="264" r="7" fill="#6aaeff"/><rect x="156.3" y="257" width="14" height="14" fill="#facc15"/><text x="84.8" y="270" font-size="15" fill="#6aaeff" text-anchor="end">20.8%</text><text x="175.3" y="270" font-size="15" fill="#facc15" text-anchor="start">39.8%</text></svg>
```

The last row deserves attention. Those who wrote the norm think it is clear. Those who have to follow it see ambiguity almost twice as often. The study points out that neither side is neutral: creators are committed to their own work, and users feel the local effort without seeing the gain for the whole [@foorthuis2010, p. 12].

## Four predictions that tend to fail
**"If coordination matters, centralising is best."** It sounds self-evident and does not always hold. The part *Watch it unfold* shows a model in which leaving the decision with the areas wins even when coordination matters a great deal, provided that they care a little about one another.

**"More maturity brings more results."** The article on Commerzbank summarises an MIT survey in which high levels of maturity did not correlate with achieving business objectives [@beese2022, p. 93]. An earlier report from the same centre described benefit ratings rising with the stage [@rossweill2005, p. 2-3]. The 2006 book shows that even there the climb is not smooth: on the way to the third of four stages, technology hardly becomes any faster and the strategic gain is smaller [@ross2006, p. 96, 100]. The lesson [aula:maturidadeea] returns to this conflict.

**"Those who sit close to the chief executive achieve more."** An MIT dissertation with 18 Singapore government agencies plotted the distance between the head of architecture and the chief executive against declared maturity. No clear pattern appeared [@wong2013, p. 35]. There are few cases, and the agencies answered about themselves, so this does not prove that distance is irrelevant. It shows that the belief does not have the support there that people imagine.

**"If the board approves it formally, projects will follow."** In the Dutch survey of 293 people, formal approval was negatively associated with compliance once the other practices were controlled for [@foorthuis2016, p. 18]. The study offers two explanations, bureaucracy and complacency, and tests neither.

::: exemplo A five-minute test before the meeting
Ask each area to write down, without talking, how many areas the choice affects and how many days it would take to undo. Compare the sheets. If the figures for reach differ, the meeting starts by discovering dependencies. If the figures for undoing differ, somebody knows of a cost that the others do not. The divergence is the most valuable information on the page, and the average would hide it. The procedure is this lesson's suggestion, with no study measuring its effect.
:::

# rodar
## Does the hospital's yardstick survive a change of limit?
The 20-day limit was invented. Before using a number like that, it is worth asking how much the answer depends on it. The table below changes the limit, from 0 to 130 days, and shows which choices go to the hospital's table.

| Limit | What goes to the table |
|---|---|
| 0 days | Identifier, keeping results and reminder time |
| From 1 to 89 days | Identifier and keeping results |
| From 90 to 119 days | Identifier |
| 120 days or more | Nothing |

To redo the table on paper, first set aside the three choices that affect more than one area: the identifier, with 120 days, keeping results, with 90, and the reminder, with 1. Each one leaves the table when the limit reaches its number of days, because the rule asks for **more** days than the limit.

Any limit from 1 to 89 days gives the same agenda. The team can stop arguing about whether 15, 20 or 30 is right. The result changes at 90 days, because the retention period leaves the table. That is the point worth discussing: is 90 days a good estimate for redoing the retention period? If it could be 120 or 60, the position of that choice depends on an assumption, and not on the limit.

This is called **sensitivity analysis**: changing one input at a time to see whether the decision changes. When it does not, the argument about that number can end.

## A model of who should decide, with people who defend their own side
The question "centralise or leave it to the areas?" received a formal treatment from Alonso, Dessein and Matouschek. The model is small and fits on the hospital's table [@alonso2008].

There are two areas. Each knows its own local need, $\theta_1$ or $\theta_2$, and the other does not. Each area has one decision, $d_1$ or $d_2$. The loss of area 1 adds two terms: being far from what it needs and being far from what the other chose.

$$ \text{loss}_1 = (d_1 - \theta_1)^2 + \delta\,(d_1 - d_2)^2 $$

The number $\delta$ measures how much coordination matters. The number $\lambda$, between 1/2 and 1, measures how hard each manager pulls for their own area: 1/2 is someone who cares equally about both, and 1 is someone who sees only their own. People talk before the decision, and nobody is obliged to tell the whole truth.

There are two arrangements. In the **central** one, a management that wants the best for the whole listens to both and decides everything. In the **distributed** one, the areas talk to each other and each decides its own part.

What the model shows runs against the reflex to centralise:

- The more coordination matters, the **worse** the conversation with management becomes. Each area knows that management will impose a compromise and exaggerates in order to pull it closer [@alonso2008].
- The more coordination matters, the **better** the conversation between the areas becomes, because a mismatch starts to cost both of them dearly.
- If the bias is small, with $\lambda$ below 17/28, about 0.61, the distributed arrangement wins for any need for coordination greater than zero.
- If the need for coordination is small, the distributed arrangement wins for any bias.
- The central one wins when both grow together: areas very focused on themselves **and** a high need for coordination.

The sums use the formulas in proposition 4 of the article. The values are losses, on a scale where total uncertainty is 1. Lower is better. The column **Best** is what would be lost with perfect information. If you prefer, skip the formulas and go straight to the table.

$$ e_c = \frac{(2\lambda-1)\,\delta}{\lambda+\delta} \qquad e_d = \frac{(2\lambda-1)(\lambda+\delta)}{\lambda(1-\lambda)+\delta} \qquad r = \frac{e}{3+4e} $$

The letter $e$ is how far each side exaggerates when speaking, and $r$ is the information lost in the conversation because of it. The index $c$ is for the central arrangement, and $d$, for the distributed one. With these numbers, the best possible loss is $I$, the central one is $C$ and the distributed one is $D$:

$$ I = \frac{2\delta}{1+4\delta} \qquad C = I + (1-I)\,r_c \qquad D = \frac{2(\lambda^2+\delta)\,\delta}{(\lambda+2\delta)^2} + b\,r_d $$

$$ b = \frac{\delta^2\,(4\lambda^3+6\lambda^2\delta+2\delta^2-\lambda^2)}{(\lambda+\delta)^2(\lambda+2\delta)^2} $$

| Bias | $\delta$ | Best | Central | Distributed | Loses less |
|---|---|---|---|---|---|
| 0.55 | 0.1 | 0.143 | 0.1472 | 0.1443 | distributed |
| 0.55 | 0.25 | 0.250 | 0.2575 | 0.2542 | distributed |
| 0.55 | 1 | 0.400 | 0.4119 | 0.4101 | distributed |
| 0.55 | 4 | 0.471 | 0.4845 | 0.4839 | distributed |
| 0.8 | 0.1 | 0.143 | 0.1603 | 0.1521 | distributed |
| 0.8 | 0.25 | 0.250 | 0.2800 | 0.2774 | distributed |
| 0.8 | 1 | 0.400 | 0.4462 | 0.4579 | central |
| 0.8 | 4 | 0.471 | 0.5235 | 0.5318 | central |
| 1 | 0.1 | 0.143 | 0.1660 | 0.1576 | distributed |
| 1 | 0.25 | 0.250 | 0.2895 | 0.2957 | central |
| 1 | 1 | 0.400 | 0.4600 | 0.5000 | central |
| 1 | 4 | 0.471 | 0.5389 | 0.5667 | central |

Work out one row by hand to see where it comes from. With a bias of 1 and $\delta = 1$, the best possible loss is $2/5 = 0.4$. In the central arrangement, the exaggeration is $1/2$, and the noise, $0.5/5 = 0.1$. The loss comes to $0.4 + 0.6 \times 0.1 = 0.46$. In the distributed one, the exaggeration is $2/1 = 2$, and the noise, $2/11 \approx 0.182$. The first term is $4/9 \approx 0.444$, and $b = 11/36 \approx 0.306$. The loss comes to $0.444 + 0.306 \times 0.182 \approx 0.5$. The central one wins by 0.04.

Go back to the table and read the rows where the bias is 0.55. The distributed arrangement wins in all of them, and the difference almost disappears when $\delta$ reaches 4. Now the rows with a bias of 1. With $\delta = 0.1$ the distributed one still wins. From 0.25 the central one takes over. What changes the answer is the combination.

```svg alt="Map with two regions. Deciding at the centre takes the top right, with strong bias and important coordination. Deciding in the areas takes the rest" legenda="Further right, coordination matters more. Further up, each person pulls harder for their own area. The centre wins only in the corner where both are large. Below the dashed line, the areas always win."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="62" y="36" width="310" height="170" fill="#173a30"/><path d="M112.1 36 L112.1 36.0 L114.3 47.1 L116.5 56.5 L118.7 64.7 L120.9 72.0 L123.1 78.4 L125.3 84.0 L127.5 89.1 L138.6 108.3 L151.8 123.1 L165.1 132.9 L178.3 140.0 L191.6 145.4 L204.8 149.6 L218.1 152.9 L231.3 155.7 L244.6 158.0 L257.8 160.0 L271.1 161.7 L284.3 163.1 L297.6 164.4 L310.8 165.6 L324.1 166.6 L337.3 167.5 L350.6 168.4 L363.8 169.1 L372 169.6L372 36z" fill="#322a46" stroke="#c084fc" stroke-width="3"/><path d="M62 36V206H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="62" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">bias towards own area</text><text x="217" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">how much coordination matters</text><text x="62" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">little</text><text x="372" y="228" font-size="15" fill="#a9b7c6" text-anchor="end">a lot</text><text x="54" y="44" font-size="15" fill="#a9b7c6" text-anchor="end">1</text><text x="54" y="210" font-size="15" fill="#a9b7c6" text-anchor="end">0.5</text><text x="54" y="174.57142857142858" font-size="15" fill="#a9b7c6" text-anchor="end">0.61</text><path d="M62 169.6H372" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><text x="270" y="90" font-size="17" fill="#c084fc" text-anchor="middle" font-weight="700">decide at</text><text x="270" y="111" font-size="17" fill="#c084fc" text-anchor="middle" font-weight="700">the centre</text><text x="76" y="194" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">decide in the areas</text></svg>
```

::: limite How far to take this result
There are two areas of the same size, a single conversation, simultaneous decisions and a management with no interests of its own. The authors study variations and show that areas of very different size change the conclusion [@alonso2008]. The model also has no meeting cost, no queue and no legacy. Use it to ask questions, not to derive a number for your company: "do the people at this table gain anything when the other area does well?".
:::

The practical consequence is unusual in texts about architecture. Faced with areas that do not coordinate, there are two remedies. One is to take the decision away from them. The other is to work on the bias: shared targets, a common budget for the common part, people moving between areas. The second acts on $\lambda$ and preserves local knowledge.

## The platform changes the sum without giving an order
There is a way out that neither takes the decision away from the areas nor asks them to think about the whole. A team builds the common part and offers it ready to use. Let $P$ be the cost of building it, paid once, and $b'$ what each area spends to use it.

$$ C_{\text{platform}} = P + n\,b' $$

The important difference lies in $b'$. If using the platform costs an area **less** than making its own, that is, if $b' < a$, each one chooses it out of self-interest. The externality of the part *The idea* disappears from the decision, because what is good for the area has become good for the whole.

| Situation, in days | Each area with its own | Shared, imposed | Platform with $P = 20$ and $b' = 1$ |
|---|---|---|---|
| Hospital: 4 areas, 6 pairs | 42 | 24 | 24 |
| Network with 8 areas and 10 pairs | 74 | 48 | 28 |
| Two areas, 1 pair | 11 | 12 | 22 |

All three rows use the same $a = 3$, $b = 6$ and $t = 5$. The platform wins with scale and loses badly when it is built for two areas. It also has a risk that the formula does not show: $P$ is spent **before** anybody uses it. If the central team gets the areas' needs wrong, $b'$ rises, nobody adopts and the money has already gone. That is why voluntary adoption is also a measure: a platform that grows only through obligation probably has $b' > a$.

## When teams are agile, the conflict shows in the diary
Teams that deliver every two weeks and a department that thinks in years live by different clocks. Uludağ, Kleehaus, Reiter and Matthes interviewed people on both sides, and managers, in five large German companies, across 20 interviews [@uludag2019].

The final question was whether the person would recommend someone from enterprise architecture to an agile team. The study used an index that subtracts those who would not recommend from those who would do so with enthusiasm. Among the 8 team members, the result was −37.5. Among the 13 people from architecture itself, it was 76.9. Among the 4 managers, 100 [@uludag2019, p. 7]. These are tiny numbers, which do not represent German companies. The shape recalls the Dutch study in the part *Predict*: satisfaction grows with distance from the problem.

What the teams asked for helps more than the index. They wanted direct and more frequent contact, a part in defining the target and practical help, not only principles. They found the models too abstract. The people in architecture agreed with much of this and said they had no time [@uludag2019, p. 5-7].

A second study changed the structure to see what would happen. In a payments company with six teams, a single person in architecture decided everything and admitted that the overload delayed decisions. Salameh and Bass gave people in the teams the role of architecture owners, brought them all together in a group and left the company-wide questions with the person who used to decide alone. After nine weeks of observation and six interviews, those who took part reported decisions closer to the teams and more alignment [@salameh2020]. It was one team and two specialist groups, assessed by those who lived through the change.

Both studies point to the same design, which the hospital's yardstick already suggested. A decision that affects only the team stays with the team. One that crosses teams goes to a group made up **of them**. And enterprise architecture keeps its scarce time for what is expensive to undo.

## What real companies do with this choice
Kristina McElheran tested the idea where it interests us, in system purchases. She joined a commercial database about technology, collected from 1996 to 1998, to the United States manufacturing census of 1997. She was left with about 6,700 plants from more than 3,000 companies and checked, for each, whether system purchases were decided there or at the parent company [@mcelheran2010].

| What changes in the plant or the company | What happens to the chance of a local decision |
|---|---|
| The plant weighs more in the company's sales (one standard deviation more) | Rises by almost 22 percentage points, on an average of 62% |
| The plant does something outside the company's main business | Rises by up to 14%, depending on the model |
| The company is in the top quarter for exchange of products between plants, among those that exchange any | Falls by about 7.7 percentage points |
| The whole company is larger in sales (one standard deviation more) | Falls by more than 14 percentage points |

The figures come from pages 24 to 27 of the paper [@mcelheran2010, p. 24-27]. Three details give the study weight.

- **The same company does both.** Among companies with more than 10 plants, 90% had between 15% and 84% of sites deciding for themselves [@mcelheran2010, p. 20]. "We are centralised" hardly ever describes a whole company.
- **There is a contrast test.** Personal computers do not need to be identical for two plants to work together. If the exchange of products centralises purchasing because of the need to coordinate, it should not affect the purchase of PCs. And it did not, in a statistically significant way [@mcelheran2010, p. 28].
- **One prediction of the previous model failed.** The paper did not find the return of local decisions when coordination is extremely important [@mcelheran2010, p. 28]. The theory guides, and that piece of it did not show up in these data.

These are correlations, from American plants in the 1990s. The author shows who decides, not who decides **better**. A company may have centralised out of habit.

## A decade in a bank, with three different answers
The most detailed case we found follows enterprise architecture at Commerzbank, in Germany, from 2008 to 2018. It rests on 218 sets of notes and presentations, public documents and ten interviews from 2017 [@beese2022, p. 96].

**Before 2008.** The area was seen as an ivory tower. One interviewee summed up its reach as defining the version of Java [@beese2022, p. 97].

**From 2008 to 2011, crisis and merger.** The operating result went from a profit of 2,513 million euros in 2007 to a loss of 2,270 million in 2009, and the bank absorbed Dresdner Bank. Money was short and the target was clear. Control was formal: rationed resources, a target architecture defined from above, architects placed inside the merger projects. The bank finished the integration and removed duplicate systems in what was considered a short time [@beese2022, p. 97-98].

**From 2012 to 2016, rebuilding.** With investment and no ready-made target, the team concluded that guidance is not imposed by a drawing. It began to build the target in committees with business and technology. Projects started to ask for help of their own accord [@beese2022, p. 98-99].

**From 2016 to 2018, innovation.** The team grew and worked more through influence. Demand was so high that architects ran short of time to align among themselves, and some formal processes came back [@beese2022, p. 99].

The study's conclusion is that there is no single right way of doing enterprise architecture. There is a combination of controls that has to change when the situation changes. Formal control acts quickly and suits a clear target and scarcity. Informal control is slow and suits a time when nobody knows the target [@beese2022, p. 100-101].

::: limite A case also told by someone who took part in it
One of the authors works at the bank, and the collaboration began in 2008. The article itself says that the analysis is limited to one organisation. There is no identical bank that did things differently to compare with, and the merger may have gone well for other reasons. The case teaches the question "which control suits us now?", not the recipe for each phase.
:::

# linhas
## Why the two conditions multiply
The yardstick in the short text asks for reach **and** cost of undoing. The word "and" has a reason that can be derived.

Suppose a local choice has a chance $q$ of turning out wrong for the whole. If it does, $k$ other areas each suffer $s$ days of harm a month. The error takes $r$ months to undo. The expected harm that the deciding area does not see is:

$$ E = q \cdot k \cdot s \cdot r $$

It is a product. If $k = 0$, nobody else suffers, and $E$ is zero however large $r$ may be: those are the laboratory charts. If $r$ is almost zero, the error disappears before it hurts: that is the reminder time. Adding the two criteria, "reach plus cost of undoing", would put the charts on the table because they are expensive. The product does not.

The shared table costs time. If it consumes $M$ days of work per decision, it is worth taking a choice there when $E > M$. In the hospital, the table takes half a day of four people. If it deals with a single decision, $M = 2$ days, without counting the wait. With $q = 0.3$, $k = 3$, $s = 1$ and $r = 4$ months, the identifier gives $E = 3.6$. It goes to the table. The reminder, with $k = 1$ and $r = 0.05$, gives 0.015. It stays with the team. The values of $q$ and $s$ are invented, and the sum serves to show which questions the yardstick condenses: how likely it is to go wrong, who feels it, how much it hurts and for how long.

## Waiting is a decision too
A high cost of undoing raises a second question: decide now, or wait to learn more? Consider adopting the shared identifier. It costs $K$ days that do not come back. If it works, with chance $p$, it yields $v$ days in the first period and $V$ from then on. If it fails, it yields nothing. Waiting one period reveals whether it works, at the price of losing $v$.

::: teorema When deciding now is worth more than waiting
Suppose that $V > K$. Deciding now beats waiting one period exactly when $p\,v > (1-p)\,K$.
:::

::: demonstracao
Deciding now, the expected value is $p\,(v + V) - K$, because the cost is paid either way. Waiting, the organisation pays $K$ only if it learns that the option works, and does so because $V > K$. The expected value is $p\,(V - K)$. The difference between now and later is $p\,v + p\,V - K - p\,V + p\,K = p\,v - (1-p)\,K$. It is positive exactly under the condition in the statement.
:::

The left-hand side is what is lost by waiting. The right-hand side is the expected regret of having decided early. With $K = 60$ and $v = 20$, the chance of success has to exceed $60/80 = 0.75$. A team that says "I am 70% sure" should wait, or else make the error cheaper.

Making the error cheaper is the most productive work in architecture. If a pilot in two areas reduces the lost part from 60 to 15 days, the chance required falls to $15/35$, about 0.43. The decision is the same, and the way out has become wider. The lesson [aula:relogiodecisao] deals with the deadline for each type of decision.

::: limite Two assumptions that tend to fail
The model assumes that waiting brings information. Often the committee waits and nothing is learnt, and then waiting only costs. It also assumes that the world stands still: while the table thinks, each area creates its own identifier, and $K$ grows. Before postponing, write down what will be found out by the new date, and by whom.
:::

## How enterprise architecture would reach the result
Many texts link architecture to savings or agility with a single arrow. The study of 293 people from 116 organisations in the Netherlands, collected from October 2009 to May 2010, tried to open that arrow up [@foorthuis2016, p. 10-11]. The method estimates several paths at the same time. Each coefficient, called $\beta$, says how many standard deviations the second factor varies, on average, when the first rises by one, with the others held constant.

```svg alt="Diagram with six boxes. Practices point to projects comply and insight into the organisation; from there to capabilities; from there to project and organisation performance. Each arrow has a number" legenda="Follow the arrows downwards. The number is the coefficient of each path. There is no direct arrow from practices to performance. The arrow from insight to project, 0.21, was left out so that it would not cross the others."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><rect x="130" y="10" width="140" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200.0" y="30.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">architecture</text><text x="200.0" y="48.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">practices</text><rect x="12" y="104" width="126" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="75.0" y="124.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">projects</text><text x="75.0" y="142.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">comply</text><rect x="252" y="104" width="136" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="320.0" y="124.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">insight into the</text><text x="320.0" y="142.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">organisation</text><rect x="130" y="196" width="140" height="40" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200.0" y="221.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">capabilities</text><rect x="8" y="286" width="130" height="48" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="73.0" y="306.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">project</text><text x="73.0" y="324.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">performance</text><rect x="250" y="286" width="140" height="48" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="320.0" y="306.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">organisation's</text><text x="320.0" y="324.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">performance</text><path d="M160 58L99.5 98.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M92 103L104.5 101.9L97.9 91.9z" fill="#a9bdd3"/><path d="M240 58L300.5 98.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M308 103L302.1 91.9L295.5 101.9z" fill="#a9bdd3"/><path d="M138 128L242.0 128.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M251 128L240.0 122.0L240.0 134.0z" fill="#a9bdd3"/><path d="M90 152L144.6 189.9" stroke="#a9bdd3" stroke-width="2.5"/><path d="M152 195L146.4 183.8L139.5 193.7z" fill="#a9bdd3"/><path d="M306 152L255.2 189.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M248 195L260.4 193.3L253.3 183.6z" fill="#a9bdd3"/><path d="M166 236L103.4 279.8" stroke="#a9bdd3" stroke-width="2.5"/><path d="M96 285L108.5 283.6L101.6 273.8z" fill="#a9bdd3"/><path d="M234 236L292.8 279.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M300 285L294.7 273.6L287.6 283.3z" fill="#a9bdd3"/><path d="M362 152L362.0 276.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M362 285L368.0 274.0L356.0 274.0z" fill="#a9bdd3"/><path d="M138 316L240.0 316.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M249 316L238.0 310.0L238.0 322.0z" fill="#a9bdd3"/><rect x="88" y="70" width="40" height="19" fill="#0f1419"/><text x="108" y="84" font-size="15" fill="#facc15" text-anchor="middle">0.46</text><rect x="272" y="70" width="40" height="19" fill="#0f1419"/><text x="292" y="84" font-size="15" fill="#facc15" text-anchor="middle">0.34</text><rect x="174" y="108" width="40" height="19" fill="#0f1419"/><text x="194" y="122" font-size="15" fill="#facc15" text-anchor="middle">0.23</text><rect x="84" y="168" width="40" height="19" fill="#0f1419"/><text x="104" y="182" font-size="15" fill="#facc15" text-anchor="middle">0.15</text><rect x="276" y="168" width="40" height="19" fill="#0f1419"/><text x="296" y="182" font-size="15" fill="#facc15" text-anchor="middle">0.62</text><rect x="92" y="248" width="40" height="19" fill="#0f1419"/><text x="112" y="262" font-size="15" fill="#facc15" text-anchor="middle">0.21</text><rect x="264" y="248" width="40" height="19" fill="#0f1419"/><text x="284" y="262" font-size="15" fill="#facc15" text-anchor="middle">0.49</text><rect x="342" y="208" width="40" height="19" fill="#0f1419"/><text x="362" y="222" font-size="15" fill="#facc15" text-anchor="middle">0.28</text><rect x="174" y="296" width="40" height="19" fill="#0f1419"/><text x="194" y="310" font-size="15" fill="#facc15" text-anchor="middle">0.15</text></svg>
```

The important reading lies in what is missing. The architecture practices had **no** relevant direct arrow to performance. They pass through two means: projects following the norms and people understanding the organisation better. The indirect paths can be added up by multiplying the coefficients along each route. The sum is this lesson's own, from the coefficients published in figure 2 of the study, and it assumes linear relationships.

| From practices to | Sum | Total |
|---|---|---|
| Compliance | direct arrow | 0.46 |
| Insight | 0.34 + 0.46 × 0.23 | 0.45 |
| Capabilities | 0.46 × 0.15 + 0.446 × 0.62 | 0.35 |
| Projects | 0.446 × 0.21 + 0.345 × 0.21 | 0.17 |
| Organisation | 0.446 × 0.28 + 0.345 × 0.49 + 0.166 × 0.15 | 0.32 |

Read from top to bottom: each row uses the results of the ones above, with three decimal places so that rounding does not build up.

One more standard deviation in practices goes with about 0.32 in the organisation's performance and 0.17 in the projects'. The study itself stresses this difference: the model explains 59.8% of the variation in perceived organisational performance and 14.0% in project performance [@foorthuis2016, p. 17].

This has a political consequence. The project pays for the effort of following the norm, and most of the gain appears elsewhere. It is the externality of the part *The idea*, now on the good side. Telling a project that "architecture will help you" is a weak promise. An honest one would be: "the gain belongs to the organisation, and that is why we will pay for part of your effort".

## Which practices went with what
The same study tested ten practices, each controlling for the others [@foorthuis2016, p. 17-18].

| Practice | What it was associated with | $\beta$ |
|---|---|---|
| Assessing whether the project follows the architecture | More compliance | 0.28 |
| Management speaking up for the architecture and asking for it | More compliance | 0.26 |
| Organised conversations between architecture and project | More compliance | 0.19 |
| Formal approval of the architecture | **Less** compliance | −0.11 |
| Document templates and a project's starting architecture document | No notable effect | |
| Conversations among architects | More insight into the organisation | see the text |
| Linking each choice to a business objective | More insight into the organisation | see the text |

The last two have positive, significant coefficients in figure 3 of the study. We do not repeat them because the version we read does not make clear which number belongs to which arrow.

The authors themselves add a caution: compliance is not good in itself. Its effect depends on the quality of the architecture [@foorthuis2016, p. 16]. A poor norm, well policed, spreads the error efficiently.

Two other works look at the same mechanism from another angle. Tamm and colleagues, in a review of the literature, sum up four enablers: alignment, available information, resource portfolio and complementarity between resources [@tamm2011]. Lange, Mendling and Recker, with 133 practitioners, conclude that the **anchoring** of the practice in the organisation is the means through which the other factors act [@lange2016]. The names change, and our reading of the three is the same: a document standing still produces no effect.

## Why such similar frameworks appear in such different organisations
The sociology of organisations has an explanation for almost identical lists, committees and diagrams in companies that are nothing alike. Organisations also adopt a practice in order to be seen as serious. The pressure comes from three sides: from **obligation**, such as a law; from **imitation** of those who seem to know what they are doing; and from the **norms of the profession**, learnt in courses and certifications.

Hjort-Madsen used this lens on 12 federal agencies in the United States, all subject to the same requirement, and found three responses [@hjortmadsen2009].

| Response | How many | What the obligation produced |
|---|---|---|
| Accept | 3 | The minimum to receive funding; planning carried on as before |
| Improve | 7 | Use of the requirement to win management's attention and cut repeated technology |
| Transform | 2 | A change in the way of working, because a reform was already under way |

A head of technology in the first group summed up the reason: architecture had to be done in order to get money for projects. The same rule, the same funding, three destinies. The difference lay in what each agency already wanted and was able to do. In the two that transformed themselves, architecture accompanied the change and did not start it.

The research had financial support from the Danish technology agency and from two companies in the sector, as the thesis itself states. The conclusion, hardly flattering to the field's promises, suggests that the support did not bend it.

Looking at things this way changes a practical decision. Before copying another company's committee, ask what type of pressure it was born from. A ritual created to satisfy an audit works well for satisfying an audit.

## Comply, keep quiet or do it on the side
Imposition also produces responses inside projects. Hylving and Bygstad followed three projects in a large public agency and identified three of them: actively complying with the architecture strategy, being loyal and passive, and creating rebel solutions [@hylving2019]. We read the abstract. The translation to the hospital is this lesson's.

- **Those who comply** adopt the identifier and say so when it does not work. This is the response the table imagines everyone will give.
- **Those who keep quiet** agree in the meeting, do not adopt and do not tell. It is the most dangerous one, because the report shows adoption.
- **Those who do it on the side** create the parallel spreadsheet. It tends to be seen as indiscipline, and the spreadsheet is often the only prototype of what the decision should have foreseen.

A healthy table receives more complaints than it discovers spreadsheets. If nobody complains, look for the spreadsheets.

## Who pays for the common part
The sum for the whole may work out and the decision still fail, because the cost was split in a way that somebody does not accept. The problem has a field of its own in cooperative game theory. One well-known method, the **Shapley value**, charges each participant the average of what they add to the cost, considering every order in which the group could have formed. It is the only division that satisfies four properties at once: it adds up to the total cost, treats equals as equals, charges nothing to whoever adds no cost and can be added across projects [@levinger2019, p. 1].

In the example, three areas can create registers alone or together. The values are fictional, in thousands of pounds.

| Who creates the register | Cost |
|---|---|
| Reception alone | 60 |
| Laboratory alone | 40 |
| Pharmacy alone | 20 |
| Reception and laboratory | 75 |
| Reception and pharmacy | 65 |
| Laboratory and pharmacy | 50 |
| All three together | 90 |

Now imagine the areas entering the room one at a time. Whoever comes in pays the amount by which the cost rose on their arrival. There are six possible orders.

| Order of arrival | Reception | Laboratory | Pharmacy |
|---|---|---|---|
| Reception, laboratory, pharmacy | 60 | 15 | 15 |
| Reception, pharmacy, laboratory | 60 | 25 | 5 |
| Laboratory, reception, pharmacy | 35 | 40 | 15 |
| Laboratory, pharmacy, reception | 40 | 40 | 10 |
| Pharmacy, reception, laboratory | 45 | 25 | 20 |
| Pharmacy, laboratory, reception | 40 | 30 | 20 |
| **Sum** | 280 | 175 | 85 |
| **Average, dividing by 6** | 46.7 | 29.2 | 14.2 |

The average is the Shapley value. Compare it with the other two ways to pay:

| Area | Alone | Equal split | Shapley |
|---|---|---|---|
| Reception | 60 | 30 | 46.7 |
| Laboratory | 40 | 30 | 29.2 |
| Pharmacy | 20 | 30 | 14.2 |

An equal split looks fair and breaks the deal: the pharmacy would pay 30 for something it could do alone for 20. If it can, it leaves. With the Shapley value, all three pay less than they would alone, and the saving of 30 is shared among them.

The number does not settle the politics. Somebody has to estimate what each combination would cost, and the areas have an interest in inflating or hiding values, as in Alonso's model. The gain lies in the question the method forces you to ask: "how much would this area pay if it went alone?". If the answer is less than it will pay in the shared option, its resistance is not stubbornness.

## Five ways to influence, and when each one suits
The article on Commerzbank borrows from the sociology of management a list that organises the work of those who look after architecture [@beese2022, p. 94, 100-101]. The hospital column is this lesson's own.

| Form of control | What it acts on | In the hospital | When it tends to suit |
|---|---|---|---|
| Input | Money, people, equipment | The common budget pays only for registers linked to the identifier | There is scarcity and a clear objective |
| Behaviour | Rules, processes, reviews | The project shows its design to the table before signing a contract | The good way is known and can be observed |
| Outcome | Measured targets | Results linked to the wrong person, per month | The measure exists and represents the objective |
| Group | Shared norms and values | The four areas study an incident together | The objective is uncertain and there is time |
| The person | Autonomy and motivation | The pharmacy proposes the pilot and runs it | The team knows more than the table |

The first three are formal, and the last two informal. The study observed that formal ones act faster and informal ones take time. It also observed that informal ones counted even in the crisis, and that even during innovation somebody kept an eye on resources.

A practical use of the table: write down which controls your organisation uses today. If they are all in the same row, usually "behaviour", there is no alternative for when it fails. A committee that only approves and rejects has a single instrument.

## The director makes an exception at her own table
The message reaches Jussara on a Friday, at 6.10 pm: "I have cleared the imaging centre to open with its own patient number. This once. We'll talk on Monday." It is signed by Norma, the director. She created the table of the four areas, and three weeks earlier she signed the single identifier.

The imaging centre opens on Monday, with a health plan that promises forty scans a day. Otávio, who runs it, found out on Thursday that connecting the equipment to the shared identifier would take another week. He did not go to the table. He went to Norma's office.

### Nobody there wants to spoil the decision
**Otávio** has hired eleven people for that Monday, and the health plan may pull out. **Norma** answers for the money that comes in, and forty scans a day pay a lot of salaries. A table that delays the opening would cost her support too. **Noa**, from the pharmacy, agreed to spend more days on the shared number because she was told it applied to everyone. **Jussara** depends on Norma for the table to exist, and it is Norma who has gone over its head.

The sum for the whole fits in two lines, with the costs this lesson has already used. Its own number saves the imaging centre 3 days. It exchanges data with three areas, and each pair without a shared number costs 5 days of translation: 15 days, which will land on people who were not in the room.

### What Jussara answers on Sunday
Silence is tempting. The opening goes ahead, and the table loses strength without anyone announcing it: at the next hard decision, each area will know which door to try. Taking the case to Thursday's meeting, in front of everyone, can also be defended, because the rule is shared. But it would force Norma to choose between backing down in public and undoing the table's authority for good.

Jussara chooses to write before Monday, to Norma alone:

"The opening can go ahead tomorrow. I suggest we record it as an exception, signed by you: the centre uses its own number until the 30th, Otávio answers for the connection, and the opening budget pays for the 15 days of translation. Will you tell the table on Thursday, or would you rather I did it with you beside me?"

**The price.** The exception is still a win for the person who used the side door, and Noa will notice. If the 30th goes by, the second exception will come cheaper than the first. And Jussara has spent some of her credit with the person who keeps her work alive.

### A decision on loan
George Baker, Robert Gibbons and Kevin Murphy start from an awkward claim: inside an organisation, whoever is at the top can always overturn the decision of someone below. Delegated authority, then, cannot be secured by contract. It lives on a repeated promise, which holds for as long as keeping it is worth more than the advantage of breaking it that day [@baker1999].

This is a theoretical model, with no company data, and I read only the abstract. It does not say Norma was wrong: sometimes the person at the top knows something the table does not. It tells you where to look. The useful question is not "does the table have power?". It is "what does it cost Norma to undo one of its decisions?". Today it costs a two-line message. A record with a name, a date and a sum raises that price, and it also serves for the day when the exception is fair.

::: exercicio The exception came from above
The director who sponsors your forum has cleared, by phone, a purchase the forum had turned down. Her reason is good, and nobody told the other areas. Write the message you would send her, in up to six sentences. Then say, in one sentence, what you would do if she did not answer.
:::

::: solucao
One example: "I understand the reason and I don't want to stop the purchase. The other three areas heard a no last week and will find out about this yes. I suggest recording it as your exception, with a ninety-day limit and a name for who pays to adapt. I can bring the text ready. Would you rather tell the meeting, or shall I?" With no answer: "I record what happened, with the date and the reason I heard, send her the text before the meeting and ask whether anything in it is wrong".

**Marking, from 0 to 5.** It recognises a legitimate reason (1). It says who pays for the exception (1). It proposes an end date and a person responsible (1). It leaves her the choice of how to tell people (1). It has a step for silence that is neither keeping quiet nor exposing her (1).
:::

**One step up.** A principal agrees this before the first crisis: "when you need to go over the table's head, and one day you will, how do we do it?". The conversation is lighter while there is no case yet. A director in Norma's chair can notice what she herself created. She set the opening with the health plan without asking the table which connections it needed. Then she rewarded the person who brought the problem in private, on the eve. Otávio learnt the route from her. The repair within her reach is small and costly: on Thursday, to say "that was me", with the end date in the same sentence.

## The decision record, field by field
The hospital's decision can fit on one page. Each field exists because one of the previous sections showed what happens without it.

| Field | Example filled in (fictional) | Which failure it prevents |
|---|---|---|
| Decision | A single identifier for each patient, created at reception | The sentence that each area understands differently |
| Who is affected | Reception, laboratory, pharmacy, wards | The dependency discovered later |
| The fact behind it | 5 of the 6 pairs of areas exchange data every week | Standardising out of taste |
| Options turned down | One identifier per area; translation into an agreed format | Arguing again from scratch |
| Who loses, and how they will be compensated | The laboratory spends 11 extra days; the common budget pays | Silent resistance |
| Cost of undoing | 120 days; a 3-week pilot in two areas reduces it to 25 | A bet with no way out |
| Who answers for it | Iara, until June 2027 | The orphan decision |
| How we will know | Results linked to the wrong patient per month, counted before and after | The feeling of success |
| What makes us review it | Fewer than 3 pairs exchanging data, or a merger with another hospital | The rule that outlives its reason |

The field "who loses" is the least common in document templates and the one that best explains a decision's fate. The third field comes straight from the model in the part *The idea*: below 3 pairs, the right decision changes. The lesson [aula:repositorio] shows where to keep this record so that somebody can find it.

# quebre
## What the evidence does not allow us to claim
The question "does enterprise architecture work?" still has no causal answer. It is worth looking at the type of proof available, because the figures travel without their limits.

| Claim in circulation | Where it comes from | Why it does not prove a cause |
|---|---|---|
| Benefits grow with maturity | Ratings from 0 to 5 given by heads of technology in 100 firms [@rossweill2005, p. 1-3] | Whoever gives the mark answers for the area being marked |
| Good IT governance brings profits 20% higher | A comparison between firms with a similar strategy [@weillross2004, p. 1] | A profitable firm may have more time and money to get organised |
| Architecture practices lead to performance | A single questionnaire, with perceptions [@foorthuis2016, p. 10-12] | Everything measured on the same day, by the same person |
| Having access to architects increases perceived value | 47 responses in Finland, in 2023 [@tiitinen2024, p. 6-8] | A small sample and many combinations tested |

Four threats appear in almost all of them.

1. **Who answers.** In the Dutch study, the invitations went out through technology companies and architecture conferences, and 293 of the 2,500 people invited gave valid answers [@foorthuis2016, p. 11]. Those who had given up the practice were unlikely to be in those groups.
2. **Reverse causation.** An organisation that already works well can afford to keep an architecture team.
3. **The same questionnaire measures cause and effect.** An optimistic person gives high marks on both sides and creates a correlation.
4. **Attribution.** United States agencies said they did not know how to separate the effect of architecture from that of planning, budgeting and project management, which happened together [@gao2012, p. 20].

All four apply to the book by Ross, Weill and Robertson. It rests on case studies and questionnaires from 1995 to 2005 [@ross2006, p. ix-xi]. The strategic gain is a measure of perception, taken from 103 companies [@ross2006, p. 211]. One point is in its favour: the profit people declared was checked, and it moves with three years of financial results [@ross2006, p. 209]. One is against: the list of sponsors of the research centre includes ING, MetLife and TD Banknorth, which the book presents as examples [@ross2006, p. ix, xii]. And the rule of never skipping a stage comes from observed cases, with no test [@ross2006, p. 81-82].

Even so, one comparison in the book speaks to the Dutch research. In the 25 companies with the highest declared gain, 81% of projects had someone from architecture on the team. In the other 78, the figure was 49% [@ross2006, p. 110]. Both studies point to contact with the project. The difference lies with senior management: the book asks whether it defines, follows and can describe the architecture, and the Dutch study also measured **formal approval**, which came with less conformance. Presence and a rubber stamp are different things. This bridge between the two is the lesson's.

Dissatisfaction is also data. In the Finnish survey, about 70% disagreed that they were satisfied with current practices, while 72.3% completely agreed that architecture is a possibility for their organisation [@tiitinen2024, p. 7]. People believe in the idea and do not like what they have.

## United States: architecture by obligation, results without measurement
The American law of 1996 and the guidance that followed obliged agencies to have an architecture. In 2012, the audit office of Congress examined 27 of them. All had defined, in full or in part, what theirs was for. Eleven had some method or metric for outcomes. Five had measured and reported some outcome [@gao2012]. The other 22 had not reported outcomes to senior management [@gao2012, p. 19].

```svg alt="Four bars: 27 agencies examined, 27 defined what it is for, 11 have a method or metric, 5 measured and reported" legenda="Count from top to bottom. The first drop comes between saying what it is for and choosing a metric. Defining, measuring and reporting count in full or in part."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="16" y="36" width="310.5" height="20" rx="4" fill="#a9b7c6"/><text x="16" y="29" font-size="15" fill="#d3dde8" text-anchor="start">examined</text><text x="336.5" y="52" font-size="17" fill="#a9b7c6" text-anchor="start" font-weight="700">27</text><rect x="16" y="90" width="310.5" height="20" rx="4" fill="#6aaeff"/><text x="16" y="83" font-size="15" fill="#d3dde8" text-anchor="start">defined what it is for</text><text x="336.5" y="106" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">27</text><rect x="16" y="144" width="126.5" height="20" rx="4" fill="#facc15"/><text x="16" y="137" font-size="15" fill="#d3dde8" text-anchor="start">have a method or metric</text><text x="152.5" y="160" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">11</text><rect x="16" y="198" width="57.5" height="20" rx="4" fill="#fb8b8b"/><text x="16" y="191" font-size="15" fill="#d3dde8" text-anchor="start">measured and reported</text><text x="83.5" y="214" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">5</text></svg>
```

One detail explains part of the funnel. In 2009, to reduce the reporting burden, the central office stopped requiring agencies to send a self-assessment of the completion, use and results of their architecture [@gao2012, p. 5]. The obligation to produce remained. The obligation to show what it had been good for went away.

The Department of Defense is the most quoted case. The audit reported that, between 2001 and 2005, the programme to modernise business systems spent hundreds of millions of dollars on an architecture and on investment control structures that had limited value [@gao2011]. The 2011 report recognises progress and lists problems that remained.

What is not known: how much the agencies would have spent without an architecture. The audit shows an absence of measurement, and an absence of measurement is not a measurement of failure.

## Brazil: a framework that ended without anyone knowing why
Brazil's federal government tried too. The discussion of an enterprise architecture framework to support interoperability, called FACIN, began in 2011 in the governance group for interoperability standards. There were five forums between 2014 and 2017, a public consultation and a reference model. The last updates date from 2018. Then the pages went offline, and the study that rebuilt the story treats the case as a discontinuation [@vilelacury2023].

The article analysed documents and transcripts of the forums. Two findings are useful to any organisation.

- **Benefits were discussed a great deal, and barriers very little.** The article suggests that the lack of this critical analysis may help to explain the end of the agenda. It is a hypothesis, stated as a hypothesis.
- **Support from senior management appears as a difficulty in adopting the framework, and not among the problems that justified adopting it.** Those who defended architecture saw the problems it would solve. The problem that would bring it down appeared only when the talk turned to implementation.

Compare this with the part *Line by line*. A complete framework, with four components and a public consultation, is a document. The studies say that the effect passes through projects that comply and people who understand. The available text shows no decisions made because of FACIN, and we found no other evaluation in this search.

Smaller Brazilian studies tell similar stories. A dissertation at PUC-Rio linked an architecture process to the technology plan and assessed the suggestions through interviews; the author himself says that the execution in a real case was not followed up [@chequer2013, p. 95]. Another, at an agricultural cooperative in Paraná, found critical processes already mapped that few people knew or used [@rodrigues2018, p. 127].

## Brazil: one identifier per person, decided late
The hospital in this lesson is invented. Its problem happened, on a national scale, in Brazil's public health system, the SUS.

In September 2025, two ministries announced that the SUS register would be unified with the CPF, the individual taxpayer number. The announcement reported 54 million records already deactivated. The target was to deactivate 111 million duplicate or inconsistent records by April 2026 and end up with 229 million, in line with the number of CPFs [@agenciagov2025]. Adding the two figures, the starting point was about 340 million records. In December 2026, we did not find in this search an official account showing whether the target was met.

```svg alt="Three bars: about 340 million at the starting point, 286 in September 2025 and a target of 229 million" legenda="The bars are records, not people. The 340 and the 286 are this lesson's sums from the figures in the announcement: 229 plus 111, and 340 minus 54."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><rect x="16" y="34" width="313" height="24" rx="4" fill="#fb8b8b"/><text x="16" y="27" font-size="15" fill="#d3dde8" text-anchor="start">starting point</text><text x="336.8" y="52" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">340</text><rect x="16" y="92" width="263" height="24" rx="4" fill="#facc15"/><text x="16" y="85" font-size="15" fill="#d3dde8" text-anchor="start">September 2025</text><text x="287.12" y="110" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">286</text><rect x="16" y="150" width="211" height="24" rx="4" fill="#34d399"/><text x="16" y="143" font-size="15" fill="#d3dde8" text-anchor="start">target for April 2026</text><text x="234.68" y="168" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">229</text><text x="16" y="206" font-size="15" fill="#a9b7c6" text-anchor="start">million records</text></svg>
```

The choice rests on a law. Law 14,534 of 2023 establishes the CPF as the single and sufficient number to identify a person in public service databases, and names the national health card among the documents in which it must appear [@lei14534, art. 1]. It is an enterprise architecture decision made by Congress: national reach, a very expensive way back and divergent local interests.

The case teaches four things.

1. **Postponing has a price.** Each year with parallel records increased the work of joining them. It is the $K$ that grows while people wait.
2. **Identifying is different from caring for.** The announcement lists situations in which the CPF cannot be used, such as part of the care for homeless, indigenous, riverside, foreign or unconscious people, and provides for a temporary record [@agenciagov2025]. The shared option should never become a closed door.
3. **What is shared concentrates risk.** A number that links everything makes care more joined up, and surveillance too. Purpose is the subject of [aula:lgpd].
4. **A smaller register does not prove better care.** The announcement reports records, not errors avoided. The source is the government itself, which has an interest in showing progress.

## Brazil and Colombia: the standard exists, adoption is another conversation
The technical side of the problem received an early answer in Brazil's government. The country has a system that coordinates the technology departments of the federal executive, called SISP, and a set of interoperability standards, the e-PING. In 2012, the central office asked the sector bodies whether their sites, systems and infrastructure followed those standards. Of 28 bodies, 21 answered. Only 1 agreed completely and 5 agreed in part. Eleven neither agreed nor disagreed, and 4 disagreed in part [@egti2012, p. 46, 50].

The most frequent answer is the one that teaches most. Eleven bodies chose the middle of the scale to speak about their own environment. It may have been prudence, since the questionnaire came from the office that coordinates them, although they were free not to identify themselves. It may be that nobody knew. In both cases, the central table would be making decisions without knowing the ground. The document also has percentages swapped between two rows of this question, and that is why we quote the counts.

In Colombia, Cruz Bueno and Briceño Pineda reviewed the international literature to guide public bodies that were beginning to adopt enterprise architecture. They found three families of factors: social, such as culture, communication and the perception of objectives; administrative, such as management support, budget and political vision; and technical, such as interoperability and a common vocabulary. The conclusion asks for the first two to receive the same weight as the third [@cruzbueno2014, p. 73-74]. It is a review of texts, with no Colombian field data.

We looked for, and did not find in this search, a ruling by Brazil's federal audit court that assesses enterprise architecture as a practice, or a Latin American study that measures its effect before and after. What exists describes adoption, factors and intentions.

## United States, again: the harm of not having one
So far the failures have been of architecture made and not used. The opposite case is also documented. In mid-2001 the American federal police, the FBI, began a programme to modernise computers, networks and the system for investigative cases. The budget went from 379.8 to 581.1 million dollars. The new case system would consume 170 million, and in February 2005 the Department of Justice's internal audit saw neither a deadline nor a clear prospect of completion [@oig2005].

The audit listed the causes: requirements that were poorly defined and slow to evolve, contracting weaknesses, weak management of investments, **the lack of an enterprise architecture**, constant changes of leadership, unrealistic deadlines, little integration between the parts and earlier warnings left unresolved [@oig2005].

Architecture appears as one cause among eight. Those who sell architecture quote the fourth and forget the other seven. A more useful reading notices that several of them are the same illness: nobody answered for the whole. Requirements, contracts, deadlines and integration were decided at different tables. An architecture document, alone, would not have brought those tables together. The report does not say how much of the loss belonged to each cause.

Put the two American cases side by side. The Department of Defense spent a great deal on an architecture that guided little. The FBI spent a great deal without one. What was missing in both was somebody with the authority to use a view of the whole in real decisions.

## The table can cause harm too
Texts about architecture usually tell what happens without it. There are losses that it creates.

- **The queue.** Every decision that goes up waits. The cost of waiting falls on the people who use the service, who are not in the room.
- **Capture.** Whoever prepares the options chooses the result. A powerful area can turn its own system into the "common standard" and pass the cost of adapting to the others.
- **The erasure of the local.** The pharmacy that serves a remote community has needs that vanish in the average. In the model by Alonso and colleagues, that is the term $(d - \theta)^2$, and management tends to give it less weight when coordination matters a great deal.
- **The norm for other people.** In the study by Kotusev, Kurnia and Dilnutt, principles, standards and technical reference models circulated among architecture professionals and did not build a bridge to the business [@kotusev2023, p. 7]. Those obliged to comply may not even know that they exist.

One question protects against all four: "who pays for this decision and is not here?". If the answer has a name, invite the person or record the absence.

::: debate Enterprise architecture debt
Hacks and colleagues propose to call the distance between the current state and a hypothetical ideal state enterprise architecture debt [@hacks2019]. The metaphor helps to talk about future cost with senior management. The difficulty lies in the word "ideal": following Hayek and Alonso's model, nobody knows the whole ideal, and each area would describe a different one. A more defensible use compares the current state with **a decision already made and recorded**. Then there is something concrete to measure. This caveat is the lesson's own. Debt inside software is the subject of [aula:divida].
:::

# agora
## The Monday routine
This routine brings together what the previous parts support. It fits into a morning and needs no tool.

1. **Gather the week's choices**, in the words of whoever brought them. One line per choice.
2. **Ask each area for reach and cost of undoing**, on separate sheets. Keep the divergences.
3. **Check the fact that decides.** For something shared, count how many pairs of areas really exchange it.
4. **Separate.** Reach beyond one area and an expensive way back go to the table. The rest stays with the team, and this is said out loud.
5. **At the table, write three options**, including "do nothing" or "translate into an agreed format".
6. **Ask who loses** and decide whether there will be compensation.
7. **Look for a way to make undoing cheaper** before asking for more certainty.
8. **Record** it with an owner, a measure and a condition for review.

When not to use it: in an organisation with a single team, in an emergency or when the areas exchange nothing. In those cases the table is pure cost.

::: exercicio Classify and justify
A network of four libraries has five choices: (a) the time of each branch's storytelling session; (b) the number on the borrower's card; (c) the climate control system in the branch that holds rare books; (d) for how many years to keep borrowing history; (e) the colour of the spine label, which the four buildings use to return one another's books. Say what goes to the table, with reach and cost of undoing.
:::

::: solucao
**(a)** stays with the branch. A reach of one, a cheap way back.

**(b)** goes to the table. All four branches store the number, and changing it later means redoing cards and history.

**(c)** stays with the branch, although it is expensive. The cost and the benefit live in the same place. It goes to the budget, not to the architecture table.

**(d)** goes to the table. Deleting cannot be undone, and the history reveals reading habits, which brings data protection law into the conversation.

**(e)** is the case that divides opinion. The reach is four branches. The way back depends on the collection: relabelling 2 thousand books is an afternoon, and 200 thousand is a project. A good answer says which number is missing. Marks are lost by deciding without asking for it.
:::

::: exercicio Find the turning point
Six areas spend 4 days each to create a register of their own, or 7 days each to use a shared one. Each pair that exchanges data costs 3 days of translation. (1) From how many pairs does the shared one win? (2) Today there are 5 pairs, and the plan foresees 9 within a year. What do you do? (3) What if translating into an agreed format costs 2 days per area?
:::

::: solucao
**(1)** The shared one wins when $m \cdot 3 > 6 \cdot (7 - 4) = 18$, that is, with more than 6 pairs. From 7 upwards.

**(2)** Today, separate costs $24 + 15 = 39$, and shared, $42$. With 9 pairs, separate costs $24 + 27 = 51$, against 42. The answer depends on how certain the plan is. If the chance of reaching 9 pairs is high, choosing the shared one now avoids converting later. If it is low, stay separate and write down the condition: "when the seventh pair appears, the decision comes back to the table".

**(3)** Translating into an agreed format costs $6 \cdot (4 + 2) = 36$ days, with any number of pairs. That is less than the 42 of the shared one and less than today's 39. The exercise shows that in the dispute between "one each" and "one for all" both answers may be wrong. What has not been counted is the upkeep of the format, which somebody has to take on.
:::

::: exercicio Decide now or wait
Changing how documents are stored costs 90 days that do not come back. If it works, it avoids 30 days of rework in the first year. The team estimates a 60% chance. A one-quarter pilot costs 10 days and leaves the lost part, in case of failure, at 20 days. (1) By the rule in the part *Line by line*, do you decide now or wait? (2) Does the pilot change the answer? (3) Which assumption of the rule does the pilot break?
:::

::: solucao
**(1)** Chance required: $K/(K+v) = 90/120 = 0.75$. With 0.60, wait.

**(2)** With the loss reduced to 20 days, the chance required falls to $20/50 = 0.40$. The estimate of 0.60 passes. The pilot's 10 days enter the sum: in case of failure the loss is 30 days, the requirement rises to $30/60 = 0.50$, and the decision holds. If somebody corrected the estimate to 0.45, it would not pass.

**(3)** The rule assumes that everything is paid at once. The pilot splits the payment and buys information in the middle. The calculation above is an approximation: a complete model would have two stages, with the chance updated after the pilot.
:::

::: exercicio Impose, offer or leave alone
A network of schools has 10 sites. Making its own student register costs each site 4 days. Adopting a shared one, by order of management, costs 9 days per site. There are 8 pairs of sites that exchange students, and each pair costs 6 days of translation. A platform would cost 35 days to build and 2 days per site to use. (1) Which option is cheapest for the network? (2) Which would each site choose alone? (3) What happens if the estimate of 2 days is wrong and the real figure is 5?
:::

::: solucao
**(1)** Separate: $10 \times 4 + 8 \times 6 = 88$. Shared, imposed: $90$. Platform: $35 + 20 = 55$. The platform wins comfortably. Notice that imposing the shared one is the **worst** option, by a small margin.

**(2)** A site compares 4, 9 and 2, and chooses the platform, because 2 is less than 4. If the platform does not exist, it chooses its own, and this time that is right for the network too.

**(3)** With 5 days, the network would still gain if everyone adopted: $35 + 50 = 85$, against 88. But each site compares 5 with 4 and prefers its own. The platform would stand empty, with 35 days already spent. Management would have to impose it or pay the difference, 1 day per site. That is why it is worth testing the 2 days at one site before spending the 35.
:::

::: exercicio Read the study as a reviewer
A consultancy shows a survey of 60 of its clients: companies with an "architecture office" report 25% more projects on time. It proposes to create yours. Write four objections and, for each, the data that would settle it.
:::

::: solucao
**Selection.** They are its clients, and those who were dissatisfied may have left. Data: results from those who ended the contract.

**Reverse causation.** Organised companies deliver on time and also create offices. Data: deadlines of the same companies before and after.

**Measurement.** "Report" is the perception of whoever created the office. In the Netherlands, creators of the architecture gave better marks than its users [@foorthuis2010, p. 11]. Data: project records, with the same definition of deadline.

**What the treatment is.** "Office" may mean reviewing projects, drawing maps or approving purchases. The studies associate benefit with specific practices [@foorthuis2016, p. 17-18]. Data: what each office does in a week.

A fifth objection earns extra credit: 25% of what? From 40% to 50% of projects, or from 40% to 65%?
:::

::: exercicio Qualifying question: the group that bought two clinics
The Mirante Group is fictional. It is a network of three hospitals, with a shared patient register for six years, that bought two imaging clinics. These are the data available, and they do not agree with one another.

- The finance director says that keeping three registers costs £1.2 million a year. The figure came from the supplier of the single register.
- The clinics say that migrating would stop their appointments for three weeks. A similar migration, in another network, stopped them for four days.
- Of the clinics' patients, 22% have already been to one of the hospitals, in a sample of 400 names compared by hand.
- The patient safety team recorded, in one year, 9 results linked to the wrong person in the hospitals and 4 in the clinics. Nobody knows whether the clinics record everything.
- The two clinic managers have a bonus based on the number of tests in the year.
- One of the three hospitals uses an old version of the register and wants to leave it.

In up to two pages: recommend a decision, say which evidence weighs most and what it does not prove, deal with the incentives and write the condition that would make you change your mind.
:::

::: solucao
There is more than one defensible answer. Three are common.

**A. Migrate the clinics to the shared register.** It is strong if the argument is safety and the 22% overlap, not cost. It needs a pilot in one clinic, a date outside the peak and a change to the bonus for the period.

**B. Keep the registers and link patients through a common index.** It is the agreed-format option. It solves the 22% who pass through both sides and protects the appointments. The price is keeping the index and accepting linkage errors. It has to say who reviews the doubtful cases.

**C. Postpone for six months with a discovery plan.** It is defensible only with questions and dates: measure the overlap with a larger sample, visit the network that stopped for four days, audit the recording of incidents. "Wait and see" without this does not pass.

**How to read the data.** The £1.2 million comes from whoever sells the solution. The three weeks come from whoever does not want to migrate. The 22% is the cleanest evidence. With 88 cases out of 400, an approximate 95% interval runs from 18% to 26%, if the sample was drawn at random, which the question does not say. The 9 and 4 incidents cannot be compared, because the number of tests and the discipline of recording are missing. A low number may be a sign that nobody writes things down.

**What sets an excellent answer apart.** It notices that the "shared" register is no longer shared, because one hospital wants to leave, and asks why before growing on top of it. It treats the bonus as part of the architecture: as long as a manager loses money by migrating, the decision made at the table will be undone in the diary. And it names who pays for the wait, which is the people being cared for.

| Criterion | Weight |
|---|---|
| Clear recommendation, with options turned down and reasons | 25% |
| Assessment of the origin and limits of each piece of data | 30% |
| Incentives and compensation | 20% |
| Reducing the cost of undoing | 15% |
| A review condition that can be observed | 10% |
:::

## A research project that fits into one term
**Question.** In one organisation, were decisions that went through the shared table reversed less often than similar decisions that did not?

**Data.** The decision records of the last three years, with date, areas affected and whether the decision was reversed or worked around within 12 months. If there are no records, minutes and change requests will do, with some loss.

**Method.** Two people classify reach and cost of undoing without knowing what happened afterwards. Their agreement is measured. Then decisions of similar reach and cost are compared, with and without the table.

**Threats to validity.** The table receives the hardest cases, which would make the practice look worse than it is. Decisions worked around in silence do not appear in the records. One organisation does not represent the others.

**What makes it feasible.** It depends neither on an opinion survey nor on financial data. Ask for permission, remove people's names and agree beforehand on who may read the results.

# lembrar
## What is well supported and what is not
| Claim | Support today |
|---|---|
| Sensible local choices can add up to a worse result for the whole | Proved, given the assumptions of the model |
| Coordinating a great deal does not oblige you to centralise | Proved in a model with two areas [@alonso2008] |
| Companies leave system purchases with those who weigh most and centralise when units depend on one another | Measured, as a correlation, in thousands of plants [@mcelheran2010] |
| Assessing projects, management support and conversation go with following the architecture | Measured through perception, in one country [@foorthuis2016] |
| The same obligation produces anything from window dressing to reform, depending on what the organisation already wanted | Observed in 12 agencies of one country [@hjortmadsen2009] |
| Following the architecture causes better results | Open |
| One famous method is better than another | We found no empirical comparison in this search |

## Open questions and how to investigate them
::: aberto The causal effect
What is missing is a study showing what would have happened without the practice. **Question:** does reviewing projects from the point of view of the whole reduce rework between areas? **Method:** introduce the review in different units, on dates drawn at random, and compare each with itself and with those still waiting. **Data:** rework and incidents between areas, counted in the same way everywhere. **Threat:** units that are waiting learn from the first ones. **What would change the conclusion:** an effect close to zero, with a narrow interval, would bring down much of the field's discourse. In 2024 Tiitinen and colleagues ask for precisely this combination of perception and objective metrics, such as decision audit trails [@tiitinen2024, p. 1].
:::

::: aberto The value of what did not happen
Architecture tends to prevent things: the second purchase, the integration that never had to exist. Martin Meyer's thesis, at Dublin City University, built a method to assess the business value of architecture with a partner company and starts from the difficulty of measuring something that is largely intangible [@meyer2015, p. 1-2]. **Question:** can an avoided cost be estimated without inventing it? **Method:** record, on the day of the decision, the forecast for the options turned down and compare it with organisations that chose them. **Threat:** the temptation to pick the worst alternative as the comparison.
:::

::: aberto Pressure, norm and imitation
Haki, Beese, Aier and Winter simulated how systems architecture evolves when local actors, with goals of their own, respond to coercion, to norms and to imitation of their neighbours [@haki2020]. **Question:** in which type of organisation does coercion cost more than imitation? **Method:** calibrate a simulation with the real history of adoption of an internal standard. **Data:** adoption dates per team. **Threat:** several mechanisms produce the same adoption curve.
:::

::: aberto Language models reading the architecture
In 2026, Pagels, Hacks and Bemthuis tested language models at finding signs of architecture debt in loose documents. The documents were synthetic. When there was no problem, the model tuned to run inside the company almost always reported one: a false positive rate of 0.95 in the first run and 1.00 in the second, with precision of 0.26 and 0.19. The commercial model used for comparison was more precise [@pagels2026, p. 6]. **Question:** does the tool improve people's decisions or only lengthen the list of alerts? **Method:** draw lots for meetings with and without the tool and compare dependencies discovered in time. **Threat:** synthetic documents are cleaner than real ones.
:::

## What to carry into the next lesson
Enterprise architecture exists because of a mismatch between who decides and who feels it. The yardstick of reach and undoing shows where it can happen. The number of real links shows whether it does. The record shows whether the organisation learnt.

One piece is missing. If every decision needed a meeting, the table would bring the hospital to a halt. The lesson [aula:principios] shows how a decision made once can guide a hundred others, and what happens when it becomes a slogan on the wall.

If somebody asks what you do when you look after this, a defensible answer is: "I help the areas to see the cost that each creates for the others, before it becomes expensive". Notice what the sentence does not promise. It does not say that you know more than the areas, nor that the savings have already been proved.
