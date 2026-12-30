# ideia
## Title, role, person and decision are four things
The first pass separated role from job title. To clear up a real muddle, two more words are needed. The **title** is in the contract and changes once every few years. The **person** has a history, talent and bad days. The **role** is the set of decisions others expect somebody to take. And the **decision** is the event: today, at ten, the digital ticket came to have this format.

The four move independently. One person has one title and several roles. A role can change hands in a week without any contract changing. And a decision can be taken with no role behind it at all, by whoever was in the room when the deadline tightened.

::: definicao Role, in this lesson
A set of **questions** that keep coming back, with three things agreed: who answers for them, who must be heard first and until when the agreement holds. The role exists when the others know whom to ask. If only the person knows, it is still an intention.
:::

The definition is ours. It chooses the question, not the task, for a practical reason: tasks get divided and renamed with every new tool. “What is worth most now?” existed before the first computer.

The last part of the definition is the one that fails most often. When auditors asked United States government staff who led the building of HealthCare.gov, several named posts that were **vacant**. Asked which division led it, they pointed to **four different divisions** [@oig2016, p. 10]. There were people, an organisation chart and meetings. The role did not exist, because nobody outside knew whom to ask. The case comes back in full in “Break it on purpose”.

## Why four questions, and why these
A team's decisions can be divided in many ways. These four were chosen because they differ in three things that settle who should answer: the **horizon**, the **information** that weighs most and **who feels** the mistake.

| Question | Horizon | The information that weighs | Who feels it first |
|---|---|---|---|
| What is worth most now? (product) | The life of the product | What people need and the business can sustain | Users and those who pay |
| By when, with what money? (project) | From start to end of one effort | Costs, dependencies, commitments | Whoever promised and whoever waits |
| How do we do it inside the team? (technical) | Days to months | The system, the people, what was tried before | The team itself |
| What crosses teams or costs a lot to undo? (architecture) | Years | The links between systems and the price of going back | Other teams, in the future |

The idea that a decision should live close to the information is an old one in economics, and [aula:delegar] tells where it came from. What the table adds is that the information for each question lives in **different places**. The person who listens to users is not the one who knows the cost of changing the database. That is why a single head rarely answers all four well, however brilliant it is.

The middle column also explains the conflicts. Barney and colleagues, summarised in Janina Paasila's dissertation, observed that product managers pull towards the business perspective, developers towards the product and project managers towards the project, which can leave decisions misaligned [@paasila2024, p. 26]. Nobody there is acting in bad faith. Each person defends what they can see.

## Who decides is one question; at which step is another
Two people can fight over a decision and both be right, because they are speaking of different steps. In 1983, Eugene Fama and Michael Jensen divided any decision into four: **initiating**, which is proposing; **ratifying**, which is choosing among proposals; **implementing**; and **monitoring**. They called the first and third the management of the decision, the second and fourth its control [@famajensen1983, p. 4]. Their hypothesis is that, when those who decide are not the ones who bear the consequences, organisations separate management from control.

Cross the two ideas and the ticket quarrel resolves itself on paper:

| | Proposes | Chooses | Does | Checks afterwards |
|---|---|---|---|---|
| Order of the requests | Anyone | Product | Team | Product, with users |
| Ticket format | Technical | Architecture | Team | Door staff and architecture |
| Switch-over date | Project | Project, with the board | Team | Project |
| Date library | Technical | Technical | Technical | A colleague who reviews |

Rui did not lose the format decision. He still proposes and does, which is most of the work. Many disputes over “who is in charge” end when it turns out that one person wants to be **heard** and the other wants to **choose**. How to put that into a table that works is the subject of [aula:raciprojeto] and, for technology decisions, of [aula:quemdecide].

## Dividing into roles was born to solve one problem, and brought another
In the early 1970s, IBM tried a new way of organising a programming team. The inspiration was the surgical team: a chief programmer does the critical part, and specialists assist. The core had three roles: the chief, a backup programmer at the same level and a program librarian. The account published by the company says that productivity improved and that acceptance tests came out almost free of errors, in a project of 132 months of work in all [@baker1972, p. 7]. It is told by those who proposed the idea, so read it as a case report.

Two details in that old text are modern. The first is that there was **also** a project manager, beside the technical chief. The account says that the pair caused no trouble with the system's users, because everybody understood what each was responsible for [@baker1972, p. 8]. The separation between “how to do it” and “by when, with what money” was already there, with the condition that makes it work: the others know whom to ask.

The second is the figure of the librarian. The text records that the work did not call for a technician and that they combined it with secretarial duties. Notice what the division does with prestige. The surgeon appears in the story; whoever kept everything in order became a support function. **Every division of roles hands out decisions and also hands out recognition**, and both are usually designed by the same hands.

Agile reacted to that model from the inside. In place of a chief, a team with no internal titles, deciding together how to do the work. The problem that came back through the window is the one in this lesson: when nobody has a title, who answers the questions the team cannot answer alone?

## Product: the most studied role and the least uniform
The Scrum Guide is short and firm. The Product Owner is one person, not a committee. They answer for maximising the value of what the team produces and for the order of the Product Backlog. They may pass the work to others and still answer for it. And for this to function, the whole organisation must respect their decisions [@guia2020].

What is found in the field varies a good deal. Bass and colleagues listened to 55 practitioners from 10 companies and listed twelve Product Owner activities, of which eight appeared in every case [@bass2018]. Unger-Windeler and Klünder asked ten Product Owners at an oil equipment company what they did. Nine described themselves as go-betweens for all the parties. Technical decisions hardly appeared, which the authors found striking [@ungerwindeler2018, p. 5-6].

Brazil has a study of the exact border of this lesson. Lucas Abreu, at the Federal University of Maranhão, combined a literature review with interviews and questionnaires to separate product manager, product owner and project manager. Three findings matter here. The overlap exists in the literature and in what people say. Five responsibilities appear linked to **all three** roles: deadlines, budget, product vision, decisions and understanding the user's pain. And participants say that companies themselves do not understand the differences well [@abreu2025, p. 91-93].

Read the second finding carefully, because it corrects an expectation. **Having three names does not produce three territories.** The five shared responsibilities are exactly those over which two people will say “I decided”. The job title does not settle it. The question, with one person beside it, does. The fine difference between product owner and product manager, with the data owner as a third, belongs to [aula:donosdados3].

## Project: the question Scrum does not answer
The guide does not mention project managers, budgets or contracts. Many teams conclude that the question has ceased to exist. It has only been left without an owner.

Yogeshwar Shastri, Rashina Hoda and Robert Amor studied the mismatch. In theory, agile teams would have no project managers; in practice they are still there, and the study describes what they do: facilitate, mentor, negotiate, coordinate and protect. It also describes three ways of doing so, from the hardest to the softest [@shastri2021]. The question stays alive because there are still contracts with dates, budgets approved by the year and other teams waiting.

The project role has a mark the others lack: it **ends**. The Maranhão dissertation notes that a project covers one part of the life cycle, and the product manager carries on after it finishes [@abreu2025, p. 108]. That explains a common accident. When the project ends and nobody has said who keeps each decision, the product inherits systems that no one answers for. The question for the last day of a project is “which decisions are still to come, and for whom?”.

## Technical and architecture: same training, different reach
The two technical questions are asked by similar people, and so they get confused. What separates them is reach. If only the team feels it and it can be undone next week, it is technical. If another team feels it, or if going back costs months, it is architecture. The fine criterion, with the sum, is in [aula:decisao].

Research shows that the second question is nearly always answered by people **without** the title. Borowa, Nowak and Nowak asked 54 practitioners, most of them from Poland and other European countries, who takes architecture decisions. Sixteen said they had a formal architect in the team. Twenty-one said that an architect often takes part in the decisions [@borowa2026arq, p. 8]. The numbers do not match, and the study's explanation is a good one: there are **informal architects**, recognised by colleagues and invisible on the organisation chart. The final word usually rests with senior developers, subject specialists and technical leads.

One detail in the study describes a role better than many definitions. An interviewee says that you take on the role while the system is being designed and, when that is over, you go back to being an ordinary developer [@borowa2026arq, p. 11]. It is a hat, with a time to put it on and a time to take it off.

The title also misleads from one company to another. Mayara Figueiredo and colleagues interviewed 22 people from nine companies in Brazil. In five of them, whoever held the title of software architect did the work that the study classes as solution architecture. In two of those five, the same title also covered the people close to the code [@figueiredo2014, p. 1240]. Another survey, of 105 professionals, shows the reverse: 59% said their company has nobody hired as a software architect, and 68% that someone without the title does the work [@gracianoneto2025, p. 5].

So when Íris joins the cinema chain with the same title as Nara, the first conversation is not about the title. “Tell me about your last Tuesday”, says Nara. Íris spent the morning with the people who write the app and the afternoon trying out an idea. Nara's Tuesday was almost all outside the team: the door staff, the supplier of the reader, the directors. These are two jobs with one name. They write two lines and send them to the team: “for what stays inside the app, talk to Íris; for what the door staff and the supplier also feel, talk to Nara”. The name on the badge stays the same. What each of them does is now known to whoever needs to ask. The lesson [aula:arqpapeis] shows five of these days side by side.

## Five neighbours that look like a role
| Word | What it describes | How it gets confused with a role |
|---|---|---|
| Job title | The position in the contract and the pay band | “I am an architect, so I decide” |
| Speciality | What the person does best | “I know more about databases, so the choice is mine” |
| Hierarchy | Who appraises and can undo | “My manager gave an opinion, so it is decided” |
| A letter in a table | The relation to **one** decision | “I have the R on everything” |
| Owner of a system | Who looks after it day to day | “The system is mine, so the date is too” |

The second row misleads more good people than the others. Knowing more gives you the right to be heard with attention, not the right to choose. The person who understands databases best may not know that the company will close that product in March. Knowledge qualifies the **proposal**. The choice also asks for the view of whoever feels the consequence.

The third row is a problem of power, and deserves honesty. If the board can undo any decision at any time, the role is a loan. Lending is legitimate; hiding that it is a loan is not. Agree which decisions can be undone from above, by whom and with what notice.

## Some roles answer none of the four
If a role is a decision, where do the Scrum Master, the person who translates the jargon and the one who calms the customer fit? Rashina Hoda followed 58 practitioners from 23 organisations in New Zealand and India, in the doctoral thesis she defended in Wellington. She found six **informal** roles that allow a team to organise itself: whoever mentors, whoever coordinates with the customer, whoever translates between technical and business language, whoever champions the team before senior management, whoever wins customers over and whoever identifies people who threaten the working of the group. They are implicit, transient and spontaneous [@hoda2011, p. 64].

They do not compete with the four questions. They are what allows the questions to be asked. The person who translates keeps product and technical from deciding different things with the same word. An organisation that only draws the decision roles usually discovers the others when somebody goes on holiday and nothing moves any more.

Hence some care with vocabulary. Saying that a role “decides nothing” does not diminish it. The four questions are for bringing decisions out of the dark, not for measuring how important people are.

# imagine
## The stage gets the division right and hides how it is kept alive
The theatre is right to separate questions, not talents. The director may understand light better than the lighting designer and still the decision about the spotlight belongs to the lighting designer. It is also right to show that a small company doubles up roles without drama.

What the analogy hides is the daily work of keeping the division going. Beth Bechky studied film sets, where dozens of people who hardly know one another work together for a few weeks. The usual explanation would be that roles come ready-made with the craft. She saw that this is half the story. Roles are **taught and negotiated on the spot**, through three small practices: thanking with enthusiasm, admonishing politely and joking about one's own role [@bechky2006].

Think of what each one teaches. “Thank you for bringing this to me before you touched it” says whose decision it is, with no document at all. “Next time, talk to Nara first” corrects the border without humiliating anyone. And the joke makes it possible to say out loud that the director has been deciding the set.

The analogy misleads on one more point. A play opens and closes: it has the shape of a project. The product carries on, and it is after opening night that you find out which questions were left without an owner.

# preveja
## We guess who decides from the title, and are often wrong
Faced with the cinema's four decisions, almost everybody looks first for the person's **title**. The shortcut fails in a way that has been documented.

Janina Paasila interviewed ten product managers from companies in several sectors, for the dissertation she defended at Aalto University, in Finland. Going by the title, they are the people who decide the product. Five of the ten said that they do **not** take part in decisions about its vision [@paasila2024, p. 41]. One said that they spend their days in meetings, but the final word belongs to the business owner, whose stamp they need in order to go ahead [@paasila2024, p. 39].

The study also records a game worth recognising. Three people admit to giving stakeholders only the **impression** of negotiating, when the decision has already been taken. At least one of them is, in other decisions, the target of the same theatre [@paasila2024, p. 39]. Asking “who decides?” out loud spoils the play, which is why the question is uncomfortable.

Prediction improves with one swap. Instead of “what is her title?”, ask: **the last time this decision was taken, who changed their mind, and because of whom?** The recent past says more than the organisation chart.

## We suppose that whoever has the final word decides the most
Another prediction that fails is that experience concentrates decisions. In the study by Borowa and colleagues, people with more than ten years' career said they have the final word in architecture decisions **more** often than they take part in them. Those in mid-career take part more: close to 40% decide often or always [@borowa2026arq, p. 7]. One interviewee explains that seniors delegate because they are busy, and that some now have an almost ceremonial function [@borowa2026arq, p. 11].

At the other end, 26% of juniors never take part. One of the reasons given is fear: newcomers are nervous about proposing a design. The finding changes the question for whoever leads. Besides “who decides?”, it is worth asking “who would have useful information and will not speak?”. A clear role helps here in a way that is seldom remembered. It tells the junior person in which decisions their opinion is **expected**, and lifts from them the burden of guessing whether they may speak.

## “With two people at least it is covered” is the opposite mistake
Many people think a decision with two owners less serious than one with none. The reasoning is belt and braces. It works for **checking** and fails for **choosing**.

When two people check, the second catches what slipped past the first. When two people choose, the team receives two answers, and each part builds on one. The app reads Rui's format, the door reads Nara's, and the defect appears on opening night. Meanwhile both people feel responsible and neither sees a problem.

The decision with nobody behaves differently: silence. Each person supposes that somebody else is dealing with it. Why the chance of somebody acting can **fall** as more people notice the problem is a story with a name and a formula, told in [aula:quemdecide].

## When the word “role” helps performance, and by how much
Does role clarity improve work? Intuition says a lot. Travis Tubre and Judith Collins gathered the studies available up to 2000 in a meta-analysis. Role ambiguity, which is not knowing what is expected of you, goes along with lower performance: a correlation of **-0.21**. Role conflict, which is receiving incompatible expectations, is almost unrelated to performance: **-0.07** [@tubre2000].

A correlation of 0.21 corresponds to about 4% of the variation in performance. That is little for anyone promising to transform a team with a workshop on roles. It is a good deal for something that costs an hour. And the effect changes with the type of job and with who does the rating, according to the study itself.

::: limite What the meta-analysis does not say
These are correlations: people who do badly may also start to receive more confusing instructions. The measures are of individual perception, in varied occupations, not of software teams. We deal with another side of the matter, the distress that a confused role causes, in [aula:quemdecide].
:::

# rodar
## Four people, each with their question: when this gives the best result
The lesson recommends separating the questions. There is a condition under which the separation costs nothing, and it can be proved.

::: definicao Separable decisions
There are $n$ decisions, with choices $x_1, \dots, x_n$. The result for the organisation is $V(x_1, \dots, x_n)$. The decisions are **separable** when $V$ is a sum of parts, one for each decision: $V = f_1(x_1) + \dots + f_n(x_n)$.
:::
::: teorema Separating without loss
If the decisions are separable and each person chooses the option that maximises their part, without talking to the others, the set of choices maximises $V$.
:::
::: demonstracao
Let $x_i^{*}$ be the choice that maximises $f_i$. For any other choices, $f_i(x_i) \le f_i(x_i^{*})$ for each $i$. Adding the $n$ inequalities, $V(x_1, \dots, x_n) \le V(x_1^{*}, \dots, x_n^{*})$. So no combination beats the one formed by the separate choices.
:::

The date library and the order of the requests are almost separable: changing one does not alter the value of the other. Four people deciding in parallel lose nothing, and gain speed.

Now the uncomfortable case. The **size** of the first release is a product question. The **date** is a project one. They touch. Suppose these values for the organisation, invented:

| | Date in June | Date in September |
|---|---|---|
| Small release | 6 | 4 |
| Full release | 1 | 9 |

The team is at “small, in June”, worth 6. The product person thinks of enlarging the release alone: it would fall to 1, because the full one does not fit in June. They stay put. The project person thinks of postponing alone: it would fall to 4. They stay too. Each decided well, within their own question, and the organisation is stuck at 6, with a 9 available two simultaneous changes away.

```svg alt="Four squares with values 6, 4, 1 and 9; from the square with 6, one arrow leads to 4 and another to 1, both worse, and a diagonal arrow leads to 9" legenda="Start at the square with 6. Neither person improves by moving their own decision alone: red arrows. The green path to 9 requires moving both at once."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="170" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">June</text><text x="315" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">September</text><text x="8" y="86" font-size="15" fill="#a9b7c6" text-anchor="start">small</text><text x="8" y="106" font-size="15" fill="#a9b7c6" text-anchor="start">release</text><text x="8" y="206" font-size="15" fill="#a9b7c6" text-anchor="start">full</text><text x="8" y="226" font-size="15" fill="#a9b7c6" text-anchor="start">release</text><rect x="115" y="40" width="110" height="96" rx="10" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="139" y="82" font-size="32" fill="#facc15" text-anchor="middle" font-weight="700">6</text><rect x="260" y="40" width="110" height="96" rx="10" fill="#2a1a1e" stroke="#fb8b8b" stroke-width="2"/><text x="315" y="98" font-size="32" fill="#fb8b8b" text-anchor="middle" font-weight="700">4</text><rect x="115" y="160" width="110" height="96" rx="10" fill="#2a1a1e" stroke="#fb8b8b" stroke-width="2"/><text x="170" y="218" font-size="32" fill="#fb8b8b" text-anchor="middle" font-weight="700">1</text><rect x="260" y="160" width="110" height="96" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="340" y="218" font-size="32" fill="#34d399" text-anchor="middle" font-weight="700">9</text><path d="M225 72H250" stroke="#fb8b8b" stroke-width="3"/><path d="M260 72l-12-6v12z" fill="#fb8b8b"/><path d="M144 136V150" stroke="#fb8b8b" stroke-width="3"/><path d="M144 160l-6-12h12z" fill="#fb8b8b"/><path d="M196 118L284 180" stroke="#34d399" stroke-width="4"/><path d="M296 189l-16-4l8-11z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M196 118L284 180"/></circle><text x="200" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">only moving together helps</text></svg>
```

::: teorema Separate owners may stop in the wrong place
If the decisions are not separable, there may be a situation in which nobody improves the result by changing only their own decision and which is still not the best one.
:::
::: demonstracao
The table above is an example. At (small, June), changing the size alone goes from 6 to 1, and changing the date alone goes from 6 to 4. Neither improves. But (full, September) is worth 9, which is greater than 6.
:::

The lesson has two halves. Giving each question an owner is good, and for decisions that touch **an owner alone is too little**: the owners need a place to move both at once. In practice it is a short, scheduled conversation with a fixed question: “which change is only worth making if you change too?”. Nobody asks it spontaneously because, from inside each role, everything seems to be in its place.

## The other side: putting everything in a single queue
The example in the first pass compared one person deciding everything with four sharing the work. The comparison is fair as a warning and has a flaw: in the second case there are four times as many people deciding. What happens if the **same four people** could answer any question, from a single queue?

Queueing theory gives a surprising answer. Suppose each role receives 3 decisions a week and settles up to 4, with arrivals and times that vary at random. The table gives the result.

| Arrangement | Average time, from arrival to answer |
|---|---|
| Four queues, each person on their own | 5.0 working days |
| Single queue, all equally fast | 1.9 |
| Single queue, 10% slower | 2.8 |
| Single queue, 20% slower | 7.0 |

The first two rows fit on paper. In a queue with one person, the average time is 1 divided by the slack: $1/(4 - 3) = 1$ week, or 5 working days. In the single queue with four people, the chance of finding everybody busy is 51%, by Erlang's formula for queues with several people serving. Those who wait, wait $1/(16 - 12) = 0.25$ of a week. Add the quarter of a week for the analysis itself: $0.51 \times 0.25 + 0.25 = 0.38$ of a week, or 1.9 days.

With each person on their own queue, a decision takes on average 5 working days between arriving and leaving. With a single queue and four people equally good at everything, it takes 1.9. The gain comes from a waste that disappears: when separated, one person sits idle while the neighbour's queue grows. It is a classic result, and the more people are pooled the larger the effect [@vanleeuwaarden2017, p. 2].

So is separating roles wrong? Look at the other lines. If each person becomes 10% slower because they answer questions that are not their own, the single queue still wins. With 20%, it loses badly: 7 days. The turning point is close to **18%** slower. Somebody who has never spoken to a customer loses far more than that when deciding the order of the backlog, and the model does not even count the **quality** of the answer.

The field evidence is more interesting still. Hummy Song, Anita Tucker and Karen Murrell studied an emergency department that used both arrangements between 2007 and 2010. By the theory, the queue shared among doctors should have been faster. It was slower. With the dedicated queue, total length of stay fell by 17%, or 39 minutes for a case of medium severity. The observations suggest why: a doctor who knows that the patient is **theirs** looks after the whole path, and brings forward whatever is holding them up [@song2015].

The formula supposes that speed does not depend on the arrangement. In the hospital, it did. Having an owner changes how the owner behaves. It is the strongest argument we found in favour of clear roles, and it comes from outside software.

::: limite Where the comparison stops
It is one hospital, with patients arriving at any hour and a single kind of queue. A team's decisions are rarer and differ more from one another. Use the case as evidence against taking the theory whole, not as a forecast that your team will be 17% faster. The model also supposes random arrivals and spare capacity; the effect of limiting work in progress is in [aula:wip].
:::

## One plain measure for your team
::: experimento The last ten decisions
List the last ten decisions that changed the team's work. Without talking, three people write beside each one: which question it was, who decided and how many days it took. Compare the sheets.

Count three things. **Different names** for the same decision point to a role that exists only in somebody's head. **Decisions with no name** point to silence. **Days** beyond what the work can bear point to a queue or to a decision that touches another. Ten decisions do not give you statistics. They give you, nearly always, a conversation the team had been putting off.
:::

# linhas
## What the Scrum Guide says about who decides, sentence by sentence
Half the arguments about roles in agile teams quote the guide without opening it. These are the decisions it hands out [@guia2020]:

- **The order of the list** belongs to the Product Owner. Anyone who wants to change it tries to convince them.
- **How much fits in the sprint** and **how** to turn items into results belong to the Developers. The guide says nobody else tells them how to do it.
- **The size** of an item belongs to whoever will do it. The Product Owner may help them understand and choose trade-offs.
- **Cancelling the sprint** belongs to the Product Owner alone, when the goal has become obsolete.
- **The sprint goal** belongs to the whole team.
- **The definition of done** belongs to the organisation, as a minimum, or to the team.

Now what it does **not** hand out: budget, contract, a date promised to third parties, a choice that affects other teams, hiring and appraising people. The silence is deliberate, because the guide describes the work of a team, not of a company. The mistake lies in treating the silence as an answer. “Scrum has no project manager” is true. “So nobody has to answer for the date” does not follow.

The guide also settles a frequent doubt: the Scrum Master decides neither priority nor technique. They answer for the team's effectiveness. The balance between the three accountabilities is examined in [aula:scrum].

## Twelve decisions that confuse, and a way through each
The table is a starting point for your team to discuss. It supposes a medium-sized company with a product in use.

| Decision | Main question | Who chooses | Who must be heard first |
|---|---|---|---|
| New feature or technical debt | Product | Product | Technical, with chance, damage and cost |
| Switching off a little-used feature | Product | Product | Support and those who still use it |
| Promising a date to a customer | Project | Project | Whoever will do the work |
| Cutting scope to fit the date | Product and project, together | Product | Project and technical |
| Contracting a new cloud service | Architecture | Architecture | Whoever pays and whoever operates it |
| Changing the test library | Technical | Technical | Nobody outside |
| Publishing data for another team | Architecture | Architecture | The team that will read it |
| Setting how long the service may be down | Product | Product | Operations and technical |
| Rewriting from scratch | All four | The board | All four |
| Waiving a legal requirement | None of them | Nobody in the team | Legal |
| The order in which to fix serious faults | Technical, during the crisis | Whoever commands the incident | Product, for the notice to users |
| Ending the project early | Project | Whoever funds it | Product |

Three rows deserve comment. **How long the service may be down** looks technical and is a product question, because it trades money for users' comfort; the technical side says what each option costs. A **legal requirement** is not part of the trade: no team role has the authority to waive it. And **rewriting from scratch** touches all four questions at once, which is why it goes up.

## Five questions for finding the owner of a new decision
When the decision is in no table, follow the order. Stop at the first yes.

1. Does a law, a standard or a contract already say who decides? Then it is settled, and the rest is execution.
2. Will somebody outside the team have to change something, or does going back cost more than a month? **Architecture.**
3. Does the choice change a date, a sum or a commitment to third parties? **Project.**
4. Does the choice change what users can do, or what is left for later? **Product.**
5. None of these? **Technical**, and whoever does the work decides without asking leave.

```svg alt="A ladder of five steps: law or contract, crosses teams or costly to undo, changes a date or money, changes what people can do; each yes leads right, to settled, architecture, project and product; whoever reaches the end finds technical" legenda="Go down while the answer is no. The first yes gives the role. It is a good thing if most decisions reach the last step."
<svg viewBox="0 0 400 388" font-family="system-ui"><rect width="400" height="388" fill="#0f1419"/><rect x="10" y="12" width="214" height="54" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="117" y="35" font-size="15" fill="#e6edf3" text-anchor="middle">Law or contract</text><text x="117" y="55" font-size="15" fill="#e6edf3" text-anchor="middle">already decides?</text><path d="M224 39H272" stroke="#34d399" stroke-width="2.5"/><path d="M280 39l-11-6v12z" fill="#34d399"/><text x="248" y="31" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">yes</text><rect x="280" y="12" width="112" height="54" rx="10" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="336" y="45" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">Settled</text><path d="M60 66V79" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 88l-6-11h12z" fill="#fb8b8b"/><text x="74" y="83" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">no</text><rect x="10" y="88" width="214" height="54" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="117" y="111" font-size="15" fill="#e6edf3" text-anchor="middle">Crosses teams or</text><text x="117" y="131" font-size="15" fill="#e6edf3" text-anchor="middle">costly to undo?</text><path d="M224 115H272" stroke="#34d399" stroke-width="2.5"/><path d="M280 115l-11-6v12z" fill="#34d399"/><text x="248" y="107" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">yes</text><rect x="280" y="88" width="112" height="54" rx="10" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="336" y="121" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">Architecture</text><path d="M60 142V155" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 164l-6-11h12z" fill="#fb8b8b"/><text x="74" y="159" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">no</text><rect x="10" y="164" width="214" height="54" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="117" y="187" font-size="15" fill="#e6edf3" text-anchor="middle">Changes a date, sum</text><text x="117" y="207" font-size="15" fill="#e6edf3" text-anchor="middle">or promise?</text><path d="M224 191H272" stroke="#34d399" stroke-width="2.5"/><path d="M280 191l-11-6v12z" fill="#34d399"/><text x="248" y="183" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">yes</text><rect x="280" y="164" width="112" height="54" rx="10" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="336" y="197" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Project</text><path d="M60 218V231" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 240l-6-11h12z" fill="#fb8b8b"/><text x="74" y="235" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">no</text><rect x="10" y="240" width="214" height="54" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="117" y="263" font-size="15" fill="#e6edf3" text-anchor="middle">Changes what</text><text x="117" y="283" font-size="15" fill="#e6edf3" text-anchor="middle">people can do?</text><path d="M224 267H272" stroke="#34d399" stroke-width="2.5"/><path d="M280 267l-11-6v12z" fill="#34d399"/><text x="248" y="259" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">yes</text><rect x="280" y="240" width="112" height="54" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="336" y="273" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Product</text><path d="M60 294V307" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 316l-6-11h12z" fill="#fb8b8b"/><text x="74" y="311" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">no</text><rect x="10" y="316" width="214" height="54" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="117" y="349" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Technical</text><text x="236" y="349" font-size="15" fill="#a9b7c6" text-anchor="start">the doer decides</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M60 12V320"/></circle></svg>
```

The order is not one of importance. It goes from the mistake that is costliest to ignore to the cheapest. If your list of the month's decisions hardly ever reaches the fifth step, be suspicious: the team is asking for too much permission.

## New feature or technical debt: how the number crosses the border
The challenge in the first pass put a technical number on the table of whoever decides the product: a 20% chance of failure, damage of 90 thousand, against a feature that brings in 25 thousand. The sum gave 18 against 25, with the turning point at 28%. What remains is to examine the fragile part, which is the **passage** of the number from one role to another.

Suppose the technical person is woken at night when the service goes down. For them, the fix is already worth it from a 15% chance, not from 28%. They are not lying about anything: the cost they feel is a different one. Suppose also that the true chance may be any value between 0 and 40%, all equally likely, and that only they know it. They can say “high risk” or “low risk”.

The product person reasons like this: if they say “high” whenever it goes over 15%, hearing “high” means, on average, a chance of 27.5%. That gives an expected loss of 24.75 thousand, less than 25. So the decision is to build the new feature, **even after the warning**. The warning has stopped carrying useful information. And on the day when the chance is 38%, with an expected loss of 34 thousand, the sentence spoken will be the same, and it will be ignored in the same way.

Vincent Crawford and Joel Sobel studied this kind of situation in 1982: when the one who knows and the one who decides have similar but not identical interests, the message is necessarily coarser than the information, and the further apart the interests, the less it says [@crawfordsobel1982]. The example is ours and simplifies their model a good deal. Hongbin Cai and Joseph Wang tested the theory in a laboratory: the further apart the interests, the less information got through, as predicted. But people told more, and believed more, than the model allowed [@caiwang2006]. People tend to be a little more honest than the sum.

Three repairs act on the cause:

- **Show the evidence, not the adjective.** “Four outages in twenty months, here are the dates” can be checked; “high risk” can only be believed.
- **Separate the number from the recommendation.** “I estimate 20%, between 10% and 30%. I would fix it, and I will say why: I am the one who gets woken up.” The declared interest stops contaminating the number.
- **Bring the interests closer.** If product also receives the night alert for a month, the distance between 15% and 28% shrinks without a single meeting.

What is it worth to check the estimate before deciding? Suppose the chance is 10% or 30%, equally likely. Without knowing, you choose the feature, with 25. Knowing, you choose the feature in the first case, with 25, and the fix in the second, with 27. The average is 26. The information is worth **one thousand** a month, and no more. If the investigation costs a week of two people, better to decide. If the uncertainty runs from 5% to 35%, the figure rises to 3.25 thousand. The size of the doubt, not the size of the fear, says how much to investigate.

## Aviation: two people decide, and the design is deliberate
The rule “not zero, and not two” has well-built exceptions, and studying them teaches what a pair needs in order to work.

On scheduled domestic flights in the United States, the federal rule says that the pilot in command and the aircraft dispatcher are **jointly** responsible for planning before the flight, for delay and for release [@cfr121533]. One is in the cockpit. The other is on the ground, following the weather and the route. At first sight, it is our ticket format with two owners.

Read the rest of the section and the difference appears. The dispatcher monitors the flight, passes on information and must cancel or redispatch if, in the opinion of **either** of them, the flight cannot continue safely. During the flight itself, the pilot in command has full control and authority [@cfr121533]. In our reading, the arrangement has four parts:

1. **Both must agree in order to go.** One alone is enough not to go.
2. **A tie has a defined result**: you stay on the ground, which is the safe side.
3. **Joint responsibility ends at a precise moment.** After take-off, there is one person.
4. **The two have different information**, and that is the reason for there being two.

The last part is the decisive one. Two owners with the same information are expensive redundancy. Two owners with different information, a rule for ties and a time to stop are a control. Check a joint decision in your team against the list. If the safe side of the tie is missing, it will jam at the first disagreement.

## The Brazilian rule that forbids combining roles
People who work on technology contracts in Brazil's federal government find the four questions written into a rule. Normative Instruction SGD/ME No. 94, of 2022, sets up the team that plans a contract with three roles: the **requesting** member, from the area that needs the solution; the **technical** member, from the technology area; and the **administrative** member [@in94, art. 2]. After signature there is a contract manager, and inspection is divided in the same way: technical, requesting and administrative. The requesting inspector looks at it from the business point of view.

What is interesting is the prohibitions. The planning roles may not be held by the same person, except requesting and technical, in exceptional cases and with a justification approved by a committee [@in94, art. 10, § 3]. During execution, whoever manages may not inspect [@in94, art. 29, § 3]. And people must be expressly aware of the nomination and of their duties **before** being appointed [@in94, art. 10, § 2].

Two lessons are useful outside government. The first is that some pairs of roles can be combined and others cannot, and the criterion is interest. Requesting and technical both look at the solution; joining them loses quality. Manager and inspector are the one who runs and the one who checks; joining them loses **control**. The second is express awareness. How many people in your team found out that they answered for something on the day it went wrong?

::: limite A rule for contracts, not for teams
The instruction applies to technology contracts of federal bodies and has exceptions that we do not reproduce. We read the text published by the Digital Government office. To apply it, start from the version in force and from the body's own guidance.
:::

## Which roles one person can combine
Small teams combine roles, and that is fine. The risk of each pair depends on how far the interests pull in opposite directions.

| Pair | Risk | Why |
|---|---|---|
| Technical and architecture | Low | Same information; the danger is forgetting the other teams |
| Product and project | Medium | The near date swallows the distant value |
| Product and technical | Medium | Nobody defends the question the person understands less |
| Project and facilitating the team | High | Whoever presses for the date needs to hear that it will not be met |
| Deciding and checking the same thing | High | People find it hard to fail their own work |

The grades are a judgement of ours, supported by the cases in this text. Whoever combines roles gains from a small habit: **saying which hat is speaking**. “As product, I would like this in June. As project, I say it does not fit.” The sentence sounds theatrical in the first week. It makes visible the conflict that, left silent, would be settled by the more anxious hat.

## The same questions, at three sizes
The four questions do not change with the size of the organisation. What changes is where each one is answered.

| | One team | Four to eight teams | Dozens of teams |
|---|---|---|---|
| Product | One person | One per team, and one who orders across teams | Layers; the top one decides what will **not** be done |
| Project | Often the same person as product | One person for the dates that cross teams | A small group, only for efforts that end |
| Technical | The team | Each team | Each team |
| Architecture | The technical lead, a few hours | One or two people, with each team's lead | A group that looks after a few common rules |

Read the table by rows. The technical row is the only one that does not go up, and that is the best health test for an organisation that has grown: if choosing a test library needs a meeting with outsiders, something small has been promoted for no reason.

The other three go up for different reasons. Product goes up because the teams start competing for the same money. Project goes up because one team's date depends on another's. Architecture goes up because every link between systems has two sides. The table is a synthesis of ours, and the numbers of teams are approximate. What changes when there are many teams, and whether it is worth adopting a ready-made method for that, is in [aula:escalaagil].

## How a role begins, changes hands and ends
Roles are well described at birth and forgotten afterwards. Three moments deserve a gesture of their own.

**At the beginning**, the person accepts out loud, in front of those who will depend on them, and says what they will stop doing. It is the express awareness of the Brazilian rule, in one sentence.

**At the handover**, what is passed on is a list of decisions, not of files: those that are open, those that come back every month, those that were promised to somebody. For two weeks, whoever left answers questions and does not decide. If they go on deciding, the team will have two owners without knowing it.

**At the end**, somebody says that it is over. Bento's role finishes when the last cinema changes system. If nobody closes it, it becomes an empty chair on the organisation chart, of the kind HealthCare.gov staff pointed to when asked who was in charge.

This is why a good record has the column “until when”. It forces the conversation nobody schedules on their own.

## Handing over the lead without fighting for the wheel
The most delicate handover is often the meeting itself. Go back a little in the cinemas' story. Before Bento took on the project, the person who ran the Tuesday conversation was Nara, because nobody else did.

On Bento's first Tuesday, Nara arrives early and opens the agenda, out of habit. He waits for a pause that never comes. At the end, the director asks Nara: “has the reader at the door been tested?” The person who looks after that is Rui, sitting next to her. Nara answers: “nearly”. Rui knew that two screens were still missing, and one of them was the screen for the premiere.

Nobody behaved badly. Nara held the project up when it had no owner, and fears that something will be dropped in the change. Bento needs the team to look to him, and finds it impolite to ask. The director puts her question to the person who has always answered. Three reasonable habits produced **two people leading and one wrong piece of information**.

| Way out | What it gains | What it costs |
|---|---|---|
| Nara leads until Bento knows everything | Nothing is dropped in the first weeks | Nobody knows when he really starts |
| Nara disappears from the meetings | The signal is clear | He learns of old promises when somebody calls them in |
| Nara hands over within a week and stays in the room in another role | A clear signal, with the memory close by | She will have to sit quietly through things she would do differently |

The team chose the third. In the author's practice, it takes three gestures.

1. **Say in one sentence who leads.** “From today, Bento runs the Tuesdays and answers for the date. I carry on with whatever crosses systems.” The reason for the change is left out. If there is something delicate in it, it belongs in a private conversation.
2. **Stop opening the meeting.** Not even to help. When the question comes out of habit, Nara turns her head: “Bento, that one is yours”.
3. **Hand over in writing.** One page: strands of work, who looks after each, loose ends, the rhythm of the conversations, and what has been promised, to whom and for when.

There is a fourth rule, for everyone in the room: **each person speaks about what is theirs**. If Rui is present, Nara's answer is “Rui, how are the screens doing?”. If he is away, she says what is written down and offers to carry the question: “yesterday's record says two screens are still to be tested. I will check with him and reply today”. Whoever gives news of someone else's delivery becomes a spokesperson by accident. The following week, the chasing reaches the wrong person.

The written page has some support from hospitals. Nine of them adopted a single script for passing patients from one medical team to another, spoken and in writing, with training and observation. Across 10,740 admissions, medical errors fell by 23%, and the handover conversation did not become significantly longer [@starmer2014]. Two limits: the fall was clear in six of the nine hospitals, and the study compared before and after, without random allocation. And handing over a shift is not handing over the lead of a project. What carries across is the idea: agreeing **what** is handed over is worth more than trusting the good memory of whoever is leaving.

**The price of the choice.** For a few weeks, Bento will take two days to find what Nara would answer in ten seconds. She tells him afterwards, in private. The exception is a risk today: if the premiere is about to open without a reader, she speaks up on the spot.

::: exercicio The question came to you
You handed over the lead of a project two weeks ago. In the meeting, the directors look at you and ask why the delivery of another colleague, who is absent, is late. You know part of the reason. Write your answer, in up to four sentences, and the message you will send the new lead afterwards.
:::
::: solucao
One version: “Lívia leads this now, and she has the whole picture. What is on record is the new date, the 14th. I would rather the reason came from the person who looks after the delivery. Lívia, will you take the question to her?” Then, to the new lead: “They asked me out of habit. I know one detail that may help; let me tell you in five minutes, and you decide whether to use it”.

**Marking, from 0 to 5.** Gives the lead back to the person who holds it, by name (1). Says what is on record and does not guess the reason (2). Says who will bring the answer (1). Passes what they know to the new lead, without using it to show who is still in charge (1).
:::

**One step up.** A principal hands over several leads a year, and judges each handover by one sign: in the fourth week, do the questions still come to her? A director looks at her own hand. She was the one who asked the wrong person. While those at the top keep consulting the former lead, no announcement changes who is leading.

## An agreed role with no team behind it is still not much
Melissa Valentine and Amy Edmondson studied the redesign of an emergency department. Before it, any nurse could work with any doctor, each with a well-defined role. Even so, coordination failed: nobody answered to anybody for progress, and it was risky to press somebody from another occupation. The redesign created small groups with **fixed roles and changing people**, jointly responsible for a set of patients. Throughput time improved by 40% [@valentine2015].

The authors call the structure a scaffold. What it added to the role was a **whole** task in common, a visible boundary and permission to press one another. For a product team, the translation is direct. Defining who decides what solves one part. The other is for the four people to answer together for something that can be seen, such as “selling tickets at the neighbourhood cinema without a queue”.

# quebre
## HealthCare.gov: the four questions without an owner, one by one
On 1 October 2013 the website where millions of people were to buy health insurance opened in the United States. Outages began within two hours, and only **six** people managed to choose a plan on the first day [@oig2016, p. 32]. The internal audit of the department responsible studied the five years of the project and published, in 2016, a conclusion that matters to this lesson. The most critical among the many mistakes was the **absence of clear leadership**, which delayed decisions, blurred tasks and kept the agency from seeing the size of the problem [@oig2016, executive summary].

The report runs to 92 pages. Read with our four questions, it shows each one empty.

**Product: what is worth most now?** From the first plans to the first enrolment period, senior leadership never named a “business owner” with responsibility for the whole [@oig2016, p. 10]. People from different areas even disagreed about what they were building. One of them complained that the project had become something too grand, when it was a store [@oig2016, p. 9].

**Project: by when?** Here is the most disconcerting finding. Nobody in the leadership seriously discussed postponing the launch, although there were many conversations about the delay. One possible reason: some of the staff believed that the date for the **website** was in the law. The law required coverage to begin on 1 January 2014, not the website to open in October [@oig2016, p. 28]. A project question went so long without an owner that the answer became a legend.

**Technical: how do we do it?** Key people on the technical side said they had never discussed the date with the leadership, neither when it was set nor on the eve [@oig2016, p. 28]. The contracted company said it did not ask for more time because it thought it would not get any.

**Architecture: what crosses teams?** The staff were scattered across divisions with different procedures, reporting lines and lines of authority. Interviewed, two of them described each other's work in very different ways [@oig2016, p. 8]. The idea of hiring somebody to **integrate** the parts had been going round since 2011 and went no further. One person summed it up: there were two conversations going on, and they were never married up.

```svg alt="Four dashed boxes with question marks: product with no business owner, project with the date taken to be law, technical staff who never discussed the date with leaders and architecture with nobody integrating; below, three bands: a technical integrator is hired, top leadership steers daily and problems reach the leadership" legenda="Above, how the audit found each question. Below, what changed in the recovery. Arranging the case by the four questions is this lesson's reading."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><text x="12" y="22" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">before the launch</text><rect x="10" y="34" width="186" height="82" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="7 5"/><text x="22" y="58" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Product</text><text x="178" y="62" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="22" y="82" font-size="15" fill="#e6edf3" text-anchor="start">no business owner</text><text x="22" y="102" font-size="15" fill="#e6edf3" text-anchor="start">was named</text><rect x="204" y="34" width="186" height="82" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="216" y="58" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Project</text><text x="372" y="62" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="216" y="82" font-size="15" fill="#e6edf3" text-anchor="start">the date was taken</text><text x="216" y="102" font-size="15" fill="#e6edf3" text-anchor="start">to be the law</text><rect x="10" y="126" width="186" height="82" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><text x="22" y="150" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Technical</text><text x="178" y="154" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="22" y="174" font-size="15" fill="#e6edf3" text-anchor="start">never discussed the</text><text x="22" y="194" font-size="15" fill="#e6edf3" text-anchor="start">date with leaders</text><rect x="204" y="126" width="186" height="82" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><text x="216" y="150" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Architecture</text><text x="372" y="154" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="216" y="174" font-size="15" fill="#e6edf3" text-anchor="start">nobody integrates</text><text x="216" y="194" font-size="15" fill="#e6edf3" text-anchor="start">the parts</text><path d="M200 218V236" stroke="#94a3b8" stroke-width="3"/><path d="M200 246l-7-13h14z" fill="#94a3b8"/><text x="12" y="242" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">in the recovery</text><rect x="10" y="254" width="380" height="31" rx="10" fill="#12302a" stroke="#c084fc" stroke-width="2"/><text x="24" y="275" font-size="15" fill="#e6edf3" text-anchor="start">a technical integrator is hired</text><rect x="10" y="292" width="380" height="31" rx="10" fill="#12302a" stroke="#facc15" stroke-width="2"/><text x="24" y="313" font-size="15" fill="#e6edf3" text-anchor="start">top leadership steers daily</text><rect x="10" y="330" width="380" height="31" rx="10" fill="#12302a" stroke="#6aaeff" stroke-width="2"/><text x="24" y="351" font-size="15" fill="#e6edf3" text-anchor="start">problems reach the leadership</text></svg>
```

The recovery confirms the reading from the other side. After the launch, the agency hired a technical integrator to coordinate the parts. By the accounts given, this brought coordination and sped up the repair [@oig2016, p. 36]. Somebody now took the problems to the leadership, which people do not always want to do. And the head of the agency took over day-to-day steering.

::: limite Beware of the single cause
The audit also points to uncertain funding, political dispute, a badly managed contract and poor technical decisions. Clear leadership might have corrected many of the deficiencies, the text says; that is an auditor's judgement, made after the fact. And the report recalls that some people noticed at the time: in 2011, a chief information officer at the White House was already recommending that one person be appointed to run the project [@oig2016, p. 10]. The warning existed. What was missing was somebody to hand it to.
:::

## Phoenix: those who carried it out also approved and reported
The opposite of a void is excess. In Phoenix, the pay system of the government of Canada, whose technical story is in [aula:dod], an owner was not lacking. The same executive team ran the project, decided to put it into use and controlled the information that went up. Many committees guided the decisions, and most of them were chaired by that team or by people who reported to it. The head of the department received no news of the project from any independent source [@canada2018].

This is Fama and Jensen's separation, missing. Proposing and doing were in the same hands as choosing and checking. When an external review was commissioned, the team under review approved the questionnaire and the list of those to be interviewed [@canada2018].

Compare it with HealthCare.gov. There, nobody answered for the whole. Here, one group answered for everything and nobody checked it. Both systems failed in public. The joint lesson is that “one person per decision” solves half. The other half is that **whoever checks a large decision cannot depend on whoever took it**. In a team of seven, that fits in one monthly question asked by somebody from outside: “what would you tell me if I were not going to tell anyone?”.

## The “mini-CEO” of the product is an expensive myth
A much repeated phrase says that the product person is the chief executive, in miniature, of their product. It is seductive and gets in the way. A chief executive hires, fires and controls the money. The ten product managers interviewed by Paasila rarely have autonomy in decisions, above all on product vision, and spend much of their time communicating and negotiating [@paasila2024, p. 38-39].

The myth does two kinds of damage. Those who take it seriously decide alone what belonged to project or architecture, and discover the limits in public. Those who hire by it demand results without giving the means. It is the worst combination for whoever holds the role: **answering for everything and choosing little**. The difference between the two is in [aula:quemdecide].

One interview question separates promise from reality: “tell me about a decision the product person took against the board's wishes, and what happened next”. If nobody remembers one, the role is that of a spokesperson. It may be a good job, as long as it has the right name.

## The team that decides everything together meets three walls
The option turned down in the cinema case has serious defenders, and a study that shows where it gets stuck. Nils Brede Moe, Aybüke Aurum and Tore Dybå followed four projects in two companies that were trying to decide together. The three challenges they found were aligning the product plan with the iteration plan, allocating people between pieces of work and dealing with maintenance [@moe2012].

Look at the three with our questions. The first is product and project touching. The second is money and people, which depend on somebody outside the team. The third is the work nobody wants, which always loses in a collective decision. None of them is about **how to do it**, which is the part teams usually decide well together.

The rule that comes out is modest: decide as a group what the whole group will carry out and feel. For what comes from outside, or what nobody defends spontaneously, give it a name.

## When the role becomes a shield
Clear roles also protect people who do not want to move. “That is not mine” may be information or may be abandonment. The sign that separates the two is the second half of the sentence. “That is not mine, **it is Bento's, and I have told him**” closes a gap. “That is not mine”, full stop, opens one.

There is a structural reason for the shield. Whoever is held to account only for their own question has an interest in defining the question narrowly. The way out is not to erase the roles. It is to add an obligation that applies to everybody: **whoever finds a decision without an owner carries it until they find one**. The decision does not become yours. The carrying does.

Lucas Gren and Paul Ralph listened to thirteen agile leaders from ten companies and reach a thesis that troubles this whole lesson: agile leadership would be a property of the **team**, shared dynamically, not of a role [@gren2022]. It can live with the four questions if we distinguish two things. Leading is making the decision happen, and may come from anybody. Answering for the decision is being the one who explains the choice six months later. A team in which everybody leads and nobody answers is lively and forgetful. A team in which one person answers and nobody else leads is a queue.

## Combining roles has contractual consequences in Brazil
“You look after architecture as well, don't you?” The sentence sounds like a compliment and may be a legal problem. Brazilian labour law presumes that, without proof or an express clause to the contrary, the employee agreed to any service **compatible with their personal condition** [@clt, art. 456, sole paragraph]. It is a broad rule that tends to favour the company. The limit lies in the word compatible.

When the sum of roles stops being compatible, and whether there is a pay difference due, is argued case by case in the labour courts. This lesson does not settle that and gives no legal advice. What it recommends is organisational: write down the extra role, until when it holds and what comes **off** the plate of whoever received it. A new role with nothing taken away is hidden work. If in doubt about a contract, see an employment lawyer or the union.

## Who loses when the questions are handed out
**Whoever has the role and not the power.** The junior person named “owner” of a service that three directorates fight over will sign other people's decisions. Before accepting a role, ask: who can undo my decision, and how often do they do it?

**Whoever does the work nobody calls a decision.** Organising, reminding, welcoming newcomers, translating. These are the informal roles that Hoda described. When appraisal sees only the four questions, these people vanish at promotion time. Write those roles down too, and take turns at the ones nobody wants.

**Whoever is far away.** Roles agreed in the corridor do not reach people working in another time zone. The four-line record is, above all, a tool of equality.

**The users.** None of the four questions belongs to them. If the product person only listens to those who pay, the first question becomes “what is worth most to the board now?”. It is worth checking, once a month, how many decisions changed because of somebody who uses the product.

## When the border moves: agents that write code
In 2025, a Microsoft survey of 885 of the company's own product managers recorded how they use generative artificial intelligence at work. Only 12% used it to make prototypes and write code [@ulloa2025, p. 4]. Even so, the subject of roles came up strongly. One participant predicted that engineering will move up, a little further from the programming, product management will move down, and the two will swap many responsibilities [@ulloa2025, p. 10].

The four questions help in looking at this without alarm. The **task** changes hands: a product person can now make a working prototype in two hours. The **question** stays where it was. A prototype made by the product person does not transfer to them the decision on how the system stores personal data. The new danger is the technical decision taken by omission, inside code nobody read because “it was only a test”.

The study's title quotes a participant, and the sentence works as a rule: accountability must not be delegated to anyone who is not human [@ulloa2025]. In the four-line record, in the field “who answers”, only a person's name fits. What changes when a task is handed to a machine is in [aula:delegar].

::: limite One company, speaking of itself
These are employees of the company that sells one of the tools, studied by researchers largely connected to it. The study acknowledges the limit of being a single organisation. The forecasts about roles are participants' opinions.
:::

One decision is still missing, the one about the tool itself: which AI may be used, with which data, by which team? It touches all four questions, and so it tends to have no owner. The split below is the author's practice, with no study behind it, told with the cinema chain. The last row is the lesson's own.

| Decision | Who answers |
|---|---|
| Which tools are allowed, with which data, and how use and cost are observed | Architecture, after hearing security and legal |
| Which model suits the case, and how to build with it | The team |
| Whether the result is worth what each use costs | Product |

Nara settles once that customers' names and cards do not go into an outside tool. Rui chooses the model that suggests films, and changes model without asking permission. It is the usual test: what crosses teams goes up, and the rest stays with whoever does the work.

## When not to separate the roles
**Three people in a room.** With the whole team hearing everything, conversation is enough. Agree only two things: who breaks ties and who speaks to people outside.

**Discovery at the start.** While nobody knows what to build, separating product from technical slows the learning. Decide together and set the date when the questions will be handed out.

**A crisis in progress.** During an incident, one person commands all the questions, for a few hours, and hands the command back when it ends.

**To cure mistrust.** If two areas do not speak, a table of roles becomes ammunition. The difficult conversation comes first, and it is in [aula:conversadificil].

# agora
## For Monday: thirty minutes with the month's decisions
1. **Five minutes, alone.** Each person writes three decisions from the last month that jammed, came back or surprised somebody.
2. **Five minutes, gather.** Take out the repeated ones. Keep five.
3. **Ten minutes, ask.** For each: which question is it? Use the ladder of five steps. Only then write a name.
4. **Five minutes, look for contact.** Which pair of decisions only improves if both change together? Schedule a conversation for it.
5. **Five minutes, record and publish.** Four fields per line, where people outside the team can see it too.

The record of the fictional cinema chain came out like this:

| Decision | Question | Who answers | Until when |
|---|---|---|---|
| Order of the requests | Product | Olga | Review in six months |
| Digital ticket format | Architecture | Nara, after hearing Rui and the door staff | While there is only one team |
| Switch-over date | Project | Bento, with the board | Until the switch-over is finished |
| Date library | Technical | Whoever does it | Always |

Look at the last row. “Whoever does it” is a complete answer: it says nobody needs to ask. A record with nothing but managers' names is a sign that small decisions are going up without need.

## The charter of a role, in six lines
When the same question causes confusion twice, write a short charter. This is Nara's, from the cinema chain:

1. **The question I answer:** what affects another system or costs more than a month to undo.
2. **What I choose:** formats exchanged between systems, contracting a new service, where each piece of data lives.
3. **What I do not choose:** the order of the requests, dates, how each person writes their part.
4. **Whom I hear first:** whoever will do it and whoever will receive it on the other side. In the case of the ticket, Rui and the door staff.
5. **How quickly:** two working days. Beyond that, whoever asked goes ahead with the option they proposed.
6. **Until when:** review in March, or when there is a second team.

The third line prevents the most quarrels, because almost nobody writes it. The fifth stops the role from becoming a queue: silence now has a known result, and it favours whoever has their hands on the work. Use that rule only for what can be undone; for what is costly, silence cannot count as a yes.

## Three sentences to use in a meeting
**When two people tell the team different things:** “Before we choose the answer, let us choose the question. Is this about what is worth most, about the date or about how to do it?”

**When nobody answers:** “I will carry this decision until Thursday. If no owner appears by then, I will take it to the board with two options.”

**When you combine roles:** “Speaking as project, June does not fit. Speaking as product, I would cut the popcorn sales and keep June.”

## Exercises
::: exercicio 1. Basic: which question is this?
Classify as product, project, technical or architecture and say what made you decide: (a) whether to use the same customer register as the chain's shop; (b) changing the colour of the buy button; (c) hiring two people before Christmas; (d) splitting a long function into three; (e) stopping ticket sales by telephone.
:::
::: solucao
(a) Architecture: another system comes to depend on the choice, and going back is expensive. (b) Technical or product, depending on the reason. If it is to make it legible, whoever does it decides; if it is to sell more, it is product, and calls for a measurement. (c) Project: money and date, within an effort that ends. (d) Technical. (e) Product: it changes what people can do. Notice that somebody will be left without an alternative, so the conversation with support comes first.

Item (b) is the most useful. The **same** action belongs to different questions depending on the motive. So classify the why, not the task.
:::
::: exercicio 2. Basic: propose, choose, do, check
Rui says: “Nara took the format decision away from me”. Using Fama and Jensen's four steps, write what Rui keeps, what he lost and a sentence Nara could say.
:::
::: solucao
Rui keeps initiation, because he proposes options, and implementation. He lost ratification, which is choosing among the options when they affect the door. Checking now includes the door staff. One possible sentence: “Bring me two options with what each one costs the app. I choose thinking of the reader as well, and I give the reason in writing. If I am wrong about the app, correct me beforehand.” The sentence gives Rui real influence and makes clear where it ends.
:::
::: exercicio 3. Intermediate: do the decisions touch?
For each pair, say whether it is separable or needs a conversation: (a) ticket price and programming language; (b) delivery date and amount of testing; (c) whether to store the national ID number and the registration screen.

Then, for the table below, starting at (A, X), say whether anybody would move away on their own and which combination is best.

| | X | Y |
|---|---|---|
| A | 5 | 7 |
| B | 3 | 10 |
:::
::: solucao
(a) Separable, in practice. (b) Needs a conversation: shortening the date changes what each hour of testing is worth. (c) Needs a conversation, and with a fifth voice: storing personal data has legal rules, and the screen changes with the answer.

In the table, whoever chooses the column moves alone: from X to Y, with A, the value goes from 5 to 7. Then, with Y fixed, whoever chooses the row swaps A for B and reaches 10, the best. Here, changing one at a time works. The difference from the lesson's example is that there is a path in which every step improves. When it exists, separate owners get there, as long as the second **knows** that the first has changed.
:::
::: exercicio 4. Intermediate: join or separate the queues
Two people decide purchase requests. Each receives 2 a week and settles 4. In separate queues, the average time between arriving and leaving is $1/(4-2) = 0.5$ weeks. With a single queue and two people, the formula for two servers gives $W = \mu / (\mu^2 - \lambda^2)$, where $\lambda$ is the arrival per person and $\mu$ is each one's pace. (a) Work out $W$ with $\mu = 4$. (b) How much slower can the two become before the single queue loses?
:::
::: solucao
(a) $4/(16 - 4) = 0.333$ weeks, against 0.5. (b) We look for $\mu$ with $\mu/(\mu^2 - 4) = 0.5$, that is, $\mu^2 - 2\mu - 4 = 0$, so $\mu = 1 + \sqrt{5} \approx 3.24$. The two can be up to about 19% slower. Beyond that, it is worth separating.

The number resembles the 18% in the example with four people. That is a coincidence of the values chosen: with more or less spare capacity, the turning point moves. And the sum ignores the finding from the emergency department, where having one's own patient **changed** the pace.
:::
::: exercicio 5. Advanced: criticise the claim
“A study of 54 practitioners showed that Scrum teams do not need architecture: only 11% have an architect.” The study's table has 9 answers from Scrum teams. Point out the problems and write what can be said.
:::
::: solucao
(1) Eleven per cent of nine is **one** person. (2) Not having the title is not the same as not needing the decision; the study itself shows informal architects. (3) The answers came from people the researchers met at events and online, mostly in Poland and other European countries. (4) “Does not need” is the respondents' opinion, and the study suggests it depends on what the person has already lived through.

What can be said: “in this small sample, formal architecture posts were rare in Scrum teams, and architecture decisions tended to rest with experienced people without the title” [@borowa2026arq, p. 7-13].
:::
::: exercicio 6. Advanced: design a joint decision
The cinema chain wants Nara (architecture) and Bento (project) to decide **together** when each cinema is released to the new system. Use the four parts from the aviation case to design the rule. Then say when it should stop being joint.
:::
::: solucao
**Different information:** Nara knows whether that cinema's reader works; Bento knows whether the local staff were trained and whether there is a big opening that week. **Both to go, one not to go:** either can hold the release. **A defined tie:** with no agreement by Wednesday, the cinema stays on the old system that week, which is the safe side. **A time to stop:** once sales open, the cinema's manager answers, with Nara's telephone number.

The rule should end when the information stops being different. If, after six cinemas, Nara's and Bento's checks fit on the same list, one person goes through the list and the pair is dissolved. A control that nobody closes becomes a queue.
:::
::: exercicio 7. Qualifying level: the co-operative that gave everyone a title
**The case, fictional.** The Serra Alta credit co-operative has 60,000 members and four technology teams. Eight months ago it created four posts per team: product, project, technical lead and architecture. The data:

- the time between asking for a change and using it went from 31 to 44 days;
- in an internal survey, 81% say “I know what my role is”, up from 52%;
- of the last 40 decisions, 14 were redone; in 9 of them, scope and date had been decided in different weeks;
- the four architecture people disagree with one another about the single register, and each team followed its own;
- the product people say the board changes the order by message, at night;
- the technical lead of one team resigned and wrote that she “answered for everything and chose nothing”;
- the board concludes that “people are missing” and wants a fifth post, of coordination;
- a consultancy proposes the opposite: abolish the posts and let the teams decide.

Write an opinion of up to one page: what the data show, what to refuse in the two proposals, what to do in six weeks and how to know whether it worked.
:::
::: solucao
**What a good opinion recognises.** Role clarity went **up** and the result got worse. The two facts are compatible: knowing what my role is does not say who decides when two roles touch. It is also what the meta-analysis would lead us to expect, since the link between clarity and performance is small.

**Three different problems.** Nine of the fourteen redone decisions are scope and date taken separately: decisions that touch, with no common place. The single register crosses the four teams and has four owners: what is missing is **one** architecture question answered above the team. And the order changed at night shows that the product person has the post and not the choice; the resignation letter describes the same illness.

**What to refuse.** The fifth post adds a desk without moving any choice. Abolishing the posts may be right on one point, that four per team are perhaps too many, and does not solve the single register or the night message: with no owner, the decision of whoever has most power prevails in silence.

**Six weeks, defensible answer A.** A fixed twenty-minute conversation each week between product and project, with the question “what is only worth it if you change too?”. One of the four architecture people chooses on the register, for six months, after hearing the other three. The board sends requests through a single place, and the product person may say no in writing.

**Defensible answer B.** Reduce to two roles per team, product and technical, with project and architecture shared among the four. It costs a delicate conversation about posts already given, and calls for support from those who look after people and from legal.

**How to know.** Decisions redone because scope and date were separate, days between asking and using, and how many times the order changed outside the agreed place. The clarity survey alone would mislead again. The rise from 31 to 44 days may have another cause: ask what else changed eight months ago.

**Marking criteria, 10 points.** Explains clarity rising while the result gets worse (2). Separates the three problems (2). Identifies decisions that touch and proposes where to talk (1). Treats both proposals with what is good in them (2). Faces the board's power (1). Gives a deadline and a measure that is not only opinion (1). Raises a rival cause for the 44 days (1). Loses 2 points for blaming the resignation on the person's temperament.
:::

## A research project that fits in a semester
**Question.** Are decisions that touch and have separate owners redone more often than the others?

**Method.** Choose two or three teams that record decisions. Gather the last sixty, with permission. Two people, without knowing which were redone, classify each pair of decisions close in time as separable or not, with a written guide. Another person marks which were redone within ninety days.

**Measure.** The proportion of redone decisions in the two groups, agreement between the classifiers and, for those that touch, whether there was a joint conversation.

**Analysis.** Compare the proportions with a confidence interval. With sixty decisions, only a large difference will show: say so before collecting.

**Threats.** Important decisions tend to touch **and** to be redone, because they are important: record the size of each. Teams that record decisions are better organised than average. And “redone” may be learning, not error: ask the team to say which it was. Check with your institution whether ethics approval is needed.

# lembrar
## What is in dispute today
::: debate Defined roles or leadership that circulates?
**For roles.** HealthCare.gov shows what happens when nobody outside knows whom to ask [@oig2016]. In the emergency department, having one's own patient shortened the time, contrary to what the theory predicted [@song2015].

**For circulation.** Agile leaders describe a command that passes from hand to hand, and the research that listened to them concludes that leadership belongs to the team [@gren2022]. Fixed roles age: the right person for a decision changes with the subject.

**Where each side is right.** The role wins when the decision repeats and when there are outsiders waiting for an answer. Circulation wins in new work, within a small group that talks every day. The structure of the redesigned emergency department combined the two: fixed roles, changing people and a whole task in common [@valentine2015].
:::
::: debate Does a project manager still make sense in agile teams?
**No.** The guide does not mention one, and part of their work passed to the team and to the Product Owner [@guia2020].

**Yes.** Field studies continue to find them, facilitating, negotiating and protecting the team [@shastri2021]. Dates and money do not disappear because a method ignores them.

**Where each side is right.** The project **question** exists whenever there is an effort with a beginning, an end and a promise to somebody. The **post** depends on the size of the promise. A team that delivers to users every week, with no outside date, lives well without it. A change of system in thirty cinemas does not.
:::

## Three open problems, and how to investigate them
::: aberto Why is role clarity so weakly linked to performance?
The meta-analysis shows a small link for ambiguity and almost none for conflict [@tubre2000]. One hypothesis of this lesson: the clarity that matters is that of **others** about me, and the questionnaires measure mine. **Possible method:** ask each person in the team who answers for ten real decisions, work out the group's agreement and relate it to decision time. **Threat:** teams that do well talk more, and talking may cause both.
:::
::: aberto Who decides the architecture when nobody has the title, and with what effect?
We know that informal architects exist [@borowa2026arq]. Little is known about what happens when they leave. **Data:** decision records and code history of teams that lost the person recognised as the reference. **Method:** compare, before and after, the time and the reversal of decisions that cross teams. **Threat:** people leave projects that were already going badly.
:::
::: aberto Where do the borders lie when part of the work is done by machines?
Participants in the Microsoft survey expect responsibilities to be swapped between product and engineering [@ulloa2025, p. 10]. That is a forecast, and from a single company. **Possible method:** follow the decision records of some teams for a year and see whether the **question** each person answers changes, or only the task they do. **Threat:** titles change name faster than decisions change hands.
:::

## What would make this lesson change its conclusion
The lesson argues for one person per decision, chosen by the question, with a scheduled conversation for decisions that touch. Three results would make it retreat.

An experiment with software teams in which clear owners did **not** shorten decision time or reduce rework. The strongest support we have comes from a hospital.

Evidence that decisions taken by two people, with no rule for ties, turn out better in software than those taken by one. Research on group decisions makes that imaginable for new and difficult problems.

And a demonstration that nearly all of a team's decisions touch one another. If so, the separation would be more illusion than economy, and the best design would be a small group deciding together.

## To keep
- Look for the question before the person: what is worth most, by when, how to do it, what crosses teams.
- The role exists when people **outside** know whom to ask.
- Proposing, choosing, doing and checking are steps. Many quarrels end when each person says which one they want.
- Decisions that touch need owners **and** a scheduled conversation.
- Whoever finds a decision without an owner carries it until they find one.
- The project ends. On the last day, say who gets each decision that is still to come.
