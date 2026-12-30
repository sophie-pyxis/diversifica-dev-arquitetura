# ideia
## The project autopsy became a rehearsal for next week
Cora's meeting has a darker ancestor. Before agile methods, software teams met at the **end** of a project to understand what had happened. The name said it all: *postmortem*, an examination after death. Lehtinen, Itkonen and Lassenius recall this origin and point to the difference agile methods made: the conversation moved into the development period and became continuous [@lehtinen2017, p. 2410-2411].

A change of calendar changes what the meeting is. Whoever examines a finished project learns for a future one, with other people and another problem. Whoever examines the last two weeks can change the next two, with the same team and the same work. The examination becomes a **rehearsal**: there is an afterwards close at hand, similar enough to compare.

Three texts mark the way. In 2000, Norman Kerth published the first collection of retrospective activities. In 2006, Esther Derby and Diana Larsen proposed a five-phase agenda: set the stage, gather data, generate insights, decide what to do and close [@matthies2020, p. 2]. Notice the order. Data comes before ideas, and the decision is a phase of its own, with time set aside. The three-column boards most common today kept the ideas and lost both ends.

The third text is the Scrum guide. The 2017 edition required the sprint plan to contain at least one high-priority improvement from the previous retrospective [@revisoes2020]. The 2020 edition loosened the rule: the improvements with most impact are dealt with as soon as possible and **may** go into the plan [@guia2020]. The duty became a possibility. The guide grew less prescriptive, and the responsibility for closing the loop passed entirely to the team.

## Two traditions live in the same meeting
Anyone who leads a retrospective inherits two ideas about learning that are hardly ever introduced together.

The **reflection tradition** says that experience only teaches those who stop and think about it. John Carroll, Jenny Rudolph and Sachi Hatakenaka, at MIT, studied problem investigations in nuclear and chemical plants and described them as a reflective practice off the production line, where making sense, analysing and imagining alternatives happen away from the rush of the work [@carroll2002, p. 5]. The product is a new understanding.

The **experiment tradition** says that understanding is not enough. You have to change something on purpose and compare. In 1969, the psychologist Donald Campbell asked governments to treat their reforms this way: try a programme, find out whether it worked, and then keep, copy, modify or discard it [@campbell1969, p. 409]. Swap “government” for “team” and the lesson's decision rule is already there: keep, adjust or undo. The product is a decision with evidence.

| Question | Reflection tradition | Experiment tradition |
|---|---|---|
| Where does learning come from? | Thinking about what was lived through | Changing something and comparing |
| What does it fear? | Haste, defensiveness, silence | Chance, wishful thinking, selective memory |
| What does it need? | Time and trust | A measure, a rule and a date |
| How does it fail? | A good talk with no consequence | The right sum on the wrong question |
| What is left afterwards? | A new way of seeing | A recorded decision |

A retrospective made only of reflection produces minutes like the three Cora read. A retrospective made only of experiment can measure, with great care, a change nobody asked for. This lesson's design fits the two together: reflection chooses the question, and the experiment demands the answer.

::: definicao Closed retrospective
A retrospective is **closed** when it leaves five items on record: a **fact** that describes the current situation with a number; a **change** the team can make; a **prediction** of what the number will do; a **rule** that says, beforehand, what leads to keeping, adjusting or undoing; and a **date** on which the team applies the rule. If one item is missing, the retrospective is **open**.
:::

The definition belongs to this lesson. It was written so that somebody who was not in the room can check it. Take yesterday's minutes and look for the five items: the answer is yes or no, with no argument about the mood of the conversation. An open meeting may still have value, and the part on what goes wrong comes back to this.

## Fixing and learning are different verbs
“The tests are slow, let us split them into two groups” fixes. “Why do our tests grow without anybody noticing?” learns. Chris Argyris and Donald Schön called the first move single-loop, adjusting the action to reach the same goal, and the second double-loop, questioning what lies behind the goal. The lesson [aula:scrum] introduces the distinction; what matters here is what becomes of it in a room with one hour on the clock.

Carroll and colleagues arranged the difference into two orientations. The **controlling** one looks for the cause, follows the rule and wants the problem out of the way. The **rethinking** one accepts not knowing for a while and distrusts its own assumptions [@carroll2002, p. 7 and 41]. They observe that the first has a head start, because the habits of the industry and the demands from above favour it.

Dingsøyr and colleagues found this imbalance in a large project in Norway. They read the minutes of ten retrospectives from two teams, with 109 issues and 36 actions. The actions were small improvements, and the short time did not seem to favour deep learning [@dingsoyr2018, p. 3-5]. The authors suggest setting aside more time. It is their suggestion, and the study did not test it.

One possible reading, which belongs to this lesson: the small experiment is a door to the big question, as long as somebody opens it on the agreed date. When splitting into two groups yields only 1 minute, the result says that the team's explanation for the slowness was wrong. That is the cheap moment to ask what else the team assumes without having measured it.

## The neighbours it is confused with
| Conversation | What triggers it | Central question | Where it is in the course |
|---|---|---|---|
| Retrospective | The calendar | What do we change in our way of working? | This lesson |
| Incident review | An incident | How did the system allow this? | [aula:posmortem] |
| Imagined failure exercise | The start of a plan | What will have gone wrong? | [aula:premortem] |
| PDCA cycle | An improvement hypothesis | Did the change work, and what do we do now? | [aula:pdca] |
| A3 | A problem worth studying | What is the cause, and what proves it? | [aula:a3] |
| Sprint review | The end of the sprint | Is the product useful? | [aula:scrum] |

The costliest confusion is with the incident review. An incident brings a strong fact, which nobody disputes, so the energy turns up by itself. The retrospective arrives on an ordinary Monday, with no fact at all. Somebody has to bring one. That is what Cora did with the three sets of minutes.

# imagine
## The choir is right about the next rehearsal and hides who picks the song
**Where it is right.** Thursday's rehearsal is like the previous one in almost everything: same voices, same room, same song. That is why the recording of the entry can be compared. A team has the same luck when it changes one thing and leaves the rest alone for two weeks.

**Where it misleads.** The entry to the second song happens once per rehearsal, and anybody can hear the result at once. The time an automatic test takes varies every day for dozens of reasons. In the choir, one good Thursday is convincing. In the team, one good day proves nothing, and much of this lesson exists because of that difference.

**What it hides.** The story says that “we” agreed to count four beats. Who proposed it? Did the altos, who come in later and are always late, say anything? Or did the conductor speak, and the rest agree? The decision may be good, measured and dated and still have come from a single voice. None of the five items in the definition gives that away. You have to look at the room.

# preveja
## Memory gets some topics right and others wrong
Almost every team walks into the room convinced that it knows how the fortnight went. The best test of that belief comes from the study cited in the lesson. Lehtinen and colleagues had two archives from the same organisation: what the teams wrote in 37 retrospectives, between 2012 and 2014, and what the task system recorded over the same period. They could compare them [@lehtinen2017, p. 2417 and 2441].

On **defects**, memory worked. When the teams wrote that there were many, the count was rising; when they said they had fixed many, it was falling [@lehtinen2017, p. 2442-2443].

On **estimates**, it failed. Two periods with similar accuracy received opposite comments: in one, “good estimates”; in the other, “the effort was wrong”. In one of them, the same meeting recorded both sentences [@lehtinen2017, p. 2441-2442].

Why the difference? The authors show that a defect is visible to those who work with it. The accuracy of an estimate is a relation between two numbers that hardly anyone works out. A practical criterion follows, and it is this lesson's inference: **trust the room for what can be seen, and bring the data for what has to be calculated.** Duration, proportion, trend and comparison with last month belong to the second group.

::: limite What this study allows us to say
It is a single organisation, with about 30 people, in one-hour meetings of 3 to 5 participants. The researchers were not in the room: they read what was written, and part of the conversation may have been left out. The authors themselves say that the quantities do not carry over to other places; the explanations perhaps do [@lehtinen2017, p. 2415-2416 and 2446-2447].
:::

## The room talks about what is close by
Another common prediction: the retrospective shows the most important problems. The numbers suggest something more modest. Of the 879 sentences recorded, 75% were about sprint planning, implementation and testing, the team's daily life. Sales and requirements, management and the Product Owner's work, added together, came to about 13% [@lehtinen2017, p. 2427].

The authors contrast this with research on project failure, which gives great weight to factors outside the team [@lehtinen2017, p. 2431]. The retrospective sees well what is a metre away. That is not a flaw in those who take part. It is the range of the instrument, and it is worth knowing the range before using the result as a portrait of the company.

There is also a tilt towards the negative. Positive sentences came to 57% of the negative ones [@lehtinen2017, p. 2428]. A lack of praise, then, tells you little about how things are going.

## What everybody already knows fills the meeting
Six people meet to bring together six points of view. The natural prediction is that each one will offer what only they saw. Research shows the opposite. Mesmer-Magnus and DeChurch gathered 72 studies, with 4,795 groups, and confirmed the tendency: groups spend more time on information everybody already has than on information held by one person [@mesmer2009, p. 535 and 541].

The phenomenon has an arithmetical cause. If four people saw the slow tests and only one saw that the slowness starts after lunch, there are four chances of somebody mentioning the first fact and one of mentioning the second. The meta-analysis adds something useful for whoever leads the meeting: sharing exclusive information was more closely associated with good performance when the discussion had structure [@mesmer2009, p. 540]. A good part of the studies use decision tasks set up for research, with a right answer. A real team has history, hierarchy and questions with no answer key.

A translation for Monday: before opening the conversation, ask each person to write down in silence **one fact they think only they noticed**. The question changes what people search for in their memory.

## Most ideas do not work, including the good ones
Five proposals cheered up Ravi's room. How many would work? Intuition answers “almost all of them, if we do them properly”.

Microsoft's experimentation team had a way of knowing: it split users at random between the new version and the old one. The account, from 2009, says that about a third of ideas improved the measure they were meant to improve, a third made no difference and a third made it worse [@kohavi2009, p. 7-8].

These are changes to products, assessed by people who were selling the practice of testing inside the company. Nobody knows whether the proportion holds for changes to a way of working. It serves as a cautious starting point: when you walk into the decision date, expect “it did not work” to be a common result. Those who accept only success end up manufacturing it.

# rodar
## Five promises per meeting become a queue nobody sees
Bento asked how to know which of the five changes had worked. There is an earlier question: on what day would they be done?

The records studied by Lehtinen and colleagues add up to 180 actions in 37 meetings [@lehtinen2017, p. 2427]. That is 4.9 per meeting. In the Norwegian project, 36 actions in 10 sets of minutes, or 3.6 [@dingsoyr2018, p. 3-4]. These are small teams, in busy weeks. Suppose one of them really manages to make **one** improvement per fortnight, and promises five.

Call $a$ the actions promised per meeting and $c$ the actions finished. After $n$ meetings, the queue of promises has

$$ F(n) = n\,(a - c), \qquad a > c $$

With $a = 5$ and $c = 1$, a year of fortnightly meetings ($n = 26$) creates 130 promises, finishes 26 and leaves 104 open. If the team served them in order of arrival, the year's last promise would come out four years later, because $104 / 26 = 4$. Nobody serves them in order of arrival. What happens is quieter: each meeting forgets the one before and starts again.

```svg alt="Chart over 26 meetings. The yellow line of promises climbs to 130, the green line of finished actions climbs to 26, and the gap between them is 104" legenda="The sum in the text, with 5 promises and 1 finished action per meeting. The gap between the lines is the queue. It grows in a straight line and shows up in no single set of minutes."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M50 30V200H310" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M50 200L300 40V168Z" fill="#facc15" fill-opacity=".12"/><path d="M50 200L300 40" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><path d="M50 200L300 168" fill="none" stroke="#34d399" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><path d="M312 44V164" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 200L300 40"/></circle><text x="262" y="48" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">promised: 130</text><text x="306" y="188" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">done: 26</text><text x="322" y="102" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">104</text><text x="322" y="122" font-size="15" fill="#a9b7c6" text-anchor="start">open</text><text x="50" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="300" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="175" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">meetings</text><text x="200" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">Every meeting adds four to the queue.</text></svg>
```

The sum has a consequence that goes against good will. Working harder and reaching $c = 2$ does not solve it: the queue still grows by three per meeting. Promising less solves it the same afternoon. **The number of actions per meeting should be no larger than the number the team finished since the last one.** It is the same logic as the limit on work in progress, from [aula:wip], applied to improvement itself.

The study of 37 meetings offers a detail that helps explain why this queue stays invisible: earlier minutes were not used as input for the next meeting [@lehtinen2017, p. 2417]. Cora's gesture, opening with the three sets of minutes, was missing there.

## Two changes at the same time cannot be separated
Bento's objection can be proved. Suppose the test time is a base plus the effect of each change in force.

::: teorema Changes that arrive together cannot be told apart
Let $y = \mu + \sum_{i=1}^{k} \beta_i x_i + \varepsilon$, where $x_i$ is 0 before and 1 after change $i$. If the $k$ changes arrive on the same day and none is withdrawn, the data determines at most $\mu$ and the sum $\beta_1 + \dots + \beta_k$. With $k \ge 2$, no individual effect can be recovered.
:::

::: demonstracao
Before the date, every $x_i$ is 0 and the expected mean is $\mu$. After it, every one is 1 and the expected mean is $\mu + S$, with $S = \sum \beta_i$. Every observation relies on the effects only through $S$. Take $\beta_1' = \beta_1 + t$ and $\beta_2' = \beta_2 - t$, for any $t$. The sum does not change, and neither does the distribution of the data. So infinitely many combinations of effects explain the same numbers, and no number of days chooses between them.
:::

Notice the last sentence. Measuring for longer does not help. Ravi could write down the minutes for a year and still not know whether the credit belonged to the new machine or to the deleted tests. A good effect may even be hiding a bad one.

The way out is to change one thing at a time, or to bring the changes in on different dates. There is an honest exception: when the pain is great and the reason does not matter now, put everything together, improve and accept not knowing. Write that in the minutes, so that nobody says later that it was the machine.

## Voting picks the topic most people saw, not the one that costs most
If only one topic fits, somebody has to choose. The custom is a vote: each person sticks on two or three dots. It is quick, gives everyone an equal voice and has a blind spot. People vote for what they remember, and we have seen that memory and size are different things.

In the study of 37 meetings, lack of experience with the system received many votes, was little discussed and led to hardly any action [@lehtinen2017, p. 2427]. The vote said “this matters”, and the conversation did not know what to do with it.

A ten-minute table puts together what the vote shows and what it hides. The numbers are invented.

| Topic | Votes | Hours lost per week | Can the team change it alone? |
|---|---|---|---|
| Slow tests: 6 rounds of 18 min per day | 7 | 9 | Yes |
| Long meeting: 6 people, twice, 30 min too long | 3 | 6 | Yes |
| Waiting for an environment, 2 people idle for a day | 2 | 16 | No |

The topic with fewest votes is the one that costs most, perhaps because only two people go through it. And the team cannot solve it alone. The table does not decide for anybody. It separates two decisions that the vote mixes up: **what to try here** (the tests) and **what to take outside** (the wait). The two can go side by side, because the outside request takes one person half an hour, and not the whole team a fortnight.

## A date works better with a trigger than with a deadline
“Let us split the tests by the 25th” sounds like a firm commitment. The psychology of action has a better way of writing the same sentence.

Peter Gollwitzer distinguishes the intention to reach a goal from the **implementation intention**, a plan of the form “when X happens, I will do Y”. A meta-analysis of 94 studies, with more than 8,000 participants, compared the two. Those who made the plan with a trigger reached the goal more often than those who had only the intention: a difference of 0.65 standard deviations [@parksstamm2009, p. 365]. In one of the studies, about opportunities that do not last long, 70% took the chance, against 33% of those who had only the goal [@parksstamm2009, p. 369].

| Goal | Plan with a trigger |
|---|---|
| Measure the test time | When the 10 o'clock round ends, Bento writes the minutes on the board |
| Split the tests | On Tuesday, at 2 pm, Lígia and Ravi set up the two groups |
| Review the result | On Monday 25 January, the meeting starts with the table |

Does it work in groups? Thürmer, Wieber and Gollwitzer tested it. Groups of three that planned in the “we” form, and also those that planned in the “I” form, did better than the comparison groups in a task of physical persistence. The “we” form relied on talking: when communication was hampered, the gain was lost [@thurmer2017]. The task was holding up a heavy ball. The distance to a software team is large, and the result is best treated as a clue.

::: limite A plan with a trigger charges a price
Those who tie an action to one situation see the others less. In one experiment, participants with a plan were better at finding the expected cues and **worse** at finding equivalent cues that were not in the plan [@parksstamm2009, p. 371]. In other words: a team with a date and a rule can spend two weeks beside a better solution without noticing. Leave a line on the card for “what we saw and were not looking for”. The effect also relies on really wanting the goal [@parksstamm2009, p. 364]; a plan made to please the boss does not inherit these numbers.
:::

## How many days are enough to see the difference?
The first pass says that five days are too few to be certain. We can say how far short they fall. If the minutes vary around the mean with standard deviation $s$, and you want to detect a drop of $d$ minutes with an 80% chance, accepting a 5% rate of false alarms, the approximate number of days **in each period** is

$$ n \approx 2 \left( \frac{(1.96 + 0.84)\, s}{d} \right)^2 $$

In the lesson's lists, the standard deviation is 2.8 minutes. With $s = 2.5$, a round value:

| Drop that matters | Days before and days after |
|---|---|
| 1 minute | 99 |
| 2 minutes | 25 |
| 4 minutes | 7 |
| 8 minutes | 2 |

The last row is optimistic, because the formula is an approximation and works badly with so few days. The general reading holds. Cora's team wanted to go from 18 to 10, a drop of 8 minutes. Two weeks are enough. To find out whether the gain was 1 minute, it would take almost five months of working days on each side.

The practical rule that follows sounds strange and is liberating: **choose experiments whose expected effect is large compared with everyday variation.** A small team has no way of seeing a small gain. If the expected improvement is 5%, either it is good for another reason, and then needs no trial, or it is not worth the fortnight. The difference between common variation and a signal is the subject of [aula:controle].

::: experimento Measure your own variation before you promise
Choose a number that already exists: test time, hours until the first review, minutes of meeting. Write down ten days without changing anything. Work out the largest minus the smallest. If the improvement you imagine is less than half of that range, change the measure or the idea. The criterion of one half is this lesson's pocket ruler, and not a test.
:::

## The card for an experiment fits on half a page
These are the five items of the definition, filled in for Cora's team. The rows in italics were added by the lesson.

| Item | Filled in |
|---|---|
| Fact | Over 5 days, a round took from 12 to 19 minutes; the middle one, 18 |
| Change | Split the tests into two groups that run at the same time |
| *Why it should work* | We think the time is spread evenly across the tests |
| Prediction | The median over 10 working days falls to 10 minutes or less |
| *What must not get worse* | Failures that slip through unseen: today, 1 per fortnight |
| Rule | Up to 10 and no more failures: keep. Up to 10 with more failures: adjust. Above 10: undo |
| Date | 25 January, first item on the agenda; Cora brings the table |
| *What we saw and were not looking for* | Blank until the 25th |

The most valuable row is the third. “We think the time is spread evenly” is a belief about the system, and the 17-minute measure knocks it down. Without that row, the team discovers that the change failed. With it, the team discovers **why**: a few tests hold most of the time, and splitting them into two groups does not shorten them. The next experiment is born wiser.

## The meeting pays for itself if one change a year works
Four people, one hour, 26 times a year: 104 hours. That is the minimum price, with no preparation. Now suppose that a single experiment in the year cuts 8 minutes from every round, that the team runs 6 rounds per working day and that one person waits for each. Over 220 days, 176 hours are given back.

The sum is illustrative, and its use is to swap the question. “Is the retrospective worth it?” has no answer. “What was the last change it produced, and how much did it give back?” has one. If nobody can remember any, the team is paying 104 hours a year for a conversation. It may be a good conversation. It helps to know that this is what you are buying.

# linhas
## A topic returns for three reasons, and each needs a different answer
Cora's three sets of minutes show repetition. The first pass concludes, rightly, that talking a fourth time does not help. It remains to ask why the topic returns, since the answer changes what to do.

In the three-year study, 43 sentences appeared more than once, and ten of them returned in more than a tenth of the meetings. The teams created actions for these topics: 19% of all actions. Even so, the topics kept coming back [@lehtinen2017, p. 2437]. Lehtinen and colleagues propose three types [@lehtinen2017, p. 2440-2441]:

1. **The simple scapegoat.** The team points to a small cause and, without meaning to, hides a large one. “The specification was incomplete” kept repeating; behind it was a lack of conversation between those who know the customer and those who write the program. A new specification template would not solve it.
2. **The problem with no solution.** Estimates never come out exact. The teams invented 15 actions to improve them, and the accuracy did not change. The way out is to stop trying and change whatever relies on the estimate.
3. **The one that returns by nature.** Defects keep appearing. The topic vanished after the organisation invested in testing and fixing. The way out is to look after the cause that makes the volume grow.

| Sign in the minutes | Likely type | Next step |
|---|---|---|
| The same simple cause, and several actions already taken | Scapegoat | Ask “if this were perfect, what would still hurt?” |
| Different actions every time, and a measure that does not move | No solution within the team's reach | Accept the variation and protect the plan |
| It comes and goes along with a count | Natural recurrence | Tackle whatever feeds the count |
| No action on record | Nobody has tried | One experiment, with a date |

The last row belongs to this lesson, and it is Cora's case: nobody remembered having done anything. Before diagnosing complexity, check whether there was an attempt.

The number 15 comes from the table in which the authors list the actions on badly estimated effort [@lehtinen2017, p. 2439]. Their content is worth a look: “average the points from 10 sprints”, “have clearer requirements”, “those who know the area describe the work needed”. Hardly any says who, when or how they will know. They are close relatives of “let us improve this”.

## Not every action has the same strength
Swap “split the tests” for “remind everybody to write fast tests”. Both fit in the minutes with an owner and a date. One changes the system; the other asks people to remember.

Healthcare has studied this difference. Hibbert and colleagues analysed all 227 investigations of serious events in the public system of the state of Victoria, Australia, between 2010 and 2015. They classified the 1,137 recommendations with a criterion from the United States veterans' department, which calls strong the action more likely to work and to last. The result: 8% strong, 44% medium, 48% weak. The most common were reviewing a policy or document and providing training. In 72% of the investigations there was no strong one [@hibbert2018].

These are hospitals, investigating serious events, with a dedicated team. If almost half the actions there were weak, a one-hour meeting should not expect better without making an effort. The staircase below adapts the idea for a software team. The steps belong to this lesson.

```svg alt="A staircase of four steps. From bottom to top: remind people, write the rule, make the right way the default and stop the mistake from passing" legenda="Read from the bottom up. The higher the step, the less the change relies on anyone's memory. The top step costs more, which is why it deserves the experiment."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><rect x="14" y="232" width="372" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="28" y="253" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">1. Remind people</text><text x="28" y="273" font-size="15" fill="#b9c5d2" text-anchor="start">“please write fast tests”</text><rect x="48" y="176" width="338" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="62" y="197" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">2. Write the rule</text><text x="62" y="217" font-size="15" fill="#b9c5d2" text-anchor="start">2 s limit per test, in the guide</text><rect x="82" y="120" width="304" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="96" y="141" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">3. Make right the default</text><text x="96" y="161" font-size="15" fill="#b9c5d2" text-anchor="start">the test template is fast already</text><rect x="116" y="64" width="270" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="130" y="85" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">4. The mistake cannot pass</text><text x="130" y="105" font-size="15" fill="#b9c5d2" text-anchor="start">tests over 2 s are rejected</text><text x="200" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">more strength, more cost</text><text x="200" y="306" font-size="15" fill="#a9b7c6" text-anchor="middle">less strength, relies on memory</text></svg>
```

Use the staircase as a question and not as a law. A reminder may be right when the problem will last a week. An automatic lock can stop the mistake and create another, such as somebody switching the lock off. The point is not to stop at the first step out of habit, and the lesson [aula:poka] takes the idea further.

## A rule written beforehand protects against three temptations
Why agree the rule **before** looking at the number? Because afterwards there are three ways of concluding that it worked.

**Choosing the day.** That is the “from 18 to 11” in the notes. The same goes for the week, the type of test and the person who measured.

**Choosing the measure.** The time did not fall, but “people are in better spirits”. It may be true and it may matter. It was not the question.

**Choosing when to stop.** This is the most discreet. Somebody looks at the table every day and announces success on the first morning the sum works out. We simulated the case: no real effect, minutes varying with a standard deviation of 2.5, five days before and up to ten after, success defined as an average drop of 2 minutes or more. Those who wait for the ten days and look once are wrong 7% of the time. Those who look every day and stop when they like what they see are wrong 34% of the time.

$$ \Pr[\text{wrong} \mid \text{one look}] \approx 0.07 \qquad \Pr[\text{wrong} \mid \text{look until it works}] \approx 0.34 $$

The data is the same, and the error is almost five times larger. The date in the diary therefore has a statistical function as well as a social one. It fixes when to look.

::: exemplo Stopping early is still allowed, in the right direction
If the tests in two groups bring the site down on the third day, nobody waits for the 25th. The rule needs two doors: a **harm** door, which can be used at any time, and a **success** door, which only opens on the date. Write both down. The asymmetry is deliberate: stopping for harm protects people; stopping for success protects wishful thinking.
:::

## How much is “it worked” worth?
Put two pieces together: most ideas improve nothing, and every measure is sometimes wrong. Suppose, with the proportion Microsoft reported, that a third of ideas cut 4 minutes, a third change nothing and a third add 4. The team declares success when the average falls by 2 minutes or more. We repeated the simulation for three ways of measuring.

| How the team measures | Good idea approved | Neutral idea approved | Bad idea approved | Of the “it worked”, how many were good |
|---|---|---|---|---|
| One day against one day | 71% | 29% | 5% | 68% |
| Five against five | 90% | 10% | 0% | 89% |
| Ten against ten | 96% | 3% | 0% | 97% |

With one day on each side, almost one in three celebrated successes is false. The team keeps the change, teaches it to colleagues and starts carrying a practice that does nothing. A year of that explains a good part of the rituals nobody can justify. That last sentence is the lesson's interpretation, and the table relies on the numbers assumed. Redo it with your own.

## The date is also a way out
Setting the decision day helps you to start. It helps even more to **finish**. Whoever proposed the change grows attached to it, and giving up feels like admitting a mistake. Psychology calls this escalation of commitment: continuing to invest when the signs are already bad.

Barrett and colleagues interviewed 24 school administrators in the United States about programmes that were not producing results. The programme hardly ever took the blame. The blame went to the implementation, the leadership or the measure itself [@barrett2023]. Anyone who has heard “it did not work because we did not do it properly” will recognise the scene. Sometimes the sentence is true. That is why it has to be answered beforehand: the card says what counts as having done it properly.

Wieber, Thürmer and Gollwitzer took the problem into the laboratory. Groups of three decided, in three rounds, how much to invest in a fictional nursery, with worse and worse news. Half of them agreed beforehand: “when we are about to decide, we will judge as outside observers, with no responsibility for past decisions”. Those groups cut the investment. The ones that had only the goal of deciding well kept the amount [@wieber2012, p. 284-285].

The sentence fits in a set of minutes. On the date, somebody who did not propose the change reads the result aloud and asks: “if we had not done this, would we start it today?”.

## What is beyond the team's reach needs another door
In the Norwegian project, only 6 of the 36 actions dealt with the project as a whole or with other teams [@dingsoyr2018, p. 4]. It is not hard to see why. Acting there means asking, and asking relies on somebody listening.

The study of the plants shows what happens after the request. Carroll and colleagues compared 27 investigations carried out by teams with what the teams themselves and the managers said about them. Both sides thought the reports were good, and hardly ever the **same** reports: the correlation between the ratings was 0.18, too weak to tell apart from chance [@carroll2002, p. 15]. The teams valued what taught something general. Management valued what brought effective action, and complained about long lists.

One report from the best-regarded plant tells of an open negotiation. The team made more than twenty recommendations. Management discussed the cost and benefit of each one and kept six. Four were carried out [@carroll2002, p. 16]. At first sight, it is waste. The text treats it as an example to follow, because the refusals were written down, with reasons.

Four lines come out of the comparison for a request that goes up:

1. **The fact, with a number and a period.** “Over 6 weeks, we waited 4 days on average for the environment to be released.”
2. **One request only.** The most important, and not all seven.
3. **What we have already done ourselves.** It shows that the problem was not passed on.
4. **The date on which we will talk again, whatever the answer.** Including “no”, and why.

::: exemplo Filled in
“Over six weeks, we measured an average wait of 4 days for a test environment. We ask the platform team to accept our request through a form, with no meeting. We have already gone from three environments to two. On 8 February we will come back to you on this, whatever the answer.” The case is fictional.
:::

Whoever receives it has an obligation in return: to answer by the date. An explained “no” closes the topic with dignity. Silence makes it come back in the fourth set of minutes.

# quebre
## The ten numbers in the notes cannot tell improvement from chance
The first pass replaced “from 18 to 11” with “from 18 to 17”. The awkward question is still missing: does that 1 minute exist?

There is a way of answering that needs no formula. If the change did nothing, the ten numbers are ten ordinary days, and the label “before” or “after” was stuck on at random. There are 252 ways of choosing which five days would be the “before” ones. We worked out the difference between the medians in all of them. In 72, the drop was 1 minute or more. In other words: in 29% of the random arrangements, the team would see an improvement as large as the one it celebrated, or larger. With means instead of medians, it is 67 in 252, or 27%.

This procedure is called a **permutation test**. It does not say that the change is useless. It says that this data does not separate it from chance.

Compare it with the challenge in the first pass. Reorganising the tests took the times to 11, 10, 9, 12 and 10. Against the same five days before, only 2 of the 252 arrangements give so large a drop, less than 1%. Now the conversation changes. Five days were enough because the effect was large, as the table of days predicted.

::: limite The test assumes that the days are interchangeable
If the before fell in a week of month-end closing and the after in a holiday week, the days are not comparable, and no sum corrects that. The test takes care of chance. The other explanations are still standing.
:::

## The worst month always improves afterwards
There is a more treacherous mistake than that of the good day, because it happens to people who measure properly. Teams choose what to discuss **when it hurts**. And pain peaks exactly when the number is out of the ordinary.

Campbell told the classic case. In 1955, road deaths in the state of Connecticut reached 324, a record. The government tightened speed enforcement. The next year there were 284. The governor announced 40 lives saved, a fall of 12.3%, and declared the programme worthwhile [@campbell1969, p. 412].

Campbell put the two years next to the others. The series went up and down a good deal before any programme, and the 1956 fall was barely larger than other falls with no programme at all. More important: the enforcement came **after the worst year**. A year chosen for being extreme tends to be followed by a more ordinary one, programme or no programme [@campbell1969, p. 413-414]. The name for this is **regression to the mean**. The author did not conclude that the measure was useless. On balance he saw some benefit, and noted that after it the series stopped rising. He concluded that the announcement did not prove what it said.

Now do the sum for a team. Test time varies around 18 minutes, with a standard deviation of 2.5, and nothing changes. After six fortnights, the team acts on the worst one. In the following fortnight the number falls by 3.2 minutes on average, and it falls 86% of the time. The chance comes from a plain argument: among seven equal fortnights, the last one beats all the earlier ones only once in seven.

```svg alt="Eight points of time per fortnight swing around a line at 18 minutes. The sixth point is the highest; right after it the team acts, and the seventh drops back near the mean" legenda="Illustrative drawing, with no measured data. The yellow line marks the day the team decided to act, after the worst point. The drop that follows would happen anyway. Compare with the dashed line of the mean, not with the peak."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M30 24V200H388" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M30 122H388" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="8 6"/><path d="M50 122L94 138L138 112L182 142L226 118L270 58L314 126L358 110" fill="none" stroke="#475569" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><circle cx="50" cy="122" r="7" fill="#f472b6"/><circle cx="94" cy="138" r="7" fill="#f472b6"/><circle cx="138" cy="112" r="7" fill="#f472b6"/><circle cx="182" cy="142" r="7" fill="#f472b6"/><circle cx="226" cy="118" r="7" fill="#f472b6"/><circle cx="270" cy="58" r="7" fill="#fb8b8b"/><circle cx="314" cy="126" r="7" fill="#f472b6"/><circle cx="358" cy="110" r="7" fill="#f472b6"/><path d="M292 200V72" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M270 58L314 126"/></circle><text x="258" y="40" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">worst so far</text><text x="300" y="190" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">the team acts</text><text x="36" y="162" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">mean: 18 min</text><text x="300" y="162" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">“it worked!”</text><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">fortnights</text><text x="200" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">Nothing changed, and the number fell by itself.</text></svg>
```

This has an uncomfortable consequence. **A retrospective that chooses its topic by this week's pain will seem to work almost every time, even if it does nothing.** The team learns a false lesson about its own method.

Three defences, in order of cost:

1. Compare with the average of several periods, and never with the worst of them.
2. Prefer chronic topics. Campbell gives the same advice to those who govern: work on persistent problems, instead of reacting to the peak of the moment [@campbell1969, p. 414]. Cora did this without knowing it, by choosing what had come up three times.
3. Wait a fortnight before acting, if the pain allows it. If the number comes back by itself, you have saved the experiment.

## Seven more explanations for your success
Chance and regression are two of the nine threats Campbell listed against the conclusion that “it was the change” [@campbell1969, p. 411]. The others visit software teams too. The examples belong to this lesson.

| Threat | How it shows up in a team | How to check |
|---|---|---|
| History | In the same week, the office network was replaced | Ask “what else changed?” and write it down |
| Maturation | Whoever joined two months ago got faster | Look at the trend from before |
| Effect of measuring | Everyone takes care because Bento is writing it down | Measure for longer, with no target announced |
| A changed ruler | The clock now counts from the queue, and not from the start | Do not change the measure along with the process |
| Selection | The group that agreed to try it was the most organised | Take turns at who starts |
| Loss | The tests that used to hang were taken out of the count | Count what left as well |
| Selection with maturation | The volunteer group also learns faster | Give the other group its turn later |

You do not need to rule out all nine. Campbell is explicit: an alternative only brings down the conclusion if it is **plausible** in that case [@campbell1969, p. 411]. Ten minutes with this table, on the decision date, are enough to find the one that matters.

## Two weeks punish the changes that are worth most
Now a criticism of this lesson's own rule. A two-week experiment favours whatever gives results in two weeks.

Nelson Repenning and John Sterman, at MIT, studied more than a dozen improvement programmes in companies from several industries. They found a pattern with two curves. Working harder and skipping maintenance improves the number now and worsens it later. Investing in capability worsens the number now, because it takes hours away from delivery, and improves it later. Those who decide by looking only at the beginning always choose the first path, and get stuck in it. They call this the **capability trap** [@repenning2001, p. 65 and 73-74].

```svg alt="Two curves start from the same point. The red one rises and then falls below the start. The green one falls and then rises above the start. A vertical line marks the second week, where the red one is higher" legenda="Higher is better. A drawing of the two dynamics described by Repenning and Sterman, not to scale. In the second week, the shortcut wins. The decision date has to fall after the crossing, or the rule has to look at another measure."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M40 24V210H388" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M40 120H388" fill="none" stroke="#475569" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 6"/><path d="M40 120C80 60 120 60 170 100S290 180 384 186" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><path d="M40 120C80 176 130 170 176 130S300 50 384 44" fill="none" stroke="#34d399" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><path d="M96 34V210" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M40 120C80 176 130 170 176 130S300 50 384 44"/></circle><text x="102" y="38" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">week 2</text><text x="384" y="172" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">shortcut</text><text x="330" y="34" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">invest in the cause</text><text x="214" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">time</text><text x="200" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">In week 2, the shortcut looks better.</text></svg>
```

The case of the Lima refinery, in Ohio, gives the scale. In the first six months of the preventive maintenance programme, costs **rose by 30%**. A rule of “undo if it gets worse in two weeks” would have ended everything. Management had simulated the dip beforehand, in a game, and held on. Years later, the pumps failed every 58 months instead of every 12, and the refinery, which was going to be closed, was sold and stayed open [@repenning2001, p. 85-86]. The numbers come largely from those who ran the programme, and there is no way of knowing what would have happened without it. The article also mentions a team that solved, in two weeks and for 5,000 dollars, a waste it had known about for eight years [@repenning2001, p. 86].

The two stories from the same refinery call for different rules.

| The change is of the type | Example | Rule |
|---|---|---|
| Quick and visible effect | Splitting how the tests run | Result in 2 weeks |
| Gets worse before it gets better | Rewriting the slow tests, training in pairs | At 2 weeks, check whether **it was done** and whether anything broke; result in 3 months |
| Diffuse effect | Changing how the team disagrees | Accounts and observation; do not pretend there is a number |

In the second row, write the expected dip next to the prediction: “delivery will fall for a month”. A dip that was announced is data. A dip without warning is a fright, and frights end projects.

## Research on talking after the work is strong, and it is not about you
The most used argument in favour of the retrospective comes from another field. In military teams, health teams and training, reviewing the action soon after it improves performance. The lesson cites the meta-analysis by Tannenbaum and Cerasoli, with 46 samples and an average effect of 0.67 standard deviations [@tannenbaum2012]. The lesson [aula:scrum] discusses that work. A newer and larger synthesis arrived at a similar number.

Keiser and Arthur gathered 61 studies, with 915 teams and 3,499 people, and found an effect of 0.79. Two characteristics helped consistently: the talk being aligned with whom you want to develop, the individual or the team; and having an **objective record** of performance. Talks led by the team itself were effective when aimed at the team and supported by an objective record. More structure helped among the military, and made no clear difference in healthcare [@keiser2021].

Read what this result supports and what it does not. It supports bringing data and letting the team lead. It is about training, with a task that repeats and a performance that can be measured. A software team's fortnight has a task that changes and a result that takes time. Dingsøyr and colleagues wrote in 2018 that they knew of no studies of the learning effect of retrospectives, and that they could not find out how many of the 36 actions were carried out [@dingsoyr2018, p. 2 and 4]. In this search, we did not find a controlled experiment that measures whether teams that hold retrospectives deliver better than teams that do not.

It is a remarkable gap for so widespread a practice. Use the evidence for what it is: a good reason to try, and no reason to make it compulsory.

## Two organisations that already knew
The study by Carroll and colleagues brings two industrial cases that look distant and are the large version of Cora's minutes.

**The heater.** At a petrochemical plant, a heater exploded and caught fire, at a cost of 16 million dollars. The team that investigated found three changes made by different areas, each one reasonable on its own. One of them: maintenance had replaced the process for cleaning the tubes, assumed that the new one worked as well as the old, and **nobody checked**. The residue built up, the metal overheated above the sensor, and the tube burst [@carroll2002, p. 18-20].

It is the card without the measure row and without the date. The improvement was put in place and declared good on the same day. The team recommended that every process change should start recording context and side effects. Six months later, one person said that the practice was for real. Another said it was only talk [@carroll2002, p. 19].

**The power station.** In 1996, the United States nuclear regulator ordered the three units at the Millstone station to stay closed until it could demonstrate an environment in which people could speak about safety. The official review recorded that every problem found had already been pointed out to management before, and was still there [@carroll2002, p. 21]. People spoke, the records existed, and those who insisted were treated as a nuisance.

The turnaround took more than two years. The measures included a confidential channel, an employee panel with direct access to the top and a review of every disciplinary action by a group with a workers' observer. The new leadership also reversed a decision in public when it was shown that two dismissals had been improper [@carroll2002, p. 22-23].

The comparison with a retrospective has a limit: there was a regulator, the press and risk to life. What carries over is the order of things. **A topic that returns for the fourth time does not always call for method. Sometimes it calls for somebody with power to answer.** No card replaces that. The first author was advising the station's board [@carroll2002, p. 6], which explains the access and asks for careful reading.

## Complaining gets in the way of the meeting, and it is information too
Lehmann-Willenbrock, Allen and Kauffeld filmed 59 team meetings at 19 German companies and classified every remark. In a typical hour there were 11 proactive remarks, such as planning an action or taking on a task, and 54 in the opposite direction, such as complaining or denying responsibility [@lehmann2013, p. 373 and 381-382]. An earlier study, with 92 meetings, linked functional conversations, such as solving problems and planning actions, to better team results; complaining and criticising people were linked to worse results, with a stronger relation than the positive one [@kauffeld2012].

The solution looks plain: ban the complaint. The study itself points to another one. Remarks that organise the conversation, such as “let us look at this point first” or “we have five minutes left”, made action planning more likely and complaining less likely in the remarks that followed [@lehmann2013, p. 377-379]. And satisfaction did not rest on having **many** such remarks. It rested on their coming from several people. When a single person does the organising, the authors suppose that they come across as bossy [@lehmann2013, p. 379 and 382]. These are industrial teams, 90% men, in one country.

::: debate What should we do with the complaint?
**Contain it.** It feeds on itself, takes up decision time and is associated with worse results.

**Listen to it.** It may be the first sign of something nobody has measured. People who complain still believe it is worth speaking. Silencing the complaint leaves the meeting pretty and the problem intact.

**Where each is right.** The data is about how often complaints occur in a meeting, and not about what they say. This lesson's position: the first complaint is a fact to look into, and the third repetition of the same fact is the time to ask “what would we do differently by the 25th?”. A complaint about a person, present or absent, leaves the agenda and goes to another conversation, with care.
:::

## Who speaks, who keeps quiet and who uses what was said
The statement that usually opens retrospectives is credited to Norman Kerth, whose book we have not read. In short, it asks everyone to believe that each person did the best they could, with what they knew, with their skills and resources and in that situation. As a rule of method, it is excellent: it forces you to look for the cause in the system. As a statement about the world, it may be false, and sometimes somebody in the room knows it. If there was humiliation or harassment, asking the person who was hurt to “believe the best of everyone” protects whoever did the harm. Say out loud that the statement holds for failures of work and does not cover disrespect, and that there is another route for that.

Equality in the room does not come for free either. Larissa Galeno, Wesley Mota and Rafael de Mello, at the Federal University of Rio de Janeiro (UFRJ), interviewed eight Brazilian women developers about retrospectives. All of them identified with their teams and recognised the company's efforts on diversity. Even so, they differed on whether they felt comfortable saying what they think [@galeno2024]. It is a small study, and we read its abstract. It is enough to bring down the sentence “everybody speaks up here”. What sustains or destroys that openness is in [aula:segpsico].

And there is the risk of the data. This lesson insists on bringing numbers into the room. Milani and colleagues heard from people in 19 teams and found the other side: metrics that put the team on the defensive, needing to justify every result; managers who look at the dashboard alone and do not show it [@milani2025, p. 5]. Only 6 teams reported using objective data in the meeting. The answers came from clients of a company that sells exactly that kind of dashboard, and which took part in the research.

Four agreements reduce the risk:

- The data is about the **process**, never about a person. “Review waits 2 days”, and not “Lia takes 2 days”.
- The team chooses what to measure and may stop measuring.
- The public minutes carry the decisions; what people said stays in the room. Dingsøyr and colleagues suspect that minutes open to the whole project, including the customer, may have toned down the criticism [@dingsoyr2018, p. 5].
- Nothing said there goes into a performance appraisal.

## The chair at the back
A fictional taxi co-operative has a team of seven looking after its app. Abílio heads the team and is fond of it. At every retrospective he sits at the back and announces: “pretend I'm not here, I'm one of you”. For six meetings, the notes have been about tests, coffee and time zones.

Yara runs them. At the seventh, she asks each person to write down, in silence, one fact that delayed the fortnight. She reads the slips aloud.

“Four finished versions waited to be released. Three days on average.”

Silence. Dirceu examines the cap of his pen. The person who releases versions is Abílio, and nobody else.

“Is that me?” says Abílio, smiling. “Good that it's come up. It's a phase, I've been travelling a lot. I'll look at it later. Who wrote it?”

Nobody answers. Nádia suggests talking about the tests.

The scene lasted forty seconds, and it held a kind boss, a measured fact, an invitation to speak and no change at all. Notice the three things Abílio did without malice. He explained before asking. He asked for the name. And he left the “later” without a date.

**What each of them was protecting.** Abílio releases alone because last year a bad version left 90 drivers without fares on the eve of a public holiday, and he was the one who took the phone calls. He thinks nobody complains because nobody minds. Dirceu, who wrote the slip, has his annual review next month. Nádia changed the subject out of tact towards both. Yara receives the complaint from the team, and her salary from the boss.

**What research adds.** Leigh Tost, Francesca Gino and Richard Larrick had groups solve problems together and made some of the people leading them **feel** more powerful. Those leaders took up more of the talking time, and their groups communicated less openly and performed worse [@tost2013, p. 20-21 and 39 of the manuscript]. It only happened when the person held the position: the group co-operated with its own silence. And there is a finding that helps Yara. When leaders were reminded that the others were needed for the result, the effect practically vanished [@tost2013, p. 39 of the manuscript]. These are classroom or laboratory simulations, with students, groups of three to six and bosses who lasted an hour. Abílio hardly speaks. The study does not cover the quiet boss whose glance is enough, and that part remains this lesson's observation. It does suggest, though, that the useful sentence is not “talk less”. It is “we need what they know, and you have no way of knowing it alone”.

**Yara's decision.** That same afternoon, she thought of three moves.

The first was to ask Abílio to stop coming. The talk would be frank the next day, and releases would go on depending on someone who had not heard it. The second was to take him the complaint, on the team's behalf. It is quick, and it turns Yara into a messenger: next time nobody writes, because she tells. The third was to take him **the fact alone** and ask him for something visible, in front of everyone. It takes longer, and depends on Abílio accepting some discomfort.

She went for the third, with a few sentences said in private: “The slip said three days. I checked the dates: 3.2. I won't say who wrote it, and I'm asking you not to ask again. At the next meeting, could you open by saying what you're going to try, and leave after ten minutes?”

Abílio did not like the request about the name. He was curt with her for two days. At the next meeting he opened like this: “I was releasing everything because I'm afraid of another holiday eve. For two weeks, whoever reviewed it releases it, except on Fridays. If it goes wrong, the phone call is still mine”. And he left. The experiment had a rule, a measure and a date, as this lesson asks. None of the other six could have proposed it.

The price was shared around. A version released by Nádia broke the receipts for an afternoon. And Dirceu never knew whether the boss had found out who wrote the slip. Nor did Yara.

::: exercicio Thirty seconds in the chair at the back
Part one: you are Abílio, and the slip was read out a second ago. Write what you would say, in up to three sentences. Part two: you are running the meeting, and the boss has answered as in the scene. Write what you would say **there and then**, so that the topic does not die. Part three: say in what case the boss should not be in the room at all.
:::
::: solucao
Abílio: “That delay is me. I don't need to know who wrote it. On the 25th I'll bring a proposal, and I'd like you to tell me now what must not get worse.” Whoever runs the meeting: “The slip stays on the board with a return date, the 25th. On to the next one, and the name doesn't matter for this”. The boss stays out when the subject is how they have treated someone, when a review or a dismissal is under way, or when the team asks. If there is humiliation or harassment, the retrospective is not the place: the organisation has its own channel for that, and whoever runs the meeting should know which it is.

**Marking, from 0 to 5.** The boss's words own it without explaining it away (1), do without the name (1) and carry a date (1). Whoever runs the meeting keeps the topic alive without cornering anybody (1). The case for absence is concrete and recognises the right channel for what is serious (1).
:::

**One step up.** A principal notices that six retrospectives without a hard topic are a piece of data, and asks what the team has decided not to say. Abílio's director has a mirror of her own. After the holiday eve, she told him: “don't let this happen again”. He obeyed in the only way that depended on him alone, by becoming the door everything goes through. The three days of waiting were born in that sentence, and only she can exchange it for another: “what risk do you accept, and on which day of the week?”. What holds the conversation up when the boss is in the room is the subject of [aula:segpsico].

## Changing the game freshens the talk and does not guarantee the change
When the retrospective grows stale, the most common advice is to change the activity: a boat, the mood of the month, an awards ceremony. There are two serious studies of this.

Matthies and Dobrigkeit followed 19 retrospectives, with students, a games company and a large company. They applied 11 activities against problems they had identified. In 9 of 10 applications, the problem improved in the eyes of those taking part. In three cases, the activity brought a new problem. The only one that held out was plenty of talk and no action, which gave way only at the second attempt, with another activity [@matthies2020, p. 6-7].

Przybyłek and colleagues used games in six teams at three companies. Most people liked them, and participation became more balanced. In one of the teams, almost every session ended in the same conclusion: there was a lack of communication with whoever decides on the product. The game varied, and the problem was not within the game's reach [@przybylek2022]. The authors acknowledge that they measured perception, and not results.

The lesson puts the two together: **an activity solves boredom and silence. An open loop is solved with a rule and a date.** If the team complains that the meeting is boring, check first whether it is useless. The two complaints sound alike.

## In Brazil, everybody values the record and few consult it
Project management uses the name **lessons learned** for a relative of the retrospective, made to pass knowledge on to other teams. Brazilian research on it is larger than research on retrospectives, and serves as a warning.

Diógenes Rocha studied an energy company in the state of Minas Gerais, in a master's dissertation at UFMG. The three managers who answered the questionnaire saw value in the record. In the company's practice, it was not asked for as a routine, had no standard, and there was no institutional base in which to keep and consult it [@rocha2018, p. 110-113 and 130]. Three people do not represent a company, and the author says he expected more answers. What the case shows is the distance between agreeing and doing, the same as in Cora's minutes.

Cláudia Guzzo, in a doctoral thesis at USP, examined five repositories of lessons available on the internet and tackled the other end: why can somebody who finds a lesson not use it? The answer goes through **context**. Without knowing in which project, under which constraints and for whom it held, the lesson turns into generic advice [@guzzo2023, p. 14]. It is a good argument for the “why it should work” row on the card.

At an oil company studied in an MIT master's thesis, one of the ten people interviewed described the most common cause of abandonment frankly: people leave the meeting with an extra task, on top of the day's work, may not do it, and it falls through the cracks [@kittipeerapat2022, p. 112]. An action with no room in the plan is a request for overtime in disguise.

And on retrospectives, the rapid review by Gomes, França and de Mello, also at UFRJ, published in 2026, gathered 16 papers on remote teams. Moving from discussion to action appears among the central challenges, and follow-up among the factors that make the practice work [@gomes2026].

## The meeting that exists to be seen
Why do so many teams keep a retrospective that changes nothing? The sociology of organisations has an answer that is fifty years old. John Meyer and Brian Rowan proposed, in 1977, that organisations adopt certain structures because they are expected to, and protect the real work by keeping the two apart. The name is **decoupling**: the practice exists on paper and does not touch everyday life [@boxenbaum2017, p. 7]. It works as long as everybody trusts that the other side does what it says, which is why those who decouple avoid inspection [@boxenbaum2017, p. 8].

Newer research describes a second, more uncomfortable form. The organisation **carries out** the practice rigorously, and the practice does not lead to the end that justified it. The rigidity may even worsen the result, because it takes away the flexibility needed to reach it [@boxenbaum2017, p. 28].

The two forms have different symptoms in a team. The application belongs to this lesson.

| Form | What you see | What helps |
|---|---|---|
| On paper only | Meeting booked and cancelled; minutes copied from the last one | Ask who needs it to exist, and why |
| Carried out and useless | Full attendance, template filled in, queue growing | Change what is asked for: count finished actions, and not meetings held |

Take care with the second row if you coordinate several teams. The day “finished actions” becomes a target with a score, the actions become small. The remedy for the ritual can become the next ritual, this lesson's card included.

## When not to hold one
- **When nothing can change.** A closed contract, a team that breaks up next week, a decision already taken. Inviting opinions with no power to act teaches that speaking is useless. Hold a farewell, if that is what it is, and call it that.
- **When there was a serious incident that week.** It deserves its own conversation, with method and time.
- **When the conflict is between two people.** A full room makes it worse.
- **When the queue of actions is full.** Swap the meeting for an hour's work on the oldest action. It is the best retrospective that team can have.
- **When the calendar demands it and nobody brought a fact.** Cancel in five minutes, without guilt, and ask what people would measure for the next one.

# agora
## A 60-minute agenda, with the weight of each piece of evidence
It suits a team of 4 to 8 people. The times are this lesson's suggestion. The right-hand column says what each step rests on, so that you know what you can change without fear.

| Minutes | What to do | What it rests on |
|---|---|---|
| 0 to 10 | Read the result of the previous experiment and apply the rule | The lesson's reasoning; in the study of 37 meetings, this was not done |
| 10 to 15 | Show one or two numbers about the process, over the whole period | Meta-analysis of training: an objective record helps |
| 15 to 22 | Each person writes in silence one fact only they noticed | Meta-analysis of shared information |
| 22 to 35 | Group and choose **one** topic, preferably chronic | Regression to the mean |
| 35 to 50 | Fill in the card: change, why, prediction, what must not get worse | The lesson's reasoning |
| 50 to 57 | Write the rule, the date and the trigger “when X, we will do Y” | Meta-analysis of plans with a trigger |
| 57 to 60 | Put the action in the fortnight's plan, taking out something the same size | The lesson's reasoning |

The last step is the one most often missing. An action that goes into the plan while nothing comes out is born as overtime. If nobody agrees to take something out, the improvement is not a priority, and it is better to know that at 9.57 on Monday than in the next set of minutes.

Take turns at leading, and ask another person to watch the clock. The study of the 59 meetings suggests that organising the conversation pays off more when the task is shared.

## Exercises
::: exercicio 1. Open or closed?
Say which of the five items are missing in each record, and close one of them.

(a) “We agreed to review code faster.” (b) “Review takes 3 days. From tomorrow, whoever opens a change posts it in the channel. We come back on 8 February.” (c) “If the review queue goes above 5, we stop opening new changes. We will see at the end of the month.”
:::

::: solucao
(a) It has a direction, and nothing else: fact, concrete change, prediction, rule and date are missing. (b) It has a fact, a change and a date. The prediction and the rule are missing. (c) It has a change, which is already a plan with a trigger. The fact, the prediction and the rule for judging are missing; “the end of the month” is a weak date, which nobody booked.

Closing (b): “Today review takes 3 days, at the median of 20 changes. From tomorrow, whoever opens a change posts it in the channel and says how big it is. We expect a median of 1 day. Up to 1 day, with no more defects: keep. Between 1 and 2: adjust. Above 2: undo. We decide on 8 February, first item on the agenda.”
:::

::: exercicio 2. The queue that will not close
A team has 60 open actions from past meetings. It finishes 1.5 per fortnight on average and wants to clear the queue in 12 fortnights. How many new actions can it promise per meeting? What do you recommend?
:::

::: solucao
We want $60 + 12\,(a - 1.5) = 0$, that is, $a = 1.5 - 5 = -3.5$. There is no such thing as a negative promise. Even with no new promises, it would take $60/1.5 = 40$ fortnights, more than a year and a half.

The recommendation is to close the queue. Read the 60 in 15 minutes. Keep the ones that still hurt **and** have somebody willing to do them, three at most. Delete the rest and write in the minutes: “we closed 57 actions we were not going to do”. A topic that matters comes back by itself, now with a new fact. Deleting looks like giving up. The giving up had already happened; it had not been said.
:::

::: exercicio 3. The permutation test by hand
Before: 9, 8 and 10 days. After: 6, 7 and 8. If the change did nothing, what is the chance of a result as favourable as this, or more? What is the smallest possible value with three days on each side?
:::

::: solucao
There are $\binom{6}{3} = 20$ ways of choosing the three “before” values. The observed sum is 27. The values available are 6, 7, 8, 8, 9 and 10. The only choices that add up to 27 or more are {8, 9, 10}, and there are two eights, which gives 2 choices. The chance is $2/20 = 10\%$.

If there were no tie, the most extreme arrangement would be a single one: $1/20 = 5\%$. With three days on each side, no result, however handsome, falls below 5%. With four, the minimum is $1/70$, about 1.4%. The size of the sample limits what you **can** discover before you even measure.
:::

::: exercicio 4. Prove regression to the mean without assuming any curve
Let $X_1, \dots, X_m, X_{m+1}$ be measurements of a stable process, independent, with the same distribution and no ties. The team acts after observing the worst value among the first $m$. Show that the chance of the next measurement being below that worst value is $m/(m+1)$.
:::

::: solucao
The opposite event is $X_{m+1}$ exceeding all the earlier ones, that is, $X_{m+1}$ being the largest of the $m+1$ values. As the measurements are independent and have the same distribution, changing their order does not change the joint distribution. So each of the $m+1$ positions has the same chance of holding the largest value. With no ties, exactly one holds it. The chance of it being the last is $1/(m+1)$, and the complement is $m/(m+1)$. $\blacksquare$

With $m = 6$, that is $6/7 \approx 86\%$, the number in the text. The proof did not use the bell curve. It used the fact that nothing changed. If the process has a trend or a memory, the result changes, and the way to know is to look at the long series.
:::

::: exercicio 5. Climb the staircase
Rewrite each action two steps higher and say what the new step may spoil. (a) “Remember to update the documentation.” (b) “Be more careful with the production configuration.” (c) “Arrive on time for the daily meeting.”
:::

::: solucao
(a) The change template brings up the piece of documentation linked to the code, already open for editing. Risk: text written to satisfy the field. (b) The configuration only changes through a reviewed request, and a test rejects values out of range. Risk: in an emergency, the lock delays the repair; provide a recorded way out. (c) Move the meeting to after the time children go into school, or replace it with a written message. Risk: somebody in another time zone misses the conversation.

Item (c) has a hidden lesson. The original action treats lateness as a lack of will. Climbing the staircase forces you to ask why people are late. Repenning and Sterman describe the opposite mistake: blaming the person, tightening up, seeing the number improve for a short while and concluding that the person was to blame after all [@repenning2001, p. 76-77].
:::

::: exercicio 6. A rule for what gets worse first
The team wants to work in pairs on every change to the payments module. It expects to deliver 20% less for six weeks and, after that, to have half the defects. Write the decision rule, with both doors.
:::

::: solucao
**At 2 weeks** (was it done?): at least 8 out of every 10 changes in pairs; otherwise, the question is why it was not done, and not whether it worked. **Harm door**, at any time: delivery falling by more than 35% for two weeks running, or somebody asking to leave the pairing without being able to talk about it with the team. **Success door**, at 12 weeks: defects per change down to half the average of the previous six months **and** delivery back to at least 95%.

Points that count in marking: the 20% dip is announced; the deadline for success goes past the sixth week; the comparison uses the average, and not the worst month; and people's well-being has a door of its own. The limits are choices, and what matters is that they were written beforehand.
:::

## A qualifying case: the pairing that worked too well
::: exercicio 7. The Girassol co-operative
Girassol, which is fictional, sells the produce of 300 farming families. The order system team has 7 people. In May, the worst month of the year, the retrospective decided to work in pairs on the deliveries module, from June. The written rule: “time to deliver a change of up to 8 days: keep”. Three months later, this is the data.

| Month | Days per change | Defects |
|---|---|---|
| January | 9 | 4 |
| February | 8 | 5 |
| March | 11 | 3 |
| April | 8 | 6 |
| May | 14 | 9 |
| June | 10 | 3 |
| July | 9 | 2 |
| August | 9 | 2 |

Additional facts. (1) In July somebody joined with ten years' experience in deliveries. (2) Since July, only what came from a customer counts as a defect; before, what the team found counted too. (3) Two people say, in private, that they are exhausted by pairing all day. (4) The director saw “from 14 to 9 days, 36% faster” on a slide and wants the practice in the other five teams in October. (5) In the August retrospective, nobody mentioned the tiredness.

Write the recommendation in one page at most. Say what the data supports, what to decide in the team, what to answer the director and what to do with fact 3.
:::

::: solucao
**The time did not improve.** From May to August there is a 36% fall, and May is the worst month. The average from January to April is 9 days. From June to August it is 9.3. Against the five months before, May included, the average was 10. Swapping the labels at random among the 8 months, a result as good or better appears in 27 of the 56 arrangements, 48%. By the written rule, with a limit of 8 days, the decision would be to undo.

**Defects, perhaps.** The average fell from 5.4 to 2.3. Only 2 of the 56 arrangements give an equal or smaller sum, 3.6%. That sets chance aside, and does not set aside two strong explanations: the ruler changed in July and the experienced person arrived in the same month. June, with 3 defects, is the only month free of those two changes, and March had already had 3 with no pairing at all. The target was switched too: defects were not in the rule.

**In the team.** Three paths can be defended. *Undo*, out of respect for the rule. *Adjust*, pairing only on risky changes, with a new rule about defects and the count redone by the old criterion, which is possible if the records were kept. *Keep for two more months*, with the same recount. The second seems best, because it responds to the tiredness and turns the suspicion about defects into a question that can be tested. What cannot be defended is keeping it on the grounds of the time gained.

**To the director.** “The 36% compares with the worst month. Compared with the start of the year, the time is the same. There is a promising sign in defects, which we cannot yet separate from two other changes. I propose trying it in two teams, drawn by lot from the five, with the other three as a comparison, and deciding in January.” Drawing lots and starting in stages are Campbell's suggestions for reforms that cannot begin everywhere on the same day [@campbell1969, p. 426].

**The tiredness.** It was said in private, and it stays private. Do not take “two people complained” to the room. Take an open question about the pace of pairing, in writing and with no names, and put a harm door linked to it in the rule. August's silence is data about the meeting: it was not the place where that could be said.

**Marking criteria.** Excellent: uses the earlier average and names the regression, spots the change of ruler, honours or openly renegotiates the rule, protects the confidence and offers the director a design with a comparison. Good: gets three of these right. Insufficient: repeats the 36%, declares the practice proven or useless, or exposes those who spoke in private.
:::

## A small and feasible piece of research
**Question.** Does opening the retrospective with the result of the previous action increase the fraction of actions finished?

**Method.** From 8 to 12 teams at one or more organisations. All start as they are. Every four weeks, two teams are drawn by lot to adopt the ten-minute opening, until all of them use it. This stepped design gives each team its own before and compares, in the same month, those that have changed with those that have not.

**Data.** The actions in each set of minutes, classified by two people who do not know the team's phase: done, not done or impossible to know. Also record the step on the staircase and whether the action relied on somebody outside. Measure the agreement between the two people before trusting the count.

**Analysis.** Compare proportions within each team and between teams over the same period, with a confidence interval that respects the grouping. Publish the plan before collecting.

**Threats.** The team may start writing smaller actions so as to finish them: that is why the step is recorded. Knowing that somebody will read the minutes changes the minutes. Teams that agree to take part are the most organised. And finishing actions is not improving: follow a measure chosen by each team, without promising that it will move.

**Ethics.** Consent from each person, minutes with no names, no individual or team result handed to management, and the right to leave at any time.

# lembrar
## What holds today, and how firmly
| Statement | Strength | Where it comes from |
|---|---|---|
| Stopping to review, with an objective record, improves performance in training | High | Two meta-analyses, outside software |
| Plans with a trigger increase the chance of doing | High for individuals; medium for groups | A meta-analysis and laboratory experiments |
| Topics return, and actions out of reach do not solve them | Medium | One long study, one organisation |
| The worst period is followed by apparent improvement | Certain, in a stable process | Proof |
| Retrospectives improve software delivery | Unknown | We found no controlled experiment |
| The five-item card works better than free minutes | Untested | This lesson's proposal |

The last two rows matter more than the others. An honest lesson about experiments has to say that it has not been through one itself.

## A machine can summarise the meeting. Can it choose the topic?
Several tools already group retrospective comments with language models. Spichkova and colleagues tested the idea with 200 comments written for the research. The model had to separate what went well from what went badly. With the best instruction, it was right 74% of the time. At the first attempt, 96 comments **vanished** from the output; with clearer instructions, 4 to 7 still vanished [@spichkova2025, p. 4-5].

The study is preliminary, with a model from 2024 and data created by the team itself. Newer models should make fewer mistakes. The type of mistake deserves attention all the same: a comment that vanishes without warning is a person who spoke and was not heard. The authors propose an automatic check that all the items are still there.

::: debate The machine's place in the room
**For.** It reads three years of minutes in seconds and finds the topic that keeps returning, a task nobody does. It frees whoever leads to look at people.

**Against.** The summary leans towards what is frequent, and the most useful fact may have been said once, by one person. Sensitive remarks start living in a third party's service. And the team may discuss the summary instead of the work.

**A reasonable division, which is the lesson's opinion.** The machine looks for repetitions and checks whether the five items are in the minutes. People choose the topic and the rule. Before sending any remark to a tool, the team decides together, knowing where it will be kept. If there is personal data, [aula:lgpd] applies here too.
:::

## Three open questions
**1. Are the actions carried out?** Dingsøyr and colleagues could not find out how many were [@dingsoyr2018, p. 4], and the 2026 review puts the move to action among the main challenges [@gomes2026]. *How to investigate:* the project in the previous part. *Threat:* the minutes show what was written, and not what changed.

**2. How much data helps, and from what point does it frighten?** Milani and colleagues propose seeking a balance between human conversation and metrics, and ask for studies of participants' concerns [@milani2025, p. 5]. Matthies and Dobrigkeit showed that 86% of the data-gathering activities in a popular catalogue use no project data [@matthies2021]. *How to investigate:* teams drawn by lot to open with process data, with data chosen by the team or with no data, measuring how many people speak and how many new facts emerge. *Threat:* the effect rests on the team's history of being held to account.

**3. Does the short cycle prevent deep learning?** Dingsøyr and colleagues suspect so and suggest more time [@dingsoyr2018, p. 5]. Healthcare offers a similar warning: in 73 papers that claimed to use test cycles, fewer than 20% documented a full sequence of them, and only 15% of those analysed in depth followed numbers at least monthly [@taylor2014]. *How to investigate:* compare teams that alternate three short meetings and a long one with teams that hold only short ones, and classify the actions by type of loop. *Threat:* those who classify have to agree on what “deep” means.

## What would make this lesson change its conclusion
- A controlled experiment in which teams with free minutes improved as much as teams with a fact, a rule and a date.
- Evidence that a rule written beforehand makes teams choose only what is convenient to measure, at the expense of what matters.
- Data showing that more actions per meeting, in ordinary teams, lead to more change and not to a longer queue.
- A study in which bringing numbers into the room consistently reduced what people tell.

## To keep
Reflection chooses the question, and the experiment demands the answer. Promise no more than you finished last time. Write down why the change should work, because that is what the result teaches. Compare with the average, and never with the worst month. Look on the date, and before it only to avoid harm.

Next Monday, start with one question: **“what did we agree last time, and what happened?”**. If the answer is silence, you already have the day's topic.
