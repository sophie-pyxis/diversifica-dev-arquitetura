# ideia
## The cheapest drawing in the project draws the most expensive line
A context diagram takes an hour to make. The line around the box in the middle counts for years. It says what this team can change alone, what it has to negotiate and who gets called when something stops. Changing the colour of the box costs nothing. Moving the line changes contracts, budgets and the on-call rota.

The official definition is short. The system sits at the centre, surrounded by the people who use it and by the other systems it interacts with. The focus is on people and systems; technology, protocols and detail stay out. The elements around it are those **directly** connected to the system in the middle, and they tend to be ones the team does not answer for. The audience is everybody, technical or not, and the author recommends the diagram for any team [@c4contexto]. The page and the examples on the site are under the Creative Commons Attribution 4.0 licence [@c4contexto]. The figures in this lesson are our own, and the official text was read on 29 December 2026.

::: definicao Context of a system, in this lesson
The **context** of a system $S$ is the set of roles and systems that exchange something with $S$ with no intermediary, with a sentence for each exchange, in which one can read who starts, what passes and **who answers for it** on the other side.
:::

The part in bold is this lesson's addition. The guide asks for a title, a type, a short description and a label on each arrow. It does not ask for the name of whoever answers. Lourdes's Saturday, in the first pass, shows why it is worth adding.

## The line existed before C4
Showing a system as a single box, with arrows to what surrounds it, is a practice of the 1970s. Douglas Ross's structured analysis already described a subject from the top down, opening each box into another diagram [@ross1977]. Methods of that family tend to start with a sheet that holds the whole system in a single shape, and C4 inherited that position. The difference lies in the arrows. In flow diagrams, they carry data. In C4, they may represent dependency or flow, at the team's choice, as long as the label matches the direction of the arrow [@c4dfaq].

Michael Jackson, who spent his career studying requirements, gave the line a deeper meaning. Those who make programs look after two things: the **world**, in which the machine serves a purpose, and the **machine**. He argues that losing the balance between the two harms the work, and that it takes a fight against ingrained habits of the profession to keep it [@jackson1995]. The context diagram is the only one in C4 in which the world takes up more space than the machine. When a team does it in five minutes and runs to the containers, it hands the whole balance to the machine.

## Three different lines pass through the same place
Ask three people where Customer Care ends, and each will probably draw a line.

| Line | Question | Is the Ticketing Platform inside? |
|---|---|---|
| Of responsibility | Who gets called when it stops? | No: it belongs to the supplier, under a contract looked after by Purchasing |
| Of experience | Where does the person being served think they are? | Yes: Lourdes and the customer see a single screen |
| Of data | Where is what we know about the customer kept? | In part: the ticket lives there, the story of the case lives here |

C4 uses the first. It is a good choice, because it is the one that can be checked with a phone call. The other two go on existing, and each has a specialist who feels ignored: whoever looks after the experience, in the second; whoever looks after personal data, in the third.

This explains meetings that never end. Someone says "but the platform is part of the service", and is right on the second line. Someone else answers "it is not ours", and is right on the first. The way out is to write under the drawing **which line it uses**. One sentence is enough to end the right argument about the wrong thing: "the green line shows what the customer care team maintains".

```svg alt="Three outlines over the same boxes: that of responsibility includes customer care; that of experience includes tickets; that of data cuts tickets in half" legenda="The boxes are the same in all three bands. Only the outline changes. The context diagram uses the first, and it is worth writing that underneath it."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Responsibility</text><text x="386" y="26" font-size="15" text-anchor="end" fill="#a9b7c6">who gets called?</text><rect x="8" y="36" width="136" height="62" rx="12" fill="#34d399" opacity=".16"/><rect x="8" y="36" width="136" height="62" rx="12" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><rect x="16" y="46" width="120" height="42" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="76" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Customer Care</text><rect x="150" y="46" width="98" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="199" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Tickets</text><rect x="282" y="46" width="104" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="334" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Orders</text><text x="14" y="128" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Experience</text><text x="386" y="128" font-size="15" text-anchor="end" fill="#a9b7c6">where is the person?</text><rect x="8" y="138" width="252" height="62" rx="12" fill="#facc15" opacity=".16"/><rect x="8" y="138" width="252" height="62" rx="12" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><rect x="16" y="148" width="120" height="42" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="76" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Customer Care</text><rect x="150" y="148" width="98" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="199" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Tickets</text><rect x="282" y="148" width="104" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="334" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Orders</text><text x="14" y="230" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Data</text><text x="386" y="230" font-size="15" text-anchor="end" fill="#a9b7c6">where does it live?</text><rect x="8" y="240" width="198" height="62" rx="12" fill="#c084fc" opacity=".16"/><rect x="8" y="240" width="198" height="62" rx="12" fill="none" stroke="#c084fc" stroke-width="3" stroke-dasharray="7 5"/><rect x="16" y="250" width="120" height="42" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="76" y="276" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Customer Care</text><rect x="150" y="250" width="98" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="199" y="276" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Tickets</text><rect x="282" y="250" width="104" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="334" y="276" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Orders</text></svg>
```

## Who stays outside is a decision, and somebody made it
There is a whole tradition of thought about this line, and it did not come from technology. Werner Ulrich built, in the 1980s, **critical systems heuristics**. The central idea is that every proposal depends on **boundary judgements**: choices about which facts and which values count, and which are left out. These judgements are inevitably partial, in two senses. They show a part, and not the whole. And they serve some better than others [@ulrich2005, p. 2].

For Ulrich, no theory says which boundary is the right one. What can be demanded is that it be **declared and discussed**, including by those left outside [@ulrich2005, p. 4]. He offers twelve questions for this, in four groups: motivation, power, knowledge and legitimacy. One of them troubles any systems team: who is witness to the interests of those **affected but not involved** [@ulrich2005, p. 11]?

In the context diagram, the person affected and not involved does not appear. They do not use the system, so they have no arrow. The resident who receives the wrong goods, the driver who loses a day to a badly booked collection, the neighbour whose telephone number ended up in someone else's record: none of them "interacts". We come back to them in the part "Break it on purpose", with a way of making them appear without spoiling the drawing.

## What it is for, in five situations
The drawing is worth nothing by existing. It is worth something when it changes what someone does. These are the situations in which it tends to repay the hour spent, with the question it answers in each.

| Situation | Question | What the context needs to have |
|---|---|---|
| A stoppage on Saturday | Whom do I call? | A name that answers, in each box |
| Buying a ready-made service | What will have another owner? | Two drawings, today's and the one after |
| Someone new in the team | Whom does this talk to, and why? | Clear verbs, with no acronyms |
| Audit or regulator | Which third parties touch our data? | The direction of the data and the dashed exception |
| Cost cutting | What can we switch off without hurting anyone? | The list of those affected |

Notice that none of the five is satisfied with the figure alone. Each asks for one more column, on the page or on the sheet. There is no order of importance either. Ask which of them happened in the last year and start with that one.

## Neighbours that look like a context diagram
| Name | What it shows | How to tell them apart |
|---|---|---|
| System landscape | Several of the company's systems, with none at the centre | It is a context with no focus on a single system [@c4panorama] |
| Context map | Who influences whose model | The arrows are of power; see [aula:mapa] |
| Stakeholder map | Who has an interest or influence in the decision | It includes those who never touch the system; see [aula:stake] |
| Use case diagram | What each role can do | It shows goals, and not neighbours |
| Trust boundary | Where data becomes suspect | It is the security line; see [aula:ameaca] |

The next zoom, which opens the box in the middle, is the lesson [aula:c4cont]. Why there are four levels, and what is lost on the way up from one to another, is in [aula:c4].

# imagine
## What the drawing of the street gets right and what it does not see
**Where it is right.** The neighbour draws those she looks for and those who look for her. The plumbing at home and the flour supplier stay out for different reasons: one is too far in, the other is too far out. A context goes wrong at both ends when someone cannot resist.

**Where it misleads.** In the street, the fence is there. You can knock on it. In a system, the fence is an agreement, and it may change in a meeting without any wall moving. On the day the garage starts mending the neighbour's gate for free, the relationship has changed, and the drawing stays the same.

**What it hides.** The flour supplier vanishes because they are the neighbour's neighbour. Now suppose the bakery and the school buy from the same person. If that person falls ill, the street loses its bread and its school meals on the same morning. The drawing showed two independent neighbours. They never were. The part "Watch it unfold" puts numbers on this.

# preveja
## "This is obvious" is what people say of the drawing when it is empty
Many teams skip the context because they think it teaches nothing. Leonardo Barreto recorded this reaction in a study at the Federal University of Amazonas, in Brazil. Students drew the systems of their own projects with C4. Those who made the context found it plain and quick. Only one person considered it useful, because someone with no technical knowledge would understand the system through it. Another said that it only showed the obvious, and that they would use it again only if there were several kinds of user [@barreto2024, p. 99 and 100].

The detail that explains everything is in one of the accounts: at that stage of the project, the system **did not talk to any other** [@barreto2024, p. 99]. A context with no neighbours is a box with a stick figure. Of course it looks obvious. The value of the diagram grows with the number of neighbours that have another owner, and in a university exercise that number is zero.

The very person who found it useful also said what was hard: thinking whether there would be **other systems** to interact with [@barreto2024, p. 99]. The difficulty was not drawing. It was remembering. The prediction to make before the meeting, then, is not "will it be obvious?" but "how many different owners are there around it?". With one, a sentence is enough. With six, the drawing pays its own cost in the first hour.

## Forgetting is the most common defect
In the next experiment in the same dissertation, the participants drew systems from a list of requirements. The most frequent defect was missing something that was written down. The example for the context is a lesson in miniature: in a hotel system, the drawing had the customer and **forgot the receptionist**, who would also use the system [@barreto2024, p. 123]. Another defect was putting a single generic role where there were two [@barreto2024, p. 124 and 125].

Outside the classroom, forgetting has company. In a survey of 228 companies in ten countries, 74 of them Brazilian, people were asked to name the five most critical problems in requirements engineering. The most cited was **incomplete or hidden** requirements, by 109 companies, 48% [@mendez2016, p. 13 and 17]. The answers are the opinion of people who work in the field, and the survey does not measure context in particular. What it supports is the size of the territory: what is missing troubles people more than what is wrong.

And there is a reason for things to be missing more often than superfluous. What is wrong in the drawing, someone sees and points out. What is missing catches nobody's eye. That is why looking at the figure once more helps little, and the part "Watch it unfold" brings a way of **estimating how many neighbours are missing**.

## The name of the middle box is a prediction too
Before the neighbours, there is a bet that passes without discussion: the name of the system in focus. "Customer Care" seems clear. Ask five people for a sentence saying what it does. For one, it is the agent's screen. For another, it is everything that happens after the customer complains, including the telephone. For a third, it is the team.

The guide asks for a short description on each element, with its main responsibilities [@c4not]. In the middle box, it does more than inform. Write a sentence with two halves: what the system **promises** and what it **does not do**. "Keeps the story of each complaint to the end; does not decide refunds or book collections." The second half prevents most of the arguments about the line, because it says aloud what someone was assuming in silence.

One warning sign: if the sentence needs three uses of "and" to fit everything in, there may be more than one system in the box. If all it can say is "supports the customer care area", there may be none, and the box is the name of a department. The lesson [aula:naoescopo] deals with writing down what stays out.

## The predictions about neighbours that fail
**"A neighbour is whoever we call."** Half of the relationships start on the other side. The file that arrives every night, the auditor who consults once a year and the price robot that reads the page do not appear on the list of someone who looks only at their own calls.

**"A cloud supplier is not a system, it is the ground."** Sometimes it is. For file storage that the team configures and fills, the author of C4 recommends drawing it as a container, on the **inside**, because responsibility for the contents belongs to the team [@c4conteiner]. For a ready-made service, with rules and data that only the supplier sees from within, the box is external. The question that separates them: when the contents are wrong, who repairs them?

**"If it is in the contract, it is covered."** The contract says what happens when the platform stops. It rarely says what happens when it works and returns the wrong information. An arrow has two ways of failing, silence and lying, and the second is the one that takes time to be noticed.

::: exemplo Before drawing, three bets on a piece of paper
Ask each person in the room to write, without talking: (1) how many neighbours the system has; (2) which of them, if it stops, hurts first; (3) who answers the telephone for each. Compare after the drawing. Pay attention to the third answer. If it varies from person to person, the meeting already has an agenda.
:::

# rodar
## Why direct neighbours are enough, and for what
Cida applied a rule: whoever is in a sentence with Customer Care goes in. The rule looks arbitrary. Why stop at the first step, and not at the second? There is an exact reason, and it also says where the rule stops being useful.

Draw every piece in the world as a point and every exchange as a link. Call $V(S)$ the set of direct neighbours of system $S$.

::: teorema Everything that arrives passes through a neighbour
Let $x$ be a point outside $S$ that is not a direct neighbour. Every path from $x$ to $S$ passes through some element of $V(S)$.
:::

::: demonstracao
Take a path from $x$ to $S$ and look at the point that comes immediately before $S$. It has a link with $S$, so it is in $V(S)$. As $x$ is not in $V(S)$, that point is another one, and it is on the path.
:::

The proof has three lines and a useful consequence. **Whoever knows the direct neighbours well knows every door.** If the Courier sends wrong information, it reaches Customer Care only by the hand of Orders. To know **where** the problem comes in, whom to agree with and what to check on arrival, the first step is enough. Téo was right about the problem, and Cida about the place.

The theorem speaks of paths. It does not speak of **causes**. Two different doors may break at the same instant for a reason that lives two houses further on.

## Two doors, one supplier
The Bem-te-vi chain wants to protect itself against a stoppage. The customer can complain through the Ticketing Platform or by telephone. If one goes down, there is the other. In the context, they are two external systems, from different companies. Each is off air 0.5% of the time. The numbers are invented.

If the stoppages are independent, the two fail together only $0.005 \times 0.005$ of the time. In a year of 8,760 hours, that is 13 minutes. Now Lourdes discovers that both companies use the same cloud, and that it causes almost all the stoppages. If the cause is always shared, the backup backs up nothing: 43.8 hours a year, with both doors closed at the same time.

Between the extremes, call $\beta$ the share of each door's stoppages that comes from the common cause, and $u$ the stopped time of each. An approximation used in reliability engineering adds the two cases:

$$ P(\text{both stopped}) \approx \beta u + \big((1-\beta)\,u\big)^2. $$

| Share of stoppages with a common cause | Hours a year with no door at all |
|---|---|
| 0% | 0.2 |
| 10% | 4.6 |
| 50% | 22 |
| 100% | 43.8 |

Look from the first row to the second. A little in common changes a lot: 10% of shared cause multiplies the joint stoppage by twenty. The redundancy that the drawing suggested is worth almost nothing, and **nothing in the drawing lies**. The two boxes exist, have different owners and do not talk to each other.

```svg alt="Customer care receives complaints through two doors, the platform and telephony; behind both, dashed, the same cloud" legenda="The two boxes in the middle are direct neighbours and look independent. The dashed one is a neighbour of the neighbours. It enters the drawing only because the chain counts on one door to cover the other."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="136" y="14" width="128" height="42" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="40" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Customer Care</text><rect x="30" y="104" width="136" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="98" y="132" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Platform</text><rect x="234" y="104" width="136" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="302" y="132" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Telephony</text><path d="M160 56L112 95" stroke="#94a3b8" stroke-width="2.5"/><path d="M104 104l2 -13l10 8z" fill="#94a3b8"/><path d="M240 56L288 95" stroke="#94a3b8" stroke-width="2.5"/><path d="M296 104l-2 -13l-10 8z" fill="#94a3b8"/><path d="M98 150V204M302 150V204" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><rect x="70" y="204" width="260" height="48" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="233" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">the same cloud</text><text x="200" y="132" font-size="15" text-anchor="middle" fill="#facc15">backup?</text><text x="200" y="186" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">no</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M98 204V150"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M302 204V150"/></circle></svg>
```

## The size of this on the internet
The example is no classroom exaggeration. In October 2016, an attack brought down Dyn, a company that translates site names into addresses. Very well-known sites became unreachable for part of the United States. Aqsa Kashaf and colleagues, from Carnegie Mellon University, tell the story and measured how many of the 100,000 most popular sites were exposed to something similar [@kashaf2018, p. 1].

Two findings matter here. The first: 73% of them depended on **only** one outside supplier in at least one of three basic services, with no alternative [@kashaf2018, p. 1]. The second is about the neighbour's neighbour. Looking only at direct dependency, a failure in Akamai's name service would hit 1.3% of the sites. Adding those that depend on someone who depends on it, 18% [@kashaf2018, p. 11]. Some suppliers would not even appear on the list of the largest if the count stopped at the first step.

In a later study, with data from 2016 and 2020, the same group found 89% of the sites with a critical dependency on one of those services, and little change after the scare [@kashaf2020]. Rashna Kumar and colleagues looked at the most visited sites in 50 countries, Brazil among them, and found enormous variation: from 15% to 80% of the sites depend on a third party, according to the country [@kumar2021, p. 1].

::: limite What these numbers measure
They are infrastructure services of the web, seen from outside. The study counts exposure, and not stoppages: it says how many sites **would suffer** if a supplier fell entirely. A bank or a supermarket has other dependencies, which cannot be seen from outside. Use the result as a warning about the shape of the problem, and never as a failure rate.
:::

## Each compulsory arrow charges its share
The context also allows a sum that tends to alarm people. If Customer Care **needs** each neighbour in order to work, it is on air only when all of them are. With independent stoppages and the same availability $d$ in each, $n$ compulsory neighbours leave

$$ D = d^{\,n}. $$

With $d = 99.5\%$ and four neighbours, $D \approx 98.0\%$: that is 174 hours a year, more than seven days, without Customer Care having failed once. No neighbour broke its promise. It is the total that came out badly.

The way out is not to demand more of the neighbours. It is to look at the word "needs". Mark each arrow with one of three letters:

| Mark | What happens if the neighbour stops | At Bem-te-vi |
|---|---|---|
| **S**, stops | The service stops with it | Login for the agents |
| **D**, degrades | It carries on, worse, and someone completes it later | Looking up the purchase in Orders |
| **N**, nobody notices today | It only shows at month end | Summary for the audit |

Only the S arrows enter the exponent. Changing an S into a D, with a text such as "we could not see the purchase now, tell us what happened", tends to cost a week of work and gives back to the service the days it was losing through no fault of its own. The week is this lesson's guess. The direction of the gain is not.

The N mark has a danger of its own. What nobody notices today is noticed late. Write beside it who checks and when.

## The neighbours rule, with three written exceptions
The official definition stops at the first step, and it is good for the main drawing. What the numbers call for is a small and explicit exception. Bring a neighbour's neighbour into the context, dashed, when:

1. **Two neighbours depend on it and you count on one to cover the other.** It is the case of the two doors.
2. **The law or the contract makes you answer for it.** The part "Line by line" shows a rule of the financial system that does this.
3. **People's data passes through it.** Whoever handed over the data answers to whoever entrusted it, even if the copy is two companies further on.

Outside these three cases, Cida's rule holds: the Courier's place is the context of Orders.

## Two teams draw each other, and the arrows do not match
A relationship has two ends, and each end belongs to a team. That gives a cheap check that hardly anyone does: comparing the contexts with one another. If Customer Care says it looks up Orders, Orders ought to know.

```python rodar
contexts = {
    "Customer Care": {"Orders", "Ticketing", "Login"},
    "Orders": {"Courier", "Payments", "Login"},
    "Payments": {"Orders", "Customer Care", "Login"},
    "Login": {"Customer Care", "Orders", "Payments", "Old Portal"},
}


def status(a, b):
    a_says = b in contexts.get(a, set())
    b_says = a in contexts.get(b, set())
    if a in contexts and b in contexts:
        if a_says and b_says:
            return "both say so"
        return f"only {a if a_says else b} says so"
    return "the other side has no drawing"


pairs = {tuple(sorted((a, b))) for a, neighbours in contexts.items() for b in neighbours}
for a, b in sorted(pairs):
    print(f"{a} and {b}: {status(a, b)}")
```

Read the output as a list of conversations. Orders **does not know** that Customer Care looks it up. On the day Téo changes the format of the reply, nobody will tell Lourdes, because nobody knew she existed. Payments declares a relationship with Customer Care that Customer Care did not list: either the relationship ended, or Cida forgot a neighbour. Login knows an "Old Portal" that has no drawing nor, perhaps, an owner.

An arrow declared by both sides is not proof of truth. It is proof that two teams hold the same belief, which is already much better than one. The arrow declared by one side only is the finding. It shows a dependency that one of the parties carries alone, unknown to whoever can break it.

The comparison needs three precautions. The names have to be the same, and so the best by-product of the exercise is a common list of names. The comparison only reaches those who have a drawing. And a team may have good reason not to list a neighbour, such as Login, which serves the whole company and does not know each client. In that case, the rule is that whoever consumes introduces themselves.

## How many neighbours are missing?
The hardest problem remains: the neighbour nobody remembered. There is an old trick for counting what cannot be seen. People who study animals mark some, release them all and come back another day. If almost all those that turn up on the second visit already have a mark, the population is small. If almost none has one, there are many out there.

José Otaviano de Oliveira used the idea in a master's dissertation at the Federal University of Lavras, in Brazil, to estimate **cars parked in the town centre**, treating number plates as marks. He arrived at 6,817 vehicles, with a wide interval, from 4,360 to 9,785 [@oliveira2003, abstract]. In software engineering, a group applied the method to document reviews: each person looks for faults alone, and the number of faults found by more than one tells how many nobody found. In thirteen reviews, the estimate was of about 20% not found [@eick1992]. The technique yielded more than ten years of research in the field [@petersson2004].

Use it on the list of neighbours. Cida and Lourdes write down, **without talking**, who exchanges something with Customer Care. Call $n_1$ and $n_2$ the sizes of the lists and $m$ the number of items in common. If Lourdes remembered a fraction $n_2/N$ of all the neighbours, she must have remembered a similar fraction of those Cida wrote down: $m/n_1 \approx n_2/N$. Hence

$$ \hat N = \frac{n_1\, n_2}{m}. $$

The program does the sum with invented lists and also uses a corrected version, which behaves better with small numbers.

```python rodar
cida = {
    "Customer",
    "Agent",
    "Orders",
    "Ticketing",
    "Payments",
    "Registry",
    "Email",
    "Shops",
    "Audit",
}
lourdes = {
    "Customer",
    "Agent",
    "Orders",
    "Ticketing",
    "Payments",
    "Email",
    "Telephony",
    "Social media",
}

n1, n2 = len(cida), len(lourdes)
common = len(cida & lourdes)
seen = len(cida | lourdes)
plain = n1 * n2 / common
corrected = (n1 + 1) * (n2 + 1) / (common + 1) - 1
variance = (n1 + 1) * (n2 + 1) * (n1 - common) * (n2 - common) / ((common + 1) ** 2 * (common + 2))

print("only Cida saw:   ", *sorted(cida - lourdes))
print("only Lourdes saw:", *sorted(lourdes - cida))
print("seen by the two together:", seen)
print("plain estimate:", plain)
print("corrected estimate:", round(corrected, 1))
print("approximate deviation:", round(variance**0.5, 1))
```

```svg alt="Two crossing circles: 3 neighbours only on Cida's list, 6 on both and 2 only on Lourdes's; outside them, a question mark" legenda="What sits in the overlap was remembered by both. The larger it is in relation to the edges, the fewer neighbours are likely to be missing."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><circle cx="150" cy="136" r="96" fill="#6aaeff" opacity=".18"/><circle cx="150" cy="136" r="96" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="250" cy="136" r="96" fill="#34d399" opacity=".18"/><circle cx="250" cy="136" r="96" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><text x="96" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Cida: 9</text><text x="304" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Lourdes: 8</text><text x="200" y="132" font-size="30" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="200" y="154" font-size="15" text-anchor="middle" fill="#a9b7c6">in both</text><text x="102" y="122" font-size="24" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="298" y="122" font-size="24" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="102" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">audit</text><text x="102" y="165" font-size="15" text-anchor="middle" fill="#a9b7c6">registry</text><text x="102" y="184" font-size="15" text-anchor="middle" fill="#a9b7c6">shops</text><text x="298" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">telephony</text><text x="298" y="165" font-size="15" text-anchor="middle" fill="#a9b7c6">social</text><circle cx="150" cy="262" r="14" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 4"/><text x="150" y="267" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">?</text><text x="174" y="267" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">about 1 is missing</text></svg>
```

The two of them saw 11 neighbours. The estimate is 12, with a deviation of one. **One is probably missing, perhaps two.** The meeting goes on for ten more minutes, now with a concrete question. Someone remembers the council's system, which by law receives a monthly summary of the complaints.

Notice also **who** saw what. Cida, from architecture, brought the audit, the registry and the shops. Lourdes, from customer care, brought the telephone and social media, where people actually complain. Neither of them would have made the good list alone.

## The estimate is a floor
The method supposes that all neighbours are equally memorable. They are not. Orders comes to everybody's mind; the annual report, to nobody's. This spoils the sum in a known direction.

::: teorema If everyone remembers the same ones, the sum falls below the truth
Let $p_i$ be the chance of the first person remembering neighbour $i$, and $q_i$ that of the second, with memories independent between the people. If the neighbours most memorable to one are also the most memorable to the other, then the expected number of items in common satisfies
$$ E[m] \;\ge\; \frac{E[n_1]\,E[n_2]}{N}. $$
:::

::: demonstracao
We have $E[n_1] = \sum p_i$, $E[n_2] = \sum q_i$ and $E[m] = \sum p_i q_i$. If $p$ and $q$ grow in the same order, then $(p_i - p_j)(q_i - q_j) \ge 0$ for every pair. Adding over all pairs $i, j$:
$$ 0 \le \sum_{i,j} (p_i - p_j)(q_i - q_j) = 2N \sum_i p_i q_i - 2 \sum_i p_i \sum_j q_j. $$
So $N \sum p_i q_i \ge \sum p_i \sum q_i$, which is the statement.
:::

More items in common make $\hat N$ smaller. When everyone remembers the same ones, the sum says "it is complete" with a confidence it does not deserve. The remedy comes out of the theorem: choose two people whose memories are **different**. Someone from technology and someone from the counter. Two architects agree a great deal and, by the sum, nobody is missing.

::: experimento Twenty minutes with your system
Ask for the two lists on paper, with no talking. Join names that repeat under different nicknames, and keep the nicknames, because they are a finding. Do the sum. If $m$ is zero, do not calculate anything: the two people are talking about different systems, and the conversation has to start there. If you can get three lists, compare the pairs.
:::

# linhas
## Lines 1 and 2: two roles, and those not on the sheet
"The Customer opens a complaint." "The Agent resolves cases." Both use the same system for different reasons, and so they are two boxes. The test is in [aula:c4]: if they ask the system different questions, they are different roles.

The sheet leaves three roles out, and each absence has a reason of its own.

- **Whoever supervises.** Lourdes's manager looks at reports. It is one more role, forgotten because it looks like "the same screen".
- **Whoever grants exceptions.** Someone authorises refunds above a certain amount. If they do so by message, outside the system, it is a relationship the drawing can show and that nobody wrote down.
- **Whoever operates.** One person resends by hand the cases that get stuck. They do not "use" the system. They keep it working.

To find forgotten roles, ask about **times**: who touches this in the small hours, at month end, once a year? People's memory keeps scenes better than lists. This is a suggestion of the lesson, and it is worth testing.

## Line 3: what fits in an arrow
"Customer Care looks up the purchase in Orders." The C4 guide asks three things of the arrow: one direction only, a specific label, and a label that matches the direction [@c4not]. It leaves open whether the arrow shows dependency or data flow, and advises that the text match the direction [@c4dfaq]. The choice is not innocent. In the same relationship, dependency points to Orders, because it is Customer Care that needs it, and the data travels the opposite way.

| The label says | The arrow points to | The reader thinks of |
|---|---|---|
| "looks up the purchase in" | Orders | What stops if Orders stops |
| "sends the purchase data to" | Customer Care | What information leaves from where |

There is a third reading, used in the drawing of the first pass: the arrow leaves from whoever **starts** the conversation. It tends to coincide with dependency and parts from it in one common case. When Orders tells Customer Care about a delay, the one who starts is Orders, and the one who needs the information is Customer Care.

Choose one reading for the whole drawing and write down which it was. For the conversation about responsibility and on-call, dependency works better. For the conversation about privacy, flow works better, because what matters is where the data passes. Two honest drawings are worth more than an ambiguous one.

The short label is a summary. Behind it lies an agreement, and the agreement needs more fields than fit in the figure. Keep them on a sheet, one per arrow:

| Field | On the arrow to Orders |
|---|---|
| Who starts | Customer Care |
| What passes | Purchase number, items, amount, delivery date |
| In what unit and format | Amount in centavos; date with the Brasília time zone |
| How often | At each case opened; 3,000 a day |
| What we do with no reply | We open the case without the purchase, and the agent completes it later |
| How we would know of a wrong reply | Amount of the purchase different from what the customer states |
| Who answers on the other side | Sales team; on-call at the extension given |

The unit field looks like a programmer's detail. A case in the part "Break it on purpose" shows that it has already cost a spacecraft.

## Line 4: the neighbour's neighbour, and when the law brings it back
"Orders requests a collection from the Courier." The sentence is true, and the box stays outside the drawing. If Bem-te-vi were a bank, the answer might change.

Resolution CMN 4,893, a Brazilian rule, deals with the contracting of data processing, storage and cloud services by institutions authorised by the Central Bank. Contracting a relevant service has to be **reported** to the regulator within ten days, with the name of the company, the service and the countries and regions where it may be provided [@cmn4893ctx, art. 15]. The contract has to provide, among other things, for the supplier's duty to **notify subcontracting** of relevant services, and for the return and deletion of the data when it ends [@cmn4893ctx, art. 17].

Translated to the drawing: the cloud supplier's box has a compulsory sheet, and the box of whoever it subcontracts matters too. The rule pulls part of the second step into your field of view. The dashed context of the previous part stops being a whim. It was read on 29 December 2026, already with the changes of 2025. This is a study reading; whoever has to comply with the rule should listen to the legal and compliance departments.

There is a lesson for those who are not a bank. The regulator does not ask for a diagram. It asks for answers that a good context diagram would already have: who the third parties are, what they do, where the data is, what happens at the end. A team that keeps the arrow sheets answers such a request in an afternoon.

## The cases the team argues about
Every team gets stuck on the same doubts. The answers below are this lesson's, unless stated, and the criterion comes before the answer.

| Case | Criterion | Answer |
|---|---|---|
| The company's login service | Does another team answer for it? | External system. It appears once, with the arrow "confirms identity in" |
| The cloud everything runs on | Do the contents belong to the team? | Out of the context; it goes to deployment, in [aula:c4din] |
| File storage in the cloud | Do the contents belong to the team? | Inside, as a container [@c4conteiner] |
| The email provider | Does it receive something and act? | External system |
| A spreadsheet from another department that the team reads | Does another department answer for it? | External system, even though it is a file |
| The pouch with paper forms | Is something exchanged? | The person who brings it goes in, with the verb |
| An open-source library | Does it run on its own? | Out; it becomes a risk on another list |
| Another company's robot that reads the site | Does it interact? | External system, even uninvited |
| The system that will exist next year | Does it already answer to anyone? | Out of the current one; make a second drawing, with a date |

The last row but one makes for good conversations. A robot nobody invited is a neighbour with whom there is no agreement. Putting it in the drawing brings up the question: do we want this relationship? The last row prevents the context that mixes the present with the wish, in which nobody knows whether the arrow already works.

## Who answers: the list beside the drawing
Cida began to write a name beside each box. The name has to pass a plain test, Lourdes's on Saturday: **does it work for calling?** "Purchasing" is a department and does not answer on Saturdays. "Support for contract 214, such-and-such number, reply within 4 hours" works. Three answers tend to disguise the absence of an answer:

- **The name of someone who has left.** Check by asking the person.
- **The name of a committee.** A committee decides in a meeting, and the stoppage is now.
- **"Everyone."** It means nobody, politely.

Split into two fields what almost always appears as one: who **repairs** and who **presses for the repair**. On the Ticketing Platform, the supplier repairs and Purchasing presses. Lourdes needs the first on Saturday and the second on Monday. A table of roles for the whole project is another tool, and it is in [aula:raciprojeto].

## How to run the context hour
The drawing comes out better when it is born from the sentences, as Cida did. This script fits in an hour, with four to seven people. The times are the lesson's suggestion.

1. **Invite for difference (beforehand).** Someone who programs, someone who serves customers, someone who pays the contracts, someone from a neighbouring system. The theorem on the estimate asks for different memories.
2. **Silent lists (10 min).** Each person writes who exchanges something with the system. Two lists go to the sum of those missing.
3. **Sentences (15 min).** One per relationship: who, verb, whom. If the sentence does not have the name of the system in focus, it goes on another sheet, with the name of whoever will look after it.
4. **Verbs (10 min).** Replace "integrates", "uses" and "accesses" with something that can be seen: looks up, sends, authorises, notifies, charges.
5. **Mark and owner (15 min).** S, D or N on each arrow. A name to call. Leave blanks blank, and circle them.
6. **Those affected (5 min).** Who feels the effect and does not touch the system? Five lines at most.
7. **Reading (5 min).** Someone from outside reads the drawing aloud. Wherever they hesitate, there is a repair to make.

The circled blank is worth more than a guessed name. It has a date to be filled in and a person in charge of asking. The worst result of such an hour is a complete figure in which three of the names were invented in order to finish.

## When the box changes owner, the figure hardly changes
The decision in the first pass was to keep Customer Care in-house and contract the platform beside it. Suppose the board chooses to take everything to the supplier. Compare the two contexts. The people are the same. Orders is still there. One box vanishes, and the verb of one arrow shifts. Anyone looking quickly concludes that almost nothing has changed.

What changed is on the sheets, and can be read in four lines:

1. **Who repairs** is no longer Cida's team but a support desk with a contractual deadline.
2. **Who can change the behaviour** is now the supplier, on a date it chooses.
3. **Where the customer's story is kept** has moved house. Looking it up depends on the contract being alive.
4. **Who introduces themselves to Orders** is now an outside company, and Téo has to decide whether he wants to open the door to it.

The fourth line tends to be forgotten, because the contract was negotiated without Téo in the room. A purchase redraws the neighbours' context too.

So always ask for **two contexts** in a purchasing decision: today's and the one after, side by side, with the sheets. And a third, that of the end: what does the figure look like on the day after the contract closes? For financial institutions, the rule already obliges them to provide for the return and deletion of the data [@cmn4893ctx, art. 17]. For the others, nobody obliges them, and the question is the same. The lesson [aula:lockin] measures the size of that rope, and [aula:saida] prepares the day of the end.

## When to reread the page
The context changes slowly, and that is why nobody remembers to reread it. A date every three months helps. It does not catch the change that happens in between. Tie the rereading to **events**, which someone notices anyway:

- a contract signed, renewed or closed;
- a person named on the page who changes job;
- a team split, merged or dissolved;
- a stoppage in which someone called the wrong number;
- a new law or rule about data that crosses the line;
- a request for access from someone who is not on the list.

The last item is the best detector a team has. Whoever asks for access is introducing themselves as a neighbour. If the request is granted and the page does not change, one more relationship is born that only one side knows about. A short rule settles it: **no new access without a new line on the page**. The cost is two minutes, and whoever approves the access already has the information in hand.

## What stays out, however much people ask
**Technology.** The official definition leaves it out, because the drawing has to serve people from outside the field [@c4contexto]. There is a second reason: writing "Kafka" on the arrow makes the meeting discuss Kafka.

**The inside of others.** If you draw the parts of Orders, you are stating something you do not control. Téo's team will change the inside without telling you, and has every right to.

**Everything.** A real system may have thirty neighbours. For crowded figures, the author suggests splitting into several, each with a focus and at the same height [@c4faqctx]. For the context, the cut that tends to work is by **kind of relationship**: one drawing with those who use, another with those who supply data, another with those who receive reports. All three with the same system at the centre, and a single list saying in which one each neighbour appears.

## What stays in, even when both ends ask you to remove it
The list above protects the drawing from those who want to add. Sometimes the request runs the other way: erase an arrow that is true. The scene below is fictional and combines several situations.

Aurelina drew the context of the Orders system in a shoe factory. One of the arrows says: *"Orders **waits for the size run** from the Planning Spreadsheet"*. The size run is the sum of how many pairs of each size go into each box. The person who does it is Ivone, in Planning, in a file of her own that arrives at 5 p.m. Of the 2,400 orders in an ordinary week, 912 stand still until then. That is 38%.

Two messages arrive that same afternoon.

From Rubens, the sales director: *"Looks great. Do take out the spreadsheet, it is an internal detail. I am showing this to the chief executive next week."*

From Ivone: *"If you could avoid mentioning the file, I would be grateful. Officially we already use the new system."*

### Why both want the same thing
In March Rubens announced that Sales had become independent of the other areas. He believed it: nobody had told him about 5 p.m. The arrow contradicts him on a sheet that bears the company's logo.

Ivone has another fear. The new system gets the children's sizes wrong, and she went back to her file so that orders would leave correct. She mentioned it to her manager in passing, in a meeting. If the spreadsheet appears, she may become the person who disobeyed. She may also become indispensable, and she does not want to spend her holidays with the telephone in her hand.

Theory helps to explain why one arrow weighs so much. Bob Hinings, David Hickson and colleagues studied seven organisations, with four areas in each. The group's hypothesis is that an area's power grows out of the **dependences** others have on it: when it copes with someone else's uncertainty, when it sits at the centre of the flow and when nobody can replace it [@hinings1974]. Ivone has all three, and none of them is on the organisation chart. The arrow did not create that power. It made it visible, which is uncomfortable for those who depend and for those depended upon.

Does making it visible lead to a repair? Not always. Tiziana Casciaro and Mikołaj Piskorski separated two situations that tend to be mixed together. When two firms depend **on each other**, they tend to join. When the dependence weighs **on one side only**, joining meets an obstacle, because the strong side has little reason to change [@casciaro2005]. Those are mergers between American companies from 1985 to 2000, and we read only the abstracts of both studies. The lesson draws from them a question for the conversation: what would Planning gain if the wait ended?

### What Aurelina does with the messages
Erasing is convenient and has a practical defect: on the first Thursday that Ivone falls ill, 912 orders will stop, and the sheet will say there was no reason for it. Showing the figure to the chief executive without warning anyone is truthful too, and teaches both areas to tell nothing to the person who draws.

Aurelina speaks to each of them first, and changes the **form** of the arrow. The fact stays.

To Ivone first, because she has the least protection: "The file is going to appear, because without it the orders stop. I want to write the reason too: the new system gets the children's sizes wrong. Do you have two examples? And your manager needs to hear this from you before seeing the drawing. Would you like me to come along?".

To Rubens: "The arrow stays. It is 912 orders a week, and without it the sheet promises an independence we do not have. I am bringing the repair with it: correct the children's sizes in the system, with a date to be confirmed with the team by Friday. You could be the one to tell the chief executive that we have found the cause of the wait".

Rubens does not answer that day. On the next, he takes the sheet with the arrow and presents it as a discovery made by Sales. He mentions neither Ivone nor Aurelina. Aurelina decides not to contest her own credit. Ivone's is another matter: she asks in writing for the name to be recorded in the repair, because Ivone found the error. She gets it. And she stops being invited to Rubens's monthly meeting, without anyone saying why. **A true arrow can cost an invitation.**

**One step up.** A principal notices that both ends asked for the same thing and treats that as a finding: where everyone agrees to erase, there is something nobody knows how to say. The chief executive would have to ask why Rubens announced independence. In January she herself had put "autonomy of the areas" among the targets that earn a bonus. An area that depends on another and is paid to say it does not will prefer a shorter drawing.

::: exercicio Answer the request to erase
The enrolment system of a chain of courses closes a class only after Joel, in the office, has checked the discounts by hand. The coordinator writes: "take Joel out of the drawing, it makes us look like amateurs". Write the reply to her and, in one sentence, what you say to Joel first.
:::
::: solucao
One version, to the coordinator: "I understand the concern about how it looks. If I remove the check, the drawing says the class closes by itself, and in the week Joel is away nobody will know why it stopped. I suggest writing 'discount check, done by the office', with the number of classes a week and what the system still needs in order to do it. If you prefer, the version for outside readers can have less detail, with a note saying it is a summary." To Joel: "your check will appear by what it does; please see whether it is right and whether there is anything I should not write".

**Marking, from 0 to 5.** Keeps the fact and explains the consequence of erasing it (2). Changes the form where possible: the function in place of the name, a declared summary (1). Acknowledges her interest without irony (1). Speaks to Joel before publication (1). An answer that threatens to take the case higher in the first message loses a mark.
:::

# quebre
## An arrow with no unit: the Mars Climate Orbiter
On 23 September 1999, NASA lost a spacecraft on its arrival at Mars. The board that investigated pointed to one root cause and several contributions. The root cause fits in an arrow.

A program on the ground worked out the effect of small thruster firings and wrote a file. Another program, for navigation, read the file to estimate the trajectory. The interface specification said that the value should come in newton-seconds. The program wrote it in pound-force-seconds. The difference is of 4.45 times, and by that factor navigation underestimated the effect of the firings [@nasa1999, p. 16 and 17].

Three facts in the report matter to anyone who draws contexts.

**The agreement existed.** The interface document carried the format and the unit, and it was not followed [@nasa1999, p. 16]. Writing on the arrow sheet is the beginning. Someone has to check that both sides keep to it.

**The arrow failed before it lied.** In the first four months of flight, format errors prevented the use of the file. The navigation team began to receive notices from the contractor by email and to do its own sums. When the file finally worked, in April, it became visible that something was wrong, and the problem was not closed [@nasa1999, p. 17 and 18].

**The doubt had no owner.** Faced with the conflict in the data, people exchanged emails, instead of using the formal process for recording anomalies. The report says that this helped the problem to escape [@nasa1999, p. 22].

Read the three points again with the arrow sheet in hand. The unit was written. The field "how we would know of a wrong reply" had no answer. Nor did the field "who answers", because the real question is not who sends the file. It is **who gets told when it looks odd**.

::: limite One root cause does not tell the whole story
The board itself lists eight contributing causes, among them failures of communication between teams and of training. Reducing the loss of the spacecraft to "they got the unit wrong" repeats the habit of blaming whoever typed. The lesson about interfaces is one of the lessons, and not the complete explanation.
:::

## Many neighbours, nobody at the centre: HealthCare.gov
On 1 October 2013, the United States opened the site where millions of people would buy health insurance. At launch and for some time afterwards, it went off air and malfunctioned. The oversight office of the health department studied the case from within: it interviewed 86 people and read thousands of documents, over a period of five years [@oig2016].

The report's summary names as the **most critical** failure the absence of clear leadership, which delayed decisions and left the project's tasks confused. It also speaks of poor management of the main development contract and of weak coordination between those who made policy and those who did the technical work [@oig2016]. Recovery took about two months. Among the factors that helped, the report cites a "badgeless" culture, in which civil servants and contractors worked as a single team, and hard prioritising [@oig2016].

For this lesson, the case teaches the limit of the drawing. A context diagram with all the neighbours and all the contracts would show many boxes with an owner. The hole was **in the box in the middle**. Nobody answered for the whole. The first pass recommended writing who answers for each neighbour. Add the question nobody asks, because it seems rude: **who answers for the system in focus?** If the answer has three names, the drawing has made its most important finding.

The "badgeless" culture deserves a reservation. It worked in an emergency, with a whole country watching. Rubbing out the boundary for two months to save a launch is different from having no boundary. After the crisis, someone has to say again whose each thing is, or the next stoppage finds a team that no longer exists.

## One box that every arrow passed through: the attack of July 2025
Not every Brazilian financial institution connects to the Central Bank's network by itself. Many contract an **information technology service provider**, accredited to act as that bridge. On 1 July 2025, one of those providers, C&M Software, was attacked. According to Agência Brasil, the public news agency, the criminals used leaked credentials of the company's clients and diverted money from reserve accounts that institutions keep at the Central Bank [@agenciabrasil2025]. The same agency later reported at least 400 million reais diverted [@agenciabrasil2025b].

The regulator's response is the part that matters to our drawing. The Central Bank ordered C&M to **disconnect the access** of institutions to the infrastructures it operated. There were reports of banks with Pix, the instant payment system, suspended for some time [@agenciabrasil2025]. Think of one of those institutions, which was not invaded and had no money diverted. In its context there was an arrow to the provider. The next morning, the arrow was cut by a decision taken **by another neighbour**, with good reason and without asking permission.

```svg alt="An institution linked to a provider, which links it to Pix, transfers and settlement; the institution's arrow is struck out" legenda="Follow from left to right. Cutting one arrow switched off all three services. The drawing is a sketch of the situation, and not the architecture of a real company."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="14" y="104" width="98" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="63" y="135" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Institution</text><rect x="156" y="96" width="96" height="68" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="204" y="135" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Provider</text><rect x="290" y="20" width="98" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="339" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pix</text><path d="M252 130L281 43" stroke="#94a3b8" stroke-width="2.5"/><circle cx="284" cy="43" r="4" fill="#94a3b8"/><rect x="290" y="108" width="98" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="339" y="136" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Transfers</text><path d="M252 130L281 131" stroke="#94a3b8" stroke-width="2.5"/><circle cx="284" cy="131" r="4" fill="#94a3b8"/><rect x="290" y="196" width="98" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="339" y="224" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Settlement</text><path d="M252 130L281 219" stroke="#94a3b8" stroke-width="2.5"/><circle cx="284" cy="219" r="4" fill="#94a3b8"/><path d="M112 130H147" stroke="#94a3b8" stroke-width="2.5"/><path d="M156 130l-11 -6v12z" fill="#94a3b8"/><path d="M124 112l18 36M142 112l-18 36" stroke="#fb8b8b" stroke-width="4"/><text x="110" y="196" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">cut by order of</text><text x="110" y="215" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the regulator</text><text x="110" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">three services,</text><text x="110" y="79" font-size="15" text-anchor="middle" fill="#a9b7c6">a single door</text></svg>
```

Three readings follow.

- **One box may carry many arrows.** If Pix, transfers and settlement pass through the same provider, a context showing five Central Bank services linked straight to the system is wrong. The real path has a box in the middle, and that box is the neighbour.
- **The credential is also a relationship.** Someone on your side keeps the key that opens the door on the other side. The arrow sheet needs one more field: who has the key, and who notices if it is used out of hours.
- **The regulator is a neighbour.** It does not appear because it does not exchange messages every day. It can stop an arrow of yours.

In September of the same year, the Central Bank published new rules for those providers, with requirements for accreditation, governance and risk management, continuous provision of information and the possibility of precautionary measures [@bcb108]. The paper that proposed them speaks of increasing transparency. In the language of this lesson, the regulator began to demand the sheet of a box that lies on many people's path.

::: limite What is known from these sources
They are news items from the first days, with amounts that varied between reports, and an official document that deals with the rules and does not describe the attack. The company stated that it was a victim. The investigations were under way when the texts were written, and this lesson did not follow the outcome.
:::

## The neighbour that lives inside your house
In July 2024, Windows computers all over the world froze at the same time. The cause was a content update to a security program by the company CrowdStrike, installed on each machine. The company's own technical report explains the mismatch: the definition of one type of rule said it would receive **21** fields, and the code that called it supplied **20**. The difference passed through several stages of testing, because no earlier rule used the last field [@crowdstrike2024, p. 2 and 3].

It is once more an arrow on which the two sides disagree. What is new is the place. How many of the organisations affected had that box in their context diagram? We do not know. The kind of relationship helps people forget: the program is **inside** the company's machines, and so it does not look like a neighbour. But another organisation maintains it and, in this case, sends changes to it without passing through your release cycle.

A new criterion remains for the list of doubtful cases: **who can change the behaviour of my system without asking me?** Whoever can is an external system, even if the program runs on your computer. Look for automatic updates, for rules downloaded from outside, for prices and texts read from another company's service. Each is an arrow that points inwards and that hardly anyone draws.

The report is by the company that caused the stoppage. The technical facts are detailed, and the interest in showing that the problem is settled is evident.

## The context nobody questions becomes a fence
Ulrich warns that hiding a boundary judgement is a form of power: whoever knows it and does not declare it is talking about one thing and pretending to talk about another [@ulrich2005, p. 2 and 3]. A well-drawn context diagram carries this danger, because it **looks neutral**. Three uses deserve suspicion.

**"It is outside our scope."** The sentence is useful and often true. It becomes a fence when the problem exists, hurts someone and nobody says whose it is. The test: who ends up with it? If the answer is "I do not know", the line is being used in order not to see. The Courier left the drawing of Customer Care, and that was right **because** Téo received it in his.

**The affected person who has no arrow.** Bem-te-vi decides that complaints with no purchase number will be refused. Dona Alzira paid in cash and lost the receipt. She tried to use the system, it refused her, and in its numbers she does not exist. In the diagram, all is still well. There is a cheap way of making her appear: a short list under the figure, with the title "affected, with no interaction", and a sentence for each. The list does not spoil the drawing, and it changes the conversation about the rule.

**The neighbour who lost their voice.** When a department is drawn as an "external system", it starts to be treated as a supplier. The people there stop being invited. The drawing does not cause this by itself. It gives a ready-made image to those who already preferred it that way.

::: debate Should the context show who is affected?
**No.** The diagram answers "with whom does the system exchange something". Filling the figure with the whole world destroys the only quality it has. For interests and effects, there are other tools.

**Yes.** The context is the only drawing everyone sees. What is not in it does not get discussed, and those who suffer most tend to be those who appear least.

**This lesson's position.** Outside the figure and on the same page. The figure keeps the rule of direct neighbours. The list of those affected goes underneath, with at most five lines, and is read aloud in the same meeting.
:::

## What research supports about this diagram
We found little, and it is right to say how much. Lauma Jokste and Jānis Kampars used C4 in a system for winter road maintenance in Latvia, with many roles and interests, and report that the method adjusted the level of detail to each audience [@jokste2024]. It is a project account, with no comparison. Naoyasu Ubayashi and colleagues dealt with the underlying problem in embedded systems: the usual methods do not say **how to decide** how far the context goes, and whoever explores it with no criterion gets lost in an endless list. They proposed following only the elements that affect, directly or indirectly, the values the system observes or controls [@ubayashi2011].

Notice the word *indirectly*. For a car brake, the second and third steps may kill. The rule of direct neighbours is a communication convention of C4, good for conversation, and not a law about where danger ends.

| Claim | Support we found |
|---|---|
| The context helps people who are not technical | Accounts by students and by a project; no measurement [@barreto2024] |
| The most common defect is forgetting | A count in a small experiment, with students [@barreto2024] |
| Two independent looks reveal what is missing | A method tested on document reviews, and not on contexts [@eick1992] |
| Indirect dependency greatly increases the damage | Measured on a large scale, in web services [@kashaf2018] |
| Writing who answers avoids long stoppages | This lesson's reasoning, resting on cases; we did not find a study |

The last row is the central advice of the first pass. We go on giving it, because it costs minutes and the alternative costs Saturdays. But it is sensible advice, and not a result.

# agora
## The context page, filled in
The drawing takes up half the page. This is the other half, for the Bem-te-vi chain. Everything is fictional.

**Context: Customer Care.** The green line shows what the customer care team maintains. The arrows show dependency. Checked on 12 March by Cida and Lourdes; next check in June.

| Neighbour | What is exchanged | Mark | Who repairs | Who presses |
|---|---|---|---|---|
| Customer | Opens a complaint | does not apply | does not apply | does not apply |
| Agent | Resolves cases | does not apply | does not apply | does not apply |
| Orders | Customer Care looks up the purchase | D | Sales on-call | Téo |
| Ticketing Platform | Customer Care logs the ticket | S | Contract support, within 4 hours | Purchasing |
| Company login | Customer Care confirms the identity | S | Infrastructure on-call | Cida |
| Audit | Receives a summary on the 5th | N | Customer care team | Lourdes |
| Council | Receives a monthly summary | N | (blank; Cida will ask by Friday) | (blank) |

**Neighbour's neighbour that matters:** the same cloud supports the Ticketing Platform and the telephony. The telephone does not work as a backup for the platform. Decision pending.

**Affected, with no interaction:** whoever lost their receipt; the driver who receives the rebooked collection; the shop that accepts the return.

**Outside this drawing:** the Courier, which is in the context of Orders, with Téo.

The blanks are visible on purpose. Whoever receives the page knows what is not yet known.

## Exercises
::: exercicio 1. In or out?
The system in focus is a clinic's Appointment Booking. Decide and justify: (a) the patient; (b) the database of time slots; (c) the health insurer that authorises the appointment; (d) the laboratory that receives the test request **from the medical record**, which is another system; (e) the daughter who books her mother's appointment; (f) the service that sends text messages; (g) the person who missed the slot because nobody told them it existed.
:::

::: solucao
(a) In, as a person. (b) No: it is inside; it goes to the containers. (c) In, as an external system, if Booking talks to it. (d) No: it is a neighbour of the medical record. (e) In, and it is a role of its own. She has another question ("may I book for someone else?") and another permission. Merging her with the patient hides a rule about health data. (f) In, as an external system. (g) Not in the figure, and in the list of those affected. There is no exchange at all, and that is exactly their problem.
:::

::: exercicio 2. How many are missing?
Three people listed neighbours. Ana listed 10; Beto, 10; Caio, 6. Ana and Beto have 9 in common. Ana and Caio have 3 in common. (a) Work out the two plain estimates. (b) Why do they differ so much? (c) Which one should be trusted?
:::

::: solucao
(a) Ana and Beto: $10 \times 10 / 9 \approx 11.1$. Ana and Caio: $10 \times 6 / 3 = 20$. (b) Ana and Beto remember the same things; they probably have the same job. By the theorem of the floor, similar memories pull the estimate down. (c) The second is more informative about what is missing, and also more unstable, because it rests on only 3 common items. The useful answer is not a number: there are well over 11, and Caio knows where. Sit down with him.
:::

::: exercicio 3. The backup that does not back up
A service has two message providers, each off air 1% of the time. The team estimates that 20% of each one's stoppages come from a common carrier. (a) How many hours a year are both out together? (b) How many would it be with independent stoppages? (c) What is worth more: lowering each one's stoppage from 1% to 0.5%, keeping the common share at 20%, or lowering the common share from 20% to 5%?
:::

::: solucao
(a) $0.2 \times 0.01 + (0.8 \times 0.01)^2 = 0.002 + 0.000064 = 0.002064$. Times 8,760, that is 18.1 hours. (b) $0.0001 \times 8{,}760 = 0.9$ hour. (c) First option: $0.2 \times 0.005 + (0.8 \times 0.005)^2 = 0.001016$, or 8.9 hours. Second: $0.05 \times 0.01 + (0.95 \times 0.01)^2 = 0.00059$, or 5.2 hours. Reducing what is common wins. Better suppliers with the same root go on falling together.
:::

::: exercicio 4. Proof: the single door
Show that, if a system $S$ has a single direct neighbour $v$, then every stoppage of $v$ cuts $S$ off from the rest of the world. Then give an example in which that is good.
:::

::: solucao
Let $x \ne v$ be a point outside $S$. By the first theorem, every path from $x$ to $S$ passes through $V(S) = \{v\}$. Without $v$, no path remains. As $x$ is any point, $S$ is cut off.

It is good when cutting off is what is wanted. A system that keeps encryption keys behind a single door has one place to watch, one to record and one to close. The same property that alarms in the example of the July 2025 provider protects here. The drawing does not say whether the single door is a defect. It shows that it exists.
:::

## A qualifying case: the benefit that was late
The fictional municipality of Serra Clara pays a monthly allowance to 12,000 families. The system is called Benefit. In March, 640 families did not receive it. The mayor wants a context diagram and "the culprit". You receive these facts.

1. The official context, two years old, has four neighbours: Family, Social Worker, Federal Register and Paying Bank.
2. The Benefit team states: "Our system did not fail. We sent the 12,000 payments on the 1st".
3. The Paying Bank states: "We received 11,360 orders. We rejected none".
4. A civil servant at the municipal treasury, Neide, says: "The file goes through me. I take out those with a debt to the municipality and send it to the bank. I have done it this way since 2023, the previous secretary asked for it".
5. Of the 640 families, social services heard 50. None knew of any debt. In 31 cases, the debt belonged to a relative with the same surname at the address.
6. The municipal law on the allowance does not provide for cuts because of debt.

Write one page: the corrected context, the answer about the culprit, what to do this week and what to change in the drawing so that this does not happen again.

::: solucao
**The corrected context.** A person is missing. Between Benefit and the Paying Bank there is Neide, who receives the file, consults a list of debts at the treasury and sends another file. The arrow "Benefit sends payments to the Bank" is false. There are two arrows, with a decision in the middle, and one more neighbour: the list of debts.

**"The culprit."** The question is badly put, and the page needs to say so respectfully. Neide carried out a request and did not hide it. The request came from someone in office, with no record and no support in law. The Benefit team told the truth and did not check the arrival: the arrow sheet did not have the field "how we would know". The bank also told the truth. Twelve thousand left, 11,360 arrived, and **nobody had the job of comparing the two numbers**. That is the hole.

**This week.** (a) Pay the 640 families, without requiring any of them to prove anything. The law does not provide for the cut, and the burden is the municipality's; the legal office confirms the form. (b) Suspend the filter. (c) Check the months since 2023: March was the month in which someone complained, and nothing says it was the first. (d) Tell the families in clear language, with a telephone that answers. (e) Protect Neide from becoming a scapegoat, in writing.

**In the drawing.** Neide goes in for as long as the step exists. If it is abolished, she comes out, and the date is recorded. Each payment arrow gains its pair of checks: how many left, how many arrived, who compares and at what time. The list of those affected gains a line: "family that stops receiving and does not know why".

**What is not known.** The 31 cases come from 50 families heard, and we do not know how they were chosen. If they are a random sample, somewhere between half and three quarters of the cuts may have hit the wrong person. Even if it were zero, the cut would still have no basis in law. The number helps to size the problem, and does not decide it.

**Defensible answers that differ.** Drawing Neide as part of Benefit, and not as a neighbour, is acceptable if the answer says that she will report to the same team. So is recommending that the check be automated. Automating the **filter** is not: it would give speed to an unlawful rule.

**Marking criteria (10 points).** Finds the human link and separates the two arrows: 2. Refuses the search for a culprit without erasing responsibilities: 2. Notices that nobody compared the totals: 2. Puts paying the families first and asks for no proof: 2. Asks about the earlier months: 1. Treats the 31 cases with the care due to the sample: 1. Anyone who proposes a new context without Neide loses 3 points.
:::

## To use on Monday: six questions
1. Which line does our drawing use: responsibility, experience or data?
2. Who starts the conversation and was never listed by us?
3. Do two neighbours of ours depend on the same thing?
4. Who can change the behaviour of our system without asking us?
5. Does the name beside each box answer on Saturday?
6. Who is affected and has no arrow?

## A small and feasible piece of research
**Question.** Do two lists made separately reveal neighbours that the joint meeting does not?

**Method.** Across twelve systems in one organisation, draw lots for six to have the usual meeting and six to have the script with silent lists. Then build for each system a reference list from what can be observed: calls recorded on the network, contracts, files exchanged and an interview with whoever is on call.

**Data.** The proportion of the reference list found by each group, the time spent and the difference between the estimate of those missing and the real shortfall.

**Threats.** The reference list also forgets what is done on paper or by telephone, and favours those who remember machines. Twelve systems are few for a small effect. The people in the second group know they are taking part in something new and may try harder.

**What could be concluded.** If the estimate always errs on the low side, the theorem of the floor is showing itself in practice, and the size of the error becomes a correction factor for that organisation. If the lists find nothing more, the script is a wasted hour, and the usual meeting will do.

# lembrar
## The debate behind a single box
**Does the boundary exist or is it drawn?** For whoever operates, it exists: there is a gate, a contract, a telephone. For Ulrich, it is always somebody's judgement, with winners and losers [@ulrich2005]. The two positions meet at a practical point. Even those who believe the line is a fact need to write down which line they used. And even those who believe it is a choice need a telephone that answers on Saturday.

**One step or more?** C4 stops at the direct neighbours, so that the conversation fits on a page. Research on dependencies on the internet shows that the second step changes the size of the damage [@kashaf2018]. The financial regulator asks for news of the subcontractor. Three written exceptions, like the ones in this lesson, are an agreement between clarity and risk. Another team may draw the agreement somewhere else.

**Draw or extract?** Network records and system catalogues can generate part of the context by themselves, and the author of C4 himself mentions catalogues as a source [@c4dfaq]. What comes out is what machines exchange. Neide, in the Serra Clara case, does not appear in any network record.

## What is open
**How much of the real context do teams know?** We did not find, in this search, a study comparing the context drawn by teams with the one observed. *How to investigate:* the small piece of research in the previous part, in more than one organisation. *Threat:* only what leaves a trace gets observed.

**Does writing who answers shorten the stoppage?** It is the central recommendation, and measurement is missing. *How to investigate:* compare the time between detection and the first right contact, before and after publishing the page, across many incidents. *Threat:* the team that publishes the page is already better organised, and the gain may come from that.

**How can common dependency be shown without crowding the figure?** One dashed box settles one case. With eight neighbours and four clouds, the figure vanishes. *How to investigate:* give people on call the same information as a figure, as a table and as both, and measure who finds the common point first.

## What would change this lesson's advice
- A study showing that teams with a drawn context take as long, or longer, to find who answers during a stoppage would weaken the central recommendation.
- If the Central Bank's rule changes what is required about subcontractors, the second exception changes with it. The version read is the one in force on 29 December 2026.
- If independent lists do not reveal new neighbours in real organisations, the sum of those missing becomes a curiosity.

## If you keep four sentences
1. The line around the box says who answers; write that underneath it.
2. A direct neighbour is enough to know where the problem comes in, and not enough to know what falls together.
3. The most common defect is forgetting: two silent lists, by different people, count how many are missing.
4. Whoever is affected and has no arrow goes on the page too.
