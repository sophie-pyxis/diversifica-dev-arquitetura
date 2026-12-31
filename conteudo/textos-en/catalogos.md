# ideia
## The three sheets hold the same relation in different ways
The first pass gave each artefact a question. What remains is to say what they are inside, because that is where you find out what each one loses.

Take two sets: $A$, the applications, and $D$, the data. "Enrolment creates pupil" links one element of $A$ to one element of $D$. The set of all such links is a **relation**, $R \subseteq A \times D$. The sign $\times$ means "every possible pair"; $\subseteq$ means "some of them".

::: definicao Catalogue, matrix and diagram, in this lesson
A **catalogue** is a set with attributes: the list of $A$ and, for each item, what is known about it. A **matrix** is the relation $R$ written out in a grid, with one cell for every possible pair, including the pairs that are not linked. A **diagram** is the same relation drawn as points and lines, in which only the linked pairs appear.
:::

The last sentence holds a difference that is often missed. In the matrix, absence takes up room: there is a cell for "Transport and pupil", and someone has to decide what to write in it. In the diagram, absence is a missing line, and nobody notices a line that is not there. That is why the matrix is a tool for asking and the diagram a tool for explaining.

```svg alt="At the top, four application names in boxes; in the middle, a grid of two data items by four applications with four marks and four dashed empty cells; at the bottom, the same applications joined by lines to pupil and route" legenda="Read from top to bottom. The dashed cells in the grid are questions waiting for an answer. In the drawing below they vanish: a missing line draws nobody's attention."
<svg viewBox="0 0 400 388" font-family="system-ui"><rect width="400" height="388" fill="#0f1419"/><text x="16" y="28" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Catalogue: what exists</text><rect x="16" y="40" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="59" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">Enrol</text><rect x="110" y="40" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="153" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">Meals</text><rect x="204" y="40" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="247" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">Library</text><rect x="298" y="40" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="341" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">Transp.</text><text x="16" y="104" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Matrix: every pair</text><text x="166" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">Enrol</text><text x="226" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">Meals</text><text x="286" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">Library</text><text x="346" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">Transp.</text><text x="120" y="164" font-size="15" text-anchor="end" fill="#e6edf3">pupil</text><rect x="138" y="142" width="54" height="30" rx="4" fill="#17202c" stroke="#64748b" stroke-width="2"/><circle cx="165" cy="157" r="8" fill="#facc15"/><rect x="198" y="142" width="54" height="30" rx="4" fill="#17202c" stroke="#64748b" stroke-width="2"/><circle cx="225" cy="157" r="8" fill="#facc15"/><rect x="258" y="142" width="54" height="30" rx="4" fill="#17202c" stroke="#64748b" stroke-width="2"/><circle cx="285" cy="157" r="8" fill="#facc15"/><rect x="318" y="142" width="54" height="30" rx="4" fill="#0f1419" stroke="#475569" stroke-width="2" stroke-dasharray="4 4"/><text x="120" y="200" font-size="15" text-anchor="end" fill="#e6edf3">route</text><rect x="138" y="178" width="54" height="30" rx="4" fill="#0f1419" stroke="#475569" stroke-width="2" stroke-dasharray="4 4"/><rect x="198" y="178" width="54" height="30" rx="4" fill="#0f1419" stroke="#475569" stroke-width="2" stroke-dasharray="4 4"/><rect x="258" y="178" width="54" height="30" rx="4" fill="#0f1419" stroke="#475569" stroke-width="2" stroke-dasharray="4 4"/><rect x="318" y="178" width="54" height="30" rx="4" fill="#17202c" stroke="#64748b" stroke-width="2"/><circle cx="345" cy="193" r="8" fill="#facc15"/><text x="16" y="252" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Diagram: only linked pairs</text><rect x="16" y="266" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="59" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Enrol</text><rect x="110" y="266" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="153" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Meals</text><rect x="204" y="266" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="247" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Library</text><rect x="298" y="266" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="341" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Transp.</text><rect x="90" y="340" width="96" height="32" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="138" y="361" font-size="15" text-anchor="middle" fill="#e6edf3">pupil</text><rect x="270" y="340" width="96" height="32" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="318" y="361" font-size="15" text-anchor="middle" fill="#e6edf3">route</text><path d="M59 296L115 339" stroke="#a9bdd3" stroke-width="2.5"/><path d="M153 296L138 339" stroke="#a9bdd3" stroke-width="2.5"/><path d="M247 296L161 339" stroke="#a9bdd3" stroke-width="2.5"/><path d="M341 296L318 339" stroke="#a9bdd3" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M59 296L115 339"/></circle></svg>
```

Jill Larkin and Herbert Simon named this situation in 1987. Two representations have **informational equivalence** when each can be rebuilt from the other. They have **computational equivalence** when, in addition, whatever can be concluded quickly from one can also be concluded quickly from the other [@larkin1987, p. 67]. The first can exist without the second. Jatobá's matrix and a diagram with the same pairs hold the same information, and the question "who else creates this data?" costs a glance along one row in the matrix and a hunt for arrows in the diagram.

The paper carries a warning that consultancy slides tend to leave out. The gain from a diagram depends on how it was built and on who is reading. An arbitrary drawing does not inherit the advantage by being a drawing [@larkin1987].

## The idea was born to divide up systems, in the 1970s
The trio is often presented as an invention of TOGAF. Svyatoslav Kotusev followed the documents backwards and found a family. IBM's Business Systems Planning already worked with relationship matrices, networks of systems and flowcharts. Enterprise Architecture Planning, which came later, used lists, relationship matrices and diagrams. TOGAF speaks of catalogues, matrices and diagrams [@kotusev2016, p. 34]. The name of the first piece changed.

The original use helps to explain the matrix. Data planning in the 1980s noted, for each process, the data it uses or creates. It then gathered the data that travelled together, in an **affinity analysis**, and drew the boundaries of the systems around those groups [@goodhue1990]. The matrix decided where to cut. Anyone who fills one in today with no cut in view is repeating the gesture without the reason.

The same researchers, from MIT and Minnesota, who described the method also followed those who applied it. The outcome appears in the part on what goes wrong, and it is not encouraging.

::: limite What was not read at the source
The pages of the TOGAF standard that define the three forms require registration, and this lesson has not read them in full. The lineage above comes from historical work by Kotusev, who is an open critic of the frameworks. What is claimed here is that the three forms exist and in which order they appeared. It is not a verdict on the standard. The standard itself is the subject of [aula:togafpartes].
:::

## Three ways of classifying artefacts, with three consequences
The split into catalogue, matrix and diagram looks at **form**. There are at least two others, and each changes what the architect does on Monday.

**By role in the decision.** Kotusev studied 27 organisations and classified what he found by content, audience, use, life cycle and purpose. He counted 288 artefacts, about 10.7 per organisation. Twenty-one were unique. The other 267 fitted into 24 types [@kotusev2019, p. 106]. No type is called "catalogue" or "matrix". They are called inventory, system portfolio, landscape diagram, roadmap, principles. The form became a detail.

**By pressure.** Stefan Bischoff, Stephan Aier and Robert Winter, of St Gallen, crossed two questions: how much an artefact is used, and how much its use grows when someone demands it. Four classes came out, and the names say it all: the shelf-warmers, the superstars, the annoyances and those that benefit from pressure [@bischoff2014, p. 5]. Kotusev criticises the foundation: the 26 artefacts in the questionnaire were taken from TOGAF with no apparent justification [@kotusev2019, p. 105]. The result on the application by data matrix is the most awkward in this lesson, and it has a section of its own.

| Classify by | Question that guides you | Mistake it prevents | What it fails to see |
|---|---|---|---|
| Form | List, grid or drawing? | Using a drawing where a grid was needed | Whether anyone uses it |
| Role | Who decides what with this? | Keeping an artefact with no audience | How the form helps or hinders reading |
| Pressure | Would anyone read it if nobody asked? | Mistaking obedience for usefulness | The artefact that is rare and vital |

This lesson chooses by the decision, which is the second row, and uses the first to settle the format. The third works as an audit: once a year, ask what would happen if the pressure stopped.

## Libraries got there first, and started from the person searching
The people who have studied catalogues longest are not in technology. They are in library science, and the current reference model of that field's international federation starts from a different place. Before it lists any fields, it lists **the user's tasks**: find, identify, select, obtain and explore [@ifla2017, p. 15]. Data that serve only the internal administration of the collection are left out of the model, on purpose [@ifla2017, p. 15].

Translate that to a company's applications, and the translation is this lesson's own:

1. **Find.** "What systems do we have for school meals?" Needs a name, nicknames and a purpose.
2. **Identify.** "Is this 'School Web' the same as 'SW2'?" Needs a unique code and former names.
3. **Select.** "Which of the two will do?" Needs an owner, a status, a cost and any obligation.
4. **Obtain.** "Whom do I talk to for access?" Needs a contact and a route.
5. **Explore.** "What else depends on it?" Needs the links, that is, the matrix.

The gain is immediate. A field that helps with none of the five tasks is in the catalogue out of habit. And item 5 explains why the list on its own is frustrating: exploring is a task about relationships, and the list has none.

## Neighbours the three are confused with
| Thing | What it is | How it differs from the three artefacts |
|---|---|---|
| Repository | The place that keeps decisions and versions | It holds all three and says which is in force today; see [aula:repositorio] |
| Configuration database | The operational record of what is installed | It comes from scanning and changes daily; the catalogue records purpose and owner |
| Personal data inventory | The record of processing operations | It is a catalogue the law requires; see [aula:lgpdregistro] |
| View | A cut for one audience | It is drawn from the three; see [aula:visoes] |
| Model | The rules on which kinds of thing and link exist | It says what may be crossed; see [aula:archimate] |
| Data catalogue | The record of data sets, with meaning and lineage | It has another audience and another pace; see [aula:catalogo] |

The most disputed border is the second. The configuration database answers "what is running on this machine?". The catalogue answers "why do we pay for this, and who decides?". A scan finds programs. It does not find reasons.

# imagine
## What the party teaches and what it hides
**Where it is right.** The list, the table and the floor plan come from the same guests and serve three people: the one who orders the meals, the one who checks the tables and the one who arrives at the door. Choosing the sheet means choosing the person.

**Where it misleads.** The party happens once. The next day, all three sheets go in the bin and nobody loses anything. A company's catalogue has to stay right while guests come and go every week, and it is that upkeep that decides whether it is worth having. The party also has a guest list drawn up by someone with the authority to do so. In a company, half the work is finding out who is in the room.

**What it hides.** Anyone who was not invited appears on none of the three sheets. The cook, the cleaner and the musician are at the party and off the table. Every catalogue has a rule of entry, and whatever falls outside it drops out of the decisions. The part on what goes wrong comes back to this with real names.

# preveja
## The empty cell is the costliest reading mistake
Look again at Jatobá's matrix. The **pupil** row has a blank cell under Transport. Almost everyone reads "Transport does not create pupil". The sheet does not say that. It says nobody wrote anything there.

Raymond Reiter separated the two readings in 1977, for databases. Under the **closed world assumption**, whatever is not written down is taken to be false. Under the **open world assumption**, whatever is not written down is unknown, and only what can be proved counts [@reiter1977, p. 1]. The first is convenient when the record is complete by construction. An airline's passenger list is like that: anyone not on it did not board.

An application catalogue is almost never complete by construction. Reading its absences as negatives applies the airline's rule to a guest list someone wrote from memory.

::: exemplo The same cell, three meanings
**"No."** Someone asked the Transport team, and the answer was no.

**"We don't know."** The question was never asked.

**"Does not apply."** Transport was switched off in March, and the column is still there.

One dot in the grid serves for all three. Three different marks cost the same ink.
:::

Simon Razniewski's thesis, defended in Bolzano, in northern Italy, grew out of this problem, and in a real network of schools. The province gathered in a central database the data the schools sent in, by various routes, and some of it was often missing when someone ran a report [@razniewski2014, p. 9]. The story that opens the work is made up by its author, and instructive: a manager sees top marks in mathematics fall by 37%, takes fright, and discovers that the marks had not arrived yet [@razniewski2014, p. 11-12].

His solution is to record **completeness statements** next to the data: "the upper-school pupils are all here". With them, a program can tell whether the answer to a query is reliable or partial. An architect can copy the idea with no program at all. Write at the top of the matrix: "complete for Enrolment, Meals and Library, as of 14 March; Transport has not replied".

## The list hid the conflict, and intuition did not complain
The second mistaken prediction is the one the lesson provokes. Faced with four names, most people miss nothing. The list looks complete because it is well formed: every row is filled in. What is missing is a whole dimension, and a missing dimension leaves no hole.

A sum shows the size of what the list leaves unsaid. Four applications and five data items make 20 cells. Each cell can be "creates" or "does not". That is $2^{20}$, or 1,048,576 possible matrices. Suppose the lists tell you that every application creates something and every data item is created by someone. There are still 693,601 matrices consistent with what you know. In one of them, each data item has one source. In another, all of them have four.

## Grid or drawing: which do people read better?
The third common prediction is "a drawing is always clearer". It has been tested many times, with results that depend on the question.

Mershack Okoe, Radu Jianu and Stephen Kobourov put people recruited online in front of a real network with 258 points and 1,090 links. About 50 people saw each format. In ten tasks about paths and neighbours, the diagram had more correct answers in five and fewer in two. In four tasks about groups it was a draw, with one exception in the matrix's favour [@okoe2017, p. 2 and 8]. The most cited earlier study, by Ghoniem and colleagues, had concluded almost the opposite for large, dense networks: the matrix won on every task tested, and the diagram had an edge only in small, sparse networks, on tasks about connection. That is how Okoe and colleagues summarise it [@okoe2017, p. 3].

Both studies used grids whose rows and columns are the same things. Jatobá's matrix has applications on one side and data on the other, and its natural drawing is two columns with lines in between. Moataz Abdelaal and colleagues compared that format with the other two, with 150 people, using networks of 500 points for the overview tasks. The two-column drawing helped people see the overall structure. The matrix was the most reliable across the tasks as a whole [@abdelaal2022, p. 1-2].

| The question is | Prefer | Why |
|---|---|---|
| Who else touches this data? | Matrix | The answer sits in one row |
| What groups exist? | Matrix with rows and columns reordered | The blocks appear |
| Where does the data pass on its way here? | Diagram | Following a path across a grid is tiring |
| Is this heavily or lightly connected? | Matrix, above all when dense | The lines of a drawing cover one another |
| How do I explain it in two minutes? | Diagram with few boxes | The story has a beginning and an end |

::: limite How far to take these experiments
The people were paid online volunteers, with no link to architecture. Of the 240 recruited by Abdelaal and colleagues, 150 passed the attention filters [@abdelaal2022, p. 9]. The networks were synthetic or made of cooking ingredients. Nobody had a stake in the result. In a real meeting, whoever reads the matrix is also defending a system of their own, and none of these studies measured that.
:::

## What organisations actually keep
Ask a group of architects which artefacts a mature company has, and the answer usually comes from the manual. In Kotusev's 27 organisations, inventories appeared in 11, portfolios linking systems to capabilities in 7, landscape diagrams in 15 [@kotusev2019, p. 107-108]. More than half had no inventory kept by the architects. And none had a full description of its current state; they had practical cuts of it [@kotusev2019, p. 111].

What was declared did not predict what was practised either. Five of the organisations were on the official list of TOGAF users, others said they used it as a basis, others used no framework at all. The author found no clear difference in the sets of artefacts [@kotusev2019, p. 113]. If you predicted "whoever adopts the method has the method's artefacts", the sample disagrees.

# rodar
## One afternoon to build the matrix that answers a question
Jatobá's team did not start with the spreadsheet. It started with the head office's sentence: "where does the pupil record come from?". This is the script it followed, with timings suggested by the lesson.

1. **Write the decision down (10 min).** "Choose a single source for the pupil record by June." If nobody can finish the words "we are going to choose...", stop here.
2. **Choose the two sides of the grid (10 min).** The decision speaks of applications and data. Suppliers, servers and people belong in another matrix.
3. **Choose the verb of the cell (15 min).** "Uses" is vague. Jatobá chose "creates", because the decision is about the source. A different verb makes a different matrix.
4. **Cut the rows (15 min).** Only the data the decision touches, from five to fifteen items. "All the data" is the surest way never to finish.
5. **Ask the people who operate it (60 min).** A fifteen-minute talk per application, with whoever types the data in, not whoever bought the system.
6. **Mark the three states (10 min).** Yes, no and no answer, with the date.
7. **Read by row, then by column (20 min).** A row with two sources is a conflict. A row with none is orphaned data. An empty column is an application with no role, or a question nobody asked.
8. **Decide, and write what would change your mind (20 min).** Recording the choice is the subject of [aula:adr].

Step 5 weighs the most. Ehrensperger and colleagues asked 26 enterprise architecture experts how the information is gathered. The most cited challenge, by 26.9% of them, was resources: manual collection takes time, and teams end up gathering only what they judge most important [@ehrensperger2020, p. 8]. The script makes that cut beforehand, in the open, instead of letting it happen through tiredness.

## The crossing with three states, on one sheet
The table below rebuilds the matrix with two changes. Each application has a code, so that its name may vary. And a fifth application has turned up, the Portal, for which nobody replied.

| Application | Pupil | Address |
|---|---|---|
| A1, Enrolment | creates | creates |
| A2, Meals | creates | does not |
| A3, Library | creates | does not |
| A4, Transport | does not | does not |
| A5, Portal | no answer | no answer |

Now count each column twice. The first time, only the "creates" cells: that is the minimum number of sources. The second time, add the "no answer" cells: that is the maximum, if every one of them turns out to be "creates".

| Data | Minimum | Maximum | Who to ask |
|---|---|---|---|
| Pupil | 3 | 3 + 1 = 4 | Portal |
| Address | 1 | 1 + 1 = 2 | Portal |

Read the two middle columns as a range. The **pupil** data has at least 3 sources and at most 4. The **address** data has between 1 and 2. The decision on **pupil** can be taken today: with 3 or with 4, there is a conflict. The decision on **address** cannot: if the Portal creates addresses too, the case changes shape.

Notice the order of the work. First you write down every possible pair, with every application in the catalogue. Only then do you look for the answers. That is what separates the matrix from a list of links: whoever starts from the answers received leaves the Portal out, in silence, and the range becomes a false number.

::: experimento Change one cell, and predict before you count
Copy the first table onto paper or into a spreadsheet. Change the cell for Transport and pupil to "no answer". The minimum stays the same, and the maximum rises to 5. Then add a column, **route**, created only by Transport. How many applications will need asking? The other four, because nobody said anything about them.
:::

## How many applications are missing? Two incomplete lists can answer
A catalogue has a flaw it cannot show by itself: what is missing. Ecology solved a similar problem, counting the fish in a lake without emptying it. You catch some, mark them, put them back and fish again, and the share of marked fish the second time says something about the total. Statistical offices use the same sum to estimate how many people were left out of two registers. The methods manual of the Dutch office describes it, with the conditions it requires [@cbs2026, p. 4].

Suppose Jatobá's IT team lists 90 applications and finance, going by contracts, lists 70. They have 45 in common. The numbers are invented. So 45 are only on the IT list, 25 only on the finance list, and 115 have been seen by someone.

$$ \hat m = \frac{n_{A}\, n_{B}}{n_{AB}} = \frac{45 \times 25}{45} = 25 $$

Here $n_A$ is how many are only on the first list, $n_B$ only on the second, and $n_{AB}$ on both. The result estimates those on **neither**. The total would be close to 140. Chapman's correction, recommended for small samples, adds 1 to the denominator and gives 24.5 [@cbs2026, p. 4].

```svg alt="Two overlapping circles inside a dashed frame: 45 only on the IT list, 45 on both, 25 only on the finance list, and outside the circles about 25 that neither list saw" legenda="Each circle is a list. The space between the circles and the frame is what is missing, and the sum estimates it from the size of the overlap. If the overlap is wrong, so is the estimate."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><circle cx="150" cy="140" r="98" fill="#6aaeff" fill-opacity=".22" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="140" r="98" fill="#34d399" fill-opacity=".22" stroke="#34d399" stroke-width="2.5"/><rect x="6" y="6" width="388" height="268" rx="14" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 6"/><text x="108" y="136" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">45</text><text x="205" y="136" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">45</text><text x="302" y="136" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">25</text><text x="104" y="160" font-size="15" text-anchor="middle" fill="#6aaeff">IT only</text><text x="205" y="160" font-size="15" text-anchor="middle" fill="#facc15">on both</text><text x="308" y="160" font-size="15" text-anchor="middle" fill="#34d399">finance only</text><text x="20" y="262" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">on neither list: about 25</text></svg>
```

The sum has four conditions, and a company catalogue usually breaks at least two of them [@cbs2026, p. 4-6].

**The lists must be independent.** If IT learnt half the names by reading finance's contracts, the overlap grows by copying. The estimate of what is missing shrinks, and the company is reassured for no reason. The manual observes that this dependence is very common, because entering one register leads to entering the other.

**The names must match.** Suppose 5 of the 45 in common are spelt in different ways and count as distinct. The overlap falls to 40, the exclusives rise to 50 and 30, and the estimate of what is missing jumps from 25 to 37.5. The total goes from 140 to 157.5. The spelling mistake has invented applications.

**Every application must have some chance of appearing.** The spreadsheet a teacher keeps at home is in no contract and on no server. Neither list would catch it, and the sum does not include it.

The first two deviations push in opposite directions. So the number serves as an order of magnitude and as an argument, and not as a measurement. "We have seen 115 and there are probably more than 130" changes a meeting in which someone has said the survey is finished.

::: limite Whose application of the method this is
The method and its conditions come from the statistical manual. Using it to count a company's systems is this lesson's proposal. In this search we found no study validating it on architecture catalogues.
:::

## When the matrix pays for itself
The last sum on the practical side is the shortest. Keeping an artefact costs hours. It pays when it changes a decision for the better. Call $c$ the yearly cost, $n$ the number of decisions a year in which someone consults it, $p$ the chance that the consultation changes the choice, and $g$ what is gained when it does. The artefact pays for itself if

$$ n \cdot p \cdot g > c $$

At Jatobá, with invented numbers: Lia spends 60 hours a year. The matrix is opened in 10 decisions. It changes one in five. Each change saves, on average, 50 hours of correcting records. That is $10 \times 0.2 \times 50 = 100$ hours, against 60. Worth it. If the decisions fall to five a year, it is 50 against 60, and it stops being worth it.

The hardest number is $p$. One question helps: in the last few decisions where someone opened the matrix, what would the person have done without it? If the answer is always "the same thing", $p$ is zero, and no $n$ rescues the artefact. Constantly consulting a document that never changes anything is an expensive habit. The theory behind this inequality, the value of information, opens the next lesson, [aula:medirea].

The sum has a known blind spot. Protective artefacts are rarely opened and are worth a great deal on a single day. With $n$ close to zero and $g$ enormous, the sum depends on a product of two numbers nobody can estimate well. In those cases, decide by the worst harm you can accept, and not by the average.

# linhas
## What is lost in moving from one form to another
The three forms hold the same relation, with one proviso that changes the routine of whoever keeps the files.

::: teorema The lists do not determine the matrix, and the relation does not determine the lists
**(a)** Knowing $A$ and $D$ does not tell you $R$, provided neither set is empty. **(b)** Knowing the pairs in $R$ lets you recover $A$ and $D$ if, and only if, every element of $A$ and every element of $D$ takes part in at least one pair.
:::

::: demonstracao
**(a)** If $A$ has $m$ elements and $D$ has $n$, there are $mn$ possible pairs and $2^{mn}$ relations. With $mn \ge 1$ there are at least two: the empty one and the one with every pair. Both have the same lists.

**(b)** From $R$ you recover exactly the elements that appear in some pair. If all of them appear, the recovered list is the whole list. If an element appears in no pair, it is not in $R$ in any form, and nothing in $R$ tells you it exists.
:::

Part (a) justifies the matrix. Part (b) justifies keeping the catalogues even after the matrix exists. An application with no links at all is precisely the one somebody would like to discuss: either it is a candidate for retirement, or it is a hole in the survey. If the company keeps the pairs and throws the lists away, it vanishes.

The diagram suffers from the same trouble, with an aggravating factor. A loose box, with no arrows, looks like a drawing error, and the first thing someone does is delete it to tidy the picture.

## Two correct matrices can give a false conclusion
After the first matrix comes the temptation to chain them. We know which application uses which data. We know which process uses which data. Multiplying one by the other, we would know which application supports which process.

We would not. Look at Jatobá: Transport reads the pupil record, because of the address. The process "manage allergies" uses the pupil record, because of the health form. The composition concludes that Transport supports the management of allergies, and that is false.

::: teorema Three pairs do not make a trio
There are two different relations between application, data and process that have exactly the same three two-sided matrices.
:::

::: demonstracao
Take two applications, two data items and two processes, each numbered 0 and 1. Let $P$ be the set of trios whose sum is even and $I$ the set of trios whose sum is odd. Each has four trios, and they have none in common. Now choose any two values, say application $a$ and data item $d$. There is a single process $p$ that makes $a+d+p$ even, and a single one that makes it odd. So the pair $(a, d)$ appears in the projection of $P$ and in that of $I$. The same holds for the other two kinds of pair. The three matrices of $P$ and the three of $I$ are equal: all of them full.
:::

The consequence is practical. If the decision depends on a trio ("which application creates which data **in which process**?"), ask for the trio. A cheap way is to put the third element inside the cell: instead of a "C", write "C, at enrolment". The table stays readable until the cell holds two or three words.

The composition is still useful as a **list of suspects**. It never misses a support that runs through a recorded data item, and it makes some up. It serves to decide whom to ask, and not to answer.

## How many links fit in a drawing before the lines cross
The matrix grows calmly: ten applications and ten data items are a hundred cells, whether full or empty. The diagram has a limit that does not depend on who draws it.

::: teorema A limit for drawing two families of boxes
If a diagram links applications to data, has $V \ge 3$ boxes in all and more than $2V - 4$ links, then any drawing of it on paper has lines that cross.
:::

::: demonstracao
Suppose a drawing with no crossings and, for the tightest case, with everything connected. It divides the paper into $R$ regions, counting the outer one. Euler's formula says that $V - E + R = 2$, where $E$ is the number of links. Every link goes from an application to a data item, so any closed loop has an even number of sides, and at least four. Each region is bounded by at least four sides, and each link is a side of at most two regions. So $4R \le 2E$, that is, $R \le E/2$. Putting this into the formula, $2 = V - E + R \le V - E/2$, and hence $E \le 2V - 4$. If the drawing has loose parts, joining them would increase $E$ without creating a crossing, and the limit still holds.
:::

Three applications that each touch the same three data items give 6 boxes and 9 links. The limit is 8. There is no way to draw that without crossing. With ten applications and ten data items, the limit is 36 links, out of a hundred possible pairs.

The theorem does not say that crossings prevent reading. It says when the fight with the drawing tool is lost. If the team has spent an afternoon pushing boxes apart to untangle lines, count $E$ and $V$ before going on. Above the limit there are two honest ways out: go back to the grid, or cut the subject until it fits. A drawing that explains the path of the address uses four boxes, and the other twenty stay in the file it came from.

## Changing the order of the rows is an analysis, and not a tidy-up
The order of the rows and columns is not part of the relation. You can shuffle everything without changing a single pair. That is what makes the matrix a tool for discovery: among the many possible orders, some show what the others hide.

```svg alt="Two grids with the same twelve dots. In the top one the dots are scattered. In the bottom one they form a meals block, an office block and a transport block, which meet in the address column" legenda="Columns: pupil, class, address, route, menu and stock. The two grids say the same thing. Only the bottom one shows meals on its own and the address as a bridge between the office and transport."
<svg viewBox="0 0 400 414" font-family="system-ui"><rect width="400" height="414" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">In the order of the interviews</text><text x="168" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">menu</text><text x="209" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">pupil</text><text x="250" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">route</text><text x="291" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">stock</text><text x="332" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">class</text><text x="373" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">addr</text><text x="142" y="76" font-size="15" text-anchor="end" fill="#e6edf3">plan routes</text><circle cx="168" cy="71" r="2" fill="#64748b"/><circle cx="209" cy="71" r="2" fill="#64748b"/><circle cx="250" cy="71" r="8" fill="#facc15"/><circle cx="291" cy="71" r="2" fill="#64748b"/><circle cx="332" cy="71" r="2" fill="#64748b"/><circle cx="373" cy="71" r="8" fill="#facc15"/><text x="142" y="100" font-size="15" text-anchor="end" fill="#e6edf3">serve meals</text><circle cx="168" cy="95" r="8" fill="#facc15"/><circle cx="209" cy="95" r="2" fill="#64748b"/><circle cx="250" cy="95" r="2" fill="#64748b"/><circle cx="291" cy="95" r="8" fill="#facc15"/><circle cx="332" cy="95" r="2" fill="#64748b"/><circle cx="373" cy="95" r="2" fill="#64748b"/><text x="142" y="124" font-size="15" text-anchor="end" fill="#e6edf3">enrol</text><circle cx="168" cy="119" r="2" fill="#64748b"/><circle cx="209" cy="119" r="8" fill="#facc15"/><circle cx="250" cy="119" r="2" fill="#64748b"/><circle cx="291" cy="119" r="2" fill="#64748b"/><circle cx="332" cy="119" r="8" fill="#facc15"/><circle cx="373" cy="119" r="8" fill="#facc15"/><text x="142" y="148" font-size="15" text-anchor="end" fill="#e6edf3">buy food</text><circle cx="168" cy="143" r="8" fill="#facc15"/><circle cx="209" cy="143" r="2" fill="#64748b"/><circle cx="250" cy="143" r="2" fill="#64748b"/><circle cx="291" cy="143" r="8" fill="#facc15"/><circle cx="332" cy="143" r="2" fill="#64748b"/><circle cx="373" cy="143" r="2" fill="#64748b"/><text x="142" y="172" font-size="15" text-anchor="end" fill="#e6edf3">lend books</text><circle cx="168" cy="167" r="2" fill="#64748b"/><circle cx="209" cy="167" r="8" fill="#facc15"/><circle cx="250" cy="167" r="2" fill="#64748b"/><circle cx="291" cy="167" r="2" fill="#64748b"/><circle cx="332" cy="167" r="2" fill="#64748b"/><circle cx="373" cy="167" r="2" fill="#64748b"/><text x="142" y="196" font-size="15" text-anchor="end" fill="#e6edf3">form classes</text><circle cx="168" cy="191" r="2" fill="#64748b"/><circle cx="209" cy="191" r="8" fill="#facc15"/><circle cx="250" cy="191" r="2" fill="#64748b"/><circle cx="291" cy="191" r="2" fill="#64748b"/><circle cx="332" cy="191" r="8" fill="#facc15"/><circle cx="373" cy="191" r="2" fill="#64748b"/><text x="14" y="222" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">After moving like next to like</text><rect x="149" y="256" width="79" height="50" rx="6" fill="#34d399" fill-opacity=".18" stroke="#34d399" stroke-width="2"/><rect x="231" y="305" width="79" height="72" rx="6" fill="#6aaeff" fill-opacity=".18" stroke="#6aaeff" stroke-width="2"/><rect x="313" y="353" width="79" height="48" rx="6" fill="#c084fc" fill-opacity=".18" stroke="#c084fc" stroke-width="2"/><text x="168" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">menu</text><text x="209" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">stock</text><text x="250" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">class</text><text x="291" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">pupil</text><text x="332" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">addr</text><text x="373" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">route</text><text x="142" y="274" font-size="15" text-anchor="end" fill="#e6edf3">serve meals</text><circle cx="168" cy="269" r="8" fill="#facc15"/><circle cx="209" cy="269" r="8" fill="#facc15"/><circle cx="250" cy="269" r="2" fill="#64748b"/><circle cx="291" cy="269" r="2" fill="#64748b"/><circle cx="332" cy="269" r="2" fill="#64748b"/><circle cx="373" cy="269" r="2" fill="#64748b"/><text x="142" y="298" font-size="15" text-anchor="end" fill="#e6edf3">buy food</text><circle cx="168" cy="293" r="8" fill="#facc15"/><circle cx="209" cy="293" r="8" fill="#facc15"/><circle cx="250" cy="293" r="2" fill="#64748b"/><circle cx="291" cy="293" r="2" fill="#64748b"/><circle cx="332" cy="293" r="2" fill="#64748b"/><circle cx="373" cy="293" r="2" fill="#64748b"/><text x="142" y="322" font-size="15" text-anchor="end" fill="#e6edf3">lend books</text><circle cx="168" cy="317" r="2" fill="#64748b"/><circle cx="209" cy="317" r="2" fill="#64748b"/><circle cx="250" cy="317" r="2" fill="#64748b"/><circle cx="291" cy="317" r="8" fill="#facc15"/><circle cx="332" cy="317" r="2" fill="#64748b"/><circle cx="373" cy="317" r="2" fill="#64748b"/><text x="142" y="346" font-size="15" text-anchor="end" fill="#e6edf3">form classes</text><circle cx="168" cy="341" r="2" fill="#64748b"/><circle cx="209" cy="341" r="2" fill="#64748b"/><circle cx="250" cy="341" r="8" fill="#facc15"/><circle cx="291" cy="341" r="8" fill="#facc15"/><circle cx="332" cy="341" r="2" fill="#64748b"/><circle cx="373" cy="341" r="2" fill="#64748b"/><text x="142" y="370" font-size="15" text-anchor="end" fill="#e6edf3">enrol</text><circle cx="168" cy="365" r="2" fill="#64748b"/><circle cx="209" cy="365" r="2" fill="#64748b"/><circle cx="250" cy="365" r="8" fill="#facc15"/><circle cx="291" cy="365" r="8" fill="#facc15"/><circle cx="332" cy="365" r="8" fill="#facc15"/><circle cx="373" cy="365" r="2" fill="#64748b"/><text x="142" y="394" font-size="15" text-anchor="end" fill="#e6edf3">plan routes</text><circle cx="168" cy="389" r="2" fill="#64748b"/><circle cx="209" cy="389" r="2" fill="#64748b"/><circle cx="250" cy="389" r="2" fill="#64748b"/><circle cx="291" cy="389" r="2" fill="#64748b"/><circle cx="332" cy="389" r="8" fill="#facc15"/><circle cx="373" cy="389" r="8" fill="#facc15"/></svg>
```

The two grids have the same twelve pairs, between six of Jatobá's processes and six data items. In the bottom one there is a meals block, on its own, an office block and a transport end, tied to the office by the address. The first order is that of the interviews. The second was chosen to bring neighbouring marks together.

There is a measure for this. The **measure of effectiveness** adds up, for all cells that are neighbours horizontally and vertically, the product of their values; the more marks touch, the larger the sum [@zhu2024, p. 2]. In the top grid it is 2. In the bottom one, 12. No order of the same pairs beats that; we checked them all.

$$ ME = \sum_{i,j} m_{ij}\, m_{i+1,j} + \sum_{i,j} m_{ij}\, m_{i,j+1} $$

The first sum depends only on the order of the rows, and the second only on the order of the columns. So you can search for one at a time. Even so, the number of orders grows fast: six rows have 720, and fifteen have more than a trillion. Programs use shortcuts. A person with squared paper sorts out fifteen rows in an afternoon, moving like next to like.

The block is the question back at its origin, affinity analysis. It suggests where a system could begin and end. The mark outside the block is more useful still: the address, created at enrolment and used in the routes, is the link that will need a contract between two teams.

::: limite The block suggests, and does not prove
The drawing depends on the pairs you included and on the verb of the cell. With "reads" instead of "creates or maintains", almost everything uses pupil and the blocks melt together. And an algorithm always returns some handsome order, even for marks placed at random. Before cutting a system because of a block, shuffle the marks, reorder again and see whether the fake picture convinces you as much.
:::

## Every column has to pay its own rent
Jatobá's template began with 34 columns per application, supplied by a tool. Lia, who looks after the matrix, cut it to nine. The test was the librarians' question: which task of which person does this field serve?

| Field | Task and person | Decision it changes | What forces a review |
|---|---|---|---|
| Code | Identify; everyone | None by itself; it holds up the crossings | Never changes |
| Name and nicknames | Find; help desk | Where to send the call | Change of brand |
| What it is for, in one sentence | Select; purchasing | Buy another or use this one | New contract |
| Who answers for it | Obtain; everyone | Whom to ask | The person leaving |
| Status | Select; projects | May anything new be connected to it? | Decision to retire it |
| End of contract | Select; purchasing | Renew or replace | Amendment |
| Personal data? | Identify; data protection officer | Goes into the statutory record | New field on a form |
| What stops if it stops | Select; head office | Order of recovery | Incident |
| Checked on, by whom | Everyone | How far to trust it | Each check |

The cut has a cost. "Programming language" went, and one day someone will ask. Lia's answer: when the decision exists, the column comes back, filled in for the applications it touches.

The last row deserves attention. The date of the check is the only field that speaks about the catalogue rather than the application. Without it, a correct row and a row from 2019 look the same.

## How much of the list is still true, and what to check first
A catalogue ages cell by cell. Web engineering studied a problem of the same shape: a search engine keeps copies of pages that change without notice, and has a limited number of visits to make. The usual assumption in that literature is that each page changes at random, at an average rate of its own [@avrachenkov2020, p. 3]. It is worth borrowing.

If a field changes $\lambda$ times a year on average, and you check it $f$ times a year, at equal intervals, the share of the time in which the catalogue is right is

$$ F(f) = \frac{f}{\lambda}\left(1 - e^{-\lambda/f}\right) $$

::: demonstracao Where the formula comes from
Right after the check, the field is correct. Once a time $t$ has passed, the chance that nothing has changed is $e^{-\lambda t}$. The gap between checks lasts $1/f$. The average of $e^{-\lambda t}$ over that gap is $f \int_0^{1/f} e^{-\lambda t}\,dt$, which gives the expression above.
:::

One check a year, on a field that changes once a year on average, leaves the catalogue right 63% of the time. If the field changes four times a year, 25%.

Now the question of whoever has one person and little time. Four fields change 0.2, 1, 4 and 12 times a year: the owner, the status, the list of links and the installed version. There are four checks a year to share among them. The numbers are invented. Intuition says to check most what changes most.

```svg alt="Three sets of four bars. In proportion to change, all at 23%. In equal shares, 91, 63, 25 and 8%. In the best split, 87, 72, 41 and 0%" legenda="Each bar shows how much of the time the field is right, with four checks a year for all four. Compare the means on the right. The best split gives up on the field that changes twelve times a year. Invented numbers."
<svg viewBox="0 0 400 388" font-family="system-ui"><rect width="400" height="388" fill="#0f1419"/><text x="14" y="30" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">In proportion to change</text><text x="386" y="30" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">mean 23%</text><rect x="26" y="94.03999999999999" width="70" height="11.96" rx="3" fill="#fb8b8b" fill-opacity=".75"/><text x="61" y="90.03999999999999" font-size="15" text-anchor="middle" fill="#e6edf3">23%</text><rect x="118" y="94.03999999999999" width="70" height="11.96" rx="3" fill="#fb8b8b" fill-opacity=".75"/><text x="153" y="90.03999999999999" font-size="15" text-anchor="middle" fill="#e6edf3">23%</text><rect x="210" y="94.03999999999999" width="70" height="11.96" rx="3" fill="#fb8b8b" fill-opacity=".75"/><text x="245" y="90.03999999999999" font-size="15" text-anchor="middle" fill="#e6edf3">23%</text><rect x="302" y="94.03999999999999" width="70" height="11.96" rx="3" fill="#fb8b8b" fill-opacity=".75"/><text x="337" y="90.03999999999999" font-size="15" text-anchor="middle" fill="#e6edf3">23%</text><path d="M14 107H386" stroke="#64748b" stroke-width="1.5"/><text x="14" y="142" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Equal shares</text><text x="386" y="142" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">mean 47%</text><rect x="26" y="170.68" width="70" height="47.32" rx="3" fill="#6aaeff" fill-opacity=".75"/><text x="61" y="166.68" font-size="15" text-anchor="middle" fill="#e6edf3">91%</text><rect x="118" y="185.24" width="70" height="32.76" rx="3" fill="#6aaeff" fill-opacity=".75"/><text x="153" y="181.24" font-size="15" text-anchor="middle" fill="#e6edf3">63%</text><rect x="210" y="205.0" width="70" height="13.0" rx="3" fill="#6aaeff" fill-opacity=".75"/><text x="245" y="201.0" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><rect x="302" y="213.84" width="70" height="4.16" rx="3" fill="#6aaeff" fill-opacity=".75"/><text x="337" y="209.84" font-size="15" text-anchor="middle" fill="#e6edf3">8%</text><path d="M14 219H386" stroke="#64748b" stroke-width="1.5"/><text x="14" y="254" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Best split</text><text x="386" y="254" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">mean 50%</text><rect x="26" y="284.76" width="70" height="45.24" rx="3" fill="#34d399" fill-opacity=".75"/><text x="61" y="280.76" font-size="15" text-anchor="middle" fill="#e6edf3">87%</text><rect x="118" y="292.56" width="70" height="37.44" rx="3" fill="#34d399" fill-opacity=".75"/><text x="153" y="288.56" font-size="15" text-anchor="middle" fill="#e6edf3">72%</text><rect x="210" y="308.68" width="70" height="21.32" rx="3" fill="#34d399" fill-opacity=".75"/><text x="245" y="304.68" font-size="15" text-anchor="middle" fill="#e6edf3">41%</text><rect x="302" y="328" width="70" height="2" rx="3" fill="#34d399" fill-opacity=".75"/><text x="337" y="324" font-size="15" text-anchor="middle" fill="#e6edf3">0%</text><path d="M14 331H386" stroke="#64748b" stroke-width="1.5"/><text x="61" y="356" font-size="15" text-anchor="middle" fill="#a9b7c6">owner</text><text x="61" y="376" font-size="15" text-anchor="middle" fill="#a9b7c6">0.2 a year</text><text x="153" y="356" font-size="15" text-anchor="middle" fill="#a9b7c6">status</text><text x="153" y="376" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="245" y="356" font-size="15" text-anchor="middle" fill="#a9b7c6">links</text><text x="245" y="376" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="337" y="356" font-size="15" text-anchor="middle" fill="#a9b7c6">version</text><text x="337" y="376" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text></svg>
```

Intuition is the worst of the three. Sharing the visits in proportion to the changes leaves each field right 23% of the time. Equal shares give a mean of 47%. The best split gives 50%, and it does something strange: it **abandons** the installed version, which changes twelve times a year, and spends its time on the other three.

::: teorema Some fields are not worth checking by hand
With a fixed budget of checks and equal weights, the split that maximises the mean of $F$ gives no visits to any field whose rate $\lambda$ is above a certain limit.
:::

::: demonstracao
The gain from one more visit is the derivative $F'(f) = \frac{1}{\lambda}\left(1 - e^{-x}\right) - \frac{x}{\lambda}e^{-x}$, with $x = \lambda/f$. As $f$ approaches zero, $x$ grows without limit and $F'(f)$ approaches $1/\lambda$. As $f$ grows, $x$ falls and $F'$ falls, because the derivative of $1 - e^{-x} - xe^{-x}$ with respect to $x$ is $xe^{-x}$, which is positive. So $F$ is concave, and the largest possible gain from a field is that of the first visit, $1/\lambda$.

In the best split, all visited fields have the same marginal gain, $\mu$; if they did not, it would pay to move a visit from the smaller to the larger. A field with $1/\lambda \le \mu$ never reaches that gain and is left with none.
:::

In the example, $\mu \approx 0.158$, and the limit is $1/0.158 \approx 6.3$ changes a year. The installed version is above it. The lesson for the catalogue has two halves. Whatever changes quickly leaves human checking and goes to an automatic scan, or leaves the catalogue. Whatever changes slowly seems to need no attention, and is where checking pays best.

::: limite Three cautions about the model
The weights are equal, and in real life getting the owner of a payment system wrong costs more than getting the owner of a noticeboard wrong. Weights shift the limit, and not the idea. Change at random also fails when everything changes together, in a reorganisation. And the model assumes the check is always right.
:::

## Brazilian law asks for a catalogue, and most bodies did not have one
Article 37 of Brazil's General Data Protection Law, the LGPD, requires those who decide on processing and those who carry it out to keep a record of their operations, especially when the legal basis is legitimate interest [@lgpd2018, art. 37]. It is a catalogue by obligation. The law does not say in what format.

In 2022 the Federal Court of Accounts, Brazil's public audit body, published a picture of 382 federal organisations. Of these, 82% had no established record gathering the characteristics of their processing of personal data [@tcu2022]. The audit relied on answers from the organisations themselves. A self-assessment tends to show a tidier house than there is, which makes the number more awkward.

The federal government published a template for an inventory to fill the gap. Nadine D'Oliveira examined it in a master's dissertation at the Federal University of Bahia, comparing it with the methods of information auditing. She found a good starting point that asks little about the path of the information, the technology involved, the services and, above all, the cost and value of the data [@doliveira2024, p. 100-101]. In this lesson's terms: the template is a well-made catalogue, and what it lacks is the matrix.

Her observation on value is the sharpest. Without asking what a data item is worth to the service, the form records that it is collected and helps nobody decide that it should stop being collected [@doliveira2024, p. 87]. The record meets the law and changes nothing.

# quebre
## A company searched and found nothing, and the answer was wrong
The most instructive case about catalogues happened in a credit reporting company in the United States, Equifax, in 2017. The main source is the report by the majority staff of a committee of that country's House of Representatives, with documents and testimony.

On 8 March, the government warned of a critical flaw in Apache Struts, a software component. On the 9th, the vulnerability team emailed the warning to more than 400 people, with 48 hours to apply the fix [@equifax2018, p. 2 and 8]. On the 15th, the security team scanned the exposed systems for the component. The scan found nothing [@equifax2018, p. 8].

The component was there, in a custom-built disputes portal with roots in the 1970s. According to the testimony of the interim head of security, the scan looked at the root directory, and Struts was in a subdirectory [@equifax2018, p. 29]. The warning depended on someone knowing they used the component. The executive responsible for the environment stated that, when the breach was announced, he was not even aware that Struts ran there [@equifax2018, p. 74]. The data of 148 million people were exposed [@equifax2018, p. 2].

```svg alt="Three folders in a staircase. A magnifying glass looks at the first, the root. The red dot for the component is in the third, inside the portal. At the top, the words no component found" legenda="Read from left to right, going down. The words at the top are true of the folder the glass looked at and false of the company. The folder names are illustrative."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M24 70q0-6 6-6h22l8 9h70q6 0 6 6v29q0 6-6 6h-100q-6 0-6-6z" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="80" y="98" font-size="15" text-anchor="middle" fill="#e6edf3">root</text><path d="M144 146q0-6 6-6h22l8 9h70q6 0 6 6v29q0 6-6 6h-100q-6 0-6-6z" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="200" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">apps</text><path d="M264 222q0-6 6-6h22l8 9h70q6 0 6 6v29q0 6-6 6h-100q-6 0-6-6z" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="320" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">portal</text><path d="M80 114V165H140M200 190V241H260" fill="none" stroke="#94a3b8" stroke-width="2.5"/><circle cx="164" cy="82" r="17" fill="none" stroke="#34d399" stroke-width="5"/><path d="M176 94l16 16" stroke="#34d399" stroke-width="6" stroke-linecap="round"/><text x="200" y="34" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">“No component found”</text><text x="204" y="74" font-size="15" text-anchor="start" fill="#a9b7c6">the search stopped here</text><circle cx="376" cy="216" r="9" fill="#fb8b8b"/><text x="320" y="294" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">it was here</text></svg>
```

Look at the scan through Reiter's eyes. The result "no component found" had two readings: "it does not exist" or "it does not exist where I looked". The company took the first. It is the empty cell of the matrix, with a consequence measured in millions of people.

The report brings three more details that an architecture course ought to keep.

**There were too many lists.** Security and IT kept separate, incomplete inventories, and the head of security testified that several lists were going around [@equifax2018, p. 60-61 and 74-75]. Two partial lists can be crossed, as in the section on how many applications are missing. Nobody crossed them.

**The problem was in writing.** An audit in 2015 had already recorded that no complete inventory of assets existed [@equifax2018, p. 69-70]. And in January 2017 employees had seen Struts in that very portal, while dealing with another flaw. The information was not written down [@equifax2018, p. 70]. The knowledge existed for a few days, in a few heads.

**The blame went to one person.** The company dismissed an executive for not forwarding the warning [@equifax2018, p. 4]. A process that needs an email to be forwarded among 400 people has already failed before anyone forgets.

::: limite What this case proves
The lack of an inventory was one of the causes, alongside a certificate that had been expired for 19 months and blinded the monitoring, old systems and decisions about priority [@equifax2018, p. 3]. The report comes from political staff and claims the breach was preventable. There is no way to know what would have happened with a good inventory. It is known that, without one, the warning did not reach those who needed to act.
:::

## Hours instead of weeks: where the promise comes from
In December 2021, the same kind of fright struck almost every organisation that makes or uses software, with the Log4j component. All of them had to find out, all at once, where it was. There is a catalogue made for this very moment, the **software bill of materials**, which lists the components of each program.

Nusrat Zahan and colleagues, of North Carolina State University, open an article with the best argument in its favour: those who had the list found the component in a few hours, and those who did not took weeks [@zahan2023, p. 82]. The sentence is repeated everywhere, and it is worth seeing what holds it up. The two references given are texts from the internet. The article itself is a review of non-academic literature: 200 pages found with a search engine, of which 62 were kept. The authors say that, at the time, no systematic peer-reviewed research had been published [@zahan2023, p. 84]. The promise is plausible. Measured, it was not yet.

The same review gathers the other side, told by those who tried. Many tools report components that are not there. Others miss those built in without a record. Updating is usually done by hand. And the list can give a false sense that it is complete [@zahan2023, p. 85]. It is the earlier scan under another name: the empty cell that looks like a "no".

A study with 17 interviews and 65 answers from people who work with these lists points to the same weakness. Among those who answered, 87.7% agree that not all of an organisation's software has one, and 53.8% agree that it is not always rebuilt when the software changes [@xia2023, p. 5-6]. Those are the two flaws of any catalogue: what is missing and what has aged. More detail cures neither. It usually makes the second worse, because there is more to age.

## Gathering has an end, updating does not
In 2016 the audit office of the United States Congress assessed the application inventories of 24 large agencies against four practices. The numbers, side by side, tell a story [@gao2016, p. 11].

| Practice | Met | Partly met | Not met |
|---|---|---|---|
| Includes business and general-purpose systems | 20 | 4 | 0 |
| Includes every unit of the agency | 16 | 8 | 0 |
| Gives name, description, owner and function | 16 | 8 | 0 |
| Is updated with quality control | 5 | 15 | 4 |

Four agencies met all four practices. The first three rows improved on the eve of a government deadline, in May 2016, and the report credits the deadline [@gao2016, p. 11]. No deadline settles the fourth row. An order produces a list. Only recurring use produces a current list.

The remedy this lesson argues for is to tie the inventory to something that already happens: no contract is renewed, no budget released and no exception opened without the application's code. Then the list gets corrected because someone needs it to obtain a signature. The next section shows why that way of asking is better than an order.

## The matrix is useful, little used, and forcing it may make things worse
Return to the study by Bischoff, Aier and Winter. It had 60 questionnaires from people in German-speaking countries and from professional communities, between November 2013 and February 2014. On a scale of 1 to 5, the map of applications had a mean use of 3.30. The application by data matrix came in at 2.44. Among the 26 artefacts, the four lowest scores belong to the four crossing matrices [@bischoff2014, p. 4-5]. All of them fell into the class of annoyances: little use, and use that rises under pressure.

Now the other half. When the team compared the use of each artefact with the benefits people reported, that same matrix appeared among those most associated with flexibility and consistency [@bischoff2014, p. 7]. The team's conclusion is direct: apply pressure, with a rule that makes keeping the matrix up to date compulsory in projects [@bischoff2014, p. 6].

Three brakes before following that advice. The same person reported use, pressure and benefit, and someone who likes the practice tends to give high marks to everything. The association does not say what causes what: tidy organisations may have matrices **and** consistency. And the authors themselves warn that they did not assess in practice the risks of applying pressure [@bischoff2014, p. 8].

Six years later, two of the three returned to the subject with an experiment. They treated architecture as a **public good**: contributing costs me, now, and benefits everyone, later. In an online game with that structure, they varied three pressures: punishing those who do not contribute, letting the group talk and letting everyone see what each one does. Without punishment, the mean final score was between 44 and 50 points. With punishment and with neither conversation nor visibility, it fell to 27. With all three together, 41 [@beese2020, p. 10]. When actions were anonymous, people punished almost at random, and everyone lost [@beese2020, p. 10-11].

The pilot is small. Each combination had 3 groups of 4 people, recruited online, and the authors say it is not known whether the result carries over to architecture [@beese2020, p. 9 and 11]. Even so, it casts doubt on the earlier advice from the same house. In this lesson's reading, the two fit into one rule: **only require the matrix from people who can see what it was used for**.

There is an older reason for the annoyance, and Jonathan Grudin described it in 1994 while studying why programs for group work failed. Those who do the extra work are not those who get the benefit. His example is the electronic calendar: whoever calls the meeting gains, and everyone else has to keep their calendar up to date [@grudin1994]. Swap "calendar" for "matrix". The architect reads it; the Transport team fills it in. Grudin notes that with large systems the management solves this by creating a job for the extra work. Jatobá did a bit of both: Lia fills it in, and each application gets back the list of who depends on it, which is what the team wants to know before changing anything.

## The complete matrix has been tried, with method and with money
Return to the data planning of the 1980s. Dale Goodhue and colleagues followed organisations that applied the method in full. In an agency the study calls LSA, nine groups of 12 to 15 people worked for about ten weeks full time. Between 70% and 80% of the hours went on modelling data. The result came out uneven across the groups and too bulky for the management, and was turned into a summary with no models in it. The parent department praised the document and found it too big and complex to support a request for funds [@goodhue1990, p. 11].

In another company, the finance division soon saw that the method would produce more information than the team could handle. It narrowed the scope and ended with eleven groups of data and eighteen guidelines [@goodhue1990, p. 14-15]. The study wonders whether eleven groups could not have been had for far less [@goodhue1990, p. 24]. And the company gained something that was not in the plan: eight directors found out that they were looking after the company's data, and not data of their own [@goodhue1990, p. 15].

That last sentence complicates the ready criticism. The artefact was expensive and little used, and the conversation needed to make it changed the attitude of those who took part. Anyone who measures only the use of the document misses the effect of the conversation. Anyone who invokes the value of the conversation to defend any document at all is dodging the sum: you can have the conversation with a ten-row matrix.

::: debate Make an inventory of everything, or only of what the decision needs?
**Everything.** The Congress auditors ask for a complete inventory, and on their ground they are right: in security, the missing item is the one that hurts. Nobody knows beforehand which component will be next.

**Only what is needed.** In 27 organisations with an established practice, none had a full description of the present, and they worked with cuts of it [@kotusev2019, p. 111]. The complete planning of the 1980s sank in its own detail.

**When each side wins.** If the harm comes from an **unknown** item, coverage matters more than depth: every system, with three fields. If the decision compares **known** options, depth matters more than coverage: ten systems, with what the choice needs. The two sides often quarrel because they picture a single list, deep and complete, which nobody can keep up.
:::

## Brazil counted 3,570 systems and looked closely at 279
Between October 2019 and February 2020, the Federal Court of Accounts wanted to know which systems of the federal administration were critical. It heard from 58 organisations. They listed 3,570 systems. Instead of going deep into all of them, the audit asked each organisation for up to five, the most relevant, and arrived at 279. A model of impact and vulnerability rated 45 as highly critical, 93 as medium and 141 as low [@tcu2020].

It is the combination in the debate above, carried out: broad, shallow coverage and narrow depth. And it produced a finding that changes decisions. Of the 279 systems the organisations themselves called most relevant, 202 had been through no process for treating risks and vulnerabilities [@tcu2020].

The design also has a blind spot, and it is one of format. "Up to five per organisation" treats a huge ministry and a small foundation alike. The sixth system of a large body may be more critical than the first of a small one, and it was left out. The five were chosen by the very organisation being audited. The public summary does not discuss this, and the observation is this lesson's own.

## Two inventories under one roof: telecommunications and a university
Two dissertations from the University of Brasília show the problem from the inside, in different sectors.

In 2008 Ana Luísa Distéfano studied telephone operators in which engineering kept one inventory of the network and IT kept another. When services came to depend on programs, the two had to talk. Her proposal joins the inventories through a matching layer with unique identifiers, and accepts a declared margin: fewer than 5% of errors in reconciling the items [@distefano2008, p. 54 and 95]. She also recommends checking the network **in portions**, in cycles, instead of a general census [@distefano2008, p. 68]. The limit of the work is that the architecture was applied to a hypothetical company. It shows that the design is coherent, and not that it works.

In 2016 Everton Agilar described the systems of the university itself. Each platform used over the years brought its own package of basic registers: person, user, student, municipality. The rules were repeated along with them [@agilar2016, p. 3]. Around them spread spreadsheets and small systems made by the departments to cover what was missing [@agilar2016, p. 4]. It is Jatobá's story, with a real address. It also shows the cause that the matrix does not record: the repeated register came from the new platform, and not from anyone's carelessness.

## Who is left off the list
Every catalogue has a door, and the door is usually that of the IT budget. The nurses' spreadsheet, the office's form and the app the school cook put together on her phone do not pass through it.

The literature calls this shadow IT. Andreas Kopper and colleagues propose separating two situations: what is hidden and what is openly managed by a business unit. The second group is no shadow at all, and deserves another name and another rule [@kopper2018, p. 53]. One of the four German cases they describe is an online sales system built by a business unit, which handled more than 90% of the company's orders [@kopper2018, p. 62].

The word you choose changes the catalogue. If the call is "declare your irregular systems", the list comes back empty, and the empty cell will be read as "there are none". If it is "tell us what you use to work, and nobody will switch anything off without talking to you", it comes back full. The team has to honour the second half of the sentence.

There are also people who end up on the list without having asked. A "who answers for it" field with a person's name creates a target when something goes wrong, as in the dismissal told above. Agree beforehand what the name means: the one who **knows whom to ask**, and not the one who **pays for the failure**. And a list of systems holding health data, published to everyone in the company, is a map for anyone who wants to do harm. The catalogue has an access classification too.

## The promise Lia could not make
In October, Lia wrote to the Jatobá schools: "Tell us what you use to do your work, spreadsheets on your phone included. **Nobody will switch anything off without a conversation.**" Back came 31 items that no list had. Caio checked ten he happened to know about. Nine had been declared.

In January, Evaldo arrived as finance director, with a mission to cut R\$ 200,000. He found the list and liked it: "At last somebody knows what we have. Send me everything by Friday. I'll cancel whatever is duplicated". The numbers are invented.

At that moment Lia learnt something about her own sentence. She looks after the matrix. She doesn't sign contracts, cut licences or decide what is switched off. She had promised on behalf of those who sign, without asking them.

### Four people, four reasons
**Evaldo** broke no promise, because nobody had told him there was one. The network pays small suppliers late, and every duplicated licence is a school meal missing. **The school cook** who built the stock app declared it because she trusted Lia. **Caio** needs the next call to come back full as well. **Marta**, from management, wants the cut and wants the list, and has not yet noticed that one can put an end to the other.

### What each answer buys
Lia writes the options on a sheet, to take to Marta.

- **Hand everything over.** Evaldo saves money by February. The rumour reaches the schools the same day.
- **Refuse.** Her word stays whole, and the person who pays the bills learns that architecture hides data.
- **Separate.** Evaldo receives at once what finance has the right to see without her: contracts, amounts and dates, with each application's code. The 31 declared items go as a total, with no school named. Each one enters the cutting sums only after a conversation, with thirty days and a tested substitute.

Marta chooses the third and signs the rule. It is the signature that had been missing since October. The promise stops being Lia's and becomes the network's.

**The price.** R\$ 40,000 of the savings slip to the next quarter. Evaldo will have to explain the gap to the people who hired him. And Lia wrote to the schools: "In October I promised something that did not depend on me alone. Now it is signed by the person who decides, and this is the rule". The sentence cost her a good deal, and it was the most forwarded message of the month.

The signature, though, came after the rumour. In April's call, Caio repeated the test with ten new tools he had seen in the schools. Four had been declared. Before, it was nine. Ten cases picked by him do not measure the network. They tell you where to look: the empty column is growing again, and this time it does not mean "we didn't ask".

### What is known about broken promises
Hao Zhao and colleagues brought together, in a meta-analysis, studies of the breach of what people believed they had agreed with their organisation. Breach went with lower trust, less satisfaction, less voluntary help and weaker performance. The exception was actually leaving the company, which showed no link. The route runs through the feeling of having been deceived [@zhao2007].

Two cautions. These are associations: people who are already unhappy see more broken promises. And the studies are about the employment relationship, and not about a catalogue; the bridge belongs to this lesson. I read the abstract. Even so, the exception is the most useful part. People stay, and help less. In a list made of voluntary declarations, "help less" means an empty cell, and nobody receives a warning.

::: exercicio Promise only what is yours
You are going to ask the teams to tell you about the critical spreadsheets they use. Write the call in up to six sentences. It must say what the list is for, what will **not** be done with it, who guarantees that and until when the guarantee holds.
:::

::: solucao
One example: "We want to know which spreadsheets hold your work together, so as to include them in this year's recovery plan. Tell us the name, what it is for and what stops if it disappears. The list will not be used to assess anyone. No spreadsheet will be switched off without thirty days of conversation and a tested substitute. The guarantee comes from Marta, in management, who signs below, until December; after that, the rule is reviewed with you. If anyone asks for the list for another purpose, you will know first."

**Marking, from 0 to 5.** It states the purpose (1). It promises something concrete, and not "don't worry" (1). The guarantee comes from someone with the power to keep it (1). It has an end date (1). It says what happens if another use comes up (1).
:::

**One step up.** A principal tests the call with a question: "who could prove me wrong in January?". She takes the sentence to that person before sending it. Marta, in her chair, has a part that does not show in the matrix. She saw October's message, thought it was nice and did not say that the decision was hers. Then she hired a director on a cutting target and did not tell him what the network had promised. Between the promise and the order, she was the only one who knew both. The arrival of someone who cuts costs calls for one more sheet: "what we have already promised, to whom, and who signed".

## When the machine fills in the matrix
Language models already write catalogues from documents, and the promise is an end to manual gathering. Benedikt Reitemeyer and Hans-Georg Fill tested part of this: which element of the ArchiMate language fits a concept from a given field. They compared the model with twelve experts, repeating the test twenty times [@reitemeyer2025, p. 11-12]. The model and the people usually agreed on the best element. The difference lay in what did **not** fit: the model gave a high probability to 25% of the irrelevant elements [@reitemeyer2025, p. 14].

For a matrix, that is the worst possible flaw. Its value lies in the empty cells that are right. An assistant that fills in too much wipes out the difference between "yes" and "we did not ask". Use it to propose rows and nicknames, with the "checked by" column blank until a person has looked. The study has twelve experts, simplified cases and one version of one model; treat the number as a sign, and not as a rate.

# agora
## Exercises, from recognition to proof
::: exercicio 1. Which artefact, and for whom
For each request, say whether the answer starts with a catalogue, a matrix or a diagram: (a) the buyer wants to know which contracts end this half-year; (b) the data team is going to change the class code and wants to know who will break; (c) a mother asks why the new address takes two days to reach the bus; (d) the head office wants to know whether any applications serve no data at all.
:::
::: solucao
(a) Catalogue, filtered by end date. (b) An application by data matrix, with the verb "reads", and not "creates". (c) A diagram of the address's path, with three or four boxes. (d) Both: the matrix shows the empty column, and the catalogue makes sure the application with no links still exists to be seen. Item (b) trips up the most people, because the matrix from the first pass has the wrong verb for it.
:::

::: exercicio 2. The range of a row
A matrix has eight applications. For the data item "telephone", three say they create it, three say they do not and two have not replied. The head office will act only if there is more than one source. Must you wait for the two replies? And if the test were "more than four sources"?
:::
::: solucao
The number of sources is between 3 and 5. For the test "more than one", the decision is already settled across the whole range, and waiting is delay for no reason. For "more than four", the range straddles the limit: only with two positive replies is the test met. It is worth asking, and a single "no" closes the matter.
:::

::: exercicio 3. What is missing from the list
IT listed 90 systems and finance listed 48. Thirty appear on both. (a) Estimate how many are on neither. (b) A colleague says that finance built its list by copying IT's and adding contracts. In which direction is the estimate wrong?
:::
::: solucao
(a) Only on the IT list: 60. Only on the finance list: 18. The estimate is $60 \times 18 / 30 = 36$, or 34.8 with Chapman's correction. The total is close to 144. (b) Copying increases the overlap, and the overlap is in the denominator. The estimate of what is missing comes out low. The real number is likely to be above 36, and nobody can say by how much without a third list.
:::

::: exercicio 4. One more visit
Field X changes twice a year on average; field Y, once every two years. Both are checked once a year. There is time for one extra check. Where should it go?
:::
::: solucao
With one visit, X is right 43.2% of the time and Y 78.7%. With two, X rises to 63.2% and Y to 88.5%. The gain is 20 points for X and 9.8 for Y. The visit goes to X. Compare this with the installed version in the text, which changed twelve times a year and received none. More change attracts checking up to a point, and beyond it repels it.
:::

::: exercicio 5. What the composition guarantees
Let $U$ be the relation "application uses data" and $Q$ the relation "process uses data". Suppose that whenever an application supports a process it does so through a data item both use, and that both matrices are complete. Prove that the composition of $U$ with $Q$ contains every true support. Show with an example that it can contain false supports.
:::
::: solucao
Let $(a, p)$ be a true support. By hypothesis, there is a data item $d$ that $a$ uses and $p$ uses. As the matrices are complete, $(a,d) \in U$ and $(p,d) \in Q$. So $(a,p)$ is in the composition. For the false support, the Transport case will do: it uses the pupil record, the management of allergies uses it too, and one does not support the other.

The result falls if either hypothesis falls. An application that supports a process through a screen, with no recorded data, is left out. That is one more reason to write down how far each matrix is complete.
:::

## A qualifying question: five papers that do not agree
The Aroeira health cooperative is fictional, and the numbers are invented. After a security incident, the board asks for a one-page opinion: **what catalogue should we make in the next six months, with one full-time person and R\$ 300,000?** Five papers arrive.

1. **IT:** there is a catalogue from last year with 212 applications and 31 fields. "It is ready, it needs updating."
2. **Internal audit:** it drew 30 rows from that catalogue. In 11, the owner or the status was wrong.
3. **Finance:** 148 software contracts. Matching by name, 96 coincide with the catalogue.
4. **Nursing:** 23 spreadsheets used every day, two of them for medicine doses. None is in the catalogue. "If we tell you, will you switch them off?"
5. **Supplier:** a tool for R\$ 280,000, with "automatic discovery of 95% of assets".

::: exercicio 6. The opinion
Write the decision, the numbers that support it with the uncertainty of each, what you refuse and what would change your mind. There is more than one defensible answer.
:::

::: solucao Reading the data
**The catalogue is not ready.** Eleven errors in 30 rows is 37%. With a sample of that size, the 95% interval runs from 22% to 54%. Even in the best case, one row in five is wrong in a field that matters during an incident.

**Applications are missing, and nobody knows how many.** Only in the catalogue, 116. Only in the contracts, 52. In both, 96. The estimate of what is missing is $116 \times 52 / 96 \approx 63$, and the total would be close to 327. But the matching was by name. If 15 equal pairs were counted as different, the exclusives fall to 101 and 37, the overlap rises to 111 and the estimate drops to 34, with a total close to 283. Finance's paper cannot be read until someone has checked the 52 names.

**The spreadsheets are on neither list.** The sum above does not reach them, because they had no chance of appearing. The greatest risk in the house may be in the fourth paper.

**"95% of assets" answers nothing.** Assets of what kind, found where, against which reference list? A tool that scans the network does not find the dose spreadsheet.
:::

::: solucao Two defensible answers
**Answer A: broad and shallow first.** Every application and spreadsheet, with five fields: code, what it is for, who can answer questions, health data (yes or no), what stops if it stops. Two months, with no new tool. After that, go deeper into those that deal with doses and patient records. It gains coverage, which is what the incident lacked. It loses the chance to settle the serious cases at once.

**Answer B: narrow and deep first.** Each area names its five most critical items, spreadsheets included, as the audit court did. In a month there are some 50 well-understood items, with a recovery plan. Only then the coverage. It gains quick protection where it hurts. It loses the items nobody thought important, and leaves the choice with those who have a stake in it.

Both turn down the purchase for now, turn down the 31 fields and promise the nurses in writing that no spreadsheet will be switched off without a tested replacement.
:::

::: solucao Marking criteria
**Pass:** treats the error rate with the uncertainty of the sample; sees that matching by name contaminates the estimate; includes the spreadsheets and answers the nurses' question; cuts fields by tying each to a decision; says what would change their mind.

**Distinction:** notes that all five papers have interests behind them; proposes something that already happens to tie the updating to, such as contract renewal; writes how far the catalogue will be complete on each date; protects the person whose name goes in the owner column.

**Fail:** "update the catalogue" without saying who, when and what for; taking 327 as a fact; buying the tool because there was an incident; treating the spreadsheets as an offence.
:::

## Ten artefacts and the decision each one changes
Catalogue, matrix and diagram are forms. At work, they arrive under other names. The list comes from the author's own practice, with examples from Jatobá, and no school network needs all ten.

| Artefact | Decision it changes | Who reads it | What forces a review |
|---|---|---|---|
| Decision record | Keep or reopen Enrolment as the source of the pupil record | Whoever inherits the system | A fact in the context changing |
| Request for comments | Adjust the proposal before deciding | Those who will be affected | Ends when the decision is made |
| Capability map | Where to invest | Head office | A new budget |
| Solution design | How to connect Meals to Enrolment | Those who build and those who operate | A change in the connection |
| Reference architecture | Start from a model or from scratch | Teams repeating the pattern | Similar exceptions |
| Technology radar | Adopt, try or avoid a tool | Teams and purchasing | Every half-year |
| Roadmap | What comes first | Head office and teams | A delay or new money |
| Risk register | Treat, watch or accept | Whoever answers for the risk | An incident |
| Cost dashboard | Keep, renegotiate or switch off | Finance and those responsible | Every month |
| Forum minutes | Who does what, by when | Whoever asked | The agreed date |

**The right artefact at the wrong time costs too.** A reference architecture written after the first case turns an accident into a rule: wait for the pattern to appear in three teams. A detailed design before the choice spends weeks on an option that may fall. And on the day Marta asked where the pupil record comes from, not even the best roadmap would have answered.

One sheet stays out of the table: the map of the people involved, with what each of them needs. It is for internal use and has one rule: write only what you would show to the person concerned. "Jonas needs to see the allergies before he lets go of his list" passes. "Jonas resists everything" does not, and it helps nobody decide either.

### Seven kinds of record, and how one leads to another
The table says what each sheet is for. It does not say how one calls for another. The author's model sorts **records**, the sheets that keep a choice and its proof, into seven kinds. Each has its own ending:

| Kind | What it keeps | At Jatobá | When it closes |
|---|---|---|---|
| Request for comments | A proposal still open | "Enrolment would be the single source. Who loses by it?" Jonas answers with the allergies | When the decision is made |
| Evidence | A measurement, a test, a cost | The grid of 14 March | On the day it is made; a new measurement is another record |
| Decision | The choice, the reasons and the refusals | Enrolment creates, the others read | When another replaces it |
| Implementation | The plan and what was done | Connect Meals, then the Library | When the last copy is gone |
| Visibility | What to watch afterwards | Retyped corrections a month: they were 80 | When the number no longer changes any choice |
| Governance | The rule now in force | No contract without an application code | When the rule is changed |
| Unusual | The edge case | The child enrolled in two of the network's schools | When it becomes a rule or stops happening |

```svg alt="Seven linked boxes. Comments becomes a decision. The decision cites evidence and starts implementation. Implementation shows its result in visibility. What repeats becomes governance, and what slips by it goes to unusual" legenda="Follow the yellow dot. Evidence sits to one side because the decision points to it, and not the other way round. Each arrow is a link written in the record."
<svg viewBox="0 0 400 376" font-family="system-ui"><rect width="400" height="376" fill="#0f1419"/><rect x="8" y="12" width="152" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="84" y="35" font-size="16" font-weight="700" fill="#facc15" text-anchor="middle">Comments</text><text x="84" y="55" font-size="15" fill="#e6edf3" text-anchor="middle">still open</text><rect x="240" y="12" width="152" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="316" y="35" font-size="16" font-weight="700" fill="#6aaeff" text-anchor="middle">Decision</text><text x="316" y="55" font-size="15" fill="#e6edf3" text-anchor="middle">choice and reason</text><rect x="8" y="112" width="152" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="84" y="135" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">Evidence</text><text x="84" y="155" font-size="15" fill="#e6edf3" text-anchor="middle">the March grid</text><rect x="240" y="112" width="152" height="54" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="316" y="135" font-size="16" font-weight="700" fill="#c084fc" text-anchor="middle">Implementation</text><text x="316" y="155" font-size="15" fill="#e6edf3" text-anchor="middle">Meals in 10 days</text><rect x="8" y="212" width="152" height="54" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="84" y="235" font-size="16" font-weight="700" fill="#f472b6" text-anchor="middle">Governance</text><text x="84" y="255" font-size="15" fill="#e6edf3" text-anchor="middle">code in contract</text><rect x="240" y="212" width="152" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="316" y="235" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">Visibility</text><text x="316" y="255" font-size="15" fill="#e6edf3" text-anchor="middle">retyping count</text><rect x="8" y="312" width="152" height="54" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="84" y="335" font-size="16" font-weight="700" fill="#fb8b8b" text-anchor="middle">Unusual</text><text x="84" y="355" font-size="15" fill="#e6edf3" text-anchor="middle">two schools</text><path d="M164 39L226 39" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(226 39) rotate(0)"/><text x="198" y="29" font-size="15" fill="#a9b7c6" text-anchor="middle">becomes</text><path d="M262 68L166 106" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(166 106) rotate(158)"/><text x="204" y="80" font-size="15" fill="#a9b7c6" text-anchor="end">cites</text><path d="M316 68L316 98" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(316 98) rotate(90)"/><text x="328" y="94" font-size="15" fill="#a9b7c6" text-anchor="start">starts</text><path d="M316 168L316 198" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(316 198) rotate(90)"/><text x="328" y="194" font-size="15" fill="#a9b7c6" text-anchor="start">shows</text><path d="M236 239L174 239" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(174 239) rotate(180)"/><text x="200" y="229" font-size="15" fill="#a9b7c6" text-anchor="middle">repeats</text><path d="M84 268L84 298" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(84 298) rotate(90)"/><text x="96" y="294" font-size="15" fill="#a9b7c6" text-anchor="start">slips by</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4.5s" repeatCount="indefinite" path="M164 39H316V239H84V312"/></circle></svg>
```

A year later, somebody asks why the Library no longer registers anyone. Caio opens the decision. From there he reaches the grid, each team's answers and Jonas's objection. It takes five minutes. Without the links, he would have seven correct sheets and no path. It is the difference between a catalogue and a matrix, now among the records themselves, and it is what makes an audit possible.

Does linking really help? The closest study we found deals with another pair, requirements and code. Patrick Rempel and Patrick Mäder measured 24 open projects. In three of the four activities they studied, more complete links came with fewer defects. The same abstract warns that the practice is unpopular, because the benefit is unclear to those who maintain it [@rempel2017]. We read the abstract. It is observation, and it is not about decision records.

Two brakes. A choice inside one team asks for a short decision record and nothing more; what each of the five levels demands is in [aula:adr]. And do not count records to show work, because the count rewards volume. Count how many were opened by somebody after they were finished. The author's project, [adr_hub](https://github.com/sophie-pyxis/adr_hub), today keeps three of the seven: decision, request for comments and evidence.

## The sheet that goes with every artefact
Before creating a catalogue, a matrix or a diagram, fill in this sheet. If the first line will not come, the artefact does not start.

| Question | Jatobá's answer |
|---|---|
| Which decision does it support? | Choosing the single source of the pupil record, by June |
| Who decides? | The education directorate, with the school office |
| What verb is in the cell? | "Creates": the application produces a new pupil record |
| How far is it complete? | Four of the five applications; the Portal has not replied |
| Checked when, by whom? | 14 March, Lia, by talking to those who type the data in |
| What forces a review? | Signing a software contract |
| Who may see it? | The whole network; contact names, IT only |
| When does it end? | December, if nobody has opened it in a meeting |

Three questions for next Monday, in front of an artefact that already exists. What was the last decision it appeared in? What does an empty cell mean in it? What would happen if I archived it today and waited for someone to complain? The third is a cheap test, and suits only what protects nobody. A recovery plan is rarely opened and is worth every hour spent on it.

For a new artefact, the measure is use. Did they read it? Did they ask about it? Did somebody quote it in a meeting you were not in? If not, the author's practice is to change the format first, and only then the content. The grid nobody opened may fit in a message. Give each technical sheet a partner as well, in the language of those who decide: cost, time and risk. For Jatobá's head office, the whole matrix became one sentence: "we retype 80 corrections a month, and half of that ends with ten days of work".

::: experimento A research project that fits in a master's degree
**Question.** Does tying the catalogue's upkeep to an administrative act keep more rows right than a yearly campaign?

**Design.** A public organisation with many units. Half of them, drawn by lot, start requiring the application's code in every request to buy or renew. The other half carries on with the yearly campaign.

**Measure.** Every two months, draw 40 rows per group and check four fields with those who operate the application, without telling the checker which group the row came from.

**Sample size.** To tell 60% from 75% of correct rows, with an 80% chance of noticing the difference and 5% of false alarms, you need about 150 rows per group. Four rounds get there, if the rows do not repeat.

**Threats.** The units talk to one another. The requirement may lead people to make up any code, and that is why the check is done with those who operate. Rows from the same unit resemble each other, which reduces the information in each and calls for analysis by unit. And a single organisation says nothing about the others.
:::

# lembrar
## What is firm and what is under discussion
**Proved.** Lists do not determine the matrix. Pairs do not recover elements without links. Three two-sided matrices do not determine a three-sided relation. These are results about sets, and they depend on no company at all.

**Measured, with limits.** Matrix and drawing have advantages in different tasks, in experiments with online volunteers. Inventories are less common in companies than the manuals suggest, in a sample of 27, told almost always by architects. Among 24 agencies, gathering was common and controlled updating was rare.

**Documented in a case, with no proof of cause.** The lack of a reliable inventory contributed to an enormous breach. The idea that having the list shortens the response from weeks to hours is widely repeated and plausible, and we found no measurement of it.

**This lesson's opinion, with arguments.** Start from the decision; use three states in the cell; tie the updating to something that already happens.

## The underlying discussion: describing or agreeing?
Behind the choice of artefact there are two ideas about what describing an organisation is for.

In the first, the catalogue is a **portrait**. It is good if it is faithful, and the ideal is a complete record from which every answer can be drawn. Auditors think like this, and so do people who respond to incidents.

In the second, the artefact is a **temporary agreement** between people who have to decide together. It is good if the conversation moves, and can be thrown away afterwards. Kotusev's research points that way when it describes architecture as a collection of different documents, for different audiences, and not as a single description [@kotusev2019, p. 112].

Jatobá's matrix belongs to both. It portrays who creates the record. And on the day the head office looked at the row with three marks, it became an agreement: Enrolment creates, the others read. After the agreement, the old matrix describes a past. Keeping it as history is useful. Showing it as the present misleads.

## The same sheet for two audiences, or a sheet for each
There is a second debate, smaller and more practical. Should one artefact serve several groups at once?

Kotusev, Kurnia and Dilnutt studied this question in a university and found two mechanisms. In **implicit duality**, everyone looks at the same picture, and it is open enough for each group to understand what it needs. The capability map is the example. In **explicit duality**, the document has separate parts, each written for one audience [@kotusev2023, p. 11-12]. Other artefacts in the same place, such as one-page diagrams and standards, circulated almost only among architects [@kotusev2023, p. 7].

This lesson's matrix cannot count on the first mechanism. Its cell must have a single meaning, because someone is going to decide by it. The ambiguity that helps a strategy map ruins a grid of "creates and reads". The road left open is the second: the whole grid stays with whoever looks after it, and each audience gets its row, its column or its small drawing. That is why Jatobá showed families a path with four boxes and never showed them the matrix.

The study covers a single Australian university. It helps to think about the mechanism, and not to say how common it is.

## Three open questions
::: aberto How much completeness is it worth declaring?
Razniewski found few completeness statements in a large collaborative map: about 5% of the pages examined in 2013 carried them. He points out that they age, because the world gains new things, and suggests dating them [@razniewski2014, p. 108]. For architecture catalogues, the question stands. **How to investigate:** compare decisions taken with the same matrix, with and without the statement, in an experiment with professionals. **Data:** the choice and the stated confidence. **Threat:** participants know they are being observed and read more carefully than in a meeting.
:::

::: aberto When does automatic scanning make the catalogue worse?
Of the 26 experts asked by Ehrensperger and colleagues, seven already imported data automatically, and the sector planned to invest more [@ehrensperger2020, p. 9]. A machine updates what changes quickly and fills the list with items that have no written purpose. **How to investigate:** follow, before and after automation, the share of rows with a confirmed owner and the time taken to find the right person for a call. **Threat:** those who automate are usually those who already looked after the catalogue better.
:::

::: aberto Can a language model leave the cell empty?
The ArchiMate test suggests that the weak point lies in recognising what does not apply [@reitemeyer2025, p. 14]. It remains to be seen whether that holds for relations between applications and data, with real documents and newer models. **How to investigate:** build a reference matrix with those who operate the systems, ask the model for the same matrix and count invented "yes" and invented "no" separately. **Threat:** the reference makes mistakes too, and the human error may coincide with the model's if both read the same old document.
:::

## What would make this lesson change its conclusion
The lesson recommends few artefacts, tied to decisions. It would change its position in the face of a study that followed organisations for some years and showed that those with a broad inventory, kept with no immediate use, decide better or recover faster, once you discount the fact that they are richer or better organised. We did not find that study in this search.

It would also change if keeping a catalogue came to cost almost nothing. Much of the argument against the complete list is an argument about human work. The other part would remain: an enormous, correct list still needs someone who knows what to ask it.

## What to carry into the next lesson
An artefact exists so that someone can decide. The form comes from the question: a list for existence, a grid for relationship, a drawing for explanation. The empty cell has to say why it is empty. Every row has a date. And what stays off the list is a choice too, with a consequence for whoever was left off.

The next question is how to know whether all this work changed anything. That is the subject of [aula:medirea].
