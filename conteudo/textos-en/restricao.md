# ideia
## Three definitions of a bottleneck that can point to three places
The first pass used the cleanest case: four stages in a row, very different capacities and nothing unexpected. There, the stage with the lowest capacity, the one with the longest queue and the one that pays most when improved are the same. Outside that case the three come apart, and many arguments about "who is the bottleneck" are arguments about definitions.

::: definicao Constraint, by three routes
- **By capacity.** It is the resource whose capacity is equal to or less than what is asked of it.
- **By accumulation.** It is the stage in front of which work piles up.
- **By effect.** It is the stage at which a small increase in capacity most increases the result of the whole system.
:::

The first is the definition in Eliyahu Goldratt's books. It appears in this form, with its source, in a study of courts by Moshe Bar Niv, Zvi Lieber and Boaz Ronen [@barniv2010, p. 267]. The second is the practical advice this lesson gives: look at where things pile up. The third comes from systems engineering. Since the 1990s, Semyon Meerkov and colleagues have given the name bottleneck to the machine with the largest effect on the output of the system. As that effect is hard to measure while the line is running, they use an indirect rule, based on how much each machine is blocked or without material [@biller2008, p. 14889]. Stephan Biller and his co-authors draw from this definition a consequence that the other two do not see: the bottleneck may move to another machine because the **quality** of the parts changed, with every capacity the same as before [@biller2008, p. 14888].

This lesson uses the third as the **meaning** and the other two as **clues**. The reason is money. Anyone looking for the constraint wants to know where the next pound pays most, and only the definition by effect answers that.

| Situation | Lowest capacity | Longest queue | Greatest effect |
|---|---|---|---|
| The shop in the lesson, at the start | photo | photo | photo |
| An earlier stage works in large batches | another stage | the one that receives the batches | perhaps the one that makes them |
| All have similar capacity, and days vary | none stands out | changes from day to day | all have some effect |
| Fewer pieces arrive than could be handled | the lowest in the shop | none | the way in |

## Not every constraint is a machine or a person
The last row of the table has already left the warehouse. Bar Niv and colleagues separate four types [@barniv2010, p. 268-269].

1. **Of resource.** The shop's photography. A specialist. An operating theatre.
2. **Of market.** Orders are missing, or pieces to sell are. It is where the shop ends up in the part about what goes wrong.
3. **Of policy.** A rule nobody revisits: "we only publish on Fridays", "every request needs three signatures".
4. **Dummy.** A cheap resource that holds up an expensive one. Their example is the judge who types her own rulings because there is nobody to type them.

Fernando de Souza's dissertation, at the University of São Paulo, records a remark by Goldratt that changes the order of the search: most of the time, the physical constraint is a reflection of a behaviour or a procedure in the organisation [@souza1997, p. 6]. In the shop, Lia does not photograph six pieces because somebody decided, without saying so, that cleaning and dragging is the photographer's job. The camera is the visible constraint. The silent arrangement is the one behind it.

Pieter Pretorius took this further. In his view, the five steps were written for physical constraints. If the constraint is a bad policy, it makes no sense to "exploit it better" or "align the rest to it". The right step is to replace the policy [@pretorius2013, p. 5-7 of the PDF]. The remark avoids a common absurdity: a team that organises all its work around an approval whose purpose nobody remembers.

## The idea is old, and so is the dispute over what is new
That the scarcest thing rules the whole is an old observation. In agronomy it is called a law. A plant grows according to the nutrient it lacks most, and adding the others does no good. The principle is usually attributed to Justus von Liebig. Rienk van der Ploeg, Wolfgang Böhm and Mary Beth Kirkham argue that Carl Sprengel published it earlier, in 1828, and propose sharing the name between the two [@vanderploeg1999].

Goldratt's version was born far from the fields. In 1979 he launched a computer program for scheduling factories. Kevin Watson, John Blackstone and Stanley Gardiner tell this story in a review of more than four hundred texts. The program came in a sealed box, and the factory received the schedule without knowing how it had been made. Some stations were kept busy and others idle. Workers were assessed on individual efficiency. The outcome was predictable: they ignored the schedule and produced for stock, so as not to look idle [@watson2007, p. 390].

The novel *The Goal*, of 1984, was written largely to solve that problem of living together: explaining to people why a stopped machine may be the right decision [@watson2007, p. 391]. The five steps in this lesson came later. The order matters. **The method was born of a failed implementation, and what was missing was conversation, not an algorithm.**

And what is new? Samuel Cogan, at a Brazilian conference on costs, points out that calculating the gain per unit of the scarce resource was already in cost accounting textbooks before Goldratt [@cogan2004, p. 6 of the PDF]. Dan Trietsch is harsher: he says the whole is a useful way of focusing, with an impressive record, and that it is neither a theory nor mandatory, contrary to what the publicity claims [@trietsch2005]. Watson and colleagues reply from elsewhere. For them, the merit lies in bringing known parts together on a common, practical foundation [@watson2007, p. 400].

This lesson's reading: the parts are old, the order of the five steps is a useful contribution, and the word "theory" promises more than it delivers. What follows separates what can be proved, what has been measured and what is the experience of those who apply it. The use of the same idea to protect project deadlines, with the critical chain, is left to the lessons [aula:critico] and [aula:buffer].

# imagine
## The bridge does not mention that cars have drivers
**Where it is right.** Widening the road before the bridge lengthens the queue and does not change how many get across. It is the lesson's first rule, visible from a distance.

**Where it misleads.** A bridge has a fixed width. A person does not. Someone working at the slowest stage speeds up on sensing the queue grow, gets tired, makes mistakes, asks for help or leaves. The capacity "3 a day" for Lia is an average of how she has worked until now, under the rules in place until now.

**What it hides.** On the road, nobody blames the bridge. In a team, the slowest stage has a name and a desk. Saying "the bottleneck is photography" in a meeting sounds like "the problem is Lia". The lesson's case shows the opposite: she carries work that belonged to others. A fairer and more exact way of speaking is: "everything passes through the photo; what are we putting in its way?".

# preveja
## We think of adding before we think of taking away
Most people get it right that doubling the repair team does not help, once they have done the sum. The commonest stumble comes next. With the photo identified, the idea that appears is to buy the second camera. Taking away from Lia everything that is not photography comes to mind later.

Gabrielle Adams, Benjamin Converse, Andrew Hales and Leidy Klotz studied this preference in eight experiments. Faced with an object, a text or a situation to improve, people look first for what to add, and overlook solutions that consist of removing. The effect shrinks when the task reminds them that removing is allowed, and grows when a person's mind is occupied [@adams2021]. A meeting at the end of the day, with the room full of furniture, is a good example of an occupied mind.

The five steps can be read as an antidote. The second, exploit, asks what to take away. The fourth, elevate, asks what to buy. The order forces the first question. That reading is this lesson's; the experiments did not test the method.

## Looking at who is busiest points to the wrong place
The second intuition that fails is to look for the most tired person. Joana works without stopping and is not the limit. Nuno waits all afternoon and seems to have time to spare. Busyness says how much each person works. It does not say how much of that work reaches the end.

Goldratt and Fox's rule 3 separates the two: activating a resource is different from utilising it [@watson2007, table 1]. Eight repairs a day activate the workshop. Three of them are utilised. The other five become an obstacle at Lia's door.

That is why individual measures get in the way. If the shop rewards each team for what it produces, Joana has an honest reason to fill the room. It is what happened in the factories with the sealed program: nobody sabotaged anything, and each person did what their assessment asked for [@watson2007, p. 390].

## Equal shares look fair and hardly help
The third intuition is to share out. "A quarter of the money for each stage." The lesson rejects that option in one line. The size of the loss is worth seeing. Suppose the money buys 4 units of daily capacity. One for each stage takes the photo from 3 to 4, and 80 pieces come out in 20 days. All four on the photo take it from 3 to 7, and 140 come out. The first split sounds balanced and delivers a quarter of the gain.

Fairness between teams is a serious value. It has a better home than the capacity budget: in the workload, in recognition and in who is heard before the decision.

# rodar
## With nothing unexpected, the whole obeys the smallest number
The sum in the meeting was done with examples. It holds for any number of stages.

::: teorema The line without variation
Stages in sequence have capacities $c_1, \dots, c_n$ a day, and $a$ pieces a day arrive. There is free space between them and no variation. After an initial period, the daily output is
$$ s = \min(a, c_1, \dots, c_n) $$
and the queue before stage $i$ grows, each day, by $\min(a, c_1, \dots, c_{i-1}) - \min(a, c_1, \dots, c_i)$.
:::
::: demonstracao
Let $s_i$ be the daily output of stage $i$, with $s_0 = a$. The stage passes on no more than it receives and no more than it can. If it receives more than it can handle, it works at full capacity and leaves a queue; if it receives less, it passes everything on. In both cases, $s_i = \min(s_{i-1}, c_i)$. Applying this from 1 to $n$, $s_n = \min(a, c_1, \dots, c_n)$. What is left over before stage $i$ is $s_{i-1} - s_i$. $\blacksquare$
:::

Two consequences explain what the shop saw. Raising a capacity that is not the minimum does not change $s$. And the queue grows in front of **every** stage that is slower than all the earlier ones, not only in front of the slowest of all. In the warehouse, repair (8) is below the arrivals (9): there is a small queue there too, of one piece a day. Whoever stops at the first queue they find may attack the wrong one.

## With good and bad days, the whole delivers less than the smallest
Now the real case: each stage has good days and bad days. *The Goal* became famous for a game with dice that shows this. Four people in a row pass matches along, and each passes at most what their die says. The average of a die is 3.5. How much does the row deliver per round?

::: teorema Variation only takes away
If the capacities on a given day are drawn at random, and no pieces are kept between stages, the average output is $E[\min(C_1, \dots, C_n)]$, and
$$ E[\min(C_1, \dots, C_n)] \le \min(E[C_1], \dots, E[C_n]) $$
:::
::: demonstracao
In any draw, $\min(C_1, \dots, C_n) \le C_i$, for each $i$. Taking averages, $E[\min] \le E[C_i]$ for each $i$, including the smallest of them. $\blacksquare$
:::

One stage's good day is wasted when it coincides with another's bad day. The program counts every case of the dice and then simulates the row with space to keep pieces between stages.

```python rodar
from itertools import product
from random import Random

FACES = range(1, 7)


def without_storage(stages):
    """Average of the lowest die, counting every case."""
    cases = product(FACES, repeat=stages)
    return sum(min(c) for c in cases) / 6**stages


def with_storage(days, times=400):
    """Four equal stages, with free space between them."""
    done = waiting = 0
    for seed in range(times):
        draw = Random(seed)
        queues = [0, 0, 0]
        for _ in range(days):
            moves = draw.choice(FACES)
            for i in range(3):
                queues[i] += moves
                moves = min(draw.choice(FACES), queues[i])
                queues[i] -= moves
            done += moves
        waiting += sum(queues)
    return done / times / days, waiting / times


for stages in (1, 2, 4):
    print(f"{stages} stage(s), no storage: {without_storage(stages):.2f} a day")
for days in (20, 200, 1000):
    mean, waiting = with_storage(days)
    print(f"4 stages, {days:4} days with storage: {mean:.2f} a day, {waiting:.0f} pieces waiting")
```

Four *identical* stages of 3.5 deliver 1.76 when nothing can be kept. Half. With space to keep pieces, the average climbs slowly towards 3.5, and the price appears in the last column: waiting pieces that never stop growing. There is no slowest stage in this example. Even so, there is loss and there is a queue.

This is the rule that the case with nothing unexpected was hiding. **In a line with variation, making all the capacities equal is a bad target.** Goldratt and Fox put it in the first of their nine rules: balance the flow, not the capacity [@watson2007, table 1].

## Where one more unit pays most
Go back to the definition by effect. The next program simulates three stages with daily variation and twelve waiting places between them. It then adds a unit to each stage, one at a time, with the same draws, and measures the difference. This computes the effect that Meerkov and colleagues use in their definition, in the one place where it is cheap: a simulation.

```python rodar
from random import Random

DAYS, SPACE = 20_000, 12


def output(capacities):
    """Daily variation and 12 places between stages."""
    draw = Random(7)
    queues, total = [0, 0], 0
    for _ in range(DAYS):
        a, b, c = (int(draw.random() * (2 * m + 1)) for m in capacities)
        left = min(c, queues[1])
        queues[1] -= left
        passed = min(b, queues[0], SPACE - queues[1])
        queues[0] -= passed
        queues[1] += passed
        queues[0] += min(a, SPACE - queues[0])
        total += left
    return total / DAYS


def gains(capacities):
    base = output(capacities)
    print(f"capacities {capacities}: {base:.2f} come out a day")
    for i, name in enumerate(("first", "second", "third")):
        larger = list(capacities)
        larger[i] += 1
        gain = output(larger) - base
        print(f"  1 more at the {name:6}: {gain:+.2f}")


gains([8, 3, 10])
gains([6, 6, 6])
gains([7, 6, 7])
```

There are three different answers.

- **Capacities 8, 3 and 10.** One unit at the second brings almost one piece a day. At the others, nothing. This is the world of the first pass.
- **Capacities 6, 6 and 6.** There is no smallest. Every stage brings a little, and the middle one brings more, because it suffers from missing pieces on one side and missing space on the other. The line delivers 4.4, well below 6.
- **Capacities 7, 6 and 7.** The second is the smallest and brings most. Its neighbours, with one unit to spare, still bring close to 0.1 each.

The sentence "only the constraint changes the total" is true when the gap between stages is wide, and approximate when it is narrow. The shop in the lesson has 3 against 8. There the sentence holds. If one day the photo is at 9 and repair at 8, give the sentence the weight of an approximation, and measure.

```svg alt="Three groups of three bars with the gain from one more unit at each stage. In the 8, 3, 10 group only the middle bar exists, at 0.87. In the 6, 6, 6 group all three are small and the middle one is slightly larger. In the 7, 6, 7 group the middle one is larger and its neighbours are small, but present." legenda="Each group is a line with three stages, and the capacities are underneath. The height is how many more pieces come out per day when that stage gains a unit. The more alike the capacities, the less the word bottleneck describes the line."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">What one more unit brings</text><path d="M16 196H388" stroke="#94a3b8" stroke-width="2"/><text x="40" y="189" font-size="15" fill="#6aaeff" text-anchor="middle">0</text><rect x="64" y="65.5" width="28" height="130.5" rx="3" fill="#facc15"/><text x="78" y="58.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0.87</text><text x="116" y="189" font-size="15" fill="#6aaeff" text-anchor="middle">0</text><text x="78" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8 · 3 · 10</text><rect x="150" y="178.0" width="28" height="18.0" rx="3" fill="#6aaeff"/><text x="164" y="171.0" font-size="15" fill="#6aaeff" text-anchor="middle">0.12</text><rect x="188" y="170.5" width="28" height="25.5" rx="3" fill="#facc15"/><text x="202" y="163.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0.17</text><rect x="226" y="178.0" width="28" height="18.0" rx="3" fill="#6aaeff"/><text x="240" y="171.0" font-size="15" fill="#6aaeff" text-anchor="middle">0.12</text><text x="202" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">6 · 6 · 6</text><rect x="274" y="184.0" width="28" height="12.0" rx="3" fill="#6aaeff"/><text x="288" y="177.0" font-size="15" fill="#6aaeff" text-anchor="middle">0.08</text><rect x="312" y="161.5" width="28" height="34.5" rx="3" fill="#facc15"/><text x="326" y="154.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0.23</text><rect x="350" y="182.5" width="28" height="13.5" rx="3" fill="#6aaeff"/><text x="364" y="175.5" font-size="15" fill="#6aaeff" text-anchor="middle">0.09</text><text x="326" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">7 · 6 · 7</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">extra pieces a day, stage by stage</text></svg>
```

::: experimento Four people, a die and a pot of paper clips
Sit four people in a row. The first has a full pot of paper clips. In each round, each person rolls the die and passes on at most the number shown, limited to what is on their table. Note how many clips reach the end in 20 rounds and how many stayed in the middle. The simulation above predicts, on average, about 54 at the end and 16 in the middle. Then give two dice to three of the people and only one to the other, and compare. Where the clips pile up stops being a surprise.
:::

# linhas
## Step one, identify: read who is blocked and who is idle
The definition by effect asks for an experiment nobody wants to run: raise each stage and see what changes. The arrow rule of Meerkov and colleagues uses two states that can be seen from a distance [@biller2008, p. 14889].

- A stage is **blocked** when it has finished and has nowhere to put the result.
- A stage is **starved** when it is free and has received nothing to do.

Read the line as if following arrows. If a stage is always blocked, the problem is after it. If a stage is always starved, the problem is before it. The constraint is the place that the arrows from both sides point to. In the measured version, each pair of neighbours is compared: if the earlier one is blocked for longer than the later one is starved, the arrow points ahead; otherwise, back. The stage from which no arrow leaves is the bottleneck. In the shop, repair is blocked, because the room filled up, and publishing is starved. The two arrows meet at the photo. It is what Pedro saw by walking through the warehouse, with no spreadsheet at all.

```svg alt="Four boxes in a row: check, repair, photo and publish. A blue arrow leaves the repair side, blocked, towards the right; a green arrow leaves publishing, starved, towards the left. They meet under photo." legenda="Each arrow leaves a stage that cannot work and points to where the cause is. Blocked looks ahead; starved looks back. The stage the arrows point to is the candidate for constraint."
<svg viewBox="0 0 400 208" font-family="system-ui"><rect width="400" height="208" fill="#0f1419"/><rect x="8" y="46" width="90" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="53" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">check</text><rect x="106" y="46" width="90" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="151" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">repair</text><text x="151" y="114" font-size="15" fill="#6aaeff" text-anchor="middle">blocked</text><rect x="204" y="46" width="90" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="4"/><text x="249" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">photo</text><rect x="302" y="46" width="90" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="347" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">publish</text><text x="347" y="114" font-size="15" fill="#34d399" text-anchor="middle">starved</text><path d="M20 136H236" stroke="#6aaeff" stroke-width="3"/><path d="M236 136l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.4s" repeatCount="indefinite" path="M20 136H236"/></circle><path d="M388 136H262" stroke="#34d399" stroke-width="3"/><path d="M262 136l10 -6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M388 136H262"/></circle><path d="M249 124V98" stroke="#facc15" stroke-width="3"/><path d="M249 94l-6 11h12z" fill="#facc15"/><text x="128" y="162" font-size="15" fill="#6aaeff" text-anchor="middle">blocked looks ahead</text><text x="325" y="162" font-size="15" fill="#34d399" text-anchor="middle">starved looks back</text><text x="200" y="194" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">the arrows meet at the photo</text><text x="200" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">work moves to the right</text></svg>
```

The reading has three traps in office work.

**Nobody looks idle.** Someone without work in the main flow finds other work. Nuno answers messages in the afternoon and looks busy. The right question is: "what do you do when nothing arrives from the stage before?".

**The blockage stays hidden.** If a stage can pile things up without limit, it never stops. It piles. That is the case of the hundred pieces of furniture, until the door would not open. In a digital system the room never fills, and the sign appears only if somebody sets a limit or looks at the age of the items.

**The queue may come from a batch.** If the earlier stage hands everything over on Friday, the next has a queue on Monday and time to spare on Thursday. The average queue is long and there is capacity left over. Count the queue on different days before concluding.

When the clues disagree, return to the definition. Imagine each stage with one more day of work a week, one at a time, and ask what would reach the end. Often the answer becomes clear in the attempt to give it.

## Step two, exploit: open up the constraint's day and count the minutes
Before buying, the shop wants to know how much photography would be done if Lia only took photographs. A small sum organises the conversation. The daily capacity of a stage is

$$ c = \frac{H \times u \times q}{t} $$

where $H$ is the hours available, $u$ is the fraction of them used on the work that only that stage does, $q$ is the fraction of pieces that come out right first time and $t$ is the time per piece. The numbers below are invented, for a day of 8 hours.

| Situation | Hours | Fraction on photos | Right first time | Hours per photo | Photos a day |
|---|---|---|---|---|---|
| Today | 8 | 50% | 90% | 1.2 | 3.0 |
| With no cleaning or dragging | 8 | 90% | 90% | 1.2 | 5.4 |
| And only pieces already checked | 8 | 90% | 100% | 1.2 | 6.0 |
| Second camera, changing nothing else | 16 | 50% | 90% | 1.2 | 6.0 |

The last two rows arrive at the same place. One costs a camera and a salary. The other costs half an hour of conversation and some work from the workshop. The table does not prove that the change of routine will give 6. It says how much the shop fails to find out when it buys first.

The lost half of the day is not an exaggeration for an exercise. Bar Niv and colleagues estimate at about 50% the time knowledge workers spend on things other than their own particular contribution, and say that the Israeli judges they consulted reported a similar proportion: postponed hearings, incomplete files, tasks the office could do [@barniv2010, p. 270]. It is an estimate by the authors and a perception of those who answered, and not a measurement with a clock.

The factor $q$ deserves a step of its own. A faulty piece that passes through photography spends the shop's most expensive hour in order to be thrown away. The same piece turned down at checking spends an hour that was to spare. Hence the rule: **check before the constraint, and not after it.** The name used in the courts is the complete kit. A hearing starts only when the file has everything. Of the 94 presidents and judges consulted, 32 said that working with a complete file in evidence hearings would improve performance by more than 20% [@barniv2010, p. 274].

## A Brazilian factory with seven machines below target
The manual speaks of *the* constraint. José Carlos Martins Júnior's dissertation, at the University of São Paulo, shows what happens when demand grows and several stages fall short at the same time. The customer began to ask for a part every 36.6 seconds. Seven pieces of equipment on the line were slower than that. Working through the idle hours on Sunday as well would give 3.5% more, and did not solve it [@martins2009, p. 112-114].

The team dealt with one machine at a time, giving priority to whatever asked for less investment, came sooner and was less difficult [@martins2009, p. 97].

| Equipment | Seconds per part, before | After | What changed |
|---|---|---|---|
| Injection machine 160 | 43.4 | 36.0 | shorter mould travel and faster closing |
| Ovens | 47.3 | 34.8 | a fourth shelf inside the oven |
| Machine 110 | 46.5 | 29.4 | removal of a wait that the program made without need |
| Machine 140 | 48.8 | 35.1 | waits inside the program, and a signal for the operator |
| Machine 80 | 39.5 | 36.2 | a protective stock; later, a new bench |
| Machine 30 | 48.8 | 36.1 | provisional adjustments, until another like it arrived |
| Machine 60 | 48.8 | 32.8 | provisional adjustments, until another like it arrived |

The times are the effective ones, with stoppages already included [@martins2009, p. 115-129].

Four of the seven reached the target without buying another machine. Machine 110 is the most instructive. Part of its cycle was waiting: the program held the pressure for eight seconds after reaching it, and seven of them served no purpose [@martins2009, p. 126-127]. Nobody had looked, because the machine seemed to be working. It is Lia dragging furniture, in a metal version.

Machines 30 and 60 tell the rest. The team speeded up the rotation to gain time, with side effects that led the change to be undone when the new machine arrived [@martins2009, p. 118-121]. Making better use has a limit, and going past it is paid for in wear. **An improvement that nobody wants to keep is a loan, and it is as well to know that on the day it is signed.**

The author took part in the work, and the study covers a single line. The times were measured, which puts it above the average of the reports. The dissertation does not state the gain in money, nor compare with a line without the method.

## Ask the constraint what would help
Before designing the change, the shop asked Lia. The study of the courts did so with 94 people who occupy the rare resource, and the answers were not the ones a management team would guess [@barniv2010, table 2].

| Change | How many expect a gain above 20% |
|---|---|
| More legal aides | 54 |
| Removing dummy and policy constraints | 33 |
| Complete file at evidence hearings | 32 |
| Consecutive or frequent hearings | 27 |
| Shorter rulings, in most cases | 26 |
| Less time lost in the courtroom | 17 |
| More interns | 9 |

More than half bet on people who do the work beside theirs. Interns, who are also help, come at the bottom of the list: someone who has to be taught spends the rare hour before giving it back. The other options cost little.

These are opinions, gathered in workshops given by the authors of the method, from a group that had already heard the theory. They serve to choose what to test first. The greater value of the question is another: whoever occupies the constraint knows the interruptions that no spreadsheet records.

## The constraint's hour has a price, and the others' is worth zero
Suppose now that photography stays limited and that the shop can choose **which** pieces to photograph. A table brings a gain of 90 and takes one hour of photography. A wardrobe brings 200 and takes three. The wardrobe looks better. Per hour of photography it brings 67, and the table brings 90.

::: teorema With a single constraint, rank by gain per unit of it
There are $C$ hours of the limited resource. A piece of type $j$ brings gain $g_j$, uses $h_j > 0$ hours of it and has at most $d_j$ orders. If fractions of a piece are possible, the greatest gain comes from serving the types in decreasing order of $g_j/h_j$, until the hours run out.
:::
::: demonstracao
Suppose a plan in which orders of a type $a$ are left unserved and hours are spent on a type $b$, with $g_a/h_a > g_b/h_b$. Move $\varepsilon$ hours from $b$ to $a$. The use of the resource does not change, and the gain rises by $\varepsilon\,(g_a/h_a - g_b/h_b) > 0$. So the plan was not the best. In the best plan no such pair exists, and that is the order in the statement. $\blacksquare$
:::

**Gain** here has the meaning used in the accounting linked to the theory, where it is called *throughput*: what comes in from the sale minus what is paid to others for that piece, such as the wood. Salaries and rent stay out, because today's choice does not change them. Cogan shows that this sum coincides with the margin per unit of limiting factor in the textbooks on costs [@cogan2004, p. 6 of the PDF].

The other side of this is the most famous of the nine rules: an hour saved at a non-bottleneck is a mirage [@watson2007, table 1]. It can be proved.

::: teorema Slack is worth nothing
Consider a plan that maximises a linear gain subject to linear limits on resources. If, in the best plan $x^*$, a resource has slack, increasing the amount of it does not increase the maximum gain.
:::
::: demonstracao
Suppose that, with more of that resource, there were a plan $x'$ with a larger gain. Consider the plans $x_\varepsilon = (1-\varepsilon)x^* + \varepsilon x'$. The other resources are respected, because $x^*$ and $x'$ respect them and the limits are linear. The resource with slack is respected too, with no increase at all, if $\varepsilon > 0$ is small. The gain of $x_\varepsilon$ is larger than that of $x^*$, because it is a weighted average with that of $x'$. So $x^*$ was not the best, a contradiction. $\blacksquare$
:::

Economists call **shadow price** the amount by which the maximum gain rises with one more unit of a resource. The theorem says that the shadow price of what is left over is zero. It is the exact version of the definition by effect, in a world with no chance in it. A warning is due, in line with the simulation: when days vary, the resource that is left over **on average** may be missing **today**, and its value is then no longer zero.

## Cost per piece hides the constraint
Every month Pedro receives the average cost per repaired piece. The workshop team costs 200 a day and handles 8 pieces, and the report shows 25 per piece. The numbers are invented. See what the same report would say of each decision, over 20 days, with the room empty at the start.

| Decision | Cost per repair | Pieces on the site | Pieces in the room |
|---|---|---|---|
| Today: repair at 8, photo at 3 | 25 | 60 | 100 |
| Repair holds back and follows the photo, at 3 | 67 | 60 | 0 |
| The photo goes to 6 and repair keeps to it, at 6 | 33 | 120 | 0 |
| The photo goes to 6 and repair stays at 8 | 25 | 120 | 40 |

The report gives its best mark to the situation that clogs the room, and complains about the two in which the shop got organised. The flaw is in the divisor. "Pieces repaired" includes those nobody will see.

The accounting linked to the theory swaps the question for three, about the whole: how much **gain** comes in a month, how much money is tied up in **stock** and how much it costs to keep the doors open. A decision is good when it improves the three together. The workshop team costs 200 a day in all four rows; what changes is what goes out and what stands still.

Watson and colleagues point out that this accounting has problems of its own. Goldratt used old words with new meanings, and many articles define throughput incompletely, as price minus raw material [@watson2007, p. 398]. Cogan's article recalls that the central calculation already existed [@cogan2004, p. 6 of the PDF]. And there is a limit of time: treating salaries as fixed is reasonable for deciding the week and wrong for deciding the year. **Use the sum of gains to choose what passes through the constraint this week. Use the full sum to decide whether the shop should exist at this size.**

## With two limits, the plain ranking goes wrong
In the shop, photography has 40 hours a week and repair has 60. There are three types of piece, each with up to 25 orders. Both resources are tight. The program fills the week in order of gain per hour of one resource, then of the other, and finally tests every combination. The numbers are invented.

```python rodar
from itertools import product

# per piece: gain, photo hours, repair hours
PIECES = {"table": (90, 1, 3), "chair": (60, 1, 1), "wardrobe": (200, 3, 2)}
PHOTO, REPAIR, ORDERS = 40, 60, 25


def total(amounts):
    rows = list(zip(amounts, PIECES.values()))
    photo = sum(q * p[1] for q, p in rows)
    repair = sum(q * p[2] for q, p in rows)
    if photo > PHOTO or repair > REPAIR:
        return -1
    return sum(q * p[0] for q, p in rows)


def by_constraint(column):
    """Fills up in order of gain per hour of the resource."""
    order = sorted(PIECES, reverse=True, key=lambda n: PIECES[n][0] / PIECES[n][column])
    amounts = dict.fromkeys(PIECES, 0)
    for name in order:
        while amounts[name] < ORDERS:
            amounts[name] += 1
            if total(amounts.values()) < 0:
                amounts[name] -= 1
                break
    return total(amounts.values()), amounts


best = max(product(range(ORDERS + 1), repeat=3), key=total)
print("by photo hour: ", *by_constraint(1))
print("by repair hour:", *by_constraint(2))
print("best of all:   ", total(best), dict(zip(PIECES, best)))
```

Following the photo hour gave 1,800. Following the repair hour gave 2,660. The best combination gives 2,980, and it is the order of neither resource. Choosing only tables uses little photography per piece and exhausts repair at the twentieth.

The flaw has been known for decades. Cogan reports the disagreement: in the 1990s one group of authors maintained that the method and linear programming reach the same result; Gerhard Plenert showed that, with several limited resources, mathematical optimisation does better. Cogan himself reworked examples and concluded that they are equivalent [@cogan2004, abstract]. One of the arguments he gathers is that the difference comes from requiring whole pieces [@cogan2004, p. 16 of the PDF].

The example above does not depend on that. If fractions are allowed, the best plan gives 3,000, with 14.3 tables and 8.6 wardrobes, and the two plain orders stay below it, with 1,800 and 2,667. There is a short proof that 3,000 is the maximum. Give the photo hour a price of 60 and the repair hour a price of 10. A table consumes $60 + 3 \times 10 = 90$, exactly what it brings. A wardrobe consumes $3 \times 60 + 2 \times 10 = 200$, also what it brings. A chair consumes 70 and brings 60. No plan can bring more than the value of the hours available: $40 \times 60 + 60 \times 10 = 3{,}000$. These are the shadow prices of the week. With two limits, both hours have a price, and the photo hour's is six times the repair hour's.

Vinicius Sobreiro and Marcelo Nagano, in a Brazilian article, treat the problem as a knapsack, a classic of computing. They propose a rule better than an earlier one in the same style and compare it with the optimum. On large problems it fell on average 17% below the optimum, in seconds instead of minutes [@sobreiro2013, p. 476]. It is an honest trade, with a number on it: speed against a sixth of the result.

**For a team:** with one clear limit, use the plain rule. With two limits close together and a lot of money at stake, call someone who knows how to optimise. With two limits close together and little at stake, test three or four combinations in a spreadsheet and choose.

## Step three, subordinate: the hard part is letting things stop
Aligning the rest with the constraint means that the other stages work at its pace. The method has an image for this. The constraint is the **drum**, which beats time. A small reserve before it is the **buffer**. A signal that releases new work only when the reserve falls is the **rope**. In the shop: Lia sets the pace, up to 18 pieces wait, and repair stops when the waiting space is full.

The 18 can be read in days. The lesson [aula:littleproc] gives the conversion: 18 pieces, with 6 going out a day, are 3 days of protection. If repair tends to fail for one day, 3 is ample. If a spare part takes a week to arrive, it is too little. The size of the reserve comes from the length of the failures it has to cover, and the simulation in the first pass shows that each extra place protects less than the one before.

The step looks painless on paper and is the one that hurts most. It asks Joana, on some days, to stop repairing. If she is assessed by pieces repaired, the rule punishes her for cooperating. So alignment begins with the measure: the workshop now answers for **"the photo never stopped for want of a good piece"**, and the free time goes to cleaning, moving, training or resting. Without a change of measure, the rope lasts two weeks.

Limiting the open work across the whole board, and not only before one stage, is a similar subject with a lesson of its own, [aula:wip].

## Step four, elevate: how far it pays to buy
The shop raised the photo, and repair became the limit. Raise repair, and the way in becomes the limit. Followed for ever, the cycle has a strange destination. Trietsch draws attention to it: the method forbids balancing the capacities, and the fourth step, repeated, balances them [@trietsch2005]. It is an internal contradiction, and the simulation gave the reason to worry about it. A balanced line delivers well below its parts.

The way out is to swap "elevate the constraint" for "elevate as far as it pays". There is a classic sum for that.

::: teorema How long to go on buying capacity
Daily demand on a stage is a random whole number $D$. Each unit served brings gain $p$, and each unit of capacity costs $k$ a day, used or not, with $k < p$. Moving the capacity from $K$ to $K+1$ pays exactly when
$$ \Pr[D > K] > \frac{k}{p} $$
:::
::: demonstracao
The extra unit serves somebody only on days when $D \ge K + 1$, that is, $D > K$. On those days it brings $p$; on the others, nothing. The average gain it brings is $p \Pr[D > K]$, and the cost is $k$. It pays when the first exceeds the second. As $\Pr[D > K]$ falls when $K$ rises, you buy until the first time the inequality fails. $\blacksquare$
:::

The probability $\Pr[D > K]$ is the chance that this stage is the limit on any given day. Trietsch calls it **criticality** and proposes that it should follow the economic value of each resource: what is expensive may often be the limit; what is cheap, almost never [@trietsch2007]. In the one-stage model, his rule is the theorem above.

An example. A spare camera costs 10 a day, and each day without photographs loses 100. It is worth buying as long as the chance of needing it exceeds 10%. A specialist who costs 80 a day, on the other hand, is justified only if she would be missed on more than 80% of them. From this comes a piece of guidance that the fifth step does not give: **choose where you want the constraint to stay.** Leave it at the expensive, rare resource, and give slack to the cheap ones. The dummy constraint in the courts, the typing that holds up the judge, is criticality in the wrong place.

```svg alt="Two bars. The spare camera, which is cheap, has a short bar of 10% of days as the limit. The specialist, who is expensive, has a long bar of 80% of days." legenda="The bar shows up to what share of days it pays to let each resource be the limit. The sum is the cost per day divided by what is lost when it is missing. A cheap resource that often holds up an expensive one is money badly shared out."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="20" y="28" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">How much shortage is worth living with</text><text x="20" y="64" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">spare camera: costs 10, a shortage costs 100</text><rect x="20" y="74" width="300" height="24" rx="4" fill="#17202c" stroke="#4b5968"/><rect x="20" y="74" width="30" height="24" rx="4" fill="#34d399"/><text x="332" y="92" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">10%</text><text x="20" y="134" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">specialist: costs 80, a shortage costs 100</text><rect x="20" y="144" width="300" height="24" rx="4" fill="#17202c" stroke="#4b5968"/><rect x="20" y="144" width="240" height="24" rx="4" fill="#f472b6"/><text x="332" y="162" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">80%</text><text x="20" y="202" font-size="15" fill="#a9b7c6" text-anchor="start">share of days on which it may be the limit</text></svg>
```

# quebre
## When the constraint is a conflict between two good reasons
The shop agrees that Lia should only take photographs. Two weeks later she is dragging furniture again. Nobody disobeyed. The workshop delivers the piece to its place when there is time, and there is not always time.

For cases like this, the theory has a tool that the first pass did not show. It is called the **cloud**, or conflict resolution diagram. Eduardo Katayama's dissertation, at the University of São Paulo, presents it with a software example: the team wants to sell more, and so needs new features quickly; it also wants to sell more, and so needs quality. Both needs serve the same goal and call for opposite actions [@katayama2011, p. 27-28]. The method tells you to write down the assumptions that link each box to the next and look for the false one.

In the shop, it looks like this.

| Box | On one side | On the other |
|---|---|---|
| Common goal | More good pieces on the site | More good pieces on the site |
| What each side needs | The photo not to stop | Repair to keep its pace |
| What each side does | The workshop moves the piece | The workshop only repairs |
| Hidden assumption | Only the workshop can move it | Every minute of repair becomes a piece on the site |

The assumption on the right is false: more than half of the repaired pieces stop in the room. The one on the left deserves doubt too: the person who publishes spends the afternoon waiting. If Nuno moves the pieces, the conflict vanishes and nobody gives way.

The cloud is good at moving a conversation away from "who is right". Its limit is that it depends on what people are willing to write down. Watson and colleagues record the academic criticism: these are qualitative tools, resting on interpretation, and it has yet to be shown that two teams with the same problem reach the same diagram [@watson2007, p. 399]. Treat the cloud as a script for a conversation, and not as proof.

## Eighty success stories and no failure is bad news
Pedro repeated the investment because "it worked last time". The method's literature has the same problem, on a larger scale.

Victoria Mabin and Steven Balderstone gathered more than 80 applications of the theory of constraints reported in books and articles. They found large improvements and, despite extensive searches, **no report of a failure** [@mabin2003]. The averages are widely quoted: delivery time down by 70%, in 32 observations; manufacturing time down by 65%, in 14; stock down by 49%, in 32; throughput or revenue up by 63%, in 22, leaving out one case of 600% [@watson2007, p. 400].

Seventeen years later, the review by Alan Bacelar-Silva, James Cox and Pedro Rodrigues on healthcare found 42 implementations. All reported a positive outcome [@bacelar2020]. The authors went to conference videos in the field precisely to reduce publication bias [@bacelar2020, method]. The conference, however, belongs to the organisation that certifies those who apply the method. Looking for failures there has little chance of success.

Failures exist. The review by Watson and colleagues tells of one from the early days: a confectionery manufacturer sued the company that sold the program, claiming that the product did not suit its case. The matter ended in a settlement [@watson2007, p. 390]. The same text says that several plants had problems with implementation. None of this appears in a collection of success stories.

How much does the absence of failures distort? The program supposes that each company's result is the true effect plus a large swing of luck and context, and that only those who improved by more than 20% become a report. The numbers are invented; the mechanism is real.

```python rodar
from random import Random


def changes(true_effect, how_many=10_000):
    """Each company's result, in %: real effect plus chance."""
    draw = Random(3)
    return [draw.gauss(true_effect, 30) for _ in range(how_many)]


def mean(values):
    return sum(values) / len(values)


def reports(true_effect):
    everyone = changes(true_effect)
    told = [c for c in everyone if c > 20]
    share = 100 * len(told) / len(everyone)
    print(
        f"real effect {true_effect:2}%: {share:.0f}% become a report, averaging {mean(told):.0f}%"
    )


for true_effect in (0, 10, 30):
    reports(true_effect)
```

With a true effect of **zero**, the published reports show an average improvement of 38%. With an effect of 30%, they show 48%. Looking only at the reports, the two worlds are much alike. So what can be said honestly is this: the cases prove that the method *can* go along with large improvements. They do not prove how much of that is an effect of the method, nor how often it fails.

::: limite What it would take to know
Comparable groups, with and without the intervention, chosen before the result. Registration of the plan before starting. Measurement by someone who did not sell the project. In this search we did not find a trial of that kind for the five steps in teams of knowledge workers.
:::

## The result of a few weeks left with one person
The same authors of the healthcare review later published a case of rare frankness. A doctor applied the five steps in his eye imaging practice. The constraint was himself: he could examine five people an hour, as long as he did not stop to solve problems that others could solve. The schedule for each session went from 12 to 15 slots at once and reached 18 four weeks later. The number of patients treated rose by 64%, with hardly any spending [@bacelar2022, abstract and section 3].

Some months later, the doctor moved to another country. The rules began to fall apart. There was no written description of the roles, nor anyone else prepared to lead the change. Among the limitations, the authors say that supervisors and staff had received little or no training in the method [@bacelar2022, sections 3 and 4.1].

Read both halves. The first is the kind of number that appears in a presentation. The second explains why so many reports stop at "a few weeks". When only the beginning is measured, an improvement that lasts and one that evaporates look the same.

It is action research: those who study it take part in the change, in a single place. It shows in detail what is possible, and not what is likely. What this lesson takes from it is a criterion for the shop: the change of routine counts as done only when it is written down, when a second person can explain it and when it survives the holidays of whoever proposed it.

## Theory of constraints, Kanban or Lean: the studies contradict one another
The question appears in every company that has tried one of the three. Watson and colleagues looked for the answer in comparisons between the theory of constraints and the pull system of Japanese origin, a relative of Kanban. They found three results: studies in which the theory produces less with more stock; studies in which it produces more with less; and one in which it wins with little stock and loses once there is enough stock to cover the variation [@watson2007, p. 398].

Their diagnosis is that ill-defined procedures led researchers to opposite conclusions. The reader is left not knowing whether the difference exists in practice [@watson2007, p. 398]. The third result suggests a reading that reconciles them: what decides is how much variation there is and how much room there is to absorb it, and not the name of the method.

In practice, the three approaches ask different questions, and they fit on the same wall.

| Question | Who asks it best | Lesson |
|---|---|---|
| How much work should be open at the same time? | Kanban | [aula:kanban] and [aula:wip] |
| What does the person served value, and what is waste? | Lean | [aula:valor] and [aula:vsm] |
| Where does the next effort pay most? | Theory of constraints | this one |

A small team can use the board of the first, the walk of the second and the question of the third, without picking a side. Those who have to choose are the ones selling training.

## Capacity changes when people notice their part in it
The lesson's sum treats "3 a day" as a property of the stage. A laboratory experiment shows why that misleads. Kenneth Schultz and colleagues put people on lines with a lot of stock or a little between stages. With little stock, whoever was the cause of the idleness **sped up**. The low-stock line produced more than the models predicted. In that experiment, the gain in pace completely cancelled the loss caused by the stoppages [@schultz1998].

This cuts both ways. There is good news: the huge reserve that the model recommends may be unnecessary. And there is a risk: the speeding up was seen in a laboratory. Nobody measured there what happens to someone who is the cause of the stoppage every day, for a year. Using this result to keep Lia under pressure goes beyond what the study shows.

## When the constraint is a person
The method's vocabulary came from machines. "Exploit the constraint" is the original name of the second step, and applied to a person the word has a sense nobody should want. That is why the lesson says *make better use of*. Changing the word does not solve everything. Three harms are predictable.

**Saturation.** If every minute of Lia's is a minute of the shop's, the break disappears, the conversation disappears, the time to learn disappears. A person busy 100% of the time has no way to absorb anything unexpected, and the queue in front of her explodes, as the queueing theory cited in [aula:little] shows. The aim is that she should not stop *for want of a good piece*, and not that she should never stop.

**Power and blame.** Whoever is the constraint gains importance and loses holidays. The team comes to depend on her, and every delay takes her name. The question that protects against both is: **what happens if Lia is away for two weeks?** If the answer is "the shop stops", there is a risk larger than the queue, and teaching another person comes before measuring minutes.

**Alignment without a voice.** Aligning means that other people change their own day for the benefit of one stage. In the shop, it was Joana who offered to do the cleaning. Had Pedro ordered it, the sum would be the same, and the following week would be different. The text on the courts discusses imposing schedules on lawyers and on the prison service, because the judge has the legal power to do so [@barniv2010, p. 270]. The article sees an advantage in that. It is worth asking the question it does not ask: how much of other people's time is being spent to spare the constraint's, and has anyone added it up?

## The slide said "bottleneck: Iolanda", and forty people read it
"I was at the back of the room. I saw my name before I understood the chart."

Iolanda inspects welds in a yard that builds fishing boats. The case is fictional, and so are the numbers. No hull moves on without her release. Renan, a consultant hired to find the constraint, found it: 11 release requests arrive per day, and she does 8. In 30 working days, the queue reached 90. He wrote down what he had measured and projected it at the monthly meeting, in red.

The measurement was right. The sentence was not. Everything passes through inspection; inspection is not a person.

### What the slide did not show
After the meeting, Marta, who coordinates the hulls, sat down beside her with a notebook. Of the 8 hours in the day, 3 go on hunting for material certificates that the work crews do not attach. And there were two pieces of paper that Renan had not asked to see. In March and in August, Iolanda had requested the training of a second person, for 14 thousand reais. Evaristo, the industrial director, refused both times. In the same period the yard paid 35 thousand in penalties for 14 days of delay.

Evaristo was not careless. In March the bank cut the credit line, and he refused everything that was not steel or wages. Renan had a ten-day contract and a duty to show a finding. Neither of them meant to hurt anybody.

One interest is missing, the most delicate, and it was Iolanda herself who told Marta: "if another person comes, I lose the overtime. And I lose being the one who sorts things out". A fifth of her pay is overtime. Someone who asks for help can also fear its arrival. Saying so aloud does not make her guilty of the queue; it helps to design a way out that she can accept.

### Apologise where?
Renan wants to apologise to her, in private. That is decent, and leaves forty people with the slide in their memory. Marta argues for correcting it in the same room, at the next meeting. That brings up what nobody wanted to project: the two refused requests. The person who pays for that correction is Evaristo.

They did both. Renan spoke to her the same day. Before the meeting, Marta showed Evaristo the papers, alone, and asked how he wanted to tell it. He chose to tell it: "the constraint is inspection. I was asked for help twice, and I said no, because of cash. Looking at the penalties, I said no to the cheaper one". The new slide carried the 3 hours of hunting and the name of the missing rule: with no certificate attached, the request does not join the queue.

**The price.** Training somebody takes 6 of Iolanda's 40 weekly hours for four months. Meanwhile, if the hunt for certificates does not shrink, she releases about 6.8 per day instead of 8, and the queue grows faster. And the arrangement about money cost the yard something: her average overtime becomes an allowance for whoever trains and signs, in writing, with a review in a year. Another inspector could ask why only she gets it.

### What is known about concentrating questions on one person
Anna Velyka and Marco Guerzoni mapped who goes to whom among 303 claims professionals at an Italian insurer. Knowledge rested on a few people. The more requests one of them received, the lower the chance of the answer being given the top mark [@velyka2020, p. 18 and 21]. It is a preliminary text, with no peer review that we could find, and the marks were given by colleagues at a single moment. It supports a suspicion: the most sought-after person gets worse by being sought after. It does not prove that removing requests would make her better.

On the sentence in red, there are two experiments by Jana Raver and colleagues. People who receive criticism that is inconsiderate in form and content tend to see an intention to harm, to blame the speaker and to trust him less [@raver2011]. We read the abstract. Renan had no such intention, and the finding explains why that did not help him.

::: exercicio Swap the name for the step
A report you are about to present says: "The delay is caused by Fausto, in legal, who takes too long to approve contracts". Rewrite the sentence, say what you would check before the meeting, and what you would tell Fausto the day before.
:::
::: solucao
Sentence: "Contracts wait at legal approval: more arrive than one person can read, and some go back because an annex is missing". Beforehand: how many arrive and leave, how much of his time is hunting or returning, whether somebody has already asked for help and what they were told. To Fausto: "tomorrow I will show that the queue is at approval. I want you to see it first and tell me what is wrong or missing. Is there something you have already asked for that I should mention?"

**Marking, from 0 to 5.** The new sentence has the step and a mechanism, without erasing the problem (1). Looks for what eats his time (1). Looks for earlier requests and who answered them (1). Fausto sees it first and can correct it (1). Does not promise to hide the data to please him (1).
:::

**One step up.** Beside every constraint that carries a person's name, a principal looks for the request for help that somebody turned down. A director reads the slide differently: the name missing from it is hers. She let a signature depend on one person, rewarded the one who always coped with more overtime and called it dedication. Nobody who became indispensable appointed herself.

## Courts: a case with a measurement, and what Brazil adds
The best published application outside factories is that of the Jerusalem District Court. Shany Azaria, Boaz Ronen and Noam Shamir reviewed the judicial process with the tools of the theory, put operational changes in place and compared data from before and after. The abstract speaks of the *potential* for reducing lead time [@azaria2023]. It is a careful word, and it suits a before-and-after study in one court. The same abstract reports that the intervention won an award from the foundation that bears Goldratt's name. Both pieces of information help to weigh the result.

The reasoning behind the project is the lesson's. The person who decides is the rare resource. Raising the capacity of the other departments, without raising that of the judges, leaves the throughput of the whole where it was [@barniv2010, p. 269].

The Brazilian case complicates the picture. In Adalmir Gomes's thesis, with 600 judges in São Paulo, more support staff went along with more rulings per judge, as the theory suggests. More support *judges* went along with slightly fewer rulings by the presiding judge [@gomes2014, p. 70]. Raising the constraint changed the constraint's behaviour. The effect is small, it is an association and it does not tell whether the work was merely divided. It is enough to bring down the naive sum "twice the judges, twice the rulings".

## A hospital where the constraint should stay outside
Daniel Gomes applied the theory to the burns unit of a public emergency hospital in Belo Horizonte, Brazil. The study is a good example because the answer changes twice.

**First answer: the beds on the ward.** There are 24 beds, with an average stay of 12.37 days, cleaning included. In a 30-day month there is room for $24 \times 30 / \text{12.37} \approx 58$ patients. The operating theatre could handle 105, and intensive care, 75 [@gomesd2011, p. 120-123]. Notice that this sum is Little's law, turned round to give the throughput.

There is a detail of units, observed by this lesson. Only a third of the patients go through intensive care. Seventy-five intensive care patients correspond to some 227 patients in total, not to 75. The ward is still the lowest capacity, and by a wider distance than the study's figure shows. It is the same care that the qualifying question asks for.

**Second answer: demand.** The author went to check the use. The ward had an average occupancy of 80.4% over twelve months, from 68.9% in June to 98.3% in October. His conclusion: at the moment, the constraint is external. Fewer patients arrive than the hospital can treat [@gomesd2011, p. 128-129].

In a shop, that finding would be an invitation to sell more. In a burns hospital, it is good news. The text says so plainly: a public hospital neither can nor should work, on average, at the limit of its capacity, because it needs slack for emergencies and calamities [@gomesd2011, p. 129]. October shows why. At 98%, an accident with several victims would have had nowhere to go.

This case teaches what the method's vocabulary hides. "Slack" sounds like waste when the aim is to sell. When the aim is to be ready, slack **is** the product. Before looking for the constraint, ask what the system exists for. And, if somebody proposes "turning the beds over faster", demand a measure of harm beside it: readmission within days, infection, complaint.

## Software: writing became fast, reviewing did not
A current case shows the constraint moving in public. Kaia Newman and colleagues interviewed 24 people and received 2,590 answers from developers at a large technology company, in 2026. Their starting point: artificial intelligence writes code faster than people can review it [@newman2026, abstract].

The accounts follow the lesson's script. Among those who worked before these tools, 60% come more often across changes too large to review well, against 13% who come across them less. On pressure to review faster, 42% report an increase and 13% a fall [@newman2026, p. 9-11]. The apparent solution would be to use the same technology to review. In the survey, using artificial intelligence for review was **not** associated with less difficulty in keeping up with the volume [@newman2026, abstract]. What people said helped most was support and time for review, and pushing the care upstream: those who write hand over something smaller, explained and checked [@newman2026, abstract]. It is the second and the third step, without the vocabulary.

The sum of the limit is worth doing. In the Finnish team cited in [aula:littleproc], developing took 4.5 of the 57.3 days that a request lasted [@leskinen2015, p. 72 and 75]. Double the speed of developing, and the total falls to 55 days, 4% less. Make development instantaneous, and it falls by 8%. The rest is waiting for somebody. **The gain from speeding up one stage never exceeds the share of the time it occupies.** And, if the next stage was already at its limit, the hurry also lengthens its queue.

These are accounts from a single company, gathered by researchers most of whom belong to it, and the data are perceptions. The study does not measure review time. It serves to show the mechanism as seen by those inside.

## The five steps in a security review
The interview question from the first pass deserves numbers. The case is fictional. Four teams together deliver 20 changes a week that need a security review. Two people review 12. The queue grows by 8 a week, and everyone asks for "more people in security".

**Identify.** The teams are blocked, with changes finished and standing still. Publishing is starved. The arrows meet at the review.

**Exploit.** A week of note-taking shows where the two people's hours go: 40% on changes that go back for want of information, 25% on changes that touch no data, permission or network, and 35% on cases that really need them. A short form, filled in by whoever writes the change, attacks the first part. A written criterion, which clears what carries no risk, attacks the second. If the two together give back half of the hours spent on those parts, that is, 32.5% of the week, the capacity rises from 12 to about $12 / \text{0.675} \approx 18$ changes.

**Subordinate.** With 18 against 20, there is still a shortfall. The teams agree to have no more than three changes each waiting. Whoever reaches the limit helps to write the automated test for a recurring risk, instead of starting another change.

**Elevate.** Only now is hiring discussed, and the conversation has changed. The question is no longer "how many people?" and has become "which risk still calls for a human eye?".

**Look again.** With the review at 20, the limit may move to the way in: the teams may no longer have 20 changes a week worth making. Getting there is a good problem.

What to watch beside it: security flaws found in production, among the changes cleared by the criterion. If they appear, the criterion is too wide, and the saving was false. **A constraint that protects against harm is not to be eased without measuring the harm.**

## Four ways of applying the five steps and making things worse
1. **Freezing the first answer.** "The bottleneck is photography" becomes the house truth for three years. The fifth step exists for this reason, and Goldratt wrote it as a warning against inertia. Set the date for looking again.
2. **Optimising what should not exist.** Making better use of a pointless approval is spending intelligence on a flaw. Ask first whether the stage is needed, as the lesson [aula:valor] proposes.
3. **Forcing a single line where there is a network.** If each piece follows its own path, the constraint depends on the week's mixture. The method was conceived for a flow with a recognisable path. Mapping the paths comes first, in [aula:vsm].
4. **Ignoring what is not volume.** The shop could publish 6 bad photographs a day. Every throughput target needs a quality measure beside it, seen in the same meeting.

# agora
::: exercicio 1. Where the queues are
A community kitchen receives 11 orders a day. The stages handle, per day: sorting, 12; chopping, 9; cooking, 10; packing, 6; delivering, 8. Nothing unexpected happens. (a) How many go out a day? (b) Where do queues grow, and by how much a day? (c) The owner wants to double the chopping. What changes?
:::
::: solucao
Apply the minimum stage by stage. After sorting, 11. After chopping, 9. After cooking, 9. After packing, 6. After delivering, 6.

(a) 6 go out.

(b) Before chopping, $11 - 9 = 2$ a day. Before packing, $9 - 6 = 3$ a day. There are two queues, and only the second is in front of the constraint.

(c) With 18 at chopping, 11 get through it and 10 get through cooking. The chopping queue vanishes, one of 1 a day appears at cooking, and the packing queue grows by $10 - 6 = 4$ a day. In the end, 6 still go out.
:::

::: exercicio 2. Prove the number for two dice
Two stages in sequence each have the capacity of an ordinary die, with no space between them. Show that the daily average is $91/36$, close to 2.53.
:::
::: solucao
For a variable with positive whole values, the average is the sum of the chances of being at least $k$: $E[M] = \sum_{k \ge 1} \Pr[M \ge k]$. The minimum of two dice is at least $k$ when both are, which has chance $\left(\frac{7-k}{6}\right)^2$. So
$$ E[M] = \frac{6^2 + 5^2 + 4^2 + 3^2 + 2^2 + 1^2}{36} = \frac{91}{36} \approx 2.53 $$
That is what the program counted. With $n$ stages, replace the exponent 2 with $n$. As $n$ grows, only the term $k = 1$ survives, and the average tends to 1, the worst possible result of the die.
:::

::: exercicio 3. Read the arrows
In a laboratory with five stages, a ten-minute visit noted: collection is waiting for empty tubes that do not come back; sorting has full trays and nowhere to put more; analysis works without stopping; reporting has nothing to write; delivery is chatting. (a) Mark the blocked and the starved. (b) Which is the candidate? (c) What fact, if it appeared, would bring your answer down?
:::
::: solucao
(a) Sorting is blocked: it has finished and has nowhere to put things. Reporting and delivery are starved. Collection is waiting too, but for empty tubes, which come from the end of a cleaning circuit and not from the stage before.

(b) Analysis. The arrow from sorting points ahead, and those from reporting and delivery point back.

(c) Several would do. If analysis receives everything at once in the morning and is free in the afternoon, the queue comes from a batch. If the tubes are what is missing, the constraint may be the cleaning circuit: sorting would be blocked for another reason, and collection would soon stop. Ten minutes are one photograph. Come back at another time before spending money.
:::

::: exercicio 4. The expensive hour
A printer's has 30 hours of binding a week, and time to spare in everything else. Each school book brings a gain of 40, uses 0.5 hours and has up to 40 orders. Each thesis brings 120, uses 2 hours and has up to 10 orders. Each diary brings 30, uses 0.25 hours and has up to 20 orders. Fractions are accepted. (a) What is the best plan? (b) What is one more hour of binding worth? (c) And one more hour of printing?
:::
::: solucao
Gain per hour: diary, 120; book, 80; thesis, 60.

(a) Diaries: $20 \times \text{0.25} = 5$ hours. Books: $40 \times \text{0.5} = 20$ hours. That leaves 5 hours, which make 2.5 theses. The gain is $600 + 1{,}600 + 300 = 2{,}500$.

(b) The next hour would go to theses: 60. That holds up to the tenth thesis ordered; after that, zero.

(c) Zero, by the theorem on slack. If somebody offers a faster press "to save time", ask what will be done with the time saved.
:::

::: exercicio 5. Who should be the limit?
An outpatient clinic has a specialist doctor, who costs 900 a day, and plain examination rooms, which cost 60 a day each. An appointment lost for want of either is worth 1,000 a day of delay. (a) Up to what daily chance of shortage does it pay to live with each? (b) Today, the doctor waits for a room on 30% of days. What should be done?
:::
::: solucao
(a) By the theorem, you buy capacity as long as the chance of a shortage is greater than $k/p$. For the doctor, $900/1{,}000 = 90\%$. For the room, $60/1{,}000 = 6\%$.

(b) 30% is five times the limit for the room. It pays to have another. The room is a dummy constraint: cheap, and holding up the expensive person. Note what the model hides: it treats delay as money. If the delay makes an illness worse, 1,000 is wrong on the low side, and there should be more slack in both.
:::

::: exercicio 6. The bottleneck that is not on the organisation chart
A team publishes one report a week. Writing takes 2 days, reviewing takes 1, and the director signs when she is back from travelling, on average 6 days later. Everyone says that writing is the limit. Describe the constraint, say which of the four types it is and apply the steps that make sense.
:::
::: solucao
The constraint is the rule that only the director signs. She is a busy person, and what limits is the policy. Making better use of the policy, for example by taking the folder to the airport, improves things a little and keeps the flaw. As Pretorius says, the step here is to replace it [@pretorius2013].

Questions before replacing it: what risk does the signature control? How many reports did she send back last year? If few, delegate the signing of common cases and keep hers for those that exceed a written criterion. If many, the signature does real work, and it is the cause of the returns that has to change place, to before the writing.
:::

::: exercicio 7. Qualifying question: the account that takes too long
Banco Alameda, a fictional bank, opens accounts for small companies. 50 applications arrive a day. The numbers are invented.

| Stage | Capacity a day | Queue today | Note |
|---|---|---|---|
| Registration | 60 passes | 40 | |
| Risk analysis | 45 passes | 300 | 40% of passes go back to the customer for a missing document and come in again |
| Legal | 35 passes | 90 | only 30% of approved applications go through it |
| Activation | 400 a week | 130 | done every Friday, all at once |

There are four proposals. **A:** two more analysts, analysis goes to 55 passes, 40 thousand a month. **B:** a list of documents checked at registration; returns fall from 40% to 10%, registration falls to 50 passes a day, 8 thousand a month. **C:** activate every day, 5 thousand a month. **D:** double legal, 35 thousand a month.

The director says: "legal has the smallest number, 35; that is the one". The complaints office says: "what we hear most is that the account was approved and does not open". Recommend a sequence, show the sums and say what you would measure.
:::
::: solucao
**Translate the capacities into the same unit: applications completed a day.** If each pass through analysis comes back with a chance of 40%, an application passes through it on average $1/(1 - \text{0.4}) = \text{1.67}$ times. The useful capacity is $45 / \text{1.67} = 27$ applications a day. Legal sees only 30% of applications: $35/\text{0.3} \approx 117$. Registration handles 60 and activation 80 per working day.

The constraint is analysis, at 27. The director compared numbers in different units. His 35, translated, is the largest in the table.

**The complaints office is right about something else.** Activation does not limit the quantity. It makes every approved account wait for Friday, on average half a week. It is a batch wait, which does not appear in a sum of capacity and does appear on the telephone. The bottleneck of throughput and the customer's greatest irritation are in different places, and both deserve action.

**The proposals.**

| Proposal | Applications a day | Monthly cost |
|---|---|---|
| Nothing | 27 | 0 |
| A | $55/\text{1.67} = 33$ | 40 thousand |
| B | $45/\text{1.11} = \text{40.5}$ | 8 thousand |
| C | 27, and some 3 days less waiting | 5 thousand |
| D | 27 | 35 thousand |
| B and then A | $55/\text{1.11} = \text{49.5}$ | 48 thousand |

**A defensible sequence.** B and C now. B is the second step: stop spending the analysis hour on incomplete applications. C is cheap and settles the complaint. Measure for four weeks. Only then discuss A, because with B analysis is still below the 50 that arrive, and the queue of 300 will not vanish by itself. D is turned down.

A different answer can also be sustained: B, C and A at the same time, if there is a legal deadline or a fine for the current queue. The cost is paying 40 thousand without knowing whether it was needed.

**The warning that earns the top mark.** After B and A, analysis handles 49.5, registration 50 and 50 arrive. The line is balanced and has no slack. By the lesson's simulation, when days vary it will deliver less than any of those numbers. It has to be decided where to leave slack, and registration is the cheap stage.

**The harm to watch.** Risk analysis exists to stop fraud and protect customers. More throughput with more error is a loss. Follow, on the same page, accounts closed for fraud within 90 days and refusals reversed. The quantity target must not be laid on those who do the analysis.

**Marking criteria (10 points).** Converting to the same unit, with the rework (3). Refuting the director with the translated number (1). Telling throughput from batch waiting (2). Putting B before A on cost and by the order of the steps (1). Seeing the risk of the balanced line (1). Proposing a measure of harm (1). Saying what would change your mind (1). Anyone who points to legal because of the lowest capacity loses half.
:::

::: experimento A small and feasible research plan
**Question.** In software teams, is the stage people point to as the bottleneck the one that holds requests up most?

**Data.** Board histories of 15 teams, with the date of every change of column, for six months. A single question to each member, before showing any number: "if one stage could double its capacity tomorrow, which would help most?".

**Method.** For each team, compute three candidates: longest average time in the column, longest average queue and greatest effect in a simulation fitted to the data. Compare them with the most voted answer and with the leader's. Register the plan before opening the data.

**Threats to validity.** Columns hide waiting. The board is moved late. The simulation supposes that people keep their pace, which Schultz's experiment contradicts. Teams that agree to take part may know themselves better than average.

**A useful result in either direction.** If the answers coincide, asking is cheaper than measuring. If they diverge, the meeting on where to invest needs data before opinion.
:::

# lembrar
## Three sentences on what has changed since the first pass
- A bottleneck is the stage at which one more unit most increases the result. Lowest capacity and longest queue are clues, and they can mislead.
- When days vary, stages that are alike deliver well below any one of them. Choose where to leave slack.
- The published cases are nearly all successes. They say that it works sometimes, and not how much.

## What is still being argued about
::: debate Is it a theory?
Trietsch says no: it is a useful way of focusing, with a contradiction between forbidding balance and elevating the constraint without limit [@trietsch2005]. Watson, Blackstone and Gardiner treat the whole as a management philosophy that has matured, and list flaws to be resolved, among them ill-defined procedures that led studies to opposite conclusions [@watson2007, p. 398-400]. The practical difference is small for someone with a room full of furniture and large for someone about to sell a five-year programme. Ask the supplier to say in which situation the method does **not** serve. The answer tells a theory from an advertisement.
:::

::: debate Balance, or unbalance on purpose?
The nine rules say to balance the flow and not the capacity [@watson2007, table 1]. Trietsch proposes a calculated middle way: each resource with the slack that its cost justifies [@trietsch2007]. The simulation in this lesson favours leaving slack at the cheap stages. The experiment by Schultz and colleagues warns that people do not behave like the die in the simulation, and that tight lines can yield more than predicted [@schultz1998]. Whoever decides needs to know whether their case is closer to the laboratory or to a factory over a whole year.
:::

## Open problems, and how to attack each one
::: aberto Finding the constraint when it moves
Watson and colleagues point to the lack of well-tested methods for unbalanced lines, batch size and reserve size [@watson2007, p. 398]. **Question:** with data from an ordinary board, how long does it take to detect that the constraint has changed? **Method:** simulate known changes, apply the clues of queue and waiting, and measure delay and false alarms. **Data:** public project histories. **Threat:** in knowledge work one person acts at several stages, and "the stage" may not even exist.
:::

::: aberto What happens to whoever is the constraint
The laboratory showed people speeding up when they caused the stoppage [@schultz1998]. **Question:** after six months, do the pace, the mistakes and the wish to stay in the job change for those at the limiting stage? **Method:** follow teams whose constraint moved on different dates, with a short questionnaire and records of leavers. **Threat:** the most sought-after people may have become the constraint because they were the most experienced.
:::

::: aberto If writing became cheap, where should money go?
Newman and colleagues leave to future studies the effect of the strategies that people say help [@newman2026, p. 20]. **Question:** does limiting the size of changes reduce total time more than giving review more people? **Method:** assign one of the two rules at random, by team and by month. **Data:** time from request to production, defects within 90 days, satisfaction of those who review. **Threat:** teams talk to one another, and the effect leaks from one group to the other.
:::

## What to do on Monday
1. Follow one request from beginning to end, on foot. Note where it stands still, and who is waiting for what from whom.
2. Write the capacities in the same unit: requests completed a day, with the rework included.
3. Name the candidate for constraint and say aloud what would change your mind.
4. Ask the person there what they do that somebody else could do. Ask before measuring.
5. Change one thing that costs no money. Write down the measure and the date for looking.
6. Agree on what the other stages will do with their free time, and change their measure first.
7. Set the day for looking for the constraint again.

**When not to use it.** If everything that arrives goes out on time, the constraint is at the way in, and the subject is another. If the work has no recognisable flow, map it first. If the constraint is a law or a safety protection, it is a limit of the problem and not a flaw to remove. And, if the meeting is looking for a culprit, stop: the method finds stages, and it will be used to find people.

## A sheet to take to the meeting
This is the shop's record, filled in. It fits on a page and serves as a template.

| Question | The shop's answer |
|---|---|
| What result matters? | Good pieces on the site a day |
| Where would one more unit help most? | Photography: 3 a day, against 8 at the nearest neighbour |
| What sign would change our minds? | The room emptying with the photo still at 3 |
| What occupies the constraint without needing it? | Cleaning and dragging: half the day |
| What will we stop putting there? | Pieces that are dirty, far away or faulty |
| Who changes their own day, and did they agree? | Joana and the workshop; the proposal was hers |
| What will the other stages do with the slack? | Clean, and train a second person on the camera |
| What harm will we watch? | Photographs taken again and Lia's overtime |
| When do we look again? | In two weeks, with the count of photographs |

## What would change this lesson's conclusion
The lesson recommends making better use before buying. A study with comparable groups showing that buying straight away recovers the investment faster, counting the time spent in discussion, would change the advice for cases in which the purchase is cheap and reversible. The sum for criticality already points that way: if the resource costs little next to what is lost, buy the slack and spend the meeting on something else.
