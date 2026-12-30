# ideia
## The critical path is a property of the network, not of a task
On the first pass, the critical path appeared as the longest chain. To use that phrase in a hard case, we need to say what a "chain" is, what "longest" means and what is being assumed without notice.

::: definicao Network, path and slack
A **task network** has a set of tasks, a duration $d_t \ge 0$ for each one and arrows that say who waits for whom. There can be no loops: no task waits for itself, not even by way of others.
A **path** is a sequence of tasks in which each one waits for the one before. Its length is the sum of the durations.
The **early finish** $C_t$ is the first day on which the task can end. The **late finish** $L_t$ is the last day on which it can end without pushing back the end of the project.
**Total slack** is $F_t = L_t - C_t$. **Free slack** is how late the task can run without moving the start of any other. In contracts and in scheduling software, slack is also called float.
The **critical path** is a path of maximum length. There may be more than one.
:::

Three consequences follow directly from the definition, and each corrects a habit of meetings.

The first: "critical" does not describe what the task contains. The schedule guide of the Government Accountability Office, the body that audits for the United States Congress, insists on this point. An important task may not be critical, and a mundane one, such as a training session, may sit on the path and delay everything [@gao2015, p. 77]. The word has a technical meaning, and using it as praise or as an alarm spoils the report.

The second: criticality is relative to the other tasks. Nothing changed in Sunflower Co-operative's photos when the screens grew to 12 days. Even so, the photos stopped being critical. Someone who looks only at their own task has no way of knowing whether it is on the path.

The third: the definition assumes as many people as you like. The network only records "this one waits for that one". If two tasks with no arrow between them need the same person, the network does not see the conflict. The challenge on the first pass showed this with Nina, and the section on people in the network shows why the problem changes in kind.

## There are several kinds of slack, and one of them belongs to several people at once
Total slack looks like a balance held by each task. It is not. Imagine that, at Sunflower, the screens were split into two parts in a row: designing, 3 days, and coding, 4 days. The screens path still has 3 days to spare. The scheduling program will write "slack 3" next to designing **and** "slack 3" next to coding. That is not 6 days. It is the same 3, shown twice.

The GAO guide has a similar example, in a house under construction. Digging for the sewer and inspecting the sewer have 4 days of total slack each, on the same path. Only the inspection has 4 days of **free** slack: if the digging runs late, it pushes the inspection by the same amount [@gao2015, p. 93]. Total slack is shared along the path, and whoever spends it first takes it from those who come later [@gao2015, p. 96].

| Slack | Question it answers | Who is told if it is used |
|---|---|---|
| Total | Can I run late without changing the final date? | Every task on the same path |
| Free | Can I run late without disturbing anyone? | Nobody |
| Zero | What does a day cost here? | Whoever promised the date |

A rule for living together comes out of this difference. Someone with free slack decides alone. Someone with only total slack has to ask, because the time they are about to spend is also someone else's. The rule is this lesson's; the working behind it is in the later section on delays.

The same guide warns that slack is not a safety margin either. Slack comes from the shape of the network, and a margin is a choice [@gao2015, p. 92]. A task may have 40 days of slack because nobody drew the missing arrow. In one system at the United States aviation agency, the auditors found 325 of the 481 remaining tasks, 68%, with more than a thousand days of slack. Almost all of it came from tasks tied to a final milestone with a fixed date [@gao2015, p. 94]. Enormous slack is usually a flaw in the drawing, and not a comfort.

## "Longest" and "least slack" are different definitions once there are fixed dates
Books give the two definitions as if they were one: the longest path, and the set of tasks with zero slack. They coincide in a clean network, with no imposed dates. If someone writes "the inspection has to be on day 20", they come apart.

A date imposed in the middle of the network creates zero slack, or negative slack, in tasks that do not hold up the end of the project. The GAO guide shows a case in which the tasks with least slack form one path and those that set the final date form another. The recommendation is clear: when they diverge, the longest path wins, because it is the one that pushes the date [@gao2015, p. 78-79]. Different calendars have the same effect. If one team works on Saturdays and the other does not, slack gains a day that does not exist for whoever comes next [@gao2015, p. 82].

When a report says "critical task", ask which of the two definitions the program used. It is a short question, and it separates those who read the network from those who read the colour of the bar.

## One invention with two birthplaces and a paternity dispute
The most repeated story says the method was born twice, at almost the same time. On one side, the chemical company DuPont and the computer maker Remington Rand created **CPM**, the critical path method. On the other, the United States Navy created PERT, for the Polaris missile. The part of PERT that deals with three estimates is in [aula:pert].

The article that gave CPM its mathematical basis came out in 1961. James Kelley described the method as a model that joins the sequence, the duration and the **cost** of each part of the project. The problem is a special type of linear programming and is solved by network flow [@kelley1961]. The word cost matters. CPM was born to answer a question about money: how much should we pay to finish earlier, and on which task? The version that stayed in courses, with the two passes, is one piece of the idea.

The story of two birthplaces has been challenged. Charles Smith, Vivek Sharma and Gregory Baecher compared the original forms of the two methods, the dates and the personal links between the teams. They argue that CPM was derived from PERT and presented as an original idea so that it would not look like a leak from a secret Cold War programme. They also allow that influence may have run in both directions, and note that the concepts were already in circulation before 1955 [@smith2020]. We read the abstract of this study, and not the text; treat the thesis as a serious hypothesis, and not as a closed case.

What does this dispute teach someone who coordinates a project? This lesson's reading is that the method appeared in places with three special conditions: many tasks known in advance, durations that could be reasonably estimated and an owner able to pay to speed things up. When one of them is missing, the drawing stays handsome and stops predicting.

## By 1964 there was already a second concept, for when there are not enough people
Three years after Kelley's article, Jerome Wiest wrote that CPM, PERT and their relatives assume unlimited resources. When resources are limited, the concepts of critical path and slack lose their usual meaning, because a task also waits for the person or the machine. He proposed a new way of calculating slack and gave a name to what appears in place of the path: the **critical sequence** [@wiest1964].

::: debate Critical sequence, critical chain and critical path
The **critical path** follows only the dependency arrows. Wiest's **critical sequence** also follows the waits for a resource. Decades later, the same notion became famous as the **critical chain**, within the theory of constraints, which is in [aula:restricao].
Willy Herroelen and Roel Leus, of the Catholic University of Leuven, wrote an article solely to undo confusions that circulate among managers about the role of each of these concepts and about the buffers placed in the plan [@herroelen2005].
The GAO guide treats three expressions, resource critical path, resource constrained critical path and critical chain, as names for the same thing. It calls this the most realistic model of the minimum duration, and admits that not even the most sophisticated programs derive it well [@gao2015, p. 87].
:::

The practical difference is this. With the critical path, the question is "which task holds up the date?". With the critical sequence, it is "which task **or which person** holds up the date?". Many plans fail because they answer only the first.

## The word travelled, and in each place it gained another use
In hospitals, "critical pathway" became one of the names of the care plan that describes the essential steps for a person with a given clinical problem. Thomas Rotter and colleagues list the term next to "integrated care pathway" and "care map" [@rotter2012, p. 1]. There, the path is a recommendation of what to do. It is not the chain that holds up the date. Two people in a meeting about health can use the same expression for different things.

In computer programs with several threads of execution, the original meaning came back whole. Charlie Curtsinger and Emery Berger give an example with two functions that run side by side, one of 6.7 seconds and the other of 6.4. Removing the first altogether improves the program by 4.5%, because the second becomes the critical path [@curtsinger2015, p. 1]. It is Renato's case from the first pass: help with the photos is only worth something up to the point where the screens take over.

They created a tool that measures the effect of speeding up each line **before** anyone spends time doing it. The reasoning works for projects. Instead of asking "where is most time spent?", ask "if this part shrank, would the end change?". The section where the plan is run does that calculation for Sunflower's shop.

# imagine
## The beans get the sum right and hide the stove
The kitchen gets the essential point right. Lunch comes out with the slowest dish, and watching everything equally wastes attention. It gets a detail right too: the rice has slack, up to a point. Half an hour late does not show; two hours does.

The picture misleads in three places.

**The stove has few rings.** If there is only one, the rice does not cook beside the beans, and lunch becomes the sum of the two. The analogy assumes free rings, as the network assumes free people.

**The cook knows the times.** The beans at home nearly always take the same. In a new project, a duration is a bet. The dish being watched may turn out to be the wrong one, without anyone having been careless.

**The kitchen has only one cook.** Nobody tells the rice off for being late, or the beans for holding up the table. In a project, each dish has a first name and a surname. Saying "you are on the critical path" changes how a person is treated, and the picture does not show that.

# preveja
## The mistake comes in three versions, and each swaps slack for something else
The question on the first pass asked for the effect of 2 days' delay on the screens. Someone who answers "2" adds the delay straight to the date. Someone who answers "7" confuses the length of the task with the damage. There is a third mistake, which the question did not test: thinking that the date depends only on the longest task. The delivery contract is the second longest task on the list and has the most slack.

In this search we did not find an experiment that measured how many people get exactly this sum wrong. What exists are neighbouring studies, and it is worth saying how far each one reaches.

## In students' hands, the critical path was one criterion among five
Mathieu Wauters and Mario Vanhoucke analysed the logs of 444 engineering and management students, at four institutions in Belgium, the United Kingdom and France. Each person played a simulator in which tasks had to be sped up, at a cost, to meet a deadline that changed in the middle of the project [@wauters2016, p. 5].

Nobody played at random. The decisions could be described by five pieces: the time window looked at, whether criticality was used, the order of preference, the number of tasks touched and the action taken [@wauters2016, p. 6-7]. People changed critical tasks and non-critical ones too. On average they came within 2% of the lowest possible cost [@wauters2016, p. 6].

The result is encouraging and calls for care. The participants had been taught the method, received the network ready-made and saw the criticality calculated by the program. The study shows that trained people, with the drawing in hand, decide well. It says nothing about those who have never drawn the network, and most of them had no work experience.

The most useful finding is in the errors of judgement, tested afterwards on computer-generated networks. When you don't know whether the project is complex, it costs less to assume that it is than to assume that it is not [@wauters2016, p. 19]. Translated to Sunflower: if in doubt about whether the screens could become the path, watch the screens as well.

## Almost everyone thinks it too likely that everything will go right together
Full testing only starts when delivery, photos and screens have arrived. Those are three conditions at the same time. Psychology calls this a **conjunctive** event, and the tendency to overestimate it is one of the most repeated findings in the field, with hundreds of studies.

Håkan Nilsson, Jörg Rieskamp and Mirjam Jenny went beyond confirming the error. In the first experiment, people gained experience of each separate event. They became better at ranking the combinations, and the overestimation continued: on average, 18 percentage points in the first block and 17 in the second. In the second experiment, the probabilities of each part were left in view, and the error shrank without disappearing [@nilsson2013].

The lesson for a meeting is concrete. Knowing more about each task does not mend the sum for the whole. Writing next to each incoming arrow the chance that it arrives on time helps more. This is a transfer made by this lesson: the experiment used draws, and not schedules.

::: exemplo Three arrivals at 60% each
The GAO guide does the sum with two independent tests, each with a 60% chance of ending on the day. The chance that both end is $0.6 \times 0.6 = 36\%$. With a third, it falls to 22% [@gao2015, p. 101]. None of the three people responsible lied when they said "I will probably be on time". The sentence "we will probably be on time" is false.
:::

The guide reports an extreme case in the United States Coast Guard: a ship delivery milestone with 57 tasks leading into it, already 5 days behind, and a single risk recorded for a schedule of 3,920 tasks [@gao2015, p. 102]. Before discussing who is late, count the arrows coming in. The mathematics of that meeting point, with the correction to the mean, is in [aula:pert].

# rodar
## Jussara's board in twenty lines, and what each day buys
The board from the first pass fits in a short program. It makes the forward pass and the backward pass, and then repeats the calculation changing **one** task at a time. In the output, look for the stretches where the date does not move.

```python rodar
days = {"catalogue": 5, "delivery": 8, "photos": 10, "screens": 7, "testing": 6}
waits = {
    "catalogue": [],
    "delivery": [],
    "photos": ["catalogue"],
    "screens": ["catalogue"],
    "testing": ["delivery", "photos", "screens"],
}


def passes(days):
    early = {}
    for t in days:
        before = [early[a] for a in waits[t]]
        early[t] = days[t] + max(before, default=0)
    end, late = max(early.values()), {}
    for t in reversed(list(days)):
        after = [late[d] - days[d] for d in days if t in waits[d]]
        late[t] = min(after, default=end)
    return end, {t: late[t] - early[t] for t in days}


def row(t):
    _, slack = passes(days)
    dates = [passes({**days, t: days[t] + k})[0] for k in (-4, -2, 0, 2, 4, 8)]
    return f"{t:9} slack {slack[t]}  " + str(dates)


print("change:            -4  -2   0  +2  +4  +8")
print("\n".join(row(t) for t in days))
```

Read the line for the screens. From 4 days less to 2 days more, the shop opens on day 21. With 4 more, it opens on day 22: three were absorbed and one got through. With 8 more, it opens on day 26: three were absorbed and five got through.

Now read the line for the photos towards the left. Two days less buy two days. Four less buy only three, because the screens begin to hold up testing. The catalogue and the testing don't have that limit: they are on every path that matters, and each day gained on them appears in full in the date.

```svg alt="Chart with three lines. The photos line rises from zero. The screens line stays flat until 3 days of delay and then rises. The delivery line stays flat until 7 days." legenda="Read across how late one task ran, on its own. Read up to see when the shop opens. Slack is the length of the flat stretch. Past the knee, a day costs a day in any of the three."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M60 26V210H384" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="52" y="187" font-size="15" fill="#a9b7c6" text-anchor="end">21</text><text x="52" y="133" font-size="15" fill="#a9b7c6" text-anchor="end">24</text><text x="52" y="79" font-size="15" fill="#a9b7c6" text-anchor="end">27</text><text x="60" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="174" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="326" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><path d="M60 182L364 38" stroke="#facc15" stroke-width="4"/><path d="M60 182H174L364 92" fill="none" stroke="#6aaeff" stroke-width="4" stroke-dasharray="11 5"/><path d="M174 182H326L364 164" fill="none" stroke="#f472b6" stroke-width="4" stroke-dasharray="3 5"/><text x="223.4" y="81.19999999999997" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">photos</text><text x="307.0" y="147.8" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">screens</text><text x="257.6" y="174" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">delivery</text><text x="60" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">opening day</text><text x="222" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">days of delay in one single task</text></svg>
```

The drawing shows the general shape. The final date responds to each task with a flat stretch and a sloping stretch. Total slack is the length of the flat stretch. Nothing proportional happens in between: half a delay does not do half the damage. That is why the question "how late did the task run?" is of little use on its own. The useful one is "which side of the knee are we on?".

The sum is cheap to do. Each arrow is visited once in each pass, and the work grows in proportion to the number of tasks plus the number of arrows. A network with 10 thousand tasks takes the blink of an eye. Redoing the sum every week is only expensive because someone has to tell the truth about the durations.

## When a duration is a range, "critical" becomes a chance
The durations on the board are single numbers. Jussara knows they are not certain. She asks each person for a minimum, a most common value and a maximum, all invented for this lesson:

| Task | Minimum | Most common | Maximum |
|---|---|---|---|
| Catalogue | 4 | 5 | 8 |
| Delivery | 6 | 8 | 14 |
| Photos | 8 | 10 | 16 |
| Screens | 5 | 7 | 16 |
| Testing | 5 | 6 | 10 |

The most common values are those of the plan. The program draws 20 thousand projects and notes which task was the last to reach testing.

```python rodar
import random

span = {
    "catalogue": (4, 5, 8),
    "delivery": (6, 8, 14),
    "photos": (8, 10, 16),
    "screens": (5, 7, 16),
    "testing": (5, 6, 10),
}


def draw(times, seed=17):
    r = random.Random(seed)
    wins, dates = {"photos": 0, "screens": 0, "delivery": 0}, []
    for _ in range(times):
        d = {t: r.triangular(a, c, b) for t, (a, b, c) in span.items()}
        arrives = {
            "photos": d["catalogue"] + d["photos"],
            "screens": d["catalogue"] + d["screens"],
            "delivery": d["delivery"],
        }
        last = max(arrives, key=arrives.get)
        wins[last] += 1
        dates.append(arrives[last] + d["testing"])
    return wins, sorted(dates)


wins, dates = draw(20_000)
n = len(dates)
for t, v in wins.items():
    print(f"{t} set the date in {v / n:.1%}")
print(f"mean date: {sum(dates) / n:.1f}")
for target in (21, 24, 25, 28):
    print(target, f"{sum(x <= target for x in dates) / n:.0%}")
```

Three readings, from the most visible to the most important.

**The planned path lost in one project out of four.** The screens had 3 days of slack on paper and set the date in 25% of the draws. Delivery, with 7 days of slack, almost never did: 3 times in 20 thousand. The slack in the plan ranked the tasks well and did not state the size of the risk.

**The date in the plan was almost impossible.** Day 21 was met in 5% of the projects. Each person honestly reported the most common value. It is the sum of the most common values that is not the most common result, because every range has more room on the bad side.

**Swapping the most common value for the mean still does not solve everything.** With the mean of each range, the two passes give day 24. The mean of the draws is 24.5. The missing half day comes from the meeting point: testing waits for the largest of three uncertain numbers, and the mean of the largest is above the largest of the means. Here the effect is small, because one path dominates. It grows when the paths are of similar length.

```svg alt="Three horizontal bars: photos 75 per cent, screens 25 per cent and delivery close to zero, with the planned slacks of 0, 3 and 7." legenda="Each bar shows in how many draws that task was the last to reach testing. The plan gave the screens 3 days of slack, and they still set the date in one project out of four. Invented durations."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="94" y="72" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">photos</text><rect x="104" y="52" width="210" height="28" rx="4" fill="none" stroke="#4b5968" stroke-width="2"/><rect x="104" y="52" width="157" height="28" rx="4" fill="#facc15"/><text x="322" y="72" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">75%</text><text x="104" y="97" font-size="15" fill="#a9b7c6" text-anchor="start">slack in the plan: 0</text><text x="94" y="128" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">screens</text><rect x="104" y="108" width="210" height="28" rx="4" fill="none" stroke="#4b5968" stroke-width="2"/><rect x="104" y="108" width="53" height="28" rx="4" fill="#6aaeff"/><text x="322" y="128" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">25%</text><text x="104" y="153" font-size="15" fill="#a9b7c6" text-anchor="start">slack in the plan: 3</text><text x="94" y="184" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">delivery</text><rect x="104" y="164" width="210" height="28" rx="4" fill="none" stroke="#4b5968" stroke-width="2"/><text x="322" y="184" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">~0%</text><text x="104" y="209" font-size="15" fill="#a9b7c6" text-anchor="start">slack in the plan: 7</text><text x="200" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle">what set the date in 20,000 draws</text></svg>
```

The chance that a task is on the longest path has a name in the literature: the **criticality index**. Bajis Dodin and Salah Elmaghraby define it as the sum of the chances that each path through the task is the longest. In networks with random durations, calculating it is not straightforward, and they proposed an approximation that came close to simulation in large networks [@dodin1985].

::: limite What this draw does not know
The numbers are invented and the tasks were drawn independently. In real life, rain delays the photos **and** the visit to the growers that feeds the catalogue. When the same cause hits several tasks, the date spreads more. The draw also assumes that nobody reacts: no one switches task when the delay appears. A real project has people who mend the plan along the way.
:::

The index has a weakness that helps in choosing where to act. A task that is always on the path and always lasts 1 day has an index of 100% and almost nothing to offer. Watching is one thing; investing is another. Before putting in money, join three questions: how often does it hold up the date, how much does its duration vary and how far can it be shortened.

## Before trusting the path, check the network with eight questions
The calculation is exact and obeys the network it was given. If an arrow is missing, it returns a wrong path with the same confidence. The questions below were put together from the checks in the GAO guide for the critical path and for slack [@gao2015, p. 80-89 and 93-97]. The wording and the order are ours.

1. Is all the work in the network, including what is done by suppliers, clients and approvers?
2. Does every task except the first wait for someone? Does every task except the last hold someone up?
3. Does the path run from today to delivery with no hole? A hole is usually an imposed date or a wait that nobody named.
4. Are there fixed dates in the middle? Who imposed them, and what happens if they are removed?
5. Are there waits with no owner, of the "allow 10 days" kind? Replace each one with a named task, such as "contract review by the legal team".
6. Does a support task, such as "coordinate the project", appear on the path? It lasts as long as the project lasts and holds up nothing.
7. Do the very large slacks make sense to those who do the work?
8. Do the people doing the work look at the path and recognise it? The guide asks that it make sense to those who know the subject [@gao2015, p. 87].

Apply this to Sunflower. Question 1 finds an omission: nobody put the board's approval of the prices in the network. Question 2 finds another: the delivery contract holds up testing, but it should also hold up the page with delivery times, which is part of the screens. If that arrow exists, the screens can no longer start in full on day 5. Ten minutes of questions change the network more than a week of adjusting durations.

## What changes on Jussara's Monday
With this second sum, Jussara changes the report. Instead of a list of critical tasks, she takes three lines to the board:

1. Today's path: catalogue, photos and testing, day 21 if nothing varies.
2. What could take over: the screens, in about one in four of the scenarios from our ranges.
3. What would make that happen: Teo going past 10 days while Nina finishes in 10.

The third line is the one somebody can use. It turns a percentage into a sign that can be observed on Wednesday. How much margin to put after testing, and with what rule for using it, is the subject of [aula:buffer].

# linhas
## The largest sum is the earliest date: the proof fits in two sentences
It seems odd that a **minimum** problem (the first possible date) should have a **maximum** (the longest path) as its answer. The proof shows that the two are the same thing seen from opposite sides.

::: teorema The earliest date is the length of the longest path
In a network without loops, with durations $d_t \ge 0$ and no limit on people, the earliest possible finish is equal to the length of the longest path.
:::

::: demonstracao
**No schedule finishes sooner.** Take any path $t_1, t_2, \dots, t_k$. In any valid schedule, $t_2$ starts after $t_1$ ends, $t_3$ after $t_2$ ends, and so on. So the end of the project is at least $d_{t_1} + \dots + d_{t_k}$. As this holds for every path, it holds for the longest.
**There is a schedule that finishes there.** Start each task as soon as all those before it have ended. The finish is
$$ C_t = d_t + \max_{p \to t} C_p $$
with a maximum of zero for a task that waits for nobody. The task $p$ that reaches the maximum is the one that really held up $t$. Walk backwards through those tasks until you reach one that waits for nobody. The route is a path, and the sum of its durations is $C_t$. So the last task to finish ends on a date that is the length of some path, and that date does not exceed the longest.
Together, the two parts give equality.
:::

The second half of the proof is a method of investigation. To find the critical path of a real project, ask the last task: "who arrived last and held you up?". Repeat the question to whoever it points to. In a few conversations the path appears, even with no program at all.

The first half is a **certificate**. Anyone who wants to prove to the board that the shop does not open before day 21 need not show every possible schedule. They show catalogue, photos and testing. As long as those three durations and those two arrows are true, no clever schedule finishes sooner. Discussing the date becomes discussing five facts, and not the competence of the planner.

This pair, a solution on one side and a certificate on the other, is what linear programming calls duality. It was through that door that Kelley entered, bringing the cost calculation with him [@kelley1961].

## Slack is an exact limit for one delay alone, and only for that
::: teorema The price of a delay
Let $T$ be the earliest date and $F_t$ the total slack of task $t$. If only $t$ takes $\delta \ge 0$ days longer, the new date is
$$ T' = T + \max(0,\ \delta - F_t) $$
:::

::: demonstracao
Call $q_t$ the length of the longest stretch that comes **after** $t$. The last day on which $t$ can end is $L_t = T - q_t$. So $F_t = T - q_t - C_t$, and the longest path through $t$ measures $C_t + q_t = T - F_t$.
With the delay, the paths through $t$ grow by $\delta$, and the longest of them goes to $T - F_t + \delta$. The others don't change and measure at most $T$.
If $F_t > 0$, the path of length $T$ does not go through $t$ and is still there. The new date is the larger of $T$ and $T - F_t + \delta$. If $F_t = 0$, the path through $t$ measures $T + \delta$, and it is the largest. In both cases the formula holds.
:::

The statement has a word that meetings lose: **only**. The slack of each task was calculated with all the others on time.

::: exemplo Two permitted delays that together break the date
Go back to the screens split into designing (3 days) and coding (4 days), with 3 days of slack each. The designer runs 2 days late: it fits. The coder runs 2 days late: it fits. Both respected the slack written next to their own name. The screens path went from 12 to 16 days, passed the photos, which end on day 15, and the shop opens on day 22.
Nobody lied and nobody broke the agreement. The error was in publishing slack per task without saying that there was only one.
:::

This changes how the board should be published. Write the slack **on the path**, and not on the task: "screens, designing and coding: 3 days between the two". The sentence fits on a label and avoids the quarrel.

For shortening, the formula turns around, and another limit appears. Taking days off a critical task only helps until the second longest path takes over. For the photos, that limit is 3. Someone who pays for 5 days of speeding up there buys 3 and throws 2 away.

## Paying to shorten is tractable when the price is proportional, and intractable when it comes in packages
Kelley's original question was about money. Each task can be shortened by paying. What is the cheapest way to meet a deadline?

The answer depends on the shape of the price. If each day less always costs the same, within a range, the problem has a fast algorithm. Fulkerson and Kelley solved it in 1961, as Ola Svensson, of the Swiss Federal Institute of Technology in Lausanne, recalls [@svensson2012, p. 2]. If the price comes in packages ("hire the second team: 4 days less for 9 thousand"), the situation changes. The version with discrete options is strongly NP-hard [@daboul2022, p. 2]. In ordinary words: no method is known that solves every large case in reasonable time, and there are strong reasons to think none exists.

Recent research measures how large the difficulty is. Siad Daboul, Stephan Held and Jens Vygen, of the University of Bonn, showed that with chains of up to two tasks the problem remains tractable. With three, it is already hard. For chains of up to $d$ tasks, they have a fast method that spends at most $d/2$ times the minimum, and they show that one should not expect much better [@daboul2022, p. 2-3]. Svensson had already shown that, under a conjecture accepted by much of the field, no constant factor works for every network [@svensson2012, p. 3].

Two pocket-sized errors come out of this theory, and both turn up in small meetings.

::: exemplo The cheapest one that buys nothing
Task A comes before B and C, which run side by side and last the same. Shortening A by 1 day costs 5. Shortening B costs 3, and C costs 3 as well. All three are critical. Someone who picks "the cheapest critical task" pays 3 for B and gains nothing, because C still holds things up. To gain a day you either pay 5 on A, or 6 on B **and** C together. The right one is A, the dearest of the three.
:::

::: exemplo The step by step that pays twice
You need to gain 2 days. Task A sells 1 day for 5. Task E, on the same path, sells a package of 2 days for 8. Someone who solves one day at a time buys the 5 first, because it is the smallest spend that yields a day. Another day is missing, and the only option left is the package at 8. Total: 13. Someone who looked at both days together paid 8.
:::

The way out for an ordinary project is not to study algorithms. It is to compare **combinations** and not tasks, and to write down the whole target before buying the first day. With ten options, listing the combinations in a spreadsheet solves it. With a hundred, an optimisation program is worth having, together with someone who knows how to check the result.

## When a person enters the network, the calculation stops being short
In the challenge on the first pass, Nina ended up with the photos and the screens. The solution was to draw an arrow between them. Notice what happened: the arrow did not exist in the work, and **somebody chose** its direction. Photos first or screens first?

For Sunflower it makes no difference: $5 + 10 + 7 + 6 = 28$ either way. With many tasks and few people, each disputed pair calls for a choice like this, and the number of combinations explodes.

::: teorema With two people, even without arrows the decision is hard
Deciding whether a set of independent tasks, with whole-number durations adding up to $S$, fits in $S/2$ days with two identical people, without interrupting a task, is the same as deciding whether the numbers can be split into two groups with equal sums.
:::

::: demonstracao
If it fits, the two people together have $S/2 + S/2 = S$ days available, and the work adds up to $S$. Nobody was idle. Each person's tasks add up to $S/2$: those are the two groups.
If there are two groups with sum $S/2$, give one to each person. Each works without stopping and finishes on day $S/2$.
:::

Splitting numbers into two equal groups is the **partition problem**, one of the classic hard problems. The full version, with arrows and several teams, is strongly NP-hard. Evgenii Goncharov, who published a new method for it in 2025, sums up the situation: exact methods are only viable in small projects, and in large ones approximate rules are used [@goncharov2025, p. 2].

There is good news. Two sums on the back of an envelope fence in the answer. No schedule finishes before the longest path $K$. And none finishes before the total work $W$ divided by $m$ people. In 1969 Ronald Graham proved a result that limits the error from the other side.

::: teorema The rule "take the first task that is ready" loses less than double
With $m$ identical people, if nobody is idle while there is a task ready, the finish is less than twice the best possible date. More precisely, it is at most $2 - 1/m$ times that date.
:::

::: demonstracao
The argument is Graham's [@graham1969, p. 419-420], told here in words. Look at the last task to finish. If at some moment before it someone was idle, why had it not started? It can only be because some task it depended on was still running. Repeat the question for that other task. A chain of dependencies appears that covers **every** moment at which someone was idle.
Let $D$ be the best date. The chain is a path in the network and does not exceed $D$. While it runs, at most $m-1$ people are idle. The total idle time is therefore at most $(m-1)D$. The total work is at most $mD$. Adding and dividing by $m$:
$$ \text{finish} \le \frac{mD + (m-1)D}{m} = \left(2 - \frac{1}{m}\right) D $$
:::

For Jussara, this becomes a decision rule. If the schedule put together by hand is close to the larger of $K$ and $W/m$, stop optimising. If it is far away, an afternoon of reordering is worth it. The theorem assumes identical people, and nobody is identical to anybody; when only one person knows how to take photographs, work out $W/m$ separately for her.

## The network forbids loops, and the work has them
The definition asks for a network without loops. Testing the shop, however, finds a defect, somebody mends it and testing starts again. That is a loop, and the drawing has nowhere to put it.

The usual way out is to draw the happy case: testing, 6 days, once only. See what is lost. Suppose each round of testing fails with a 30% chance, always the same, and that mending takes 2 days before testing again for another 6. The mean number of repeats is $0.3 / 0.7 = 0.43$. Each costs 8 days. Testing lasts, on average, $6 + 0.43 \times 8 \approx 9.4$ days, and not 6. The shop has gained more than three days of average delay that no box shows, and they fall on the critical path.

There are three honest ways to handle this. Draw the second round as a probable task, with the chance written on it. Use in the box the mean duration with repeats already included, and say so. Or recognise that this stretch is discovery, take it out of the network and agree a time limit for it. What does not work is to leave the loop out of the drawing and blame the person who tests.

## The program may show slack that does not exist
Put Nina on both tasks and ask the program to resolve the conflict. It places the photos from day 5 to day 15 and the screens from 15 to 22. The new date, 28, is right. Now look at the slack it shows for the photos. By the arrows, only testing waits for them, and testing starts on day 22. The program writes: 7 days of slack.

It is false. If the photos run 1 day late, Nina starts the screens 1 day later, and the shop is 1 day late. The true slack is zero.

This difference has a name: **phantom float**. Kyunghwan Kim defined it, in the PhD thesis he defended at Virginia Tech, as the distance between theoretical and real slack when resources are limited, and built a method that creates the missing arrows [@kim2003]. Seventeen years later, at the same university, Diana Franco Duran recorded that well-known programs still calculated the dates right and the slack wrong, because they ignore the contest for the resource [@franco2020].

The remedy does not depend on the program. Every time someone resolves a conflict over a person, write down the arrow and the reason: "screens after photos: same person". If one day someone else takes on the screens, the arrow goes together with the reason.

## Who owns the slack? The answer is legal, and it changes who pays
In a contract, slack is worth money. Suppose a firm promised to deliver on day 100 and planned to finish on day 90. Do the 10 days of slack belong to the firm, because it was the one that got organised? Or do they belong to the project, so that the client can spend them too?

The Society of Construction Law, in the United Kingdom, published a protocol that has become a reference in building disputes. Its position, when the contract says nothing, is that slack does not serve either side exclusively. A delay by the client only gives a right to more time if it takes the slack of the path below zero [@scl2017, p. 6 and 29].

The rule looks neutral and has a harsh consequence, which the protocol itself recognises. If the client is late first and uses up the slack, a later delay by the firm, which would have been harmless before, begins to generate penalties [@scl2017, p. 28].

```svg alt="Two timelines. In both, the plan ended on day 90, the deadline is day 100 and delivery comes on day 108. In the first, the council's 10-day delay comes before the firm's 8-day delay. In the second, the order is reversed." legenda="The same two delays in different orders. The dashed line is the contract deadline. Whoever is late after the slack has gone is the one who crosses the line. Fictional case, read so that slack serves whoever gets there first."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="250" y="30" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">deadline: day 100</text><text x="20" y="66" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The council is late first</text><rect x="140" y="80" width="107" height="32" rx="4" fill="#6aaeff"/><text x="193.0" y="102" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">council 10</text><rect x="250" y="80" width="85" height="32" rx="4" fill="#f472b6"/><text x="292.0" y="102" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">firm 8</text><rect x="30" y="80" width="107" height="32" rx="4" fill="#334155"/><text x="85" y="102" font-size="15" fill="#e6edf3" text-anchor="middle">plan: 90</text><path d="M250 40V118M250 112V119" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="380" y="136" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">the firm answers for 8 days</text><text x="20" y="174" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The firm is late first</text><rect x="140" y="188" width="85" height="32" rx="4" fill="#f472b6"/><text x="182.0" y="210" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">firm 8</text><rect x="228" y="188" width="107" height="32" rx="4" fill="#6aaeff"/><text x="281.0" y="210" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">council 10</text><rect x="30" y="188" width="107" height="32" rx="4" fill="#334155"/><text x="85" y="210" font-size="15" fill="#e6edf3" text-anchor="middle">plan: 90</text><path d="M250 160V187M250 220V227" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="380" y="244" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">the council answers for 8 days</text><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">both cases finish on day 108</text></svg>
```

The two cases in the drawing have the same delays and the same delivery day. The order changes, and so does who answers for it. Anyone who wants to avoid this writes it into the contract. The protocol recommends settling the matter before signing, observes that the word float almost never appears in standard contracts and suggests that the firm record in the schedule, as a task of its own, the time it has set aside for its risks [@scl2017, p. 28-29].

There is a second problem, that of **concurrent delays**. Both sides are late in the same period, and each points at the other. For the protocol, there is concurrency only if both events hit the critical path. If one of them happens within the slack created by the other, it caused nothing. The text admits that there are two rival legal views and chooses one [@scl2017, p. 30-31]. Here the critical path stops being a planning tool and becomes a theory of causation.

**In Brazil**, the law on public procurement and contracts deals with time without using this language. In the event of an impediment, stoppage or suspension of the contract, the schedule is extended automatically by the corresponding time, recorded by a short note on the file (Law 14.133 of 2021, art. 115, para. 5). The same law defines the risk matrix as the clause that shares out risks and responsibilities between the parties (art. 6, item XXVII) [@lei14133]. The text does not say whether an impediment that hits only one task with slack extends the whole deadline. That question is this lesson's, and the answer depends on the contract, on the matrix and on who judges. The matrix is the place to write the rule on slack before it is needed.

None of this is legal advice. In a real dispute, look for a lawyer who works with building or technology contracts, and take the history of the schedules, and not only the last one.

# quebre
## A railway worth billions called a plan the critical path when it was not
The error on the first pass was to watch an old path. The most instructive documented case is worse: presenting as the critical path a plan that was never calculated from the dependencies.

The Crossrail line, now the Elizabeth line, crosses London from east to west, with about 26 miles of tunnels and 10 new stations. There had been a fixed date since 2010: December 2018. In August 2018, four months before the deadline, the company responsible announced that it would not make it. The National Audit Office, which audits public accounts in the United Kingdom, investigated and published its report in May 2019 [@nao2019, p. 6-7].

What the auditors found about the schedule fits into four facts.

- The plan that guided the work from 2015 was a set of more or less separate plans, one for each part. It did not show the dependencies between projects and contracts [@nao2019, p. 27].
- It was designed to make suppliers move faster, and it was presented as the critical path of the programme [@nao2019, p. 27].
- At each update, in 2016, 2017 and 2018, the targets became tighter, and actual progress moved away from them soon afterwards. The assumed pace bore little resemblance to the pace the contractors had already shown [@nao2019, p. 27].
- In February 2018, the programme's management told the sponsors that the plan had always been ambitious and that, if the main contractors' programmes were added together, the work would end in 2020 [@nao2019, p. 27].

The last fact is the most revealing. The right information existed and was said in a formal meeting, six months before the announcement. The official document kept the other date.

The cause was not a lack of method. A plan can have two functions: to **press** and to **predict**. Both are legitimate. The report recognises that pressing suppliers is useful and understandable. The problem was that there was no realistic, integrated plan beside the ambitious one. Without it, the company had no way of choosing the most economical sequence or of deciding the opening date [@nao2019, p. 27]. A critical path calculated with wished-for durations describes the wish.

Costs followed. Changes to the design and to the contractors' schedules came to about 2.5 billion pounds between 2013 and 2018 [@nao2019, p. 7]. There were 36 main contracts, and the central company took on the risk of the handovers from one to the next. When a station ran late, whoever was waiting for it had to be compensated.

::: limite What this case does not prove
The report was written after the event, from documents and interviews, and states that it does not aim to apportion blame. A single case does not measure how often this happens. Nor do we know what would have happened with an integrated plan from 2015: the work was hard in any event, and part of the delay might exist with the best of schedules.
:::

## The list of favourite tasks hides the one that will run late
The same pattern appears on a smaller scale and in another disguise. A modernisation programme at the United States immigration service had 18 separate schedules. To make reporting simpler, the team built a high-level tool with tasks picked from each one. Management was concerned about one detail: the information in the summary did not match the source schedules. And, in the two schedules the auditors examined, links were missing on more than 60% of the remaining tasks in one and on 40% in the other. Neither had a valid critical path [@gao2015, p. 86].

The GAO guide draws a rule from this: do not choose in advance the tasks that go into the summary. Tasks that matter for cost or scope are not, for that reason, the ones that hold up the date, and those who only follow the favourites stop seeing the ones that have taken charge [@gao2015, p. 85]. The summary has to be **calculated** from the detail.

There is a quick test for any summary that lands on your desk. Pick a task that is not in it and ask: "if this one runs a month late, does the summary change?". If the answer is "I don't know", the summary is a shop window.

## Working faster and having more people can postpone the end
Intuition says that shortening tasks or adding people never makes the date worse. In a network with no limit on people, intuition is right: the delay formula, read the other way round, only goes down. With limited people and a fixed rule of "take the first ready task on the list", it fails.

The example is Graham's, with nine tasks [@graham1969, p. 416-419]. Task 9 is the longest, 9 days, and waits only for task 1. Tasks 5 to 8 wait for task 4. The rule does not change between the three cases.

```python rodar
import heapq

days = {1: 3, 2: 2, 3: 2, 4: 2, 5: 4, 6: 4, 7: 4, 8: 4, 9: 9}
before = {5: [4], 6: [4], 7: [4], 8: [4], 9: [1]}


def schedule(people, days):
    queue, active, done = list(days), [], set()
    free, now = people, 0
    while queue or active:
        for t in list(queue):
            ready = set(before.get(t, [])) <= done
            if free and ready:
                heapq.heappush(active, (now + days[t], t))
                queue.remove(t)
                free -= 1
        now = active[0][0]
        while active and active[0][0] == now:
            done.add(heapq.heappop(active)[1])
            free += 1
    return now


shorter = {t: d - 1 for t, d in days.items()}
print("3 people, original durations:", schedule(3, days))
print("3 people, 1 day less on all:", schedule(3, shorter))
print("4 people, original durations:", schedule(4, days))
```

With three people, the work ends on day 12. Shorten **every** task by 1 day, and it ends on day 13. Keep the durations and hire a fourth person, and it ends on day 15.

```svg alt="Two boards with three people and nine tasks. In the upper one everything ends on day 12. In the lower one, with each task a day shorter, it ends on day 13, because task 9 starts later." legenda="Each strip is a person and each number is a task. Above, task 9 starts on day 3. Below, all three people picked up short tasks on day 2, and number 9, the longest, only started on day 5. Example from Graham."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Original durations</text><rect x="40" y="44" width="264" height="26" fill="#1d2733"/><rect x="41" y="44" width="64" height="26" rx="3" fill="#facc15"/><text x="73.0" y="63" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><rect x="107" y="44" width="196" height="26" rx="3" fill="#facc15"/><text x="205.0" y="63" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">9</text><rect x="40" y="76" width="264" height="26" fill="#1d2733"/><rect x="41" y="76" width="42" height="26" rx="3" fill="#6aaeff"/><text x="62.0" y="95" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><rect x="85" y="76" width="42" height="26" rx="3" fill="#6aaeff"/><text x="106.0" y="95" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><rect x="129" y="76" width="86" height="26" rx="3" fill="#6aaeff"/><text x="172.0" y="95" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><rect x="217" y="76" width="86" height="26" rx="3" fill="#6aaeff"/><text x="260.0" y="95" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><rect x="40" y="108" width="264" height="26" fill="#1d2733"/><rect x="41" y="108" width="42" height="26" rx="3" fill="#6aaeff"/><text x="62.0" y="127" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><rect x="129" y="108" width="86" height="26" rx="3" fill="#6aaeff"/><text x="172.0" y="127" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><rect x="217" y="108" width="86" height="26" rx="3" fill="#6aaeff"/><text x="260.0" y="127" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">8</text><path d="M304 38V140" stroke="#fb8b8b" stroke-width="3"/><text x="312" y="96" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">day 12</text><text x="20" y="176" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">One day less on every task</text><rect x="40" y="190" width="286" height="26" fill="#1d2733"/><rect x="41" y="190" width="42" height="26" rx="3" fill="#facc15"/><text x="62.0" y="209" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><rect x="85" y="190" width="64" height="26" rx="3" fill="#6aaeff"/><text x="117.0" y="209" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><rect x="151" y="190" width="64" height="26" rx="3" fill="#6aaeff"/><text x="183.0" y="209" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">8</text><rect x="40" y="222" width="286" height="26" fill="#1d2733"/><rect x="41" y="222" width="20" height="26" rx="3" fill="#6aaeff"/><text x="51.0" y="241" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><rect x="63" y="222" width="20" height="26" rx="3" fill="#6aaeff"/><text x="73.0" y="241" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><rect x="85" y="222" width="64" height="26" rx="3" fill="#6aaeff"/><text x="117.0" y="241" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><rect x="151" y="222" width="174" height="26" rx="3" fill="#facc15"/><text x="238.0" y="241" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">9</text><rect x="40" y="254" width="286" height="26" fill="#1d2733"/><rect x="41" y="254" width="20" height="26" rx="3" fill="#6aaeff"/><text x="51.0" y="273" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><rect x="85" y="254" width="64" height="26" rx="3" fill="#6aaeff"/><text x="117.0" y="273" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><path d="M326 184V286" stroke="#fb8b8b" stroke-width="3"/><text x="334" y="242" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">day 13</text><text x="200" y="318" font-size="15" fill="#a9b7c6" text-anchor="middle">yellow: the chain of 1 and 9; blue: the others</text></svg>
```

The drawing shows the cause. In the original plan, when task 1 ended, someone was free to pick up task 9. With everything shorter, task 4 ended at the same moment as task 1. Tasks 5, 6 and 7 came earlier on the list, and the three people picked them up. The long task, the only one that could not wait, was left for later. Nobody broke the rule. It is the rule that cannot see the path.

Graham also proved that the damage has a limit. By the theorem in the previous section, the same team never reaches double. The practical lesson is in the remedy: put task 9 at the top of the list, and the three cases end on days 12, 10 and 12. In this example, the date obeys intuition again. Anyone who hands out work in order of arrival, in a small team with one long task hanging, is exposed to this. Priority has to know the network.

Adding people also carries the cost of teaching and coordinating, which the example leaves out on purpose. That is the subject of [aula:brooks].

## Requiring the method by contract did not show more punctual projects
If the critical path helps, projects obliged to use it should run late less often. The department of transport of South Carolina, in the United States, asked a university to check. From 2007 it began to require a CPM schedule on higher-risk works. Robert Mullen, Nathan Huynh and colleagues compared thousands of contracts before and after [@mullen2018, p. iv].

| Period | Projects | Without CPM, past the original deadline | With CPM, past the original deadline |
|---|---|---|---|
| Before the requirement | 1,856 | 58.7% | 47.8% |
| After the requirement | 2,097 | 47.5% | 54.3% |

The difference changed sign. Before, projects with CPM ran late less often. After, they ran late more often. If the sum was done with the deadline already adjusted by contract changes, the gap almost vanished: 16.1% against 14.5% in the second period. Splitting by type, size, duration and region, the authors found no pattern [@mullen2018, p. iv and 67-68].

It would be wrong to conclude that the method gets in the way. After 2007, those who received the requirement were precisely the riskier works. It is the same trap as comparing the mortality of people admitted to hospital with that of people who stayed at home. Medicine calls this confounding by indication: the reason that led to the treatment also leads to the bad outcome.

It would be equally wrong to conclude that the method helps. The authors list explanations that do not depend on risk. A scheduling tool does not attack the causes of delay. The durations used are single numbers. And the contractor may be running the works on a schedule different from the one it handed over [@mullen2018, p. 68].

That last hypothesis has support in the study itself. Of 45 contractors who answered the questionnaire, in 16 states, three quarters said they keep a working schedule separate from the contractual one [@mullen2018, p. iii]. The critical path the client watches may belong to a document that nobody follows.

Medicine went through the same difficulty with its care pathways. Rotter and colleagues started from 260 studies that really dealt with the subject, and only 27 had a trustworthy design. Most of those set aside compared before and after, with no control group, and that kind of study tends to exaggerate the effect [@rotter2012, p. 1 and 5]. When someone says "we adopted the critical path and our deadlines improved", ask the question they asked: improved compared with whom?

## Those who use it like it, and research about liking has limits
Hylton Olivieri and colleagues asked 532 construction professionals, 168 of them in Brazil, how they use three ways of planning: CPM, the collaborative planning known as Last Planner and methods based on locations within the works. CPM is the most used, by 71%, and 79% of those who use it analyse the critical path often [@olivieri2019, p. 14-17 of the manuscript].

The contrast appears in the tasks of the day. On analysing what might block this week's work, 65% of those who use Last Planner rated it well, against 46% of those who use CPM. The authors expected CPM to stand out on delays and disputes, and that hypothesis was not confirmed: Last Planner was more associated with fewer delays and quarrels [@olivieri2019, p. 21-23 of the manuscript].

The study has limits that the authors declare. The sample was gathered through professional and social networks, with no random draw. The answers are opinions. And those who choose a method usually like it. What can be taken away is modest: the critical path answers "what holds up the date?", and another conversation has to answer "what is missing before tomorrow's task can start?". A team that uses only the first question leaves the second without an owner.

## In large networks, delay comes in through doors that were not on the list
Two studies with data from real works discuss whether looking at the critical path is enough when the network has thousands of tasks.

Alexei Vazquez and colleagues studied 77 construction projects, with 323 schedules of 100 to 16 thousand tasks. The larger the network, the smaller the **fraction** of tasks on the critical path, with an exponent of about −0.79 [@vazquez2023]. In other words: when the network becomes ten times larger, the fraction falls to some 16% of what it was. The number of critical tasks does grow, by about 1.6 times, but is lost among the others. They also measured on how many tasks the delay exceeded total slack. The result did not follow the size of the critical path. It followed the density of the links and the chance of each link passing the delay on.

Marc Santolini, Christos Ellinas and Christos Nicolaides examined 14 engineering projects. A deviation in one task was associated with deviations in tasks up to four steps further on. In the worst performing projects, the largest deviations were in tasks with great **reach**, that is, with a lot hanging after them [@santolini2021].

::: debate Is the critical path dead?
Vazquez and colleagues conclude that the critical path is of limited use in large projects and that delay is a property of the whole network.
This lesson's reading is narrower. The final date is still the length of the longest path: that is a theorem, and no data overturns it. What the data overturn is the **fixed list**. If a task ran later than its slack, a path through it became longer than the old one. It joined the path. It was the first day's list that did not have it.
There are cautions. Both studies have authors who work at the same company in the projects business, and one of the articles declares that it paid the salary of one of them. The measure used was the fraction of late tasks, and not the days by which the project was late. And an association between neighbours may come from a common cause, such as the same team, without one having passed the delay to the other.
:::

For everyday work, the two studies suggest a cheap second look. Next to the slack, count how many tasks depend on each one, directly or indirectly. A task with slack 3 and forty dependants deserves more conversation than one with slack 3 and none.

## Being critical has a price, and it falls on people
The board says "zero slack". The reader hears "it will be your fault". The co-operative put Nina's name next to the photos, and from that day on every shower of rain became a failing of hers.

Three effects deserve watching. They are inferences of this lesson from the structure of the method, and not results of a study we have found.

**Pressure gathers on those who already have no room.** The person on the path gets the phone calls, the overtime and the questions. That person's rest also holds up the date, and it rarely appears on the board.

**Those with slack are treated as if they worked less.** Teo has 3 days to spare because another task takes longer, and not because he produces little. Slack is a position in the network, and not a measure of effort.

**The information gets worse.** If saying that a task has grown means becoming the centre of the next meeting, the person says so late. The critical path depends on honest durations, and the way it is used can destroy them.

The care needed fits into three agreements. The board shows tasks, and the name appears as a contact. The first question to whoever is on the path is "what do you need?". And whoever warns early that the slack has gone is thanked in public, because they gave the group the days that were still left.

In Brazil, looking only at the path of execution leaves out much of what stops public works. The Federal Court of Accounts, which audits federal spending, analysed 38,412 contracts with federal money and classed 14,403 as stalled or unfinished, 37.5% of the total [@tcu2019, p. 8]. Among the stalled works of the growth acceleration programme, the most common reason was technical, in 47% of cases, and site visits found problems that began before the works did, in the basic design [@tcu2019, p. 23]. André Brasil de Carvalho, in a PhD thesis at the Federal University of Pará, gathered twelve frequent causes of delay into four groups: supplies, labour, project management and weather [@carvalho2023, p. 8]. A critical path that starts on the first day on site was born late. Put the design, the licence, the purchase and the approval in the network.

## The arrow nobody wanted to draw
A fictional veterinary hospital is opening an imaging room. Dirce coordinates and has drawn the network on the wall. The electrical work takes 12 days. Buying the scanner has the order, 2 days, and the delivery, 10. After both come installation, 4, and training, 3. The two paths tie at 12, and the room opens on day 19.

Gaspar, from the works team, looks at the board and books two Saturdays. "If the electrics are critical, we'll push."

The trainee, copying the network into the file, asks the question: "between the order and the delivery, who signs?". Silence. Everybody there knows. The person who signs is Eunice, the clinical director. The last five purchases waited for her signature for 6, 9, 11, 8 and 11 days. The average is 9.

With the wait in its place, the purchase takes 21 days, and the room opens on **day 28**. The electrics have 9 days of slack. Gaspar's Saturdays buy nothing. The critical path runs across the director's desk, and the board on the wall had hidden it with a short line and no number.

### Why nobody said so
The reasons come out in the corridor, and all of them are decent. Dirce thought Eunice already knew. The buyer didn't want to seem to be chasing the boss. Gaspar supposed that a signature isn't a task. And Eunice operates on animals three days a week: she signs at night, when she gets home.

Frances Milliken, Elizabeth Morrison and Patricia Hewlin interviewed 40 employees. Most had at some point kept a concern from their manager. The reason given most often was the fear of being seen badly and damaging relationships [@milliken2003]. James Detert and Amy Edmondson found something deeper: rules that people carry without examining them, about when speaking is risky, which help to explain silence at work [@detert2011]. I read both abstracts.

Together, they split Dirce's problem in two. It may be that speaking costs a great deal there. And it may be that nobody has tested it in years. **Only a conversation tells one case from the other**, and it can be designed to cost little. When the wait is for another team, and not for the person in charge, see the scene in [aula:dependencia].

### Three ways to draw the same wait
| On the board | What it protects | What it spoils |
|---|---|---|
| "Purchasing process: 21 days" | Nobody is exposed | The wait vanishes inside a box again, and Gaspar stays on Saturdays |
| "Eunice: 9 days", on the wall, without warning | The truth is in view | The director finds herself in public, and the next truth never reaches the wall |
| "Purchase decision: 9 days", shown to her first | The network is right, and she can act | It takes Dirce alone into a room where nobody has been |

Dirce goes, with the sheet folded. "Doctor, I found 9 days that nobody had counted. They are the days the purchase waits for the decision. This isn't a complaint: you sign at night because by day you are operating. If the wait falls to 3, the room opens on day 22, and not on day 28. Which would you prefer: a fixed half hour on Wednesdays, or someone who signs up to a certain amount?"

Eunice spends a while looking at the five numbers. The first question is defensive: "who else has seen this?". Dirce answers with the truth: "the team knows. I wanted you to see it before it went on the wall". The second is of another kind: "up to what amount?".

**The price of the choice.** Eunice delegated purchases up to a ceiling, and in the second month someone bought the wrong bracket. She reminded Dirce, without smiling, whose idea it had been. People in finance lost the habit of catching her in the corridor for "one quick signature". And Gaspar had already used up one of the team's Saturdays.

::: exercicio Draw the wait
Choose a project of yours and look for a wait that is missing from the network, preferably that of someone with more power than you. Write the neutral name of the task, where the number came from, and the conversation with the person, in up to five sentences, with two ways out for them to choose from. Say too what you would do if the conversation weren't safe.
:::
::: solucao
Name: "decision on the contract: 7 days". Origin: the last four took 5, 8, 7 and 8. Conversation: "I measured how long each step waits, and one of them is the decision on the contract. I want you to see it before the others. If it falls to 2 days, we gain a week. Would you prefer a fixed time, or an amount up to which the team decides?". If it isn't safe: take only the combined number, along with other waits, through someone the person trusts, or record the step as an assumption of the plan.

**Marking, from 0 to 5.** The task describes a decision, and not somebody's defect (1). The number comes from counted cases (1). The person sees it before the rest (1). There are two real ways out, and the date each one buys (1). Has a plan for when speaking is risky (1).
:::

**One step up.** A principal runs her eye along the arrows looking for those that reach the people in charge, because they are the ones the team draws without a number. A director asks the question before the trainee does: "which part of this board is waiting for me?". Eunice's 9 days were never a secret. What she had created, without one harsh word, was a team that found it more comfortable to work on a Saturday than to tell her.

# agora
## From the board on paper to a dispute with no single answer
The exercises rise in difficulty. Do each one on paper before opening the solution. The challenge from the first pass, with Nina on both tasks, still works as a warm-up.

::: exercicio Two passes and money badly spent
A school is preparing its science fair. The tasks, with days and waits, are: A, theme, 4 days; B, invitations, 6 days, after A; C, buying materials, 3 days, after A; D, registrations, 5 days, after B; E, experiments, 9 days, after C; F, setting up, 2 days, after D and E.
a) On what day is the fair ready, and what is the slack of each task?
b) The head offers money to shorten the experiments by 3 days. How many days does the fair gain?
c) What question would you ask before accepting?
:::

::: solucao
a) Forwards: A ends on 4, B on 10, C on 7, D on 15, E on 16, F on 18. The fair is ready on day 18. Backwards: E and D can end by 16. E has slack 0; D, slack 1. B can end by 11: slack 1. C can end by 7: slack 0. A has slack 0. Critical path: A, C, E, F.
b) One day. The path A, B, D, F measures $4 + 6 + 5 + 2 = 17$. With E at 6 days, the old path falls to 15, and the one of 17 takes over.
c) "Can the money be split between the experiments and the registrations?" Taking 2 days off E and 1 off B, or off D, brings the fair to day 16. They are the same three days bought, and they yield 2 instead of 1.
:::

::: exercicio The slack that two people spent
At the same fair, Beatriz looks after the invitations and Davi the registrations. The board shows "slack 1" for each. Both run 1 day late and say they were allowed to. On what day is the fair ready? Rewrite the information on the board so that the confusion does not happen again.
:::

::: solucao
The path A, B, D, F goes from 17 to 19 days, and the fair is ready on day 19, one day later than planned. Total slack was 1 for the whole path.
One way of writing it: "Invitations and registrations have 1 day between them. Whoever needs it tells the other person before using it." The free slack of the invitations is 0, and that of the registrations is 1. So Beatriz always affects Davi, and Davi only affects someone if he goes past 1 day.
:::

::: exercicio Buying days for Sunflower's shop
Invented prices. Catalogue: 1 day less for 900. Photos: up to 4 days, at 400 each. Screens: up to 3 days, at 300 each. Testing: up to 2 days, at 800 each. Delivery cannot be shortened. What is the minimum spend to open on day 18? And on day 17? Explain why the second purchase has two tasks.
:::

::: solucao
**Day 18:** 3 days of photos, 1,200. No critical task is cheaper per day, and the limit of 3 days for the photos, before the screens take over, has not yet been passed.
**Day 17:** after 3 days of photos, photos and screens end together. The fourth day can come from three places: testing for 800, the catalogue for 900, or photos **and** screens together for $400 + 300 = 700$. The third is the cheapest. Total: 1,900.
With two critical paths side by side, shortening only one changes nothing. You have to cut both, or a task that is on both. We checked every combination by computer, and 1,900 is the minimum.
The staircase of prices is 400, 400, 400, 700 and 800 per day. It only goes up. Each day gained leaves more paths level, and the next one costs more. Use this to negotiate: "the first day is cheap; the fifth costs twice as much".
:::

::: exercicio Three arrivals that are not independent
Delivery, photos and screens each have a 60% chance of arriving by the agreed day. A colleague multiplies and says 22%. Between what values can the real chance of all three arriving lie? Give a story for each extreme.
:::

::: solucao
The joint chance does not exceed the smallest of the three: 60%. And it does not fall below $0.6 + 0.6 + 0.6 - 2 = -0.2$, which becomes zero, because a chance is not negative. So it lies between 0% and 60%.
**Near 60%:** all three depend on the same thing, such as the release of the money. If it comes, everything arrives; if it doesn't, nothing does.
**Near 0%:** all three compete for the same person. When one goes well, it is because the others were set aside.
**22%** is the case with no link at all. Someone who multiplies is asserting independence, and should say so out loud. Here a common cause **raises** the chance of making the meeting point; in a sequence, it spreads the total more. The effect of the link depends on the shape of the network.
:::

::: exercicio The criticality index is a price
Assume continuous random durations, so that two paths never tie. Shorten task $t$ by a fixed and very small amount $\varepsilon$, in every scenario. Show that the mean date falls by $\varepsilon$ times the criticality index of $t$. Then explain why the sum stops holding for large reductions.
:::

::: solucao
Fix a scenario. The date is the greatest length among the paths. That maximum is reached by one path only, and there is a positive distance to the second.
If $t$ is on the longest path and $\varepsilon$ is smaller than that distance, the date falls by exactly $\varepsilon$. If $t$ is not, the longest path does not change, and the date does not fall.
Taking the mean, the fall per unit of $\varepsilon$ is 1 in the scenarios where $t$ is critical and 0 in the others, except for the scenarios in which the distance is smaller than $\varepsilon$. The chance of those goes to zero as $\varepsilon$ goes to zero, and in them the fall lies between 0 and $\varepsilon$, so they carry no weight in the limit. Therefore,
$$ \lim_{\varepsilon \to 0} \frac{E[T] - E[T_\varepsilon]}{\varepsilon} = \Pr[t \text{ is on the longest path}] $$
**Reading:** the index is the value, in mean days, of each day taken off the task. A day of speeding up that costs 400 on a task with an index of 25% really costs 1,600 per mean day gained.
**Large reductions:** as $t$ shrinks, it stops being critical in more scenarios, and the gain per day falls. With Sunflower's ranges, a tiny reduction in the photos yields 0.75 of a day per day. A reduction of 1 whole day yields 0.70.
The argument is ours; the definition of the index is Dodin and Elmaghraby's [@dodin1985].
:::

## A qualifying case: 8 days late and three defensible values
::: exercicio Who answers for the 8 days?
The case is fictional. The council of Vila Serena hired the firm Ateliê Norte to deliver a system for booking medical appointments by day 100. The contract sets a penalty per day of delay and **says nothing about slack**. Delivery came on day 108.

The signed schedule has four parts. The council hands over the old data on day 30, and the firm takes 20 days to migrate them. In parallel, the firm configures the system from day 5 to day 45. When migration and configuration end, there are 25 days of testing and 15 of training. Planned finish: day 90.

What happened, according to each document:

1. The council handed over the data on day 40. Both sides agree.
2. The person doing the configuration was away for 8 days. Configuration ended on day 53. This is in the firm's internal log, and the firm did not tell the council.
3. Testing took 29 days, and not 25. The firm blames "unclear requirements". The defect log shows programming errors.
4. Training started 4 days after testing ended. The firm says the promised room was occupied. The council says it offered another, by message, and that nobody replied. The message exists. It is not known whether the other room was suitable.

Say for how many days the firm answers. Show the working, the possible readings and what information would decide between them.
:::

::: solucao
**First, the network.** Plan: migration ends on $30 + 20 = 50$ and configuration on 45, with 5 days of slack. Testing goes to 75 and training to 90. Slack to the contract deadline: 10 days.

**Step by step, one event at a time.**

| Event | Forecast finish | What changed |
|---|---|---|
| Signed plan | 90 | 10 days remain to the deadline |
| Data on day 40 | 100 | migration ends on 60; the slack to the deadline has gone |
| 8 days away | 100 | configuration ends on 53, before migration: it held up nothing |
| Testing 4 days longer | 104 | the firm's delay, on the critical path |
| Room, 4 days | 108 | disputed delay, on the critical path |

**The absence is bait.** It looks serious and is in the firm's own log. But the delay in the data gave configuration 10 more days of slack, and 8 fitted. It caused not one day. Hiding the fact, however, costs credibility in everything else.

**Reading A, contract deadline.** Without a clause, slack belongs exclusively to nobody, as the British protocol proposes [@scl2017, p. 6 and 29]. The delay in the data used up the slack and did not go past day 100: it earns no more time. After that, the 4 days of testing are the firm's. The room decides the rest. If the fault was the council's, the deadline moves to 104, and the firm answers for **4 days**. If the other room was suitable, it answers for **8 days**.

**Reading B, planned finish.** If the contract, its annexes or the applicable law give the firm back the time the council took from it, the 10 days for the data go into the deadline, which moves to 110. Delivery on day 108 is on time: **zero**. In a Brazilian public contract, the firm can argue that the missing data were an impediment and ask for an extension for the corresponding time [@lei14133]. The council can reply that only part of the work stopped. It is an open legal question in this case.

**What would decide.** The exact text of the extension clause. The risk matrix, if there is one. The minutes in which the firm warned, or did not, about the data. The capacity and equipment of the other room. The version of the schedule both sides were using on day 40.

**Marking criteria.**
- Recalculates the network after each event, in order, and not only at the end: 25 points.
- Notices that the absence is not critical and explains why: 20 points.
- Presents at least two readings of slack with the consequence of each: 20 points.
- Separates accepted fact, disputed fact and interpretation: 15 points.
- Says which document would change the answer: 10 points.
- Recognises the limits of the opinion itself and says who should decide: 10 points.
An answer with one number only, even if it is 4, loses half the points. The case was written to have 0, 4 and 8 as defensible values.
:::

## A research plan that fits in one term
**Question.** In software teams, how often was the task that held up delivery on the list of tasks being watched at the start?

**Method.** Choose 10 to 15 deliveries already finished, in one or two organisations. For each, recover the initial plan and the list of what was being followed. Then rebuild the path from back to front, with the question from the proof: "who arrived last and held you up?". Do this with two people who worked on the delivery, separately.

**Data.** Proportion of deliveries in which the final chain contained at least one task outside the list. Type of missing link: task, person, approval or supplier. Agreement between the two people.

**Threats to validity.** Memory rebuilt after the event. Cancelled deliveries, which vanish from the sample. Fear of pointing at colleagues: guarantee anonymity and ask about tasks, and not names. Ask for formal permission and follow your institution's rules on research ethics.

**What to expect.** If almost all the chains were on the list, ordinary watching works there. If half were not, the gain lies in recalculating, and not in chasing harder.

# lembrar
## Four sentences to take away
The earliest date is the longest path, and the path itself is the proof of it.

Slack holds for one delay alone and belongs to the whole path.

The list of critical tasks ages; the calculation, redone, does not.

The network cannot see people until someone draws the arrow.

## What is still debated, and when each side is right
**Watch the path or watch the network?** Vazquez and colleagues say the path loses its usefulness as the network grows [@vazquez2023]. The GAO still puts the path at the centre and asks for attention to what is nearly critical too [@gao2015, p. 88]. In a network of twenty tasks, with one path much longer than the others, the GAO is right: you can watch the path and the runner-up. In one of ten thousand, with hundreds of paths almost level, a short list is an illusion of control. What decides is the distance between the first path and the following ones, compared with how much the durations vary.

**Can a plan be a target and a forecast at once?** The Crossrail case suggests not. Those who defend tight targets say that without pressure work spreads to fill the time available. The auditors do not deny the pressure; they ask for a second, realistic plan beside the first [@nao2019, p. 27]. The separation of the two has already appeared in [aula:estimativa].

**Does the origin matter?** If CPM was derived from PERT, as Smith and colleagues argue [@smith2020], the story of two methods with opposing philosophies, one for industry and the other for research, becomes weaker. For those who use it, the effect is small. For those who teach, there is a piece of advice: do not choose between them by name, but by what is known about the durations.

**Is the method neutral?** In contracts, it decides who pays. On the board, it decides who is chased. The sum is the same for everyone; the use is not.

## Three open questions and how to attack each one
::: aberto Can projects with packaged prices be shortened almost optimally?
**Why it is open:** Daboul, Held and Vygen have a method that spends at most $d/2$ times the minimum, in chains of up to $d$ tasks. They show, under accepted conjectures, that less than $(d+2)/4$ cannot be achieved. Between the two values there is an interval with no answer [@daboul2022, p. 3].
**Method:** mathematical analysis for special cases; experiments with networks from real projects, comparing the method with the calculated optimum.
**Data:** networks with short chains, common in small teams, and real price tables.
**Threat:** networks drawn by computer may be less hard or harder than real ones.
**What would change the conclusion:** if, in real networks, the greedy choice comes within a few per cent of the optimum, the theoretical difficulty weighs little in practice.
:::

::: aberto Which group of tasks brings the project down when it fails together?
**Why it is open:** Fei Wu, Erik Demeulemeester and Jannik Matuschke observe that models usually treat delays as independent, and that this can greatly understate the worst case. They propose groups of tasks that are delayed by the same cause. Finding the worst set of groups is NP-hard, even in restricted situations [@wu2026, p. 1-3].
**Method:** in a real project, list the common causes (one supplier, one person, one test environment), mark the tasks hit by each and recalculate the date with one and with two causes active.
**Data:** records of delays with their cause, in at least twenty similar projects.
**Threat:** the cause written down is usually the one that creates least conflict.
**What would change the conclusion:** if two or three causes explain almost all the worst cases, watching causes pays better than watching tasks.
:::

::: aberto Does requiring the critical path improve punctuality?
**Why it is open:** the South Carolina study found opposite signs in two periods, and the authors themselves point out that the requirement falls on the riskier works [@mullen2018, p. 68].
**Method:** if the rule uses a cut-off, such as the value of the contract, compare works slightly above and slightly below it. Another way is to use the rule coming into force on different dates by region.
**Data:** public contracts with value, original deadline, changes and delivery date. In Brazil, part of this is open.
**Threat:** contracts may be split to stay below the cut-off. And "having the schedule" does not mean using it.
**What would change the conclusion:** a clear gain near the cut-off would show an effect of the method; no gain would show that the requirement has become paperwork.
:::

## What to do on Monday
Take the project that worries you most and set aside forty minutes with those who do the work.

1. Start with the last task and ask: "who are you waiting for last?". Walk backwards until you reach something that starts today.
2. Next to each task, write **who** does it. Where the same name appears on two parallel tasks, draw the arrow and the reason.
3. Add up the path. Add up the second longest. Write the difference between the two in large letters: it is how much you can gain before the problem moves elsewhere.
4. Count the arrows that reach the final test. If there are more than three, ask for the chance of **all** of them arriving.
5. Write the slack on the path, with the names of those who share it.
6. Set the day of the next calculation. Once a week, or the moment someone goes past their slack.

Take this ready-made sentence to the board: "Today, what holds up the date is ___. If ___ grows by more than ___ days, it becomes ___. To finish sooner, the next day costs ___."

## When not to use it, and what would change this lesson
Do not use it when the work is a queue of similar, independent items. In that case, forecasting by throughput costs less and errs less, as [aula:previsao] shows. Do not use it when the next task depends on what will be discovered in the current one: the network will feign a certainty that does not exist. And do not use it to chase a person.

Three things would change the conclusion. The first would be a study with random assignment, or close to it, showing that recalculating the path every week does not change the result. The second, evidence that teams find out by themselves, with no drawing, what holds up the date. The third, a program in common use that calculates slack correctly with shared people and relieves us of the duty to draw the arrow. Until then, Jussara's question stands: which of these tasks holds up the opening?
