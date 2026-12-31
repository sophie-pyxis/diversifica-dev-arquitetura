# ideia
## Four names for one question: who needs to know what
Team Topologies describes four types of team. The official page defines them by the part they play in relation to whoever delivers to the public [@ttconceitos].

::: definicao The four types, according to the authors
**Stream-aligned:** follows one part of the business, from request to use. **Enabling:** helps a stream-aligned team get past an obstacle and notices what it lacks. **Complicated subsystem:** exists where there is mathematics, calculation or highly specialised technique. **Platform:** offers an internal product that speeds up the stream-aligned teams [@ttconceitos].
:::

The four are not on the same level. The first exists because of the public. The other three exist because of the first, each with a different answer to the same problem: a team that serves the public has to know too many things. The enabling team **teaches** and moves on to the next team: in the book, what lasts weeks or months is the help, and the enabling team goes on existing [@skelton2019, ch. 5]. The platform **hides** what is common. The complicated subsystem **sets apart** what is rare. Martin Fowler sees the model's contribution here: dividing a company between business teams and support teams is old; treating the load on those who serve the public as the reason for the division is the new idea [@fowlertt].

The choice of criterion changes decisions. A platform designed to standardise or to cut costs takes different directions from one designed to relieve load, the same author notes [@fowlertt]. The first tends to impose. The second has to ask what gets in the way. Both may have the same name on the organisation chart and the same people.

The name deserves a warning. In mathematics, topology studies properties of shapes and continuity. Two mathematicians and two practitioners of agile methods who studied Conway's law starting from the book note that the word is used there in a loose sense, of a drawing of links, different from the rigorous concept [@matsutani2023, p. 2]. Nothing the model recommends depends on the mathematics of the name.

## The model says how things should be, and research describes how they are
Before the 2019 book, the same authors kept a catalogue of arrangements between development and operations, *DevOps Topologies*, from 2013. Leonardo Leite compared both with what he found in the field, in his doctoral thesis at the University of São Paulo. The book suggests that the types came from observation, and it **lacks a scientific methodology**, says the thesis [@leitetese, p. 63]. The book confirms the origin: the ideas came from consultancy, training and clients' feedback, and the authors warn that they do not offer a universal formula [@skelton2019, preface]. Many of the cases are told by people who took part in them.

The difference of purpose matters more than the criticism. The book presents how things should be. The thesis summarises how they are. One common arrangement, in which development and infrastructure are separate departments that collaborate, is left out of the four types because the authors advise against it, says the thesis [@leitetese, p. 63]. The book is less severe than that: it accepts teams separated by specialism in organisations with little technical maturity, provided they collaborate closely, while they learn [@skelton2019, ch. 4]. Anyone using Team Topologies to **describe** their own company will find a good part of it wrong, when perhaps it only fails to fit the vocabulary.

| What is observed | Name in Team Topologies | Difference the studies record |
|---|---|---|
| A team that looks after a product end to end | Stream-aligned | Little: the thesis calls it a product team [@leitetese, p. 63] |
| A team that advises and supplies tools, without owning a service | Enabling | The book asks for an end date for the help; in the field, the end date did not appear [@leitetese, p. 63] |
| A team that offers infrastructure ready to use | Platform | In the book, the term covers more services than in the thesis [@leitetese, p. 63] |
| A horizontal team that lends people for a time | No single name | Seen in multinational companies, alongside platforms [@lopez2022, p. 6] |
| Separate departments that collaborate | Accepted only as a passing phase [@skelton2019, ch. 4] | Common: 10 of the 28 organisations not in transition [@leite2021, p. 10] |

One detail strengthens the two most used words. According to the thesis, "platform team" and "enabler team" emerged in the speech of the people interviewed, without the book's influence [@leitetese, p. 63]. The practice already existed. The book gave it a name and a recommendation.

## The word "load" crosses three bridges to reach the team
The model's justification is **cognitive load**: a team can cope with only so much complexity. The sentence seems to need no proof, and it comes from a theory that was about something else.

Cognitive load theory was born from the study of people **learning** to solve problems [@sweller1988; @helgesson2021, p. 9]. It starts from a limit of working memory, the part of the mind that holds information for moments. **Intrinsic load** comes from the task itself. **Extraneous load** comes from the surroundings or from the way the task is presented. A third, called *germane*, is the effort that builds new knowledge [@helgesson2021, p. 9].

To get from there to "the Tests team masters five subjects", the reasoning crosses three bridges.

```svg alt="Four boxes in a staircase: one person learning, one person working, one team working and a list of subjects. Three dashed arrows join each box to the next" legenda="Go down the staircase. The evidence is strong at the top and thins out at every step. The dashed arrows are assumptions the model makes without saying so."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="14" y="12" width="300" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="33" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">One person learning</text><text x="28" y="51" fill="#a9b7c6" font-size="15" text-anchor="start">theory tested in studies</text><rect x="36" y="82" width="300" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="50" y="103" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">One person working</text><text x="50" y="121" fill="#a9b7c6" font-size="15" text-anchor="start">studies in software, with sensors</text><rect x="58" y="152" width="300" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="72" y="173" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">One team working</text><text x="72" y="191" fill="#a9b7c6" font-size="15" text-anchor="start">new theory, disputed measures</text><rect x="80" y="222" width="300" height="48" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="94" y="243" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">A list of subjects</text><text x="94" y="261" fill="#a9b7c6" font-size="15" text-anchor="start">what the lesson counts</text><path d="M40 60V72" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="4 3"/><path d="M34 72h12l-6 9z" fill="#a9b7c6"/><text x="56" y="76" fill="#facc15" font-size="15" text-anchor="start">from learning to working</text><path d="M62 130V142" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="4 3"/><path d="M56 142h12l-6 9z" fill="#a9b7c6"/><text x="78" y="146" fill="#facc15" font-size="15" text-anchor="start">from person to team</text><path d="M84 200V212" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="4 3"/><path d="M78 212h12l-6 9z" fill="#a9b7c6"/><text x="100" y="216" fill="#facc15" font-size="15" text-anchor="start">from effort to counting</text></svg>
```

**From learning to working.** In teaching, relieving the load serves to let the person learn. At work, the aim is to deliver. Taking a subject off the team brings relief today and may stop it from learning what it would need tomorrow.

**From person to team.** A team has no working memory. Kirschner, Sweller and colleagues dealt with that leap in 2018. They propose that people working together form a **collective** working memory, larger than that of any one of them. Forming it demands communication and coordination, and that has a price. Collaboration pays when the task is complex enough to justify the extra time and effort [@kirschner2018, table 2].

**From effort to counting.** Counting subjects assumes that they all weigh the same. Reports and imaging weigh far more than the reception timetable, and the same task weighs differently for someone who has done it for ten years. The book knows this. It separates subjects by difficulty, recommends that the hardest kind should occupy a team alone, and says to trust the team's own feeling when in doubt. It also admits that there is no formula, and offers no study for the limits it suggests [@skelton2019, ch. 3].

The second bridge has a consequence that the popular version of the model tends to lose. The book itself loses it: there, the team's capacity is the sum of its people's capacities [@skelton2019, ch. 1]. If the team is a larger memory with a cost of conversation, then the load also depends on **how** the team works. In the authors' proposal, clear roles and experience of working together lower the cost; more people and very uneven knowledge raise it [@kirschner2018, table 2]. Two teams with the same list of subjects may be in opposite situations.

::: debate Can the theory bear that weight?
Even in education it is disputed. In 2009, De Jong gathered conceptual, methodological and practical problems of the theory [@dejong2009]. Daniel Helgesson, who took it to software engineering in his thesis at Lund University, reports that the types of load overlap and are hard to separate [@helgesson2021, p. 18]. Outside program comprehension, he found little reflection on cognitive load in the field [@helgesson2021, p. 18].

This lesson's position: load is a **useful metaphor with a serious theory nearby**. It helps you ask questions and notice overload. It does not let you say that a team is at 87% of capacity.
:::

## A coal mine had already asked the question
Seventy years before the book, the same question appeared underground. Fábio de Biazzi Jr. tells the story in a 1994 article in the Brazilian journal *Revista de Administração de Empresas*. In the north of England, coal was dug by pairs who chose each other, did the whole cycle and knew the mine well. Mechanisation ended that. Forty men came to work in seven specialised groups, spread over three shifts, with different pay for each task. The expected productivity did not come, and absences, departures and illness increased [@biazzi1994, p. 30-31]. This was the case that Eric Trist and Kenneth Bamforth analysed in 1951 [@trist1951].

Not long afterwards, the researchers found another village, with **the same machines** and another organisation. The forty men divided themselves into subgroups that did every task, one shift started where the last had stopped, everybody earned the same, and supervision was minimal. The people who had designed that arrangement were the miners themselves [@biazzi1994, p. 31-32].

From there came the idea of **organisational choice**: technology does not determine the division of labour. It coexists with several, with different human and economic results. The stream-aligned team is a direct relative of the second group of miners: it answers for the whole cycle rather than for one stage.

The comparison also shows what was lost along the way. The school born there, called sociotechnical, argued that the arrangement should be conceived **with** those who do the work, and Trist spoke of democracy in the workplace [@biazzi1994, p. 32 and 37]. Team Topologies inherited the design of the team and handed the pen to others. The book argues that technical leaders should take part in the decision [@skelton2019, ch. 2], that the team should be asked whether the load fits [@skelton2019, ch. 3] and that the reasons should be explained to everyone. Among the steps for getting started, the team drawing its own boundary does not appear [@skelton2019, conclusion]. If the four types arrive finished from management, the form recalls the second village, and the method recalls the first.

## A neighbouring tradition asks about the system of teams
While software practice discussed types of team, organisational psychology was studying **multiteam systems**: groups with their own goals that depend on one another for a larger one. Luciano, DeChurch and Mathieu proposed describing them by two traits. **Differentiation** is how distinct and separate the teams are. **Dynamism** is how much the system changes over time. Both generate forces that strengthen the boundaries between teams and disrupt the whole, and they call for coordination mechanisms to compensate [@luciano2015].

Put the two ideas side by side. Team Topologies reduces load by **increasing** differentiation: each type has a role, and the teams specialise. The theory of multiteam systems warns of the price of that choice, which is a stronger boundary. A company may relieve every team, one by one, and create a whole in which nobody understands anyone else. The model answers this with the interaction modes, and that is why the authors insist that using the types alone achieves little [@ttconceitos].

## What belongs to the neighbouring lessons
- Why the division of people shows up in the system is the subject of [aula:conway].
- Collaborating, serving and facilitating, and when each relationship ends, are in [aula:interacao].
- How to know whether a platform already works, by the autonomy of those who use it, is in [aula:plataformatime].
- Where the boundary of a domain runs is a decision about language, in [aula:contexto2].

The question here comes before them all: **which subjects does this team carry, and who ought to carry them?**

# imagine
## The fair gets the division right and hides who controls the socket
The image works because each person at the fair helps the cooks in one way. The organisers leave power and water ready. The nutritionist teaches and goes home. The boiler stays with someone who knows how to operate it. These are the three kinds of relief: hiding, teaching and setting apart.

Three things are left out of the picture.

- **The organisers also decide.** Whoever controls the power point chooses where each stall goes, which appliance may be plugged in and who enters the fair. A platform is a service, and it is also a power.
- **The socket may not suit.** An ice cream stall needs more power than one selling pasties. When the common socket does not serve, the stall runs its own cable, and rightly so.
- **People who have never seen a cable become dependent.** On the day the lights go out, nobody in the stalls knows where to start.

All three return further on with a name and evidence.

# preveja
## The subject that comes in is the one nobody counts
The question in the first pass catches many people at one specific point: 5 minus 3 is 2, and the answer is 3. Using the platform is a new subject. It has a name, documentation, error messages and a day when it does not work.

There is a second, larger omission. The team that builds the platform carries subjects too, and among them are the **three teams it serves**. Redo the clinic's sum with everybody in it.

```svg alt="Squares per team. Today they are 4, 5 and 4, a total of 13. With the platform they are 2, 3 and 2, and the platform team has 6: three about infrastructure and three internal customers. The total is still 13" legenda="Each square is a subject. Compare the totals. The teams that serve the public fall from 13 to 7. The platform team is born with 6, because it also has to understand the three teams it serves. The load has moved."
<svg viewBox="0 0 400 362" font-family="system-ui"><rect width="400" height="362" fill="#0f1419"/><text x="14" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Today: 13 subjects</text><text x="14" y="52" fill="#a9b7c6" font-size="15" text-anchor="start">Booking</text><rect x="132" y="34" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="34" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="188" y="34" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="216" y="34" width="23" height="26" rx="4" fill="#94a3b8"/><text x="14" y="84" fill="#a9b7c6" font-size="15" text-anchor="start">Tests</text><rect x="132" y="66" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="66" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="188" y="66" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="216" y="66" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="244" y="66" width="23" height="26" rx="4" fill="#94a3b8"/><text x="14" y="116" fill="#a9b7c6" font-size="15" text-anchor="start">Billing</text><rect x="132" y="98" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="98" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="188" y="98" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="216" y="98" width="23" height="26" rx="4" fill="#94a3b8"/><path d="M14 138H386" stroke="#3b4652" stroke-width="2"/><text x="14" y="164" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">With platform: 7 + 6 = 13</text><text x="14" y="192" fill="#a9b7c6" font-size="15" text-anchor="start">Booking</text><rect x="132" y="174" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="174" width="23" height="26" rx="4" fill="#34d399"/><text x="14" y="224" fill="#a9b7c6" font-size="15" text-anchor="start">Tests</text><rect x="132" y="206" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="206" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="188" y="206" width="23" height="26" rx="4" fill="#34d399"/><text x="14" y="256" fill="#a9b7c6" font-size="15" text-anchor="start">Billing</text><rect x="132" y="238" width="23" height="26" rx="4" fill="#6aaeff"/><rect x="160" y="238" width="23" height="26" rx="4" fill="#34d399"/><text x="14" y="288" fill="#a9b7c6" font-size="15" text-anchor="start">Platform</text><rect x="132" y="270" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="160" y="270" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="188" y="270" width="23" height="26" rx="4" fill="#94a3b8"/><rect x="216" y="270" width="23" height="26" rx="4" fill="#c084fc"/><rect x="244" y="270" width="23" height="26" rx="4" fill="#c084fc"/><rect x="272" y="270" width="23" height="26" rx="4" fill="#c084fc"/><rect x="14" y="312" width="16" height="16" rx="3" fill="#6aaeff"/><text x="36" y="325" fill="#a9b7c6" font-size="15" text-anchor="start">from the service</text><rect x="204" y="312" width="16" height="16" rx="3" fill="#94a3b8"/><text x="226" y="325" fill="#a9b7c6" font-size="15" text-anchor="start">infrastructure</text><rect x="14" y="336" width="16" height="16" rx="3" fill="#34d399"/><text x="36" y="349" fill="#a9b7c6" font-size="15" text-anchor="start">using the platform</text><rect x="204" y="336" width="16" height="16" rx="3" fill="#c084fc"/><text x="226" y="349" fill="#a9b7c6" font-size="15" text-anchor="start">internal customer</text></svg>
```

The total did not fall. In this rough count, Vale Azul swaps 13 subjects for 13. The gain is another: the teams that serve the public are left with 7, and what was repeated is now done once. It may well be worth it. What it is not is the elimination of work that the presentation tends to promise.

## More people seem to solve it, and the price grows with nobody noticing
One alternative to the platform is to enlarge the teams. Those who decide that tend to err on the same side.

Staats, Milkman and Fox asked teams of two and of four people to assemble the same model out of blocks. The teams of four spent **54% more** minutes of work, adding up everyone's time. Other people, paid to take part, estimated the effort for each size. In 84% of cases, the increase they estimated fell below the real one [@staats2012, p. 135-136]. Those who built the model had also made their own estimate beforehand, and 75% erred on the same side [@staats2012, p. 137].

Outside the laboratory, in 1,118 projects at a software company, larger teams came with more optimism in the estimate: one standard deviation more in size went with 3.5% more optimism [@staats2012, p. 138-139]. It is a small and persistent effect. The authors call it the team scaling fallacy. The explanation they propose is one you will recognise: when we picture a larger team, we think of the extra hands and give little weight to the extra conversation.

## "With a platform, deliveries speed up"
This prediction is the most expensive to get wrong. The annual DORA survey of 2024 compared people who use an internal platform with people who do not. Those who do reported individual productivity 8% higher and teams performing 10% better. In the same survey, delivery throughput was 8% **lower**, and the stability of changes 14% **lower** [@dora2024, p. 49].

The authors themselves said they were surprised. We will open up that result further on. For now, keep the shape of the error: feeling better, delivering more and delivering without failures are three things, and a platform may push each of them in its own direction.

# rodar
## When the platform's sum works out
Counting subjects gives a first idea. To decide, exchange subjects for hours. Suppose, with invented numbers, that each team at the clinic spends 200 hours a month on servers, security and releases. Using the platform costs each team 40 hours a month. Maintaining the platform costs 450 hours, close to three people. Each team that uses it saves $200 - 40 = 160$ hours. The balance is that saving, added up across the teams, minus the 450.

| Teams using it | Sum | Left over a month |
|---|---|---|
| 1 | $160 - 450$ | minus 290 hours |
| 2 | $320 - 450$ | minus 130 hours |
| 3 | $480 - 450$ | plus 30 hours |
| 4 | $640 - 450$ | plus 190 hours |
| 5 | $800 - 450$ | plus 350 hours |
| 6 | $960 - 450$ | plus 510 hours |

With one or two teams, the clinic loses hours. With three, it gains a small margin. From there on, each new team adds 160 hours. The first pass's rule of thumb, "three teams or more", holds while the numbers look like these.

It remains to see what weighs most. Redo the sum changing only the cost of learning and using.

| Learning and using, per team | Saving of each team | Teams needed for a positive balance |
|---|---|---|
| 25 hours | 175 hours | 3 |
| 40 hours | 160 hours | 3 |
| 80 hours | 120 hours | 4 |
| 160 hours | 40 hours | 12 |

If learning and using the platform costs 80 hours instead of 40, it takes four teams. If it costs 160, it takes twelve. The platform may be excellent inside and fail because it is hard to use. An hour saved **for each team** is worth more than an hour saved on upkeep, and the difference grows with the number of teams.

The question management will ask is still missing: when does the investment come back? Suppose three people build the platform for six months, at 150 hours a month each. That is $3 \cdot 150 \cdot 6 = 2{,}700$ hours before the first release without help. Divide by the monthly margin in the table.

| Teams using it | Margin a month | Months to recover the 2,700 hours |
|---|---|---|
| 3 | 30 hours | 90 |
| 4 | 190 hours | 14 |
| 5 | 350 hours | 8 |
| 6 | 510 hours | 5 |

With three teams, the sum works out on paper and pays back in seven and a half years, by which time the technology has changed. The difference between three and four teams is the difference between a poor investment and a reasonable one. The clinic has two ways out: build **less**, starting with one item that can be delivered in weeks, or buy ready-made. The decision in the first pass, to start with releases and security with three people, holds only if the first use arrives well before six months, or if the stated aim is to relieve those who serve the public, and not to save hours.

::: teorema When the total really falls, counting subjects
Suppose $n$ teams that repeat $k$ common subjects. A platform takes those subjects off each and adds one, using the platform. The platform team carries the $k$ subjects plus one for each team served. The organisation's total falls if and only if $(n-1)(k-2) > 2$.
:::

::: demonstracao Counting before and after
Before, the common subjects add up to $nk$. Afterwards, they add up to $n$ (use, in each team) plus $k$ (in the platform) plus $n$ (one per internal customer), that is, $2n + k$. The total falls when $nk > 2n + k$.

Since $(n-1)(k-2) = nk - 2n - k + 2$, the condition $nk - 2n - k > 0$ is the same as $(n-1)(k-2) > 2$.
:::

Read the result with examples. With two subjects in common, the left-hand side is zero, and no number of teams makes the **total** fall. With three subjects, it takes four teams, because with three the left-hand side is exactly 2, the clinic's draw. With five subjects, two teams are already enough. The sum favours platforms that hide **a lot** at once, and is suspicious of those that wrap a single tool.

::: limite A smaller total is not the only reason
A company may accept the draw, or even a larger total, so that the team serving the public can think about the public. The clinic did so. The decision is good if it is put that way. It becomes a problem when the plan promises to save three people.
:::

## The queue explains why a central team disappoints, and why it sometimes surprises
The first pass turned down "a central team that releases for everyone", because every change would wait in the same queue. Queueing theory has something to add, and part of it goes against intuition.

Suppose 4.8 requests a day in all, and that one person settles 2 a day on average. Arrivals and durations vary at random. We want the mean time until the request is done, counting the wait.

With one person serving, the sum fits on one line: divide 1 by the slack, which is what that person can settle minus what arrives. If 1.6 requests a day reach someone who settles 2, the slack is 0.4, and the time is $1/0.4 = 2.5$ days. With several people on the same queue, the sum is longer and uses the Erlang formula. The results are ready in the tables.

| Arrangement | Requests a day for each group | Time until done |
|---|---|---|
| One specialist in each team | 1.6 for one person | 2.50 days |
| All three together in a central team | 4.8 for three people | 1.04 days |

Now suppose the platform starts to exist, and part of the requests is settled without help. The rest still goes to whoever stayed behind to serve.

| Settled without help | Requests left a day | One person serves | Two people serve |
|---|---|---|---|
| 40% | 2.88 | the queue grows without limit | 1.04 days |
| 60% | 1.92 | 12.50 days | 0.65 days |
| 70% | 1.44 | 1.79 days | 0.57 days |
| 80% | 0.96 | 0.96 days | 0.53 days |

Compare the two rows of the first table. With one specialist **inside** each team, a request takes 2.5 days. With the three together, it takes close to 1 day. Same work, same people. Together, nobody stands idle while there is a queue next door. Anyone who rejects every central team "because it becomes a queue" is ignoring the advantage of pooling capacity, the same one that [aula:little] helps to measure.

So why do so many people complain about the central team? The model assumes that the three people are interchangeable, that the request arrives complete and that nobody jumps the queue. In practice, the request comes back with questions, because the person releasing does not know the service. A day and a half of going back and forth wipes out the whole advantage.

Now read the second table, which shows the platform being built. Somebody has to stop serving in order to build. With 40% of the requests settled without help, leaving **one** person serving makes the queue grow without limit, because 2.88 requests a day reach someone who settles 2. With 60%, the slack is 0.08 requests a day, and the time is $1/0.08 = 12.5$ days, twelve times that of the central team. Only from 70% does the operation breathe.

It is the valley a platform crosses, often without having warned anyone. Two ways out appear in the sum: keep two people serving until the share without help passes 70%, or start with the most frequent request, which gets you to that share sooner. The second matches what the authors call the **thinnest viable platform**, one that offers only what is needed, with no complexity to spare [@ttconceitos].

::: limite What the queue does not see
The model uses random arrivals and durations of one specific kind, with no rush hour and no urgent requests. It serves to compare arrangements and to find the dangerous point. The 12.5 days are not a forecast for your company.
:::

# linhas
## The official text, read slowly
The model's concepts page carries nine principles and six patterns, and was read for this lesson on 26 December 2026 [@ttconceitos]. Four passages deserve attention, because it is on them that adoptions stumble.

**"It is not a method for drawing an organisation chart."** The authors say that anyone wanting to design the chart should look for other methods. The model would serve to see where work gets stuck and, with that, to design the set of teams. Whoever starts from the picture with four colours reverses the order. The text asks you to start from where things get stuck.

**"There are only four types."** The text recommends inventing no others and says that hybrids end in disaster. It brings no data for this. The sentence is the experience of consultants, and should be read as such.

**"Teams stay together."** Stability is a principle. At the same time, the boundaries are flexible and always changing. Both fit together when you keep the **group of people** and change the **subject** it looks after. Many reorganisations do the opposite: they keep the names of the subjects and shuffle the people.

**"Using only one part achieves little."** The types without the interaction modes, for instance. The sentence shields the model from a criticism, because every failure can be put down to an incomplete adoption. Keep it, and always ask what would count as a failure of a complete one.

It is also worth saying who is speaking. The same site sells courses, workshops and certification in the model [@ttconceitos]. That does not make the content false. It makes it more necessary to look for someone who has tested it without selling it. We read the first edition of the book, from 2019; the second came out in September 2025, and the official page says that it treats the platform as a **grouping** of teams [@skelton2019].

## Three yes-or-no questions produce eight answers
The challenge in the first pass classifies with three questions: does it teach for a set period? Does it offer an internal product? Does it have rare knowledge? Three yes-or-no questions have $2^3 = 8$ combinations, and the model has four names.

| How many "yes" | Combinations | What to do |
|---|---|---|
| None | 1 | Stream-aligned |
| One | 3 | Enabling, platform or complicated subsystem |
| Two | 3 | Talk: there may be two jobs in one team |
| Three | 1 | Almost certainly a team doing what nobody else wanted |

Half of the combinations have no name. The order of the questions settles the tie on paper, and settles it by decree: the same team changes type if you reverse the order. So the value of the exercise lies in the lower rows of the table. A security team that offers a tool **and** teaches other teams **and** has rare knowledge exists in many companies. Classifying it as a "platform" brings it no relief. Asking which of the three jobs it would let go does.

## Every team has a door, written down or not
Among the book's concepts there is a little-quoted one that settles a great deal without touching structure: the **team API**. The name comes from programming and covers everything others need to know in order to deal with that team, such as service level, tolerance for errors and documentation [@alves2023, p. 5].

A team without that sheet has an interface all the same. It lives in the heads of those who have known the team for years, and it is unequal: Raul's friends get in an hour what someone else waits a week for. Writing the door down is also a measure of fairness.

::: exemplo The sheet of the Releases and security team
**We look after:** releasing changes and keeping system passwords. **We do not look after:** the tests of your service. **How to use us without talking to us:** the "Release" page, with three examples. **When to talk to us:** the release failed twice, or it involves health data. **Where:** an open channel, with an answer within the same shift. **What we will change this month:** the approval template. **Who uses it today:** Booking, Tests and Billing.
:::

The field "we do not look after" is the most valuable, because that is where orphan subjects appear. If three sheets say "we do not look after the tests" and none says "we do", the clinic has found a gap before a patient did. The idea speaks to the field research quoted in [aula:conway], where people using an interface did not know whom to talk to when it failed.

## What 37 interviews show about platforms
The study on platform teams most worth citing is Brazilian. Leite, Pinto, Kon and Meirelles interviewed 37 professionals, 21 of them in teams located in Brazil, and classified the structure of each case [@leite2021, p. 4]. For each, they asked how often the organisation released, how long a change took and how quickly it recovered from a failure.

```svg alt="Circles per structure. Siloed departments, 0 of 7. Classical DevOps, 3 of 10. Cross-functional team, 1 of 7. Platform team, 4 of 4" legenda="Each circle is one interview, leaving out the nine organisations in transition. The last row is completely full, and it has four circles. It is a striking pattern and a sample too small to close the question. Data from Leite and colleagues."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="14" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">How many had high delivery performance?</text><text x="14" y="52" fill="#e6edf3" font-size="15" text-anchor="start">Siloed departments</text><circle cx="26" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="54" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="82" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="110" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="138" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="166" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="194" cy="72" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="386" y="78" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">0/7</text><text x="14" y="108" fill="#e6edf3" font-size="15" text-anchor="start">Classical DevOps</text><circle cx="26" cy="128" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="54" cy="128" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="82" cy="128" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="110" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="138" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="166" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="194" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="222" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="250" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="278" cy="128" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="386" y="134" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">3/10</text><text x="14" y="164" fill="#e6edf3" font-size="15" text-anchor="start">Cross-functional team</text><circle cx="26" cy="184" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="54" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="82" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="110" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="138" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="166" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="194" cy="184" r="10" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="386" y="190" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">1/7</text><text x="14" y="220" fill="#e6edf3" font-size="15" text-anchor="start">Platform team</text><circle cx="26" cy="240" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="54" cy="240" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="82" cy="240" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="110" cy="240" r="10" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><text x="386" y="246" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">4/4</text><circle cx="26" cy="284" r="8" fill="#34d399"/><text x="42" y="289" fill="#a9b7c6" font-size="15" text-anchor="start">high performance</text><circle cx="206" cy="284" r="8" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="222" y="289" fill="#a9b7c6" font-size="15" text-anchor="start">others</text></svg>
```

The drawing sets apart the 28 organisations with no transition under way [@leite2021, p. 10]. The four that had fully adopted the platform team were high performers. No other structure came close.

How much does that prove? There is a sum to be done and a sum to be refused. The sum: if each organisation with a platform had a chance $p$ of doing well, seeing four successes out of four is still compatible, at 95% confidence, with any $p$ above 40%. Four perfect cases do not even guarantee the toss of a coin. The refusal comes from the authors themselves: the interviews were not drawn at random, the aim was to build a classification, and discussing the sample in statistical terms would be improper [@leite2021, p. 16].

There is also a competing explanation in the data. None of the organisations with a platform team had fewer than 200 people [@leite2021, p. 12]. Whoever can dedicate a team to this already has money, people and scale. The platform may be a cause of good performance, a sign of it, or both.

A Spanish group reached a similar picture from another angle. In 31 multinational companies, López-Fernández and colleagues ordered team structures from the least to the most integrated. The more integrated, the shorter the time between deciding on a change and releasing it, with a correlation of $-0.505$. The relationship with release frequency did not pass the statistical test [@lopez2022, p. 13]. Those who computed the correlation also classified the levels, and mature companies tend to be mature in several things at once.

## The second round found the price
Leite's thesis carried the research on to 68 interviews, now asking **why** each company chose a structure and what came afterwards. It is the most useful part for anyone about to decide, and the least quoted. On the arrangement with a platform, which the thesis came to call API-mediated departments, several people reported the same things [@leitetese, p. 78].

| Recurring report | In how many interviews |
|---|---|
| It arose because infrastructure was the bottleneck of deliveries | 8 |
| Only in medium or large companies | 8 |
| It asks for investment before giving a return | 4 |
| It allows adding teams without adding infrastructure staff in step | 4 |
| Maintaining the platform is expensive, even with open-source software | 3 |
| Developers stop learning the basics of infrastructure | 3 |
| It becomes magic: people trust it too much, and blame it for errors in their own application | 3 |

The last three rows are the reverse side of the load relieved. What the team stopped carrying, it also stopped understanding. The thesis comments that the loss of knowledge may not harm the company, and does harm the **careers** of those who work there [@leitetese, p. 80]. One of the few remedies that came up more than once was to decide, on purpose, how much of the platform's inside stays in view [@leitetese, p. 78].

::: limite Counting reports is not measuring frequency
"In 3 interviews" means that three people raised the subject on their own account. It does not mean that it happens in 3 of 68 companies. In research of this kind, the number indicates that the report was repeated, not the size of the problem.
:::

## The alternatives have a price too, and it was written down
Comparing the platform only with the ideal would be unfair. The same thesis recorded what people said about the other three arrangements, and the table works as a checklist for anyone living in one of them [@leitetese, p. 76-77].

| Arrangement | When it appears | What it charges |
|---|---|---|
| Separate departments | It is the most common starting point of the changes [@leite2021, p. 13] | Developers depend on operations (5 reports), with queues and delays (4) and blame games (3) |
| Departments that collaborate | A smaller company, with enough infrastructure people to keep up with the teams (5) | Overloaded operations (5), blurred roles that cause discomfort (4), and the queue sometimes remains (3) |
| A single department | A new, small company using the cloud (10) | No defaults across teams, with repeated effort (9), higher staff costs (3), difficulty in applying house rules (4) |

The second row explains why so many companies jump from collaboration to a platform. Collaborating asks for a proportion of infrastructure people that grows along with the teams. When the company doubles and infrastructure does not, collaboration turns into overload. The platform is, among other things, a way of growing with **few** infrastructure people. Put like that, it becomes clear for whom it is a relief and for whom it is one more demand.

The research went back to the participants to find out whether they recognised themselves in the findings. Of the 75 people approached, 39 answered. Of the opinions given on each report, 65% were favourable and 15% against [@leitetese, p. 79]. That is reasonable agreement among those who spoke, not a measure of how many companies are like this.

## Team size: four studies, four answers
The model asks for small, long-lived teams. Research on size is old and discordant, and it is worth seeing why.

| Study | Sample | Result |
|---|---|---|
| Wheelan, 2009 | 329 work groups in the United States | From 3 to 8 people, more productive than those of 9 or more [@wheelan2009] |
| Stewart, 2006 | Meta-analysis of 93 studies | Project and management teams do slightly **better** with more people [@stewart2006] |
| Mao and colleagues, 2016 | 47 teams of 1 to 32 people, in an online laboratory | Larger teams produced more in total, with less effort per person [@mao2016, p. 12-14] |
| Staats and colleagues, 2012 | Experiments with blocks and 1,118 software projects | Larger teams spend more hours, and planners underestimate it [@staats2012] |

Mao's study helps to untie the knot. People in the largest teams put in about 30% less effort than those working alone. Even so, teams of 16 or more beat, in quality, the sum of the same number of isolated people, because they corrected one another's errors [@mao2016, p. 14 and 17]. The task was to mark on a map information about a disaster, which divides well, and it lasted an hour.

The answers change with the task and with the question. "Who produces most per person?" favours the small. "Who produces most in total?" favours the large, until conversation costs more than it yields. There is no magic number in these four studies. There is a better question than "how many?": **do the people in this team still know what the others are doing?**

## Keeping the team together is the best-supported advice
Among the model's principles, "keep teams together" has the firmest ground. Robert Huckman, Bradley Staats and David Upton examined 1,004 projects at a software company in India, with 11,376 people. They measured how often each pair in the team had already worked together over the previous three years. A 50% increase in that familiarity came with 19% fewer defects and 30% less deviation from budget. Familiarity predicted better than individual experience [@huckman2013, p. 28].

Faraj and Sproull had found one piece of that mechanism in 69 software teams: having specialists in the team helps little if people do not know **who knows what** and when to call on each. Coordinating knowledge was strongly related to performance, over and above its presence [@faraj2000]. That is built with time, and a reorganisation erases it.

Both studies are correlational, and a company may keep together precisely the teams that do well. Even so, the figures put a price on something that reorganisation spreadsheets treat as free. Before moving anyone in order to assemble the four types, count how many experienced pairs will be broken up.

## When the team cannot be kept, a scaffold helps
The advice to keep people together has a serious rival, and it comes from medicine. An emergency department works day and night, with overlapping shifts. There, a stable team is impossible.

Melissa Valentine and Amy Edmondson studied the redesign of an emergency department in the United States. Before it, any member of the nursing staff could work with any doctor, and nobody answered for the progress of each patient. Afterwards, the space was divided into four pods. Each pod had a fixed set of **roles**: one senior doctor, one or two residents and three nurses. People were assigned at random to a pod at the start of the shift, and the pod answered for its own queue [@valentine2015; @hbsandaime].

The authors call this a **team scaffold**: the structure stays, and people pass through it. The time patients spent there fell by 40% [@hbsandaime]. Within five hours, a pod could change all its people and go on working as a team.

The cautions about the number come from the researcher herself. The hospital was doing worse than its peers before the redesign, so it had more to gain. In four other hospitals, the result was smaller, and one of them had created the pods **without** giving them responsibility for the queue. A new effect appeared as well: rivalry between pods, in which nobody helped a neighbour in difficulty [@hbsandaime].

Put this together with the familiarity measured at the Indian company and a finer rule than "keep teams together" appears. If you can keep the people, keep them. If you cannot, because of shifts, contracts or frequent departures, keep **roles, boundary and responsibility**. What does not work is changing the people and the responsibility at the same time, and that is the risk of a reorganisation decided on the chart alone.

There is even an argument against long stability. Biazzi observes that a group kept for a long time tends to crystallise its relationships, at the expense of the task and of adaptation [@biazzi1994, p. 33]. None of the studies cited here says what the right length is.

## Autonomy helps, with an "it depends" in every study
The promise of the stream-aligned team is to decide on its own. Stewart's meta-analysis associates more autonomy with better performance, with an effect that varies with the type of work [@stewart2006]. A systematic review of self-managing teams, by Magpili and Pazos, records inconsistent results and looks for the conditions in which they work [@magpili2017].

It is worth looking closely at what "autonomous" means in a large company. Moe, Šmite, Paasivaara and Lassenius examined two telecommunications software projects, using Richard Hackman's classification, which separates who carries out the work, who monitors it, who designs the team and who sets the direction. The teams were autonomous **in part**. In both cases, the need for alignment limited the choices. In one, managers defined compulsory processes, checklists and meetings. In the other, a community of all the teams and specialists, without managers, took the shared decisions [@moe2021, abstract and section 4].

The Spanish group found the same limit from another side. Among the 31 companies, few had teams able to release without asking anyone's leave. The common case was a team that looked after almost everything and depended on an outside approval, from the business area, quality or security, to go into production [@lopez2022, p. 7]. "Stream-aligned" describes a destination. The starting point tends to be a team that does 90% of the journey and waits at the door.

Between the two telecommunications projects, the difference lay not in how much each team could decide alone, but in **who took part** in the decisions nobody can take alone. Team Topologies says a lot about the first question. The second belongs to the decision forum, in [aula:board].

A Brazilian finding shows how the measure changes the conclusion. Ingrid Lagatta, at the University of Brasília, heard 220 people from teams in four organisations, three of them public. She looked for what predicted the team's performance, as rated by the people themselves. The quality of **communication** accounted for 13.4% of the variation, and the design of the work for 6.6%. Autonomy, measured on its own, had no significant relationship. Support from colleagues and feedback on the work did [@lagatta2020, p. x and 74].

The study captures a single moment, with the same people answering both questions, and not all of them work with software. Even so, it belongs as a notice on the door of the room where autonomy is designed: taking dependencies off a team without giving it support and feedback may leave it **alone**, which is another thing.

## Measuring load without inventing a thermometer
If load justifies the design, how do you measure it? Funke and colleagues reviewed measures of **team** workload and found the usual problem: most of the time, an individual questionnaire is used and the mean is taken, on the assumption that it holds for the group. Research suggests that this shortcut misses what weighs on the team as a team [@funke2011].

::: exemplo The mean hides the person
Two teams of four answer, from 0 to 10, how demanding the work is. Team A: 6, 6, 6, 6. Team B: 2, 3, 9, 10. The mean is 6 in both. In team B, two people are near the limit, and one of them is the only one who knows how to release. Neither of the two numbers, 6 and 6, warns you. The data are invented.
:::

Helgesson offers a more modest and more useful alternative: instead of a number, a list of **places** the load comes from. From three studies with developers, he proposes eight [@helgesson2021, p. 18]: the task itself, the environment, information, tools, communication, structure, interruptions and time, that is, reconstructing what happened before.

On interruptions there is a curious experiment. Gloria Mark and colleagues had 48 people answer messages in a simulated office, with and without interruptions. Those interrupted finished the task **faster**, leaving out the time of the interruption, and with no more errors. The price showed up elsewhere: more stress, frustration, effort and time pressure [@mark2008, p. 1 and 3]. It was a task of about twenty minutes, mostly with students, in a laboratory.

Think of what that does to your indicators. A heavily interrupted team may **deliver on time** and wear itself out. Throughput gives no warning. Whoever wants to know about load has to ask about it.

Notice that only the first is the "subject" the clinic counted. A platform acts on tools and information. If the load on Tests comes from interruptions by reception, the platform may be perfect and the team will remain exhausted. The list changes the first question from "how many subjects do you have?" to "**where does the weight come from?**".

# quebre
## The 2024 paradox: more productive people, slower deliveries
The 2024 DORA report is the largest recent source on internal platforms, and its chapter on the subject is honest about what it did not understand [@dora2024, p. 49-55].

```svg alt="Bars from a central line. To the right: individual productivity, plus 8 per cent; team performance, plus 10; company performance, plus 6. To the left: throughput, minus 8; stability, minus 14" legenda="To the right, what people reported as better. To the left, what got worse. People feel more productive, and fewer changes go out, with more failures. Data from the 2024 DORA report, which is an opinion survey."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="14" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">With a platform, against without</text><path d="M258 38V252" stroke="#a9b7c6" stroke-width="2"/><rect x="258.0" y="46" width="57.6" height="28" rx="4" fill="#34d399"/><text x="323.6" y="66" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">+8%</text><text x="14" y="66" fill="#a9b7c6" font-size="15" text-anchor="start">individual productivity</text><rect x="258.0" y="88" width="72.0" height="28" rx="4" fill="#34d399"/><text x="338.0" y="108" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">+10%</text><text x="14" y="108" fill="#a9b7c6" font-size="15" text-anchor="start">team performance</text><rect x="258.0" y="130" width="43.2" height="28" rx="4" fill="#34d399"/><text x="309.2" y="150" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">+6%</text><text x="14" y="150" fill="#a9b7c6" font-size="15" text-anchor="start">company performance</text><rect x="200.4" y="172" width="57.6" height="28" rx="4" fill="#fb8b8b"/><text x="192.4" y="192" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">−8%</text><text x="268" y="192" fill="#a9b7c6" font-size="15" text-anchor="start">throughput</text><rect x="157.2" y="214" width="100.8" height="28" rx="4" fill="#fb8b8b"/><text x="149.2" y="234" fill="#e6edf3" font-size="15" text-anchor="end" font-weight="700">−14%</text><text x="268" y="234" fill="#a9b7c6" font-size="15" text-anchor="start">stability</text></svg>
```

What else it says, and what is hardly ever quoted:

- **89%** of people said they use an internal platform, under a definition the report calls quite broad. So 89% are being compared with the remaining 11%, who may differ in many ways [@dora2024, p. 50].
- Those able to do the work **without depending on a support team** reported 5% more productivity [@dora2024, p. 51].
- A team dedicated to the platform hardly moved individual productivity, and came with 6% more in that of the team [@dora2024, p. 52].
- Being **obliged** to use only the platform, from start to finish, came with 6% less throughput [@dora2024, p. 53].
- The performance gain appears at the start, falls and recovers over the years [@dora2024, p. 51].

The report raises three hypotheses for the fall in stability. The platform gives people the confidence to take more risks. The platform does not guarantee the quality of what passes through it. Or the order is reversed: teams already suffering from instability and burnout build platforms to try to get out of it [@dora2024, p. 54]. The third is the most uncomfortable, because in it the platform is a symptom.

::: limite What kind of evidence this is
It is a questionnaire survey, answered by those who chose to take part. "Productivity" is the person's perception. The authors use techniques for reasoning about cause, and none of them turns a snapshot into an experiment. Use the figures as a sign that **feeling better and delivering better may come apart**, and measure both.
:::

## When the author of the model is the witness
A group from the University of São Paulo and the Technical University of Madrid did something rare: it turned a theory about team structures into testable hypotheses. There were 34. It tested 14, and reports 11 fully supported and 3 in part [@alves2023, p. 1 and 20-22].

Look at where the test data came from. They were four chapters of the book *Team Topologies* and an interview with one of its authors, Manuel Pais, who also signs the article [@alves2023, p. 1 and 13-14]. The hypothesis "platforms reduce the cognitive load of those who use them" was given as fully supported because the book says so [@alves2023, p. 17].

There was some care: whoever prepared the interview did not know the hypotheses [@alves2023, p. 20]. What the study shows, even so, is that two theories **agree** with each other. That is a legitimate result, and the limitations are written down. It does not show that the claim describes the world. If someone quotes "validated by researchers at the University of São Paulo", ask for the methods section. In this search we did not find a study comparing companies that adopted the model with similar companies that did not.

## A Brazilian case told by those who led it
The Brazilian fintech Creditas appears on the model's website as a success story, in an account by two of the leaders who conducted the change [@ttcreditas]. It is publicity and information at once. Read with care, it teaches more than it promises.

At the start, an area with several teams spent a year without putting a new product into use. Conversations and a short questionnaire pointed to two sources of weight: a purpose that kept changing, and teams that had to settle matters with each other at every step, because of tightly connected systems.

Three decisions stand out.

1. **They measured the leadership's load before touching the teams.** They found that the confusion came down from above. That ruled out solutions such as reorganising everything or laying people off.
2. **When the teams were given autonomy, the load went up.** Unclear roles and new tasks weighed on them. Two enabling teams were created, one for the way of planning and another to teach mobile development, starting with the teams most open to change.
3. **The platform came last.** Only when the teams began to deliver did the real bottleneck appear: old services that everyone altered and nobody looked after. And the platform, at first, also **increased** the load.

The text reports a product launched within a quarter, a fall in customer problems two months after the platform and weekly deliveries. It does not give the figures, nor what else changed in the period, nor what went wrong. Those telling it led the change, and those publishing it sell the model.

The lesson that survives those discounts goes against the interest of the tellers: **relieving a team weighs more before it weighs less**. Set aside some slack for the middle of the journey.

## The main product swallows the platform
Yaser Ghanam and colleagues spent time inside a medium-sized Scandinavian company that had decided to build software platforms for several products. They did 16 interviews across eight teams, three of them platform teams [@ghanam2012, p. 1]. The article is from 2012, before the fashion, and lists what is being rediscovered today.

The platform creates dependencies that did not exist without it: among the teams that build it, between them and the product teams, and between the areas of the company [@ghanam2012, p. 5]. Since there was no time to build first and use later, it was born together with one product, the one that earned most. The priorities became that product's. The others were left without attention, and some teams began to make their own components [@ghanam2012, p. 5].

The reasons for not using the platform were sensible, seen from each area: its own targets, its own deadline, fear of exposing its plans to the whole company. A central decision body did not solve it, because the areas treated the matter as internal [@ghanam2012, p. 6-7]. And there was the human cost of closing down what already existed. One person summed up the difficulty of telling a group that the system it had built over five years would be discontinued [@ghanam2012, p. 6].

Bring this to the clinic. If Booking generates the revenue, the platform will serve Booking. Tests, the most loaded team, will be the last to be served. The defence is a rule written beforehand: what share of the platform's time goes to those who are not the largest customer, and who may change it.

## A compulsory platform is a monopoly
Economics has a name for the supplier a customer cannot replace. A monopolist need not mean harm in order to get worse: it lacks the signal that losing a customer would give. The 100% adoption of the first pass is exactly that. Whoever measures their own quality by compulsory use never receives bad news.

There is an opposite way out. Leite's thesis records a very large company that let the teams choose their own solutions, an internal "free market", and treated that as a strategy for innovation [@leitetese, p. 80]. The price appears in other interviews of the same research: repeated effort and expensive maintenance [@leitetese, p. 77].

Between the two there are intermediate arrangements, which this lesson proposes as working hypotheses.

- **A standard road with an exit.** Using it is the most convenient option, leaving is allowed, and whoever leaves takes on the support. The DORA report recommends something similar, and admits that it adds complexity [@dora2024, p. 55].
- **Compulsion only where the risk is shared.** Identity, access logs and the handling of personal data may be compulsory. The testing tool, no.
- **The reason for leaving on record.** Each exit becomes information for the platform, and not an offence.

## Buying is a type of team too
Before creating a platform, a company has three paths: each team does it, one team does it for everyone, or someone from outside does it. Economics has studied that choice for decades with the idea of **transaction cost**, the price of agreeing, checking and correcting a deal. Carliss Baldwin brought it closer to engineering: that cost is low at the boundary of a well-defined module and high in the middle of it [@colfer2016, p. 12].

Translate it for the clinic. Hosting a server has a clear boundary: you ask, you receive, you measure. Buying it outside costs little conversation. Releasing changes touches tests, timetables and house rules, and each case needs settling. There a team inside has the advantage. Security splits in two: the tool is bought, and the decision about what is acceptable stays.

This offers a test for each item of the platform: **can you write on one page what is being asked for and how it is checked?** If you can, ask for a price on the market. If you cannot, the boundary is not ripe yet, and buying will turn every doubt into a contract amendment. Notice that the same question decides whether the item can already be offered to the teams **without help**. An internal platform is a supplier, and obeys the same rule.

The cost of leaving also enters the sum. Leite records that several people mentioned high spending on public cloud among the consequences of the arrangement with a platform [@leitetese, p. 78]. When the platform wraps a single supplier, it may hide from the teams both the bill and the dependency. The full comparison of costs is the subject of [aula:tco].

## The team that became "enabling" on a Tuesday
For eleven years, the door of the room has said *Quality*. There are four people, led by Ondina. Nothing goes live at the Vale Azul clinic without their signature. In 2019, they stopped a version that swapped the side of the body on a report.

On Tuesday, a chart in four colours appeared in the general channel. Quality is in yellow: *enabling team, with an exit date*. It will teach the three teams to test, and will stop approving. Nobody lost a job or a salary. Ondina wrote one line to Helena, the director: "I read in the channel that I teach now."

The design is good. The approval held up 60 versions a month to stop one or two, and the teams never learned to find their own mistakes. **The chart got the function right and treated a demotion as if it were a caption.** Whoever used to sign and no longer signs has lost something, even if the badge says the same.

### Two studies on what is lost and what is chosen
Jennifer Carson Marr and Stefan Thau asked who does worse after losing position. Among professional baseball players, performance fell in those who had **high status** before the loss, and not in those of low status. A group experiment found the same. In another, when high-status people could reaffirm something they valued in themselves, the quality came back [@marr2014]. The authors' reading is that the loss threatens a person's idea of who they are.

Adam Grant, Justin Berg and Daniel Cable studied job titles. In a health system, people who **created their own title**, one that said what they in particular bring, reported less emotional exhaustion five weeks later. In the two comparison groups, that didn't happen [@grant2014].

We read the abstracts. Baseball isn't a test room, and a title doesn't pay for the loss of a power. Both papers point to a care that the four-colour chart lacks: a team's name is a tool for whoever draws it, and part of themselves for the people inside.

### What each person is defending
Helena needs versions out faster by September, and is afraid that consulting will turn into a veto. Omar, from Tests, likes Ondina and is tired of waiting for her. Jussara, from Appointments, remembers 2019 and sleeps better with the signature. Raul, from the platform, thinks automatic testing solves almost everything, and the "almost" belongs to Ondina. She herself knows that on Fridays she stamps things without reading them, and has never told anybody.

You, in the principal's place, have a conversation booked with her at four. There are three ways into the room:

**Persuade.** Explain cognitive load and the bottleneck. Ondina will agree with everything and do the minimum.

**Retreat.** Give the approval back "for now". Tests goes on waiting, and the next design will be born with nobody believing in it.

**Talk about what stays.** This was the one chosen, and it began with an apology: "You should have heard it from me, on Monday. The general approval is ending, and that is not under discussion. I want to discuss three things: what only you can see, what remains your decision and what you want to be called."

Three answers came out. The team keeps the decision on versions that change what appears on a report, about four a month. Teaching starts with Tests, with a date. And the name won't be "enabling". They chose *Second Look*.

**The price.** Versions that touch reports still have a queue, and Omar complained the same afternoon. The new name doesn't fit the four types, and people who know the book will correct it. One of the four asked to move to the platform, because she likes testing and doesn't like teaching. Helena had to defend the exception before the other teams, who wanted one too.

::: exercicio Tell somebody that their role has changed
A team that used to approve will now advise. Write the opening of the conversation with the person who leads it, in up to six sentences. Say what ends, what stays and what is open. Then write the two-line announcement for the other teams.
:::
::: solucao
The opening: "I've come before the announcement because it changes your work. From May, contracts below 50 thousand no longer need your team's signature. That is decided, and it is a loss, I know. The final word on contracts with patient data is still yours. How you want to teach the other teams, and under what name, is open. What am I not seeing?" The announcement: "Contracts below 50 thousand are now decided in each team. Tereza's group, which stopped the irregular contract in 2022, teaches how to read clauses and decides on those involving patient data."

**Marking, from 0 to 5.** The person hears it before the group does (1). What ends is said without decoration and without pretending it is open (1). The loss is recognised as a loss (1). The team keeps at least one real decision (1). The announcement says what the group is good at, with a fact (1).
:::

**One step up.** A principal looks, in every design of teams, for the missing column: what power each person had on Monday and will not have on Tuesday. Helena, as director, needs to remember a story that is hers. After 2019, she was the one who ordered everything to go through Ondina, and praised her for eight years for each version stopped. The bottleneck that the chart corrected was built with that praise. Saying so aloud, in the meeting where the rule changes, costs a minute and gives Ondina back the part of the story that isn't her failing.

## Who loses their chair
The diagrams show teams. A change of teams also touches managers. In Leite's thesis, one of the reasons for preferring the platform to spreading specialists across the teams is that it **does not threaten** whoever heads infrastructure: the department stays standing. Spreading the people would make someone lose their position, and that appeared as a brake on more radical changes [@leitetese, p. 78 and 80-81].

Read this without cynicism. The reason may be political and the choice may be good. The problem is not saying so. If the platform was chosen because it was the possible change, record it that way, and the company will know how to revisit the decision when the obstacle disappears. If it is presented as the only technical option, nobody will ask again.

The study of 37 interviews also caught organisations midway. Nine were changing structure, most of them leaving siloed departments, and none was **leaving** the platform team [@leite2021, p. 13]. It may be a sign that the arrangement satisfies. It may be early: the platforms were new, and an arrangement that takes a lot of work to set up is slow to be taken down. One person said that the old world still lived alongside the new, and that there were people against it on both sides: in operations, those who did not want to give power to developers; in development, those who did not want to receive it [@leite2021, p. 13].

## When the other two types age badly
The platform's risks are well known. Its neighbours' are less discussed, and the list below is this lesson's own observation, resting on one finding: in the field, enabling teams did not come with an end date [@leitetese, p. 63].

**The enabling team that does not leave.** Teaching brings prestige, and leaving takes effort. Before long it reviews everything, and the team it taught waits for approval. It has become a gate. The sign is the diary: if the same team has been in it for six months, the teaching has finished or never began. The book has a neighbouring case, a transition that stretched: a financial data company expected twelve months for two transition teams to become an enabling one, and the move took three years longer [@skelton2019, ch. 8].

**The complicated subsystem that protects itself.** Some subjects are rare indeed, like the radiation dose. Others were made rare by a lack of documentation. The name gives an elegant excuse for never explaining anything. The test is to ask what another person would need to study, and for how long. "Two years of medical physics" is convincing. "Nobody but Edu touches that" describes a risk, not a speciality.

**The stream-aligned team that carries the rest.** When the other three types have well-defended boundaries, whatever belongs to nobody falls on those who serve the public. It is the hardest case to see, because the picture looks so neat.

## Load can also become a weapon
Giving overload a name helps those who had kept quiet. The same name has other uses.

- **To refuse without conversation.** "That does not fit our load" closes the matter if nobody may ask what is taking up the space.
- **To blame.** A team that "cannot cope" with three subjects comes to be seen as weak, when the three may be badly divided.
- **To watch.** A weekly questionnaire with the person's name on it, read by the manager, stops measuring load. It starts measuring fear. The care this kind of data needs is in [aula:metricaspessoas].

In Brazil there is a legal line nearby as well. Since 26 May 2026, Regulatory Standard No. 1 (NR-1), on health and safety at work, has included work-related psychosocial risk factors in occupational risk management, with the participation and consultation of workers [@nr1, items 1.5.3.1.4 and 1.5.3.3]. The guidance from the Ministry of Labour clarifies two points that serve this lesson. The target is the conditions and the **organisation of work**, not a clinical examination of each person. And a questionnaire applied on its own is not enough as evidence of management [@nr1perguntas, p. 2, 4 and 6].

A team load sheet is not an occupational risk assessment, and does not replace one. The two look at neighbouring places. If the conversation reveals distress or illness, it is no longer about architecture: turn to the occupational health and safety area and to legal advice.

## A model for large companies, used by small ones
Go back to the sum and the interviews. In the model with hours, the platform pays from the third team. In the count of subjects, from the fourth. In the field study, no company with a platform team had fewer than 200 people [@leite2021, p. 12]. And in the thesis, the most cited cause for having a single department was being a new, small company, focused on the business and using cloud services [@leitetese, p. 77].

A company with two teams that draws four types has created more boundaries than it had. For it, the platform's part is usually played by a **bought service**, the enabling part by someone who visits, and the complicated subsystem's by a well-chosen library. The roles remain useful. The teams, not necessarily. The book itself suggests six to nine stream-aligned teams for each team of another type. It says this is what successful companies report, without naming the source [@skelton2019, ch. 5]. Taken literally, the ratio only allows the first supporting team from the seventh team onwards.

# agora
## Exercises, from the notebook to the examining board
::: exercicio Warm-up: the complete sum
Four teams repeat three subjects: releases, security and event logging. Each team also has two subjects of its own. A platform now offers all three. Count the four teams' subjects before and after. Then include the platform team and say whether the total fell.
:::

::: solucao It falls, by one
Before, each team has $2 + 3 = 5$ subjects, and the four add up to 20. Afterwards, each is left with $2 + 1 = 3$, and the four add up to 12.

The platform team carries 3 subjects and 4 internal customers: 7. The total is $12 + 7 = 19$. It fell by one. The rule confirms it: $(4-1)(3-2) = 3$, greater than 2. With the same three subjects and three teams, it would be a draw.
:::

::: exercicio Platform or teaching
Of the five teams at a credit cooperative, four release on their own within minutes. The fifth, Investments, raises a ticket for every release. Management wants to "improve the platform". What evidence would you ask for, and what would you recommend in each case?
:::

::: solucao The same complaint, two remedies
Ask for the exact point at which Investments stops. If it is a step the others also find confusing, although they manage to get past it, the platform has a defect hidden by the four teams' experience. Repair it. If it is something only Investments does not know, an enabling team spends two or three weeks with them and leaves.

There is a third case. Investments may have a requirement of its own, such as a regulatory approval the platform does not foresee. Then the remedy is an exit from the standard road, with the reason on record. Improving the platform for four teams that already manage would spend the effort where nothing hurts.
:::

::: exercicio Fixing people or fixing roles
A health call centre has 24 technology people on call, with rotas that change every week. Management wants four stream-aligned teams with fixed members. The union points out that the rotas were negotiated and cannot change now. Propose an arrangement, say which study supports it and where the support is weak.
:::

::: solucao The scaffold in place of the fixed team
Four fronts with a name, a boundary and a queue of their own. On each shift, each front receives the same **roles**, for example one person who knows the service, one from operations and one in support. The people change with the rota. The front answers for the whole queue, and the handover between shifts follows a written script.

The support comes from the emergency department studied by Valentine and Edmondson [@valentine2015]. It is weak at three points: it was a hospital doing badly beforehand, the work was done in person and the cases lasted hours. A change to a system lasts weeks and crosses many shifts. So it is worth keeping at least one person fixed per front, if the rota allows, to hold the memory of the long cases.

Expect rivalry between fronts: agree beforehand when one helps another. And do not use the arrangement to get round the negotiation of the rota.
:::

::: exercicio Taking a number apart
An internal report says: "after the platform, the teams' mean load fell from 7.2 to 6.1". The questionnaire was answered by 34 of 60 people before, and by 41 after. List at least four questions that need an answer before the number is used.
:::

::: solucao Six possible questions
Who did not answer, and why? The most overloaded people may have skipped it. Are they the same people in both rounds? What happened to the **distribution**: is anyone still at 10? What else changed in the period, such as a large delivery that ended? Did the answer carry a name, and who read it? Did the question ask about effort, quantity or stress?

A seventh, deeper one: where did the load leave from and where did it go? If the platform team did not answer, the number measures only the part that improved.
:::

::: exercicio Rewriting a justification
"We are going to create a platform team because Team Topologies recommends it and research proves that companies with a platform perform highly." Rewrite it in up to five sentences you would defend in front of someone who has read the studies.
:::

::: solucao A defensible version
"Three of our teams together spend about 600 hours a month on releases and security. We want a team of three people to offer both ready to use, starting with releases, the most frequent request. In a study with 37 interviews, the four organisations that had adopted this structure did well, and all were larger than we are [@leite2021]. A 2024 survey associated platforms with more perceived productivity and less stability [@dora2024], so we will track failures from the first week. If in six months fewer than 70% of the releases go out without help, we stop and review."

The new version says where the pain comes from, how large it is, what the evidence shows **and** what it does not, and when to give up.
:::

::: exercicio Qualifying question: Serra Clara hospital
Serra Clara hospital, fictional, has 74 people in technology. There are six stream-aligned teams: Inpatients, Outpatients, Laboratory, Pharmacy, Billing and the Patient portal. There is also an Infrastructure team of 9 people and a Security team of 4.

Survey of one quarter:

- The six teams raised 310 requests to Infrastructure. The median wait was 4 days. Of these, 190 were of the same type: creating or altering a test environment.
- Laboratory raised only 12 requests. It keeps its own environments, made by one person, Noemi.
- In the conversation about load, four teams named "interruptions from the clinical area" as the greatest weight. Two named "environments".
- Pharmacy calculates doses with a 15-year-old program. Two people understand it. In twelve months it had 3 changes and no failure.
- Security reviews every release. The median wait is 3 days. In one quarter, the review stopped 4 of 260 releases.
- An internal survey gave "satisfaction with Infrastructure" a score of 8.

Management wants to adopt Team Topologies: turn Infrastructure into a platform, Security into an enabling team and create a complicated subsystem team for the doses. Write an opinion of up to two pages: what to do first, what not to do now, on what evidence, what would change your position and how to measure.
:::

::: solucao One possible opinion and how to mark others
**What the facts say.** There is a clear and concentrated pain: 190 of the 310 requests, 61%, are of a single type. It is the best candidate for going without help. At the same time, four of the six teams name another origin for the load, interruptions from the clinical area, and none of the three proposed measures touches that. The score of 8 does not contradict the 4-day wait: it measures goodwill, and may measure gratitude for a favour.

**Do first.** Make the test environment something you create without a request. Two people from Infrastructure build it, with Laboratory and Inpatients as first users, and seven go on serving. By the logic of the queue, taking too many people off service would make the wait explode before any improvement. Bringing Noemi into the design makes use of someone who has already solved the problem, and lowers the risk of the knowledge sitting in one person. That requires her agreement and her team's.

**Do in parallel.** A short investigation of the interruptions, with the four teams and the clinical area. Perhaps what is missing is a triage channel, and not a change of structure.

**Security.** Stopping 4 of 260 is 1.5%. If the four were serious, the review is worth it; if they were formalities, it costs 256 releases 3 days with no return. Read the four before deciding. Replacing review with teaching makes sense for low-risk changes, with written criteria, and keeps the review for health data.

**Do not do now.** The team for the doses. The program changes three times a year and does not fail. The risk is the dependence on two people, and the remedy is to document, test and train a third. Creating a team would give the risk a name without reducing it.

**Other defensible positions.** Starting with the Security review, if the four stopped releases were formalities, because it hits **every** release. Or starting with the interruptions, which hit more teams, if the investigation shows a simple cause.

**What would change the position.** Finding that the 190 requests come from two teams. Finding that the doses face a regulatory change next year, which would justify strengthening the group now.

**How to measure.** Share of environments created without help, wait for the **remaining** requests, failures in releases and a new conversation about load in three months. Laboratory, which hardly uses Infrastructure, serves as a comparison.

**Suggested marking, out of 10.** Found the concentration of the 190 requests (1). Noticed that the most cited load is not touched by the proposal (2). Was suspicious of the score of 8 (1). Dealt with the Security review through the rate of 4 in 260 and asked for the content of the four (2). Told the risk of a key person from the need for a team (1). Planned service during construction (1). Defined measures with a comparison and a trigger for change (2). Answers that classify the eight teams into the four types and stop there stay below 3, however correct the labels.
:::

## A small piece of research you can do
**Question.** When a subject leaves a team for a platform, where does the load go?

**Method.** Before and after **one** platform service comes in, talk for half an hour with each user team and with the platform team. Use Helgesson's eight places as a script: task, environment, information, tools, communication, structure, interruption and time [@helgesson2021, p. 18]. For each, ask for an example from the last week. Count requests for help and failures in releases too.

**Data.** From three to six teams, in two rounds eight weeks apart. Record by team, with no person's name. Say beforehand who will read it and what for, and make it clear that taking part is optional.

**Analysis.** A table with the eight places in the rows and the teams in the columns, marking up, down or the same, with the example beside it. A second person classifies the same examples without seeing your marks.

**Threats to validity.** Whoever built the platform should not interview those who use it. Other changes happen in eight weeks. People remember better what happened yesterday. And a few teams allow you to describe, not to generalise.

**Why it is worth doing.** The studies we read ask whether the platform helps. Hardly any follows the load of **those who build it**. Even one well-described case would add something.

# lembrar
## What is firm and what still wobbles
| Claim | Status |
|---|---|
| Counting subjects, the total falls only if $(n-1)(k-2) > 2$ | Proved, within the lesson's model |
| Teams that have worked together before make fewer errors | Measured in 1,004 projects of one company [@huckman2013] |
| Planners underestimate the cost of a larger team | Measured in the laboratory and in 1,118 projects [@staats2012] |
| A platform comes with high performance | 4 of 4 organisations in one qualitative study [@leite2021]; opposite signs in a large survey [@dora2024] |
| A group's memory is larger than one person's, with a cost of conversation | Theory supported by studies of learning [@kirschner2018]; application to work still open |
| The four types cover everything and hybrids go wrong | Opinion of the model's authors [@ttconceitos] |
| Adopting the model improves the company's results | Accounts by those who adopted it; we found no comparison with those who did not |

## Open questions and how to attack them
::: aberto How do you measure a team's load, and not the mean of its people?
Funke and colleagues conclude that the concept and the measurement of team workload have not matured along with interest in the subject [@funke2011]. The article is from 2011, and this lesson's search did not find a validated instrument for software teams.

**Method:** compare, in the same teams, the individual mean, the question put to the team together and signs from the work, such as interruptions and restarts. See which one anticipates failure or delay. **Threat:** the question put to the group also measures who has the courage to speak.
:::

::: aberto Why did stability fall with platforms?
The DORA report leaves three explanations on the table: more daring, quality not guaranteed or reversed cause [@dora2024, p. 54].

**Method:** follow organisations **before** and after adoption, with release records instead of memory. If instability was already high beforehand, the third hypothesis gains strength. **Threat:** adoption is gradual, and the starting date is hard to fix.
:::

::: aberto How long should a team last?
Familiarity helped in software projects [@huckman2013]. The scaffold with people changing every shift worked too, in a hospital [@valentine2015]. Very old groups may close in on themselves [@biazzi1994, p. 33]. What is missing is under which conditions each effect prevails.

**Method:** in a company with allocation records, relate time together, type of task and defects, looking for a curve rather than a straight line. **Threat:** teams that do badly are broken up early, and the old ones are the survivors.
:::

::: aberto What does a person lose when the platform hides things?
Leite's interviews record the loss of knowledge about infrastructure and the idea that the platform is magic [@leitetese, p. 78]. We still need to know when that becomes a problem at work and in a career.

**Method:** give people from companies with more and less transparent platforms the same failure to investigate, and observe where they stop. **Threat:** those who choose to work in each company are already different.
:::

::: aberto Does artificial intelligence relieve the load or move it elsewhere?
An assistant may answer questions that used to go to the platform team. It may also add a subject: checking what it wrote. The question is the lesson's own, and we have not investigated it in the literature. A workable start is to repeat the small piece of research in the previous section, replacing the platform with the assistant.
:::

## A sheet to use on Monday
Set aside an hour with **one** team. The team does the filling in. Whoever facilitates listens and does not classify.

```svg alt="A sheet with five numbered fields: what the public notices, what is repeated in other teams, what only one person knows, what interrupts us and what we will let go" legenda="One sheet per team, filled in by the team itself. The first four fields are the conversation. The fifth is the decision: without it, the sheet becomes one more subject."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="14" y="12" width="372" height="258" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="14" y="12" width="372" height="34" rx="10" fill="#1b2f4a"/><text x="200" y="35" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">Team load map</text><circle cx="38" cy="69" r="12" fill="#6aaeff"/><text x="38" y="74" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><text x="60" y="68" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">What the public notices</text><text x="60" y="86" fill="#a9b7c6" font-size="15" text-anchor="start">subjects that always stay with us</text><circle cx="38" cy="111" r="12" fill="#facc15"/><text x="38" y="116" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">2</text><text x="60" y="110" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">What is repeated in other teams</text><text x="60" y="128" fill="#a9b7c6" font-size="15" text-anchor="start">candidate for a platform or service</text><circle cx="38" cy="153" r="12" fill="#34d399"/><text x="38" y="158" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">3</text><text x="60" y="152" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">What only one person knows</text><text x="60" y="170" fill="#a9b7c6" font-size="15" text-anchor="start">candidate for teaching, with a date</text><circle cx="38" cy="195" r="12" fill="#c084fc"/><text x="38" y="200" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">4</text><text x="60" y="194" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">What interrupts us</text><text x="60" y="212" fill="#a9b7c6" font-size="15" text-anchor="start">requests, alerts, waits this month</text><circle cx="38" cy="237" r="12" fill="#fb8b8b"/><text x="38" y="242" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">5</text><text x="60" y="236" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">What we will let go</text><text x="60" y="254" fill="#a9b7c6" font-size="15" text-anchor="start">one subject, who takes it and when</text></svg>
```

::: exemplo The Tests team's sheet, at the fictional clinic
**What the public notices:** the report on time and a legible image. **What is repeated in other teams:** servers, security and releases. **What only one person knows:** the connection to the imaging machine, which only Raul understands. **What interrupts us:** reception, about ten times a day, asking whether the report is out. **What we will let go:** reception's question. Booking will show the status of the report on screen, by 15 March.
:::

The Tests team's sheet did not ask for a platform. It asked for one line on a screen. The platform is still a good idea, because of field 2, and the quickest relief was in field 4. That is what the sheet is for: so that the answer does not come before the question.

## Choosing the relief, one subject at a time
For each subject on the sheet, and not for each team, ask the questions in the table.

| If the subject... | Likely relief | The question that knocks it down |
|---|---|---|
| Is repeated in several teams and changes little | A platform, or a bought service | Does learning to use it cost less than doing it? |
| Is missing in one team and the others already master it | An enabling team, with a leaving date | What will the team do on its own the next day? |
| Demands years of study | A complicated subsystem | Is it really rare or only badly documented? |
| Is what the public notices | It stays where it is | Does the team have the slack to look after it well? |
| Serves nobody | Stop doing it | Who would miss it, and when? |

The last row is the cheapest and the most forgotten. No design of teams beats work that has ceased to exist.

**When not to use it.** If the company has one or two teams, talk about subjects and forget the types. If the load comes from targets that change every week, the problem lies with management, as Creditas found when it measured its own leadership [@ttcreditas]. And if the reorganisation has already been decided for cost reasons, do not dress it in this vocabulary: people notice, and the word "load" loses its usefulness for years.

## What would make this lesson change its mind
The lesson recommends starting from the load on those who serve the public, with a small, optional platform where there is repetition. It would change if a study with a comparison group showed that standardising by obligation yields more than relieving by choice. It would also change if measures of team load, once validated, bore no relationship to delivery or to well-being. For now, what there is amounts to a good question with a new name, a few serious qualitative studies and many confident people.
