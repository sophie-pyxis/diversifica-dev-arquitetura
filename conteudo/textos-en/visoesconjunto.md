# ideia
## A set has qualities that no single drawing has
The first pass chose three views and left two out. Notice that neither of the two was bad. Containers was a good drawing, and it went because of the others. That is the idea of this lesson: some qualities belong to the **set**, and looking drawing by drawing does not show them.

There are three. **Coverage**: every question on the list finds an answer somewhere. **Economy**: no view is there unless somebody needs it, because each one charges for upkeep every year. **Coherence**: the views describe a system that can exist. The first two pull in opposite directions, and the third becomes more expensive with every drawing that comes in.

::: definicao Set of views, in this lesson
A group of descriptions of the same system, chosen from a **list of questions with owners**, in which every question has an answer, every view has a reader and the rules that tie one view to another are written down.
:::

What a view is, what a viewpoint is and where the two terms came from are in [aula:lentes]. How to adapt a decision to an audience is in [aula:visoes]. Here the drawings are already good. The question is which ones stay, who decides and how to know that they fit together.

## The author of the five views already said that five can be too many
The 4+1 model is usually remembered as a delivery list: logical, process, development and physical views, plus the scenarios. The paper says something else. Philippe Kruchten has a section on tailoring the model, and there he writes that not every architecture needs all five. Useless views can be omitted: the physical one, if there is a single processor; the process one, if there is a single program. In a very small system, the logical and development views can be so alike that one description will do [@kruchten1995, p. 13].

Only the scenarios escape the cut. Kruchten says that they are useful in all circumstances [@kruchten1995, p. 13]. At the same time, he admits that they are **redundant**: everything in them is already in the other four. Hence the "+1". They stay because they do two jobs: they help to discover the pieces while the design is under way, and they serve to check the result afterwards [@kruchten1995, p. 9].

That passage holds a lesson that the sum in the first pass did not see. A view can earn its place without answering any new question, if it **tests** the others. In the library, the Sequence plays that part. It follows a loan from beginning to end and forces the Context and the Deployment to agree on who exists and where.

The international standard asks for the same discipline in other words. Ademir Costa Júnior turned the requirements of the 2011 edition of ISO/IEC/IEEE 42010 into a checklist in his dissertation at the Federal University of Sergipe. Four items are about the set. Each concern has to be handled by **at least one** viewpoint. There is exactly one view for each viewpoint used. Known inconsistencies between views are recorded. And the description gives the reason why each viewpoint was included [@costajunior2020, p. 50-51].

Read the first item again: it is the coverage of the first pass. Read the last: it is the table of "why this view is here". The standard asks for a reason to include. The lesson adds the reason to leave out, which nobody requests and everybody asks about later.

## Five catalogues compared, and the most complete did not win
If the choice is free, why do so many teams start from a template with a ready-made list? Because the list saves a conversation. It is worth knowing what it costs.

Ane Cristina Varoto, in her master's work at the University of São Paulo, compared five schemes of views in 2002. She used two criteria: in which phases of development each one helps, and which software quality factors it reaches.

| Scheme | What it reaches, according to the comparison |
|---|---|
| OMT and Booch | Static, dynamic and functional aspects of objects. Narrower, simpler to apply |
| 4+1 | Adds design detail and the physical environments. Assumes the business process is already defined |
| RM-ODP | Starts earlier, with the business. Strong in distributed systems, with no view of its own for usability |
| Zachman | The broadest, in phases and in quality factors |

The last one in the table would win if the rule were "cover more". The author concludes the opposite. Zachman's views cover everything because they are generic, and the wider coverage does not make it the most suitable. In a well-defined domain, using it becomes complex and bureaucratic [@varoto2002, p. 88-89]. The selection criteria she proposes include the complexity of the domain, the phase in which detail is needed and the balance between cost and benefit for that team [@varoto2002, p. 89].

The work also leaves a distinction that helps to separate arguments. There are **complement** views, which show the same information from different angles to people in the same role. And there are **comprehension** views, which serve different specialists and carry almost independent information [@varoto2002, p. 43]. The sequence diagram and the collaboration diagram of the same loan are complement: choose one. The Context and the Deployment are comprehension: cutting one deletes an answer.

The comparison is more than twenty years old, is an analysis of texts and did not measure teams. Its underlying finding has aged well.

## What an audit of 27 agencies counted, and what it warned it had not counted
Counting deliverables is the most natural way to inspect architecture. There is a public case, on a large scale, in which this was done with honesty about the limit.

In 2006, the audit body of the United States Congress assessed the enterprise architecture programmes of 27 federal departments and agencies. The instrument had five stages and 31 elements. Among them was having products that described the agency from fixed angles: business, performance, data, services and technology. Seven agencies had moved beyond the initial stage, and none had fully reached the last two [@gao2006, p. 2 and 13].

The report makes a reservation right at the start. The scope **did not include assessing the quality** of the architecture products. A high score indicates that the agency may have a well-defined architecture, and does not guarantee it [@gao2006, p. 2]. The audit team knew that presence and usefulness are different things, and wrote it where every reader passes.

The rule of "at least three views", in the first pass, is the same measure without the reservation. Counting has its place. It serves to find out who has not started yet. It stops serving on the day when "we have the drawing" becomes the answer to "does anybody know where it runs?".

## Accounting has a set of views chosen by law
There is a field in which describing the same thing from several angles is an old obligation, with a rule for each decision in this lesson. Brazil's Law 6,404, of 1976, on companies limited by shares, tells the company to describe its financial year in a **set** of statements: the balance sheet, the statement of accumulated profits or losses, the income statement and the cash flow statement. A listed company adds the value added statement [@lei6404, art. 176].

Four choices in the law deserve copying.

**Each statement answers a question.** The balance sheet says what the company has and owes on a date. The income statement says whether it gained or lost over the period. The cash flow one says where the money came from and where it went. A company can make a profit and have no money for the payroll. Anyone reading only one of them does not see that.

**The set changes with the reader.** The fifth statement is required only of companies whose shares are traded with the public. And an unlisted company with net equity below R\$ 2 million is excused from the cash flow statement [@lei6404, art. 176, § 6º]. The law did the sum between cost and question, and wrote it down.

**The statements are tied together.** Net profit, the last line of the income statement, appears again in the one on accumulated profits [@lei6404, art. 186 and 187]. If the two numbers differ, somebody made a mistake, and you do not need to understand the business to notice. It is a correspondence rule that anybody can check.

**What does not fit has a place.** The statements are completed by explanatory notes [@lei6404, art. 176, § 4º]. That is the way out of the dated paragraph, from the decision about the auditors in the first pass.

The comparison has an important limit. All of accounting drinks from the same record of entries, and the tie comes almost free of charge. Architecture views rarely have such a record. Building one, even a small one, is what the part on the common centre defends. This passage uses the law as an example of design and does not serve as accounting guidance.

## C4 already carries the recommendation, and almost nobody reads it
The C4 model is often treated as four drawings to be done. Each page of the official guide has a field saying whom the drawing is for and whether it is recommended to every team.

| Diagram | Stated audience | Recommended to every team? |
|---|---|---|
| Context | Everybody, technical or not | Yes |
| Containers | Technical people, inside and outside the team, operations included | Yes |
| Components | People who design and develop | No. Only if it adds value, and generated automatically if it is meant to last |
| Dynamic | Technical and non-technical | No. To be used sparingly, for complicated interactions |
| Deployment | Technical people, infrastructure and operations included | Yes |

The pages were read on 29 December 2026 [@c4publicos]. Compare them with the library's choice. It followed the recommendation in two cases, disagreed on Containers and made room for the dynamic one. The guide's recommendation is a starting point for any team at all. The list of questions is what turns "any team at all" into yours. Disagreeing is legitimate when you can say why, and the sheet for the set exists to keep that why.

## What belongs to the neighbouring lessons
Choosing the zoom level of a drawing is the subject of [aula:c4]. When to go down to components, of [aula:c4comp]. Making each figure defend a single idea, of [aula:umponto]. Choosing between list, table and drawing, of [aula:catalogos]. Telling the same model to the board and to the team is next in line, [aula:doisdesenhos].

# imagine
## The house folder is right about the question and hides the contradiction
**Where it is right.** The floor plan, the electricity bill and the address do not compete. Each paper earns its place through the question it answers, and nobody asks for "at least three papers" to buy a house.

**Where it misleads.** The house is standing. If the plan shows a wall that does not exist, the buyer notices on the visit. The design of a system that has not been built yet exists only on paper. When two of those papers disagree, there is no wall to knock on.

**What it hides.** The person who puts the folder together is the one selling. The photo of the damp patch will not go in, and its absence does not look like an absence. The set of views in a design is also put together by the people who want it approved. That is why the list of questions has to come from outside the team, and the list of what was left out has to be written down.

# preveja
## We predict that we would see the contradiction
People who keep five drawings usually say they would notice if two of them disagreed. Research has tested that confidence, and it did not hold.

Christian Lange and Michel Chaudron put consistency defects into UML models and handed them to two groups: 111 students and 48 professionals. Many defects went by without anybody noticing, and different people understood different things from the same model. The study also saw people using what they knew about the subject to make up for the defect in silence [@lange2006]. That detail is the most dangerous. The experienced person fills the gap alone, moves on and tells nobody that there was a gap.

A more recent measurement points the same way with another kind of problem. Researchers in St Gallen and Karlsruhe gave 44 people, almost all with some experience of process models, drawings with one ambiguity planted in each. In 528 readings, the ambiguity was identified in 342 [@abbad2025]. That is 65%. In one reading out of three, the person did the task without saying that the drawing allowed two meanings. The figure appears in the paper as a criterion for separating the data, and not as a main result; this reading of it belongs to the lesson.

The practical conclusion is direct: "somebody would have seen it" is not a control. Coherence needs a set time, a person and a list of rules.

## We predict that drawings are missing, and people complain of surplus
A team that hears "the documentation is bad" tends to add. Dominik Rost and colleagues, in a survey of 147 professionals from several continents, found another complaint. The architecture documentation was out of date and **inconsistent**, and developers struggled with a one-size-fits-all document that does not bring the information for the task of the moment [@rost2013]. What they asked for was to find things faster. A sixth drawing makes both problems worse if nobody removes anything.

There is a Brazilian study that asked the right question years earlier. Sergio Cozzetti de Souza, Nicolas Anquetil and Káthia de Oliveira started from "how much documentation is enough?" and asked people who maintain software which documents are most useful to them [@souza2005]. We read only the abstract, which does not give the list. What can be used is the direction of the method: the answer comes from those who read, item by item, and not from those who write.

## We predict that the ready-made template gets in the way, and it also protects
After reading that a compulsory list is bad, it is tempting to throw the company template away. There is evidence on the other side. Leandro Silva, at the Federal University of Campina Grande, proposed a template for architecture documents and applied it to two real systems. The abstract reports that the sections to be filled in sped the work up, guided beginners and **stopped important topics being forgotten** [@silva2013].

These are two cases, assessed by the person who proposed the template. The mechanism is plausible and deserves respect: a list remembers the question that nobody in the room would ask. The way out is to use the ready-made list as a **reminder of questions**, and not as an order for drawings. Faced with the "Deployment" section, the library team does not ask "who draws it?". It asks "does anybody here need to know where it runs?". If the answer is no, it writes the no.

## We predict that today's good set will last to the end
The set changes with the phase. Leonardo Barreto, at the Federal University of Amazonas, assessed six documentation approaches for agile teams and took two into experiments: 4+1 and C4. In the correctness of what people produced, there was no significant difference between them. The difference appeared in the **when**. The context view, in C4, and the physical one, in 4+1, were more important and less difficult to use at the start. The component and logical ones would be useful only later [@barreto2024].

The result weakens a discussion that eats up weeks. Between two well-known schemes, the choice weighed less than the order in which the views arrived. For the library's set, this becomes one line on the sheet: each view with the date from which it is needed and the date on which somebody will ask whether it still is.

# rodar
## The library's choice is a problem with a name
The sheet with five views and five questions looks like a classroom puzzle. It is a case of a problem studied for decades, called **set covering**. It is worth writing the formal version once, because it says where intuition is right and where it fails.

Call $Q$ the set of questions and $V$ the set of possible views. Each view $v$ answers a group $A_v$ of questions and costs $c_v$ hours a year. We want the cheapest subset $S$ that answers everything:

$$ \min_{S \subseteq V} \sum_{v \in S} c_v \quad \text{with} \quad \bigcup_{v \in S} A_v \supseteq Q $$

Two rules settle most cases without any sum.

**The essential view.** If a question has a single answer, the view that gives it goes in. That was the team's first step: Context and Deployment went in that way.

**The dominated view.** If everything $a$ answers is also answered by $b$, and $b$ costs less or the same, $a$ can go. Components answers only "in what order", for 30 hours. Sequence answers that and one more, for 10. Components goes without discussion.

After the two rules, the questions "what stops together" and "in what order" were left, and only the Sequence answers both. The whole case can be solved by hand. So can almost every real case: a team has ten questions, and not ten thousand.

## Change the questions and watch the set change
The program below tests every possible group of views and keeps the cheapest that answers the list. The hours and the answers are those of the fictional case. We added a sixth question, the auditors' one about technology, which only Containers answers.

```python rodar
from itertools import combinations

answers = {
    "Context": {"who", "data"},
    "Containers": {"data", "stops", "technology"},
    "Components": {"order"},
    "Sequence": {"order", "stops"},
    "Deployment": {"where"},
}
hours = {
    "Context": 4,
    "Containers": 12,
    "Components": 30,
    "Sequence": 10,
    "Deployment": 8,
}


def choose(questions):
    sets = [
        c
        for n in range(1, len(answers) + 1)
        for c in combinations(answers, n)
        if questions <= set().union(*(answers[v] for v in c))
    ]
    return min(sets, key=lambda c: sum(hours[v] for v in c))


lists = {
    "the five in the case": {"who", "data", "stops", "order", "where"},
    "plus the auditors' one": {"who", "data", "stops", "order", "where", "technology"},
    "without 'where it runs'": {"who", "data", "stops", "order"},
    "only 'data' and 'stops'": {"data", "stops"},
}
for name, questions in lists.items():
    c = choose(questions)
    total = sum(hours[v] for v in c)
    print(f"{name}: {total} h a year")
    print("   " + ", ".join(c))
```

Read the four answers in order. With the five questions, out comes the trio from the first pass, at 22 hours. The auditors' question adds one view and 12 hours. When security stops asking where it runs, Deployment loses its place. The last line is the most instructive: for "where the data goes" and "what stops together", the best choice is to draw **only the Containers**, the view that the first pass left out.

So is Containers a good drawing or not? The question has no answer while the list does not exist. We did the sum for the 31 lists that can be formed with the five questions in the case. Context and Sequence go in for 22 of them. Deployment, for 16. Containers, for 2. Components, for none. With the sixth question on the table there are 63 lists, and Containers now goes in for 34. One new question moved a drawing from almost useless to more than half of the cases.

::: limite What a sheet of "yes" and "no" erases
The sum treats an answer as a whole thing. In life, the Context answers "where the data goes" in outline, and the Containers answer it in detail. If security needs the detail, the Context's "yes" is false. Before running any sum, read each "yes" to the person who asked and let them confirm it.
:::

## How wrong the numbers can be before the choice changes
The hours are estimates, and somebody will say that they are wrong. Before arguing over each number, see which of them changes the decision.

With the five questions, Context and Deployment are essential: they go in at any price. The contest is over the two remaining questions. Either the Sequence answers both, for 10 hours, or Containers and Components share them, for 12 plus 30. The trio stays best while the Sequence costs less than 42 hours. Its estimate can be wrong by a factor of four, and the choice is the same.

The conclusion about Components is firmer still. Even free of charge, it would go in only together with Containers, and the two together would cost 12, against 10 for the Sequence. Arguing over whether it is 30 or 20 hours leads nowhere.

What changes the choice is the **list of questions**, and not the price. That was so in the four lines of the program, and it is a good rule for spending meeting time: ten minutes on the hours, a morning on the questions.

## The next drawing is worth less than the last
"One more diagram does no harm" is the sentence that fills the folder. It can be shown that the value of each new view can only fall, or stay level, as the set grows.

Give each question $q$ a weight $w_q \ge 0$, which measures how much it hurts to go without the answer. The value of a set is the sum of the weights of the questions answered: $f(S) = \sum_{q \in R(S)} w_q$, where $R(S)$ gathers the questions answered by some view in $S$. The gain from adding $v$ is $f(S \cup \{v\}) - f(S)$.

::: teorema The gain from a view never grows when there are more views
If $S \subseteq T$ and $v$ is outside $T$, then

$$ f(T \cup \{v\}) - f(T) \;\le\; f(S \cup \{v\}) - f(S) $$
:::

::: demonstracao
The gain of $v$ over $S$ is the sum of the weights of the questions that $v$ answers and nobody in $S$ answers, that is, of the questions in $A_v$ outside $R(S)$. The gain over $T$ is the same sum for the questions in $A_v$ outside $R(T)$. Since $S \subseteq T$, everything $S$ answers $T$ also answers: $R(S) \subseteq R(T)$. So the questions in $A_v$ outside $R(T)$ are part of those outside $R(S)$. The weights are not negative, so the second sum is less than or equal to the first.
:::

The cost of upkeep does not fall along with it. The hour spent updating the fifth drawing is the same as for the first, and checking the drawings against each other gets more expensive, as the next part shows. One curve goes down and the other goes up: at some point they cross, and there the set is complete.

```svg alt="Bar chart: the first view adds 2 answers, the second 2, the third 1, the fourth 0 and the fifth 0" legenda="New questions answered by each view, in the order Context, Sequence, Deployment, Containers, Components. The last two bars are zero: those drawings repeat answers. The dashed line is a reminder that the work of upkeep stays the same."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">New answers per view</text><text x="116" y="69" font-size="15" text-anchor="end" fill="#34d399">Context</text><rect x="128" y="50" width="180" height="26" rx="4" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="324" y="69" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">2</text><text x="116" y="109" font-size="15" text-anchor="end" fill="#34d399">Sequence</text><rect x="128" y="90" width="180" height="26" rx="4" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="324" y="109" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">2</text><text x="116" y="149" font-size="15" text-anchor="end" fill="#34d399">Deployment</text><rect x="128" y="130" width="90" height="26" rx="4" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="234" y="149" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1</text><text x="116" y="189" font-size="15" text-anchor="end" fill="#94a3b8">Containers</text><rect x="128" y="170" width="8" height="26" rx="2" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 3"/><text x="152" y="189" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">0</text><text x="116" y="229" font-size="15" text-anchor="end" fill="#94a3b8">Components</text><rect x="128" y="210" width="8" height="26" rx="2" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 3"/><text x="152" y="229" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">0</text><path d="M128 254H388" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="258" y="276" font-size="15" text-anchor="middle" fill="#facc15">upkeep: every view, every year</text></svg>
```

The theorem has a hidden premise, and it is the interesting part. It assumes that views do not help each other. The section on Kruchten showed an exception: scenarios answer nothing new and increase confidence in the others. When a view comes in to **check**, its weight is not in the questions. It is in the errors it finds, and that sum is done separately.

## When a paragraph beats a drawing
On the eve, the auditors asked which technology stores the data. The first pass put three ways out on the table. A one-line sum helps you to choose.

A new drawing costs $c$ hours a year, whether or not anybody asks. An answer written on the spot costs $r$ hours for each question. If the question comes up $n$ times a year, the drawing pays off when

$$ n > \frac{c}{r} $$

Containers costs 12 hours a year. Suppose that answering in writing takes an hour and a half, counting the search and the check. The drawing pays off above eight questions a year. The auditors ask once or twice. The paragraph wins comfortably. If ten partner teams are going to integrate with the system next year, and each one will ask, the drawing wins.

The numbers are invented, and the sum forgets two effects that pull in opposite directions. The drawing answers questions that nobody asked aloud, which favours it. And a wrong drawing gives everybody the wrong answer, with an official face, which weighs against it. The paragraph carries its date, and the reader knows when to distrust it.

## Choosing by the best ratio usually works, and has a known limit
Without a program, most people use a greedy recipe: at each step, take the view with the lowest cost per new question. In the library, the Context costs 2 hours per question and goes in first. The Sequence costs 5 and goes in next. "Where it runs" is left, and the Deployment goes in. The recipe reached the best set.

It does not always get there. Václav Chvátal compared the recipe with the best solution and showed that the loss grows at most like the logarithm of the number of questions answered by the most complete view [@chvatal1979]. Two decades later, Uriel Feige proved that, under an assumption accepted in the theory of computation, no fast method guarantees anything essentially better for every case [@feige1998].

::: exemplo A list in which haste costs more
Four questions: 1, 2, 3 and 4. View $P$ answers 1, 2 and 3, for 14 hours. View $E$ answers 1 and 2, for 10. View $D$ answers 3 and 4, for 10.

The recipe compares: $P$ comes to 4.7 hours per question, $E$ and $D$ to 5. It takes $P$. Question 4 is missing, and only $D$ answers it. Total: 24 hours. The best was $E$ with $D$: 20 hours. The "complete" view looked cheap and turned into padding.
:::

For ten views, this limit is a curiosity: there are 1,023 combinations, and the program tests them all in an instant. What you take from it is a habit. After building the set step by step, go back and ask of each view that went in early: **with the others already here, are you still needed?** That is the question that catches the $P$ in the example.

# linhas
## Where the list of questions comes from
Each line of the sheet said what a view answers. What is missing is where the questions came from, because a mistake there passes through the whole sum without being noticed. A list made by the people who draw contains the questions that the people who draw know how to answer.

The script below is the lesson's own proposal. It fits into twenty minutes per person and produces questions with owners.

1. **"Tell me about the last time you needed a drawing of a system."** A real story brings the question with its context. "What would you like to see?" brings wishes.
2. **"What did you do after looking at it?"** If the answer is "nothing", the question is curiosity. Note it down, and do not draw for it.
3. **"And if the drawing did not exist?"** Here comes the weight of the question. "I would ring Caetano" weighs little while Caetano answers.
4. **"How often does this come back?"** That is the $n$ in the paragraph sum.
5. **"Who else asks this question and is not on this list?"** Finding who is missing has its own lesson, [aula:stake].

Write each question in the person's own words. "What stops together?" is better than "dependency analysis", because you can go back to Jurema with the drawing and ask: "did it answer?".

## Four kinds of question and what each one calls for
Questions seem endless and fall into a few kinds. The kind already suggests the view, and a list with a single kind is a sign that somebody was left out.

| Kind | In the library | Calls for |
|---|---|---|
| Who and with whom | Who uses it? Which systems does it talk to? | Context |
| What it is made of | Which pieces exist, with which technology? | Containers or components |
| In what order, and what waits for what | What happens in a loan? | Sequence or dynamic |
| Where it is, and what falls together | On which machine, in which room? | Deployment |

Two frequent questions fit in no row. "Why is it like this?" calls for a decision record, and not a drawing. "How much does it cost?" calls for a table. Pushing the two into a diagram produces boxes with paragraphs in them.

## The sheet for the set, filled in
The result of the conversation and of the sum fits on one page. This is the library's, with fictional data. It is the only document about the set. The rest is the views themselves.

| View | Answers | Owner | Valid until | Checked against |
|---|---|---|---|---|
| Context | Who uses it; where the data goes | Dalva asks, Mirela maintains | A neighbouring system joins or leaves | Deployment |
| Sequence | In what order; what stops together | Jurema asks, Caetano maintains | The path of a loan changes | Both |
| Deployment | Where it runs | Otto asks, Caetano maintains | The machine or the supplier changes | Context |

| Outside the set | Why | What would bring it back |
|---|---|---|
| Containers | Nobody asked a question that only it answers | A second question about technology |
| Components | Repeats the order and costs 30 hours a year | Operations starting to work inside a piece |

Three details hold the sheet up. **"Valid until" is an event**, and not a calendar date. "Review in six months" is ignored. "When we change supplier" arrives together with the change. The idea of a trigger is developed in [aula:adrvivo]. **The person who asks and the person who maintains are different**, and both are written down. If the first leaves the company, the view loses its reason. And **the second table has a field for coming back**. Without it, "left out" turns into "forgotten".

## How a view leaves the set
Coming in has a ritual: somebody asks, somebody draws. Going out has none, and that is why folders only grow. Three signs say that a view has lost its place.

- **The question is over.** Security approved the supplier, and nobody wants to know where it runs any more.
- **The owner of the question left**, and the person who took over does not recognise the view.
- **The view was wrong and nobody complained.** If the machine changed two months ago and no reader noticed, it no longer had readers. This is the strongest of the three signs.

Retiring means moving the view to the other table on the sheet, with the reason, and keeping the file with a notice at the top: "retired on such a date, do not use for decisions". Deleting without notice creates a gap that somebody will fill with the old copy saved on their own computer.

## Checking grows faster than the set
The "checked against" column looks like bureaucracy until somebody counts the pairs. With $n$ views, there are $n(n-1)/2$ pairs that can disagree: 3 pairs for three views, 10 for five, 28 for eight. Doubling the drawings multiplies the checking by about four.

Not every pair needs checking. Only those that speak of the same thing matter. In the library's set, "Lending", "Members" and "Catalogue" appear in all three views. The most productive rule is also the simplest to check: **the same name for the same piece everywhere**. A view that calls the piece "Catalogue" and another that calls it "Holdings" cannot be compared by anybody, not even by a program.

## Three views can agree in pairs and describe an impossible system
Suppose that the team checks every pair and none shows a problem. Is the set coherent? The answer is no, and the counterexample fits in the library.

The system has three pieces: Lending, Members and Catalogue. Each one can live at headquarters or in the cloud. Each view brings a requirement.

- The **Sequence** asks for Lending and Members in the same place, so that the answer at the desk is fast.
- The **Deployment** asks for Members and Catalogue in the same place, because there is one machine for the two.
- The **security** view asks for Lending and Catalogue in different places.

```svg alt="Triangle with Lending, Members and Catalogue. Two solid links ask for the same place and a dashed one asks for different places" legenda="Cover one of the links with your finger and look for an arrangement for the other two: there always is one. With all three in sight, none works."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Each pair fits. All three do not</text><path d="M128 82H272" stroke="#34d399" stroke-width="3"/><path d="M302 104L226 196" stroke="#6aaeff" stroke-width="3"/><path d="M98 104L174 196" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><rect x="14" y="62" width="116" height="40" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="72" y="87" font-size="15" text-anchor="middle" fill="#e6edf3">Lending</text><rect x="270" y="62" width="116" height="40" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="328" y="87" font-size="15" text-anchor="middle" fill="#e6edf3">Members</text><rect x="142" y="196" width="116" height="40" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="200" y="221" font-size="15" text-anchor="middle" fill="#e6edf3">Catalogue</text><text x="200" y="70" font-size="15" text-anchor="middle" fill="#34d399">same place</text><text x="344" y="150" font-size="15" text-anchor="middle" fill="#6aaeff">same</text><text x="344" y="170" font-size="15" text-anchor="middle" fill="#6aaeff">place</text><text x="56" y="150" font-size="15" text-anchor="middle" fill="#fb8b8b">different</text><text x="56" y="170" font-size="15" text-anchor="middle" fill="#fb8b8b">places</text><path d="M24 263H52" stroke="#34d399" stroke-width="3"/><text x="62" y="268" font-size="15" text-anchor="start" fill="#34d399">Sequence: the answer must be fast</text><path d="M24 287H52" stroke="#6aaeff" stroke-width="3"/><text x="62" y="292" font-size="15" text-anchor="start" fill="#6aaeff">Deployment: one machine for both</text><path d="M24 311H52" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="62" y="316" font-size="15" text-anchor="start" fill="#fb8b8b">Security: keep them apart</text></svg>
```

Take the first two: put everything at headquarters, and both are satisfied. The first and the third: Lending and Members at headquarters, Catalogue in the cloud. The second and the third: Members and Catalogue in the cloud, Lending at headquarters. Every pair has a solution. The three together do not: the first and the second force Lending and Catalogue into the same place, and the third forbids it.

Anyone checking in pairs approves this design. The defect appears only when somebody tries to build it.

Databases have studied the same situation with tables. The question was: if several tables agree in pairs on the columns they share, is there one big table of which they are all cut-outs? Albert Atserias and Phokion Kolaitis tell the result, which is by Beeri, Fagin, Maier and Yannakakis, from 1983. Agreement in pairs guarantees agreement of the whole **if, and only if**, the way the tables share columns has no cycle, in a precise technical sense [@atserias2020, p. 2]. The library's triangle is a cycle: each pair of views shares a piece, and the loop closes.

Applying the result to architecture views is this lesson's analogy. Views carry sentences and drawings, and not tables. What crosses over well is the warning: **checking in pairs does not replace checking the whole**, and the risk lives in closed loops.

## A common centre undoes the cycle
The same theorem points to the way out. If all the views share information only through a centre, checking each one against it is enough.

::: teorema With a single centre, checking against the centre settles it
Let $C$ be a set of common facts that every view shows. Suppose that any two views have only the facts in $C$ in common. If all of them admit the same possibilities for $C$, there is a system that fits all of them at once.
:::

::: demonstracao
Choose a possibility for the facts in $C$ that the first view admits. By hypothesis, each of the others admits it too, so each view has at least one complete description that fits this choice. Take one from each. Outside $C$, two views never speak of the same fact, so no choice contradicts another. Putting them all together gives a single description of the system, and each view is a cut-out of it.
:::

Translated for Monday morning: keep a short list of pieces, with name, place and owner, and have every view drink from it. In the example, the "place" column would already settle it. The three requirements would now speak of the same field, and somebody would try to fill it in. At the moment of writing "Catalogue: ?", the impossibility appears. The central list has its own price and its own debate, which are in [aula:lentes].

Kruchten's scenarios play the same part by another route. Following the loan from beginning to end, passing through real pieces, forces a decision on where each one is.

## Five rules for the library
A correspondence rule is a sentence that ties two views together and can be checked by another person. The term comes from the standard. Costa Júnior's checklist includes recording, for each rule, whether it holds or which violations are known [@costajunior2020, p. 51]. These five were written for the case.

| Rule | Ties | Who checks |
|---|---|---|
| Every piece has the same name in every view | All | A program or a text search |
| Every person or system in the Sequence appears in the Context | Sequence and Context | One person, in ten minutes |
| Every piece in the Sequence has a place in the Deployment | Sequence and Deployment | A program |
| Every item of personal data that leaves a machine appears in the Context with its destination | Deployment and Context | Otto, from security |
| The whole loan can be told with a finger on the Deployment | All three | The team together, aloud |

The last one is the one that catches the triangle. The first four compare pairs. It travels across the set.

Turning the rules that a program checks into an automatic test is the subject of [aula:fitness].

## The first check, in forty minutes
The rules do not apply themselves. This script is for the first time, with three people: the one who maintains the drawings, the one who asked one of the questions and somebody who took no part in the design.

1. **Names (10 min).** The outsider reads aloud the names of the pieces in each view. The other two say "same", "same thing with another name" or "I do not know that one". Note down the last two.
2. **Pairs (10 min).** Apply the rules that compare two views. Stop at the first doubt that nobody settles in a minute, note it down and go on.
3. **A case that goes right (5 min).** Tell an ordinary loan, with a finger on the drawing.
4. **A case that goes wrong (10 min).** Tell the same loan with the network down. This is where the views disagree most, because each author imagined a different failure, or none.
5. **Triage (5 min).** Three drawers, with an owner for each item.

The outsider is the most important piece. The people who made the drawings read what they meant to write. The study by Lange and Chaudron showed people filling gaps with what they already knew, and only somebody who does not know can trip over them.

## Not every contradiction deserves repair
The first serious check finds a lot, and the team loses heart. A Brazilian study helps to calibrate the reaction.

João Arthur Brunet Monteiro, in his doctorate at the Federal University of Campina Grande, examined differences between the declared architecture and the code in three systems. In two of them, he took each difference to the people who did the development.

| System | Differences found | Accepted as exceptions to the rule | Critical |
|---|---|---|---|
| BeeFS | 142 | 101 (71%) | 13 |
| e-Pol | 246 | 167 (68%) | 46 |

About two thirds were not defects: it was the rule that had been written too broadly [@monteiro2014, p. 64]. Among the critical ones in the second system, the repair took 183 hours of work [@monteiro2014, p. 66]. The study compares architecture and code, and not two views. The lesson carries over well all the same: checking produces a list, and the list needs **triage**.

A triage in three drawers works for views:

1. **It changes a decision or an action.** Repair before publishing.
2. **It is a real exception.** Rewrite the rule to admit it, with the reason.
3. **It is real and can wait.** Record it with an owner and an event.

The standard itself provides for the third, when it asks for **known inconsistencies** between views to be recorded. In the three organisations assessed by Costa Júnior, one agreed that it kept such a record, and two disagreed [@costajunior2020, p. 51]. Publishing a design with a written contradiction is following the standard. Publishing it with a contradiction that nobody looked for is something else. Why tolerating some of them can be healthy is in [aula:lentes].

# quebre
## The capsule in which comparing drawings took the place of the test
On 8 September 2004, the capsule of the Genesis mission came back to Earth with samples of the solar wind. The parachute did not open, and it hit the desert in Utah [@genesis2005, p. 1]. NASA's investigation found the direct cause: the sensors that should have felt the braking in the atmosphere were **upside down** in the design. The assembly was correct. The technicians installed the sensors exactly as the drawing told them to [@genesis2005, p. 24].

The drawing error is less interesting than its path to the launch. A centrifuge test had been planned, able to show whether the sensors felt the push from the right side. It was removed and replaced by an **inspection of drawings** [@genesis2005, p. 32]. The check consisted of comparing the Genesis drawings with those of an earlier capsule, Stardust, and seeing whether they were similar. It was done by somebody from electrical engineering, without the mechanical training needed to read those drawings, and it came out wrong [@genesis2005, p. 34].

```svg alt="On the left, the earlier capsule with arrows pointing up; on the right, the new one with arrows pointing down; below, the push points up" legenda="The lesson's own sketch, greatly simplified. The two boxes have the same outline and the same sensors. Only the direction changes, and it was not written in the requirement."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Two drawings that look alike</text><text x="104" y="54" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">earlier capsule</text><rect x="26" y="66" width="156" height="104" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="55" y="84" width="30" height="68" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><path d="M70 140V104M63 111L70 100L77 111" stroke="#34d399" stroke-width="3" fill="none"/><rect x="123" y="84" width="30" height="68" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><path d="M138 140V104M131 111L138 100L145 111" stroke="#34d399" stroke-width="3" fill="none"/><text x="296" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">new capsule</text><rect x="218" y="66" width="156" height="104" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="247" y="84" width="30" height="68" rx="6" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><path d="M262 96V132M255 125L262 136L269 125" stroke="#fb8b8b" stroke-width="3" fill="none"/><rect x="315" y="84" width="30" height="68" rx="6" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><path d="M330 96V132M323 125L330 136L337 125" stroke="#fb8b8b" stroke-width="3" fill="none"/><path d="M200 252V196M191 206L200 192L209 206" stroke="#facc15" stroke-width="4" fill="none"/><text x="200" y="274" font-size="15" text-anchor="middle" fill="#facc15">push the sensor should feel</text><text x="104" y="194" font-size="15" text-anchor="middle" fill="#34d399">feels it</text><text x="296" y="194" font-size="15" text-anchor="middle" fill="#fb8b8b">does not</text></svg>
```

Four facts in the report speak directly about sets of views.

**The common reference was missing.** The requirement mentioned a deceleration along an axis and gave neither a figure nor a coordinate system saying which way. The board concludes that the inversion might not have happened if the direction had been written down [@genesis2005, p. 32-33]. It is the "place" column of our triangle: the fact that would tie the two drawings together lived in neither.

**Similarity is not correspondence.** "It looks like the one that worked" compares appearances. A correspondence rule would say: "the arrow of the sensor points against the arrow of the movement". That can be checked without ever having seen the earlier capsule.

**Nobody was looking at the whole.** No one with a view of the whole system took part in the review of the electronics box, and systems engineering was not asked to sign off the drawings [@genesis2005, p. 36]. Each part was seen by people who understood the part.

**The review was too high up.** The critical review of the box was a presentation of four hours and 148 pages, with little technical content. The sensors gave rise to no noteworthy discussion [@genesis2005, p. 37].

::: limite What this case proves
The report points to several causes, including too much confidence in an inherited design, haste and too few people. Coherence between drawings is one of them. And part of the samples was put to use later, which does not appear in the pages read for this lesson. The case shows how the failure happens, and not how often.
:::

There is another accident in which a second drawing changed the system without anybody announcing it, that of the walkways in Kansas City. It is told in [aula:versaodesign].

## Specialists looked at overlaid plans and found fewer than half of the clashes
Construction has our problem in physical form. The view of the structure, that of the water and that of the electricity describe the same building. When they disagree, a pipe goes through a beam. The trade in Brazil even has a name for the check: *compatibilização*, making the designs compatible.

Lucas Martins, at the Federal University of Uberlândia, measured how much that check finds. Thirty people from the field, almost all graduates, looked for clashes planted in simple designs, with three kinds of screen: flat 2D plans, a 3D model on a computer and a model on a tablet. The colour of the pipes also varied, between that of the technical standard and another chosen for contrast.

```svg alt="Bars: flat plans 42 and 40 per cent; 3D model 49 and 71; tablet 38 and 69" legenda="Percentage of clashes found. Compare the bars within the same group: contrasting colour changes almost nothing in the flat plans and changes a lot in the 3D models."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Clashes found, in %</text><text x="100" y="76" font-size="15" text-anchor="end" fill="#e6edf3">flat plans</text><rect x="112" y="46" width="126" height="20" rx="3" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="258" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">42</text><rect x="112" y="70" width="120" height="20" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="252" y="85" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">40</text><text x="100" y="140" font-size="15" text-anchor="end" fill="#e6edf3">3D model</text><rect x="112" y="110" width="147" height="20" rx="3" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="279" y="125" font-size="15" text-anchor="middle" fill="#a9b7c6">49</text><rect x="112" y="134" width="213" height="20" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="345" y="149" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">71</text><text x="100" y="204" font-size="15" text-anchor="end" fill="#e6edf3">tablet</text><rect x="112" y="174" width="114" height="20" rx="3" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="246" y="189" font-size="15" text-anchor="middle" fill="#a9b7c6">38</text><rect x="112" y="198" width="207" height="20" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="339" y="213" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">69</text><rect x="24" y="244" width="22" height="14" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="54" y="257" font-size="15" text-anchor="start" fill="#a9b7c6">standard colours</text><rect x="206" y="244" width="22" height="14" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="236" y="257" font-size="15" text-anchor="start" fill="#6aaeff">contrasting</text></svg>
```

With the flat plans, people found about 40% of the clashes. In the 3D model with contrasting colours, 71% [@martins2018, p. 93]. The difference between the screens was significant, with the 3D model in front [@martins2018, p. 91-93]. Everybody used 2D drawing at work, most of them for more than five years [@martins2018, p. 89]. Experience with plans saved nobody.

::: limite Three cautions about these numbers
The designs were simple, with few clashes per test and up to fifteen minutes for each screen. A person who finds one more clash changes the percentage a good deal. The averages quoted in the text of the dissertation do not match exactly those in the table by colour, and one of the tables seems to have swapped two labels. That is why we use only the percentages and the direction of the result. And searching a building in 3D is not the same task as comparing a sequence diagram with a deployment one.
:::

What carries over to systems architecture is two ideas. Putting the views **on the same base** helps more than looking at one beside the other. And colour helped only when there was a common space in which to compare. Repeating the colour of each piece in three separate diagrams probably pays little.

Brazilian law already pushes the sector in that direction. Law 14,133, of 2021, says that, in tenders for works and services of engineering and architecture, building information modelling will be adopted **by preference**, whenever it suits the object of the contract [@lei14133, art. 19, § 3º]. It is the technique of the 3D model in the experiment: a common base from which the plans of each specialty come. The law speaks of buildings, and not of systems. The logic, though, is that of this lesson: when many drawings have to agree, it is worth investing in what they share.

## How much it costs to work with a drawing that lies
What is missing is the question management asks: so what if the drawing does not match? Jens Knodel, in a thesis at the Technical University of Kaiserslautern, measured part of the answer. He prepared two versions of the same system, with the same function. One followed the documented architecture. The other had many violations. Everybody received the same documentation and the same change to make.

Those who worked with the version that did not follow the drawing took, on average, 112 minutes, against 55. Twice as long. And they got 70% of the solution right, against 99% [@knodel2010, p. 19-21].

Read the table by group, because the average hides the most interesting part. Among university students, it was 116 minutes against 38: three times as long. Among eight **professionals** with more than ten years of experience, 103 against 88 [@knodel2010, p. 18-19]. The difference in time shrinks to 17%. The one in correctness stays large, 66% against 100%.

::: limite Twenty-eight people and one task
The experiment added up to 28 participants in three rounds, eight of them professionals. The task was to separate the system into components, the one that suffers most from violations of this kind. The study compares documentation and code, and not two views. The reading by subgroup is ours, and with four people on each side it only suggests.
:::

The hypothesis that remains is useful: experienced people **notice** that the drawing does not match and make up for it, spending little extra time and getting more wrong than they imagine. It is the same behaviour that Lange and Chaudron saw with the defective models. The cost of incoherence shows in the error, and not on the clock, and so nobody sees it on the timesheet.

## Why the team knows and does not repair
Nour Ali and colleagues interviewed 19 experienced professionals from 17 companies, most of them in Ireland, about keeping architecture and code consistent. Only one person was using a tool for it at the time [@ali2017, p. 232-234]. The barriers they described are about management, and not technique: it is hard to say how much inconsistency costs; customers do not see it; people are afraid to touch what works; and tying the system to the drawing takes a lot of work [@ali2017, p. 238-240].

The first barrier is partly solved by the sheet for the set. "Our diagrams are inconsistent" does not get a budget. "Otto asks where the members' register runs, and two drawings give different answers" gets an afternoon. The question with an owner turns a defect in a document into somebody's problem.

## The wrong view was right on paper
Sometimes the team knows, and the person who knows has a good reason not to say so. The scene is composite and fictional, set in a yard that repairs fishing boats.

The set has three views, approved in July. Rosaura maintains the Sequence. In it, the tablet in the dry dock sends each finished job straight to the central system. Abel maintains the Deployment. In it, the shed holds nothing apart from the tablets and the aerial.

At the December check, somebody asks why the record for one hull reached the system three hours late. Rosaura says: "impossible, the tablet writes at once". Abel looks at the table. Then he says: "there is a small server in the shed. I put it there. In August".

### Five months in one sentence
The network in the shed had gone down 11 times in six months, for 2 hours and 20 minutes on average. That is 25 hours and 40 minutes of welders standing still, because the next job is not released without the record. Abel installed a machine that keeps the records and sends them when the network returns. It worked. He told the dock foreman, out loud, and meant to correct the drawing "later".

Later became expensive. Changing the Deployment meant changing the Sequence, which is Rosaura's, and admitting that a piece had gone in without approval. Each month, the sentence he had not said grew longer.

Rosaura has something to lose too. The Sequence carries her name, and the insurer uses it: the time between the weld and the record is the proof that the inspection happened in the right order. Her view is the approved one. It is reality that disagrees.

Notice how the word "mistake" moves depending on who is speaking. For Rosaura, Abel broke the design. For Abel, the design broke first, the first time the network fell, and nobody noticed because he fixed it.

### Who may cross out the drawing
Beth Bechky observed engineers, technicians and assemblers in a factory around their drawings and machines. The objects helped the groups to solve problems together. And **authority** over them reinforced or redistributed each group's territory, and supported beliefs about whose work was legitimate [@bechky2003obj]. We read the abstract. It is a single company, watched closely, and no figure says how often this happens.

The study suggests a question for the sheet that describes the set, and the application is ours: besides who maintains each view, **who may correct it without asking permission?** At the yard the answer was "nobody knows". Abel thought he could not, and kept quiet. There is a less friendly reading, and it fits as well: he preferred not to ask, because the answer might be no.

### Three repairs, three messages
**Correct the drawing** and put the server in it. This is quick and true. It also teaches that a piece goes in first and is approved for having stayed.

**Correct reality** and switch the server off. The approved drawing holds again. At the next failure the welders stop again, and whoever defended the paper will not be in the dock.

**Write the contradiction down** and set the day to resolve it. That is the third drawer in this lesson's triage.

They chose the third, for three weeks, and the text went into both views:

*Known divergence on 9 December: there has been a server in the shed since August, without approval. When the network is down, the record arrives late, and the time kept is the tablet's. Decision by 30 December. Owners: Rosaura and Abel.*

The price appeared on the 14th. The insurer's inspector read the sentence and asked for five months of records. That took two days of work, and management asked why the document "gave itself away". Rosaura replied that he would have found the delay in the data anyway, and that she preferred to have written it first. Whether the policy allows that interval is another question, and the lawyers are the ones to answer it.

In the end the server was approved, with a backup and an alarm. Abel redrew his part. And he asked for a new column on the sheet: *emergency repair: tell us within one day, draw it within ten*.

::: exercicio Write the divergence
In a school, the approved design says that marks only enter through the system. For two terms the office has accepted a spreadsheet from four teachers with no network access. Write the known divergence note, in up to five lines, and the first sentence you would say to the school secretary.
:::
::: solucao
Note: "Known divergence on 3 August: four teachers have sent marks by spreadsheet since February, for lack of network access in block B. Risk: a mark typed twice, with no record of who changed it. Until this is resolved, the office keeps each spreadsheet it receives. Decision by 20 August. Owners: school office and technology." To the secretary: "The spreadsheet saved four classes from having no marks. I want to put it in the design so that the network problem becomes ours, and not only yours."

**Marking, from 0 to 5.** States the fact and since when, without blame (1). Gives the cause (1). Names the risk (1). Has a date and owners on both sides (1). The sentence recognises what the workaround solved, without promising that it will be approved (1).
:::

**One step up.** A principal measures how long a correction takes to enter the set. If it takes more than weeks, the views will lie out of politeness. A director notices her own question: she said that a document "gave itself away" when it told the truth. Those who heard it already know what to do with the next server.

## The tool finds the absence and does not find the meaning
If checking is tiring, a program can check. Part of that already works.

Jan Keim and colleagues, from the Karlsruhe Institute of Technology, compared the text and the model of the architecture of five open projects. The program looks for two kinds of fault. For pieces that are in the model and **not mentioned** in the text, it did very well, with an accuracy of 0.93 [@keim2023, p. 10]. For pieces mentioned in the text and absent from the model, it did a good deal worse. The measure that balances hits and false alarms came to 34% in the weighted average, and in one of the projects fewer than a fifth of the alarms were true [@keim2023, p. 8-9]. The second task is harder because the program has to decide which words in the text are names of pieces. The paper also warns that the method assumes similar and unique names on both sides: when the same piece has different names, it fails [@keim2023, p. 9]. The same-name rule, from the previous part, is also what makes automation possible.

Both kinds are presence and absence. Neither is a contradiction of meaning. "The members' register lives at headquarters" and a Members box drawn in the cloud pass both checks: the piece exists in both places. The paper itself points out that relations between pieces can also be inconsistent and leaves them for future work [@keim2023, p. 10].

Another route is to generate the drawing from what runs. Jalves Nicacio and Fabio Petrillo, from the University of Quebec at Chicoutimi, examined twenty diagrams published by well-known technology companies. All of them had at least one reading problem, such as borders without a key or arrows with no stated meaning. They then redrew one of them from a configuration file. The result came out uniform, and some elements of the original did not appear [@nicacio2021, p. 2-3]. The authors read that as a gain in clarity. There is a second reading: the file knows what executes and does not know what the author wanted to explain.

And language models? A 2026 report, with documents from a digital marketplace for cities, compared assessments made by models with those of architects. The **better** the document, the more the two assessments agreed [@elberzhager2026, p. 2]. The program helps most those who are already doing well. In the confusing documents, where help would be needed, the agreement fell.

A reasonable division of labour follows: machine for names, presence and format; person for meaning, intention and the question "can this system exist?".

## Who the set leaves out
Every set of views is also a list of who was heard. The library heard management, security and operations. The assistant at the desk uses the system eight hours a day and did not go in. Nor did the reader who cannot see the screen. Their questions, "what do I do when it goes down?" and "does my screen reader work?", have no view, and the absence does not appear in any sum in this lesson. The sum optimises the list it receives.

Rebekka Wohlrab and colleagues worked with 53 professionals from six companies in the car industry on which documents to keep. The first recommendation is to involve people from **different areas** in identifying what is shared between groups and what is for a team's local use, and to define who answers for each one [@wohlrab2019, p. 14]. The criterion organises the conversation well. A view used only inside the team can be informal and die early. A view that crosses areas needs representatives from each side.

The same study brings a warning for people who draw for others. About 90% of the 31 people who answered the questionnaire agreed that more care goes to the artefacts on which something depends directly, such as a model that generates code [@wohlrab2019, p. 10-11]. Those that serve for **another person to understand** are left for later. They are precisely Otto's and Jurema's.

::: debate The same set for every team, or one per design?
**In favour of the fixed set.** People who move between teams know where to look. Reviewers can compare. Beginners do not start from an empty page, and the list remembers questions nobody would ask, such as recovery after a disaster. In a regulated setting, the auditors expect the same form.

**In favour of the chosen set.** Every drawing has a reader. The work of upkeep goes where there is a question. And choosing forces a conversation that the ready-made list lets you skip.

**When each side is right.** The fixed set wins when many people read designs from many teams and the systems are alike. The chosen one wins when the systems are different and the team is small. One way out used in practice is the **common minimum with a written exception**: one or two drawings always present, usually the Context, and the rest justified by the list of questions. What this way out cannot do is count drawings, like the "at least three" rule in the first pass.
:::

# agora
## Exercises, from recognition to proof
::: exercicio 1. Essential, dominated or neither?
A fictional clinic has four questions: who has access (Q), where the patient records live (O), what happens if the network goes down (R) and which system talks to the laboratory (L). The possible views are: Context (Q, L), 4 hours; Containers (L, R), 12; Deployment (O, R), 8; Sequence (R), 10. Classify each view and give the best set.
:::
::: solucao
Only the Context answers Q, and only the Deployment answers O. Both are essential. Together, they answer Q, L, O and R: the whole list, for 12 hours.

The Sequence is dominated by the Deployment: it answers only R, which the other also answers, and costs more. Containers is not dominated by any single view, because no other answers L and R at the same time. Even so it stays out, because the **pair** of essentials already covers both. A view can be dispensable without being worse than any other.
:::

::: exercicio 2. The paragraph or the drawing?
Keeping a component diagram costs 30 hours a year. Answering a question in writing about the inside of a piece takes 2 hours. (a) From how many questions a year does the diagram pay off? (b) The team receives 20. Give one reason to draw even if the sum is a tie or a narrow loss, and one not to draw even if it wins.
:::
::: solucao
(a) $n > 30/2 = 15$ questions a year. (b) With 20, the diagram wins: 30 hours against 40.

A reason to draw even at a loss: part of the people who would need it do not ask. Newcomers to the team tend to guess so as not to be a nuisance, and the question that was not asked does not go into $n$. A reason not to draw even with a win: if the inside of the piece changes every week, the diagram spends a good part of the year wrong, and a wrong answer with an official face costs more than the two hours. A way in between is to generate the diagram from the code, as the C4 guide itself recommends for that level.
:::

::: exercicio 3. What kind of incoherence is this?
Classify each finding as absence, different name, contradiction of meaning or exception: (a) the Sequence calls "Reservation queue" what the Deployment calls "mq-res"; (b) the Context shows the city council receiving reports, and no other view mentions the council; (c) the Deployment puts the members' register in the cloud, and a text in the design says "members' data does not leave headquarters"; (d) the rule says that every piece has a place in the Deployment, and the app on the reader's phone does not appear there.
:::
::: solucao
(a) Different name. It is cheap and comes first, because without it the other checks do not work. (b) Absence. It may be a mistake in the Sequence, which forgot the sending, or a leftover of an abandoned idea in the Context. (c) Contradiction of meaning, and the most serious: somebody will decide on the basis of one of the two. A program that only looks for names does not find it. (d) Exception. The phone belongs to the reader, and the team does not decide where it lives. Rewrite the rule: "every piece **that we operate** has a place".
:::

::: exercicio 4. Two by two
Four pieces, A, B, C and D, can live at headquarters or in the cloud. There are four requirements: A and B in the same place; B and C in the same place; C and D in the same place; D and A in different places. (a) Show that any **three** requirements can be met. (b) Show that all four cannot. (c) What does this say about checking views in threes?
:::
::: solucao
(a) Remove the D-A requirement: everything at headquarters meets the others. Remove A-B: put B, C and D in the cloud and A at headquarters; B-C and C-D hold, and D and A are in different places. Remove B-C: A and B at headquarters, C and D in the cloud. Remove C-D: A, B and C at headquarters, D in the cloud.

(b) The first three force A, B, C and D all into the same place. The fourth forbids D and A from being there. Contradiction.

(c) Checking in threes does not guarantee the set either. The example extends to any size: with $k$ pieces in a ring, $k-1$ "same place" requirements and one "different places", every group of $k-1$ requirements can be met and the whole cannot. Only travelling round the whole ring, or filling in the "place" column of a central list, settles it.
:::

::: exercicio 5. The greedy recipe and the size of the answers
Prove that, if each view answers **a single question**, that is, if every $A_v$ has one element, the greedy recipe (lowest cost per new question) finds the cheapest set.
:::
::: solucao
If each $A_v$ has one element, each view answers one question only. So a set that answers everything contains, for each question $q$, at least one view with $A_v = \{q\}$. The minimum cost is the sum, over the questions, of the lowest cost among the views that answer each one, because no view helps with two.

The recipe compares costs divided by one, that is, the costs themselves. The first view it chooses for $q$ is the cheapest among those that answer $q$: if there were a cheaper one, it would have a lower ratio and would come first. After that, $q$ is answered, and the other views of $q$ have zero gain and do not go in. The recipe spends exactly the sum of the minimums.

The proof fits with Chvátal's result: the possible loss grows with the size of the largest answer, and with size one there is no loss.
:::

::: exercicio 6. When one view helps another
The theorem of the falling gain assumes that the value of a set is the sum of the weights of the questions answered. Build a small example in which the gain from a view **grows** with the presence of another, and say which premise it breaks.
:::
::: solucao
Give value to **confidence**. A question answered by one view is worth 1. If two independent views answer the same question and agree, it is worth 3, because somebody can now act without confirming.

Alone, the Sequence adds 1 to an empty set on the question "what stops together". With Containers already present, it takes the value from 1 to 3 and adds 2. The gain grew from 1 to 2.

The broken premise is that a second answer to the same question is worth nothing. It is reasonable for informing and false for checking. In decisions that are expensive to reverse, redundancy chosen on purpose is an extra view well spent, as long as the two were made from different sources. Two copies of the same note always agree.
:::

## A qualifying case: the health centre that stopped on Saturday
::: exercicio 7. The opinion on the set
A fictional network of 40 health centres is going to replace its vaccination system. The design was approved with four views: Context, Containers, Components and Sequence. The internal rule asks for "at least four". On the first Saturday of the campaign, the internet went down in 11 centres. The system did not record doses for five hours, and the teams took notes on paper.

The committee that is investigating received these facts:

1. The Sequence shows "Centre writes dose to Central server", with a small note: "assumes network available".
2. Containers shows a "Local database at the centre". The team says it was cut from the scope in March.
3. The approval minutes record a question from a nurse: "and at the centre up in the hills, where the network is always failing?". The answer noted was "see container diagram".
4. The Components diagram consumed 60 of the 100 hours spent on drawing. There is no record of anyone having read it.
5. A supplier offers a tool that generates every view from the code and "guarantees consistency".
6. Management wants to change the rule to "at least six views, including deployment".

Write a one-page opinion: what failed in the set, what to answer to management and to the supplier, and what to change in the rule. Say what you still need to know.
:::
::: solucao A defensible answer, with comments
**What failed.** There was a question with an owner: what happens when the network goes down? It appeared in the minutes, and not on the list that guided the choice of views. The answer existed in two drawings that contradicted each other. The Sequence assumed a network. Containers promised a local database that no longer existed. Each one, alone, looked correct. The nurse was given the **wrong** drawing as an answer, in good faith.

The cut in March should have set off the "valid until" of Containers. The absence of that trigger is the process defect. The note "assumes network available" shows that somebody knew; what was missing was the path to the person who asked.

**To management.** Six views would not have prevented the Saturday. A deployment view would help if somebody compared the two that already existed. With six, there are 15 pairs to check, against 6. The proposed rule increases the work and obliges nobody to answer the nurse.

**To the supplier.** The tool guarantees that the drawings agree with the code. The code did what the Sequence showed. It would have removed the local database from the drawing, which would already be a real help. It would not have asked whether the centre in the hills can go without recording. A small trial is worthwhile, for names and presence of pieces.

**The new rule.** Three lines: every question asked at the approval goes onto the list, with an owner and an answer pointed to; every change of scope says which views it leaves out of date; before approval, the team tells **one case with a failure** with a finger on the drawing, in front of somebody who works at a centre.

**What is still to be found out.** How many doses went unrecorded and whether they were recovered. Who decided the cut in March and who was told. Whether other centres have an unstable network. Whether the person who answered "see diagram" knew of the cut, without turning this into a hunt for someone to blame.

**Another good answer would disagree** about keeping a minimum list. In 40 centres with different teams, a common minimum that includes "what happens when it fails" protects those who have no voice in the meeting. The defence is strong, as long as the list is of questions.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Diagnosis | "The deployment diagram was missing" | Points to the contradiction between Sequence and Containers | Links the contradiction to the cut in March and to the question with no owner |
| Answer to management | Accepts or refuses without a sum | Shows that quantity does not answer questions | Brings the pairs to check and offers a rule that can be verified |
| Supplier | "The tool solves it" or "it is no use" | Separates what it checks from what it does not | Proposes a trial with a success criterion |
| People | The nurse does not appear | She is mentioned as the one who asked | She becomes part of the check |
| Honesty | Concludes everything | Lists what is missing | Says which information would change the opinion |

## A research project that fits in a semester
**Question.** Does checking views by telling a whole scenario find contradictions that checking pair by pair does not find?

**Method.** Prepare a design with three views and six planted contradictions: three between pairs and three in a cycle, like the one in the triangle. Assign pairs of people at random to two groups. One receives a list of rules by pair. The other receives three scenarios to tell with a finger on the drawing. The time is the same for all.

**Data.** Contradictions found of each kind, false alarms and time to the first one. Register the protocol before starting.

**Analysis.** Compare the two kinds separately. The hypothesis is a crossover: the list wins on pairs, and the telling, on cycles. If the telling wins on both, the list of rules loses a good part of its reason to exist.

**Threats to validity.** A planted contradiction is sharper than a natural one. Students do not know the domain and do not make up for gaps in silence, as experienced people do; repeat with professionals. And two people talk, which helps the telling more than the list.

**Size.** With six contradictions per pair of people, about 20 pairs per group allow you to see large differences, and only those. A pilot with four pairs says whether the text is clear.

# lembrar
## What is firm, what was measured and what is advice
**Firm, because it is proof.** The gain in answers from a new view never increases as the set grows. Views can agree in pairs and describe an impossible system. When they all share only a common centre, checking against the centre settles it.

**Measured, with limits.** Consistency defects go unnoticed, by students and by professionals. Specialists with overlaid plans found about 40% of the planted clashes. Working with code that contradicts the drawing doubled the average time and lowered correctness, with a much smaller effect on time among professionals. Most of the differences between drawing and code in two systems were accepted exceptions.

**Advice from practice.** The sheet for the set, the four kinds of question, the three drawers of triage and the rule of telling a scenario are proposals of the lesson, built from these sources.

**With no measurement that we found.** Whether teams that choose views by questions build better systems than teams with a fixed list. We looked and did not find a study that compares the two policies by their results.

## The underlying debate: does the set describe or negotiate?
For one tradition, views describe a system that has already been decided. Coherence, then, is a test of the quality of the description, and a tool can take care of it.

For another, views are the place where different people **negotiate** the system. The Sequence defends speed, security defends separation, and the contradiction between the two is the conversation that needed to happen. From this angle, the impossible triangle is the best possible result of a check: it showed, before any money was spent, that three sensible requirements do not fit together.

Both are right at different moments. At the start of the design, a contradiction is information, and somebody has to decide which requirement gives way. After approval, the same contradiction is a risk for whoever will act on the basis of one of the drawings. The approval date on the cover of the document says which of the two moments you are in.

## Three open questions
::: aberto Can a program find a contradiction of meaning?
**Why it is open:** the work of Keim and colleagues detects well what was not mentioned and badly what is missing from the model, and leaves relations for later [@keim2023, p. 9-10]. The study with language models saw more agreement with specialists precisely in the better documents, and its authors ask for more analysis before generalising [@elberzhager2026, p. 2].
**Method:** gather real designs with contradictions confirmed by the teams and measure how many a program finds, with what rate of false alarms.
**Threat:** teams show the designs they are proud of. **What would change the conclusion:** high accuracy on poor documents, where help is needed.
:::

::: aberto How much does contradiction between views cost, apart from that between drawing and code?
**Why it is open:** the studies we found that measure effort compare documentation and code. The professionals heard by Ali and colleagues cannot quantify the effect [@ali2017, p. 238-239].
**Method:** repeat Knodel's design with the same code and two sets of documentation, one coherent and one with a contradiction between views.
**Threat:** people who read code fast ignore the drawings. **What would change the conclusion:** if only those who do not read code are affected, the check is a service for operations and management, and its budget should come from there.
:::

::: aberto Who should sign the list of questions?
**Why it is open:** the set is the best one for the list it receives. We did not find a study that compares lists made by designers with lists made together with those who use and operate.
**Method:** in the same project, two independent lists; six months later, count which incidents each one would have covered.
**Threat:** incidents are rare. Put several projects together. **What would change the conclusion:** the same lists in both groups.
:::

## What would make this lesson change its advice
If keeping a drawing came to cost almost nothing, with reliable automatic generation, the **economy** part would lose force, and it would be worth having views on demand, made at the time of the question. Coverage would still stand: somebody needs to know what to ask. And coherence would become more important, because cheap drawings multiply.

## Take this into Monday
1. Open the team's most recent design. Write beside each drawing the name of somebody who used it in the last month. Those left without a name go to the "outside the set" table.
2. Write down the questions that appeared in the approval minutes. Mark those with no answer pointed to.
3. Look for the same piece with two names. Repair it today: it is what makes all the rest possible.
4. Choose a case **with a failure** and tell it, with your finger passing through every view. Invite somebody who operates or serves the public.
5. Write down a known contradiction that you decided to keep, with an owner and the event that reopens it.

**When not to use it.** A system with one piece and three people does not need a sheet: a drawing and a conversation will do. Nor does a one-week prototype. And if a contract or a regulator requires a fixed list of views, deliver the list. Use the choice by questions to decide in which of them to invest your care.
