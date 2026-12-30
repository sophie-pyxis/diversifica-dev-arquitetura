# ideia
## "It depends" only becomes knowledge when it says on what
Every experienced person answers "it depends". The answer has a theory behind it, about sixty years old, and knowing what that theory claims helps to tell a useful "it depends" from one that ends the conversation.

**Contingency theory** says that the performance of a unit results from the *fit* between its context and its internal arrangements [@vandeven2013, p. 392]. It was born against the idea that there was one best way to organise any company. Studies from the 1960s, such as those by Burns and Stalker, by Woodward, and by Lawrence and Lorsch, found different forms working well in different environments [@vandeven2013, p. 398]. Change the names and it is the thesis of this lesson: outbox and saga are neither good nor bad, they suit the flow or they do not.

::: definicao Contingent practice
A practice is contingent on a feature of the context when the *sign* or the *size* of its effect changes with that feature. Saying "it depends on the context" without pointing to the feature and to the direction of the change is not a claim that anyone can test.
:::

The lesson's `if` is a claim of that kind. `systems > 1` says that the outbox has no useful effect when there is only one system, and the reason is known: without a second system there is no such window as the one covered in [aula:duplaescrita]. That condition is strong because it has a mechanism. `loss > 800`, on the other hand, is a threshold that somebody chose. The two appear on the same line of the program, and deserve very different degrees of confidence.

## Three answers to the same question
Not everyone accepts that fit can be decided piece by piece.

| Position | What it says | Consequence for whoever adapts |
|---|---|---|
| Contingency in pairs | each piece fits one feature | you can decide item by item |
| Configuration | the pieces work in coherent sets | copying half can be worse than not copying |
| General practices | some practices help almost everyone | too much adapting becomes an excuse |

The second position has empirical support. Drazin and Van de Ven found no effect for the combinations tested in pairs, and did find one for the pattern as a whole [@vandeven2013, p. 404]. That explains why the lesson's challenge forbids skipping steps: an outbox without a consumer that recognises the key is not "half an outbox", it is another design, with another defect.

The third has support as well, and strong support. Bloom and colleagues chose large Indian textile firms at random to receive consulting on management practices. Those chosen raised their productivity by 11% on average. The authors asked why they had not done it before, and the main answer was lack of information, and not a poor match with the context [@bloom2013]. "Things are different here" is sometimes true and sometimes only unawareness.

Winter and Szulanski studied companies that grow by repeating the same model in many places. For them, this is not copying without thinking: there is a phase of discovering what the model consists of, and only then repetition at scale [@winter2001]. The lesson is uncomfortable for those who like to adapt early. Whoever changes a practice before understanding it does not know what they changed.

The three positions become compatible once you separate what is *core* from what is *adjustment*, and the part "Line by line" does that with the outbox.

## Adapting is not doing less
**Simplifying** is removing something that produced no effect. **Doing it by halves** is removing something that did, without knowing. **Adapting** is changing while keeping the mechanism, and recording the change. The three look the same on the day of the decision, because the immediate result is the same: less work. The difference shows at the first crash.

# imagine
The lesson's comparison gets it right in placing the decision on the load, and not on the person. The same resident walks and hires a lorry in the same month. It is also right to treat the organ as a case apart: there the rule is in charge, and the price of the lorry does not even enter the sum.

It hides the fact that loads *grow*. Today's book becomes a bookcase, the bookcase becomes a house move, and nobody sends word on the day when walking stopped being enough. And it hides the fact that the lorry is not a choice for the day only: it needs a garage, a driver and maintenance in the month when nothing is carried too. That is the part of the sum that tends to be missing when a small company looks at the design of a large one.

# preveja
## The famous company uses it, therefore it works
The most common guess about architecture starts from a success story. "The companies we admire use five services, saga and on-call." The sentence may be true and say nothing about the practice. The program creates 20 thousand companies in which the practice has **no effect at all**. Size influences both things: large companies adopt more and also succeed more.

```python rodar
import random


def company(dice):
    large = dice.random() < 0.3
    adopts = dice.random() < (0.8 if large else 0.2)
    success = dice.random() < (0.5 if large else 0.1)
    return large, adopts, success


def share(group, column):
    return sum(e[column] for e in group) / len(group)


def compare():
    dice = random.Random(14)
    everyone = [company(dice) for _ in range(20_000)]
    famous = [e for e in everyone if e[2]]
    others = [e for e in everyone if not e[2]]
    print(f"use the practice: famous {share(famous, 1):.0%}, others {share(others, 1):.0%}")
    for name, size in [("large", True), ("small", False)]:
        with_it = [e for e in everyone if e[0] == size and e[1]]
        without = [e for e in everyone if e[0] == size and not e[1]]
        print(
            f"{name:8} success with the practice "
            f"{share(with_it, 2):.0%}, without it "
            f"{share(without, 2):.0%}"
        )


compare()
```

Among the famous ones, the practice is almost twice as common. Within each size, however, success is the same with it and without it. The difference in the first line is size, seen in a mirror. The numbers are invented; the mechanism is real, and no quantity of success stories undoes it, because they all come from the same group.

Two questions protect you. Who used the practice and did not succeed? And what are companies of *my* size that do not use it doing?

## What happens when people imitate
Zhou and colleagues spent seven months, added together, inside teams at three companies, with between 50 and more than a thousand people in development. They called one of their findings the abuse of microservices, linked to the pursuit of fashionable technology. In the largest company, some parts had been split by mistake and were joined again by the architects themselves [@zhou2022, p. 8]. These are three cases, observed closely. They do not say how often it occurs.

Su, Li and Taibi looked for the way back. In a review that included writing by practitioners, they found only four well-documented cases of returning from microservices to a single program. Cost was the most common reason, followed by complexity [@su2023, p. 3]. Four is few, and the scarcity itself calls for care: companies announce migrations more gladly than retreats.

## The zero average that hides two effects
There is an opposite mistake, made by whoever reads "the study found no effect" and concludes that it makes no difference. If the practice helps large flows and gets in the way of small ones, the average may come out close to zero, with strong effects on both sides. Dybå, Sjøberg and Cruzes attribute much of the variation between studies in software engineering to context, and note that the field still looks mostly for universal relationships [@dyba2012]. Briand and colleagues go further: for them, most problems in the field have no universal solution, and research should start from real problems in declared contexts and generalise little by little [@briand2017, p. 3].

```svg alt="Graph with the size of the flow on the horizontal axis and the effect of the practice on the vertical one. A line rises from negative, for small flows, to positive, for large ones. A horizontal dashed line marks the average, close to zero" legenda="The solid line is the effect at each size. The dashed one is the average, which describes neither side. The point where the solid line crosses zero is the question that matters to you."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="40" y="30" width="170" height="180" fill="#3b1f24" opacity="0.5"/><rect x="210" y="30" width="170" height="180" fill="#173a30" opacity="0.5"/><path d="M40 24V210H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M40 120H380" stroke="#a9b7c6" stroke-width="1.5"/><text x="30" y="125" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M50 196L370 44" stroke="#6aaeff" stroke-width="4"/><path d="M40 112H380" stroke="#facc15" stroke-width="3" stroke-dasharray="8 6"/><circle cx="210" cy="120" r="7" fill="#e6edf3"/><text x="120" y="52" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">gets in the way</text><text x="300" y="196" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">helps</text><text x="48" y="104" font-size="15" fill="#facc15" text-anchor="start">average</text><text x="210" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">size of the flow</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 196L370 44"/></circle></svg>
```

# rodar
## Reckoning by the average protects those who are large
The lesson's rule compares the monthly loss with the monthly cost of the piece. For a large organisation, it is a good rule. For a small one, it can be wrong even with the right numbers, because the loss does not arrive in instalments. The program assumes an accident worth 60 thousand, with a 1% chance per month, and a protection of 800 a month that removes it. The average loss is 600. By the lesson's rule, the protection is not worth it.

```python rodar
def closes(cash, surplus, loss, chance, months):
    alive, closed = {cash: 1.0}, 0.0
    for _ in range(months):
        new = {}
        for value, weight in alive.items():
            for after, p in [
                (value + surplus, 1 - chance),
                (value + surplus - loss, chance),
            ]:
                if after < 0:
                    closed += weight * p
                else:
                    new[after] = new.get(after, 0) + weight * p
        alive = new
    return closed


CHANCE, LOSS, PROTECTION = 0.01, 60_000, 800
print(f"average loss per month: {CHANCE * LOSS:.0f}; protection per month: {PROTECTION}")
for name, cash, surplus in [
    ("small", 20_000, 1_000),
    ("medium", 100_000, 5_000),
    ("large", 1_000_000, 50_000),
]:
    without = closes(cash, surplus, LOSS, CHANCE, 60)
    with_it = closes(cash, surplus - PROTECTION, 0, 0, 60)
    print(f"{name:8} closes within 5 years: unprotected {without:5.1%}, protected {with_it:5.1%}")
```

For the small company, following the average means one chance in three of closing within five years. For the large one, the same decision is correct. **The same flow, the same loss and the same cost call for different answers**, and the difference lies in how much each can bear in one go.

This changes how to read "small companies need less protection". They need fewer *pieces to look after*. Against a loss that would close them, they need more caution than a large company does. The two can be reconciled by choosing protections of another kind: a limit on the amount per operation, an insurance policy, a partner that takes on part of the risk. The limit of R\$ 15 thousand per transaction that the regulation of Pix, Brazil's instant payment system, imposes on some participants can be read that way: instead of demanding the same structure of everyone, it reduces the size of the worst day [@bcb1]. That reading is the lesson's, not the rule's.

So add a third question to the lesson's rule: *does this loss, a single time, fit in the cash we hold?* If it does not, the average does not decide.

## Changing design has a cost too
The second problem with a fixed threshold appears with time. The lesson tells you to review the decision every six months. If the volume swings around the threshold, the review tells you to build, take down and build again. The program simulates 60 months of a flow that grows slowly, with variation from one month to the next, under three rules.

```python rodar
import random


def changes(volumes, up, down):
    large, times = False, 0
    for volume in volumes:
        if not large and volume >= up or large and volume < down:
            large, times = not large, times + 1
    return times


def history(dice):
    volumes, level = [], 70
    for _ in range(60):
        level += 1
        volumes.append(level + dice.gauss(0, 12))
    return volumes


def compare():
    dice = random.Random(3)
    histories = [history(dice) for _ in range(2_000)]
    for up, down in [(100, 100), (105, 95), (115, 85)]:
        averages = sum(changes(h, up, down) for h in histories) / len(histories)
        print(f"up at {up}, down below {down}: {averages:.1f} changes in 60 months")


compare()
```

With a single threshold, the design would change thirteen times. With a band, where you go up at 115 and only come down below 85, it is twice. The price of the band is spending some time with the "wrong" design. It is worth it when changing costs more than waiting, which is the rule in architecture.

The Brazilian banking regulator uses the same idea. Institutions are divided into five segments by size, so that regulation is proportional. Moving up a segment requires meeting the criterion for three half-years in a row. Moving down generally requires five, with exceptions laid down in the text [@cmn4553]. It is a band in time, instead of in volume, and asymmetric on purpose.

```svg alt="Volume line that rises with swings and crosses a band between 85 and 115. Inside the band nothing changes. The design changes once, when the line goes past the upper limit" legenda="Follow the blue line. It crosses the middle several times, and the design does not change. Only on passing 115 does it change, and it would only go back below 85."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="40" y="106.0" width="344" height="57.0" rx="0" fill="#22303f" stroke="none" stroke-width="2" /><path d="M40 106H384" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="34" y="111.0" font-size="15" fill="#a9b7c6" text-anchor="end">115</text><path d="M40 163H384" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="34" y="168.0" font-size="15" fill="#a9b7c6" text-anchor="end">85</text><path d="M46 195L65 169L84 184L103 150L122 165L141 127L160 154L179 117L198 142L217 112L236 133L255 93L274 116L293 85L312 127L331 78L350 100L369 72" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="255" cy="93" r="8" fill="none" stroke="#facc15" stroke-width="3"/><text x="241" y="78.7" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">changes here</text><text x="380" y="183.0" font-size="15" fill="#a9b7c6" text-anchor="end">inside the band, nothing changes</text><rect x="46" y="214" width="209" height="20" rx="4" fill="#334155" stroke="none" stroke-width="2" /><text x="150.5" y="229" font-size="15" fill="#e6edf3" text-anchor="middle">transaction</text><rect x="255" y="214" width="117" height="20" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="313.5" y="229" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">outbox</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M46 195L65 169L84 184L103 150L122 165L141 127L160 154L179 117L198 142L217 112L236 133L255 93L274 116L293 85L312 127L331 78L350 100L369 72"/></circle></svg>
```

::: experimento Measure your own band
Take 24 months of volume from one of your flows. Run the function `changes` with a single threshold and with two bands. Then estimate how many hours the last change of design cost. Multiply. If the result for the narrow band exceeds the cost of keeping the piece idle for a year, widen it.
:::

# linhas
## What each column of the table hides
The program describes a flow by three measures: `systems`, `loss` and `rule`. Clarke and O'Connor gathered, from several areas of software engineering, the situational factors that influence the development process. They arrived at 44 factors in 8 groups, with 170 sub-factors [@clarke2012, p. 17]. Nobody decides with 170 columns. The question is why three would be enough here.

The answer lies in the mechanism. The protections in this level deal with one family of failures: effects that cross more than one place. `systems` says whether the failure is possible, `loss` says how much it hurts and `rule` says whether the choice is yours. A factor enters the table when it changes one of those three answers. The size of the team, for instance, does not alter the loss. It alters the *cost* of the piece, which in the lesson is constant and, in life, is the column that varies most from one company to another.

If you can add only one column, add this one: **who looks after this at three in the morning?** A piece with no answer costs more than any estimate.

## The core that is not negotiable, and the rest
In health care, adapting evidence-based practices to new places is a field of research. The ADAPT guidance, published in the BMJ by a consensus group, starts from two observations: making use of an intervention that already has evidence can be more efficient than creating another, and implementing it with no adjustment in a new context may go wrong. The proposed path begins by assessing the fit, plans changes that preserve the *functions* of the intervention and then decides how much needs to be evaluated again [@moore2021]. The key word is function. The form may change; what produces the effect may not.

The guidance carries a criterion of honesty that architecture lacks: if the changes altered the mechanism, treat the result as a *new* intervention, with the care of someone who is creating, and not of someone who is copying [@moore2021]. An outbox without the transaction has lost the right to quote other people's experience with outbox.

Applied to the outbox, this becomes a test. The program goes through three crash scenarios and applies five changes that somebody would propose in a meeting. It counts payments lost, payments doubled and the worst wait until the credit, or until the reconciliation points to what is missing.

```python rodar
def world(together=True, key=True, interval=1, checks=1):
    lost, doubled, wait = 0, 0, 0
    for crash in ["none", "after the fact", "after delivery"]:
        notice = together or crash != "after the fact"
        deliveries = 0 if not notice else 2 if crash == "after delivery" else 1
        credits = min(deliveries, 1) if key else deliveries
        lost += credits == 0
        doubled += credits > 1
        wait = max(wait, interval if notice else checks * 1440)
    return lost, doubled, wait


changes = {
    "as in the lesson": {},
    "publish every 60 min": {"interval": 60},
    "reconcile weekly": {"checks": 7},
    "notice outside the tx": {"together": False},
    "  and reconcile weekly": {"together": False, "checks": 7},
    "consumer without key": {"key": False},
}
print(f"{'change':25}    lost   doubled  worst wait")
for name, m in changes.items():
    p, d, e = world(**m)
    print(f"{name:25}{p:8}  {d:8}  {e:7} min")
```

There are three kinds of row. Publishing once an hour only touches the wait: it is an adjustment, and whoever knows the flow can decide it. Reconciling weekly *looks like* an adjustment, and in the third row it changes nothing. Taking the notice out of the transaction, or the key away from the consumer, changes what happens to the money: that is core.

The fifth row is the most instructive. The weekly reconciliation was harmless while the core was whole. With the notice outside the transaction, the reconciliation becomes the only defence, and its period becomes the period of the error: from one day to seven. **A safe change may stop being safe because of another one.** It is the configuration position, showing up in a few lines of code.

```svg alt="Central circle with three items of the outbox core: fact and notice together, key on every notice, the receiver remembers. Around it, four adjustable items: interval, tool, batch size and time of the reconciliation" legenda="Inside the circle, what produces the effect: changing there is making another design. Outside, what is adjusted to the house. The reconciliation sits at the edge, because it depends on the state of the core."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><circle cx="200" cy="150" r="96" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="200" y="92" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">core</text><text x="200" y="124" font-size="15" fill="#e6edf3" text-anchor="middle">fact and notice together</text><text x="200" y="156" font-size="15" fill="#e6edf3" text-anchor="middle">key on the notice</text><text x="200" y="188" font-size="15" fill="#e6edf3" text-anchor="middle">receiver remembers</text><rect x="8" y="10" width="120" height="34" rx="4" fill="#22303f" stroke="#6aaeff" stroke-width="2" /><text x="68.0" y="32" font-size="15" fill="#e6edf3" text-anchor="middle">interval</text><rect x="272" y="10" width="120" height="34" rx="4" fill="#22303f" stroke="#6aaeff" stroke-width="2" /><text x="332.0" y="32" font-size="15" fill="#e6edf3" text-anchor="middle">tool</text><rect x="8" y="252" width="120" height="34" rx="4" fill="#22303f" stroke="#6aaeff" stroke-width="2" /><text x="68.0" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">batch</text><rect x="272" y="252" width="120" height="34" rx="4" fill="#22303f" stroke="#6aaeff" stroke-width="2" /><text x="332.0" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">reconciliation</text><path d="M92 44L126 82" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><path d="M308 44L274 82" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><path d="M92 252L126 218" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><path d="M308 252L274 218" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/></svg>
```

## Record the adaptation, not only the decision
Stirman and colleagues created a framework for describing changes to health practices. It asks, among other things, when the change was made, whether it was planned, who decided, what changed, whether it preserves the core elements and why [@stirman2019]. Swap "health practice" for "architecture pattern" and the framework serves with hardly any editing:

| Question | Example for the freight payout |
|---|---|
| What changed? | the publisher runs every 60 minutes, and not every minute |
| Was it planned? | yes, before going live |
| Who decided? | the owner of the flow and whoever is on call |
| Does it preserve the core? | yes: notice in the transaction, key, and memory at the destination |
| Why? | the haulier closes its accounts once a day |
| What would make us go back? | a contract with a deadline shorter than two hours |

The last row is this lesson's addition. Without it, the adaptation is orphaned: two years from now, someone will find a strange interval and will not know whether they may touch it. The natural place for that record is the decision document, covered in [aula:adr].

## Nine out of nine: the adaptation nobody could mention
The table above assumes that somebody can fill it in without fear. That is not always so. The dairy group, the people and the numbers in this scene are fictional.

The group bought a cheese factory with 14 people. All seven units follow the same distributed systems standard, with nine items: outbox, key at the destination, daily reconciliation, saga, 24-hour on-call cover and four more. Once a year, each unit ticks **yes** or **no** on each one. The dashboard of the technology director, Clarice, has shown 100% for two years.

In June, the cheese factory paid 38 milk producers twice. Jurandir, an architect at the group, goes to help and opens the code. Of the nine items, five are there.

Ivonete, who looks after the factory's systems on her own, does not pretend: "I ticked yes on everything. A **no** opens a committee, an action plan and a meeting every week. I have 60 hours a month for systems. The 24-hour cover alone needs somebody awake for all 720 hours of the month. And the form has no *not applicable*".

### A small lie with several authors
Plenty of people would see a dishonest person here. Look at the four missing items before you agree.

| Missing item | By this lesson's question | Was it serious? |
|---|---|---|
| Saga | there are two steps, with nothing to coordinate | no |
| 24-hour cover | nothing runs after 10 pm | no |
| Key at the destination | the notice can arrive twice | **yes**, it is core |
| Daily reconciliation | it was the last defence | **yes**, it is core |

Ivonete knew about the first two and was right about them. She did not know about the other two: she thought a "ready-made outbox" already included the key. The false **yes** hid, in a single gesture, a good adaptation and a hole. Had she been able to write what she had changed, somebody would have seen the hole in ten minutes of reading.

This fits a study by Gabriel Szulanski of 122 transfers of best practice inside eight companies. The usual explanation for a practice that does not take hold is lack of will. The larger barriers he found were others: those receiving it do not yet have the knowledge to make use of it, it is unclear what makes the practice work, and the relationship between sender and receiver is a difficult one [@szulanski1996]. Patricia Bromley and Walter Powell use the word decoupling for the gap between rule and practice, and warn of another that gets less notice: complying with everything and not getting the result [@bromley2012]. We read the abstracts of both. Neither is about software, and neither absolves a false form.

### What Jurandir does with what he heard
Ivonete told him because she trusted him. He has three paths, and none of them is free.

- **Fix it and keep quiet.** The two items go in within two weeks, and she is protected. But the other six units may have the same hole, and he now keeps a secret that somebody will ask about one day.
- **Report the false form.** It is true, and the next person he asks a question will lie to him as well.
- **Tell the fact and the reason, with her knowing first.** He cannot promise that there will be no consequence.

He told her, while still at the factory: "I cannot keep this to myself, because people were paid twice. I can explain how it came about, and I want you to read it before I send it. Do you want to write your part?". She did. She asked to change "omitted" to "had nowhere to declare", and left in the text that she had warned nobody about what was missing. Both sentences were fair.

The form gained a third answer, **we meet this another way**, with the questions from the table above and a life of one year. Core items do not accept that answer. The seven units had 30 days to redo the declaration without punishment for what was wrong. Four of the other six changed some row. The dashboard fell from 100% to 71%: 45 of the 63 items met to the letter, 13 met another way and 5 that really were missing.

The price turned up in different places. Clarice took to the board a worse number than the year before. Jurandir gained 13 adaptations to read every year. And the people who had really implemented all nine items, at a large unit, asked why they had done all that. The honest answer is that there was volume there to justify it, and that this too should have been written down.

::: exercicio Ask for an exemption that holds up
The company standard requires 24-hour on-call cover. Your system runs from 6 am to 10 pm, and the team has two people. Write the request for an adaptation in up to six lines.
:::
::: solucao
One version: "We ask to meet item 7 another way. The item exists so that an outage does not go all night without a response. Nothing of ours runs between 10 pm and 6 am: whatever arrives in that period stays in the queue and is dealt with in the morning, after a wait of up to eight hours. In place of on-call cover, there will be an alarm at 5.30 am if the queue is not moving, and one of us answers it. This does not cover a security failure at night, and for that we need the group's on-call team. Valid for one year, or until the system starts running after 10 pm."

**Marking, from 0 to 5.** Says what the item is for, and not only that it is heavy (1). Shows that the function is still met, with a number (1). States what is **not** covered (2). Gives a time limit and the fact that ends the exemption (1). A request that speaks only of the size of the team gets 1 at most.
:::

**One step up.** A principal also measures a standard by the exceptions people declare. Zero exceptions across seven units so different from one another was the signal, and it sat on the dashboard for two years, in green. A director recognises what the green cost. She asked for 100%, charged a weekly meeting to anyone who said **no**, and got exactly what she asked for. Ivonete signed the form, and it was Clarice who set the price of telling the truth on it.

## The Brazilian rules come with a ruler
The program's third condition, `rule`, is a yes or no. The texts in force are finer than that. They were read on 26 December 2026; confirm with your legal team which of them reach you.

**Proportional does not mean optional.** Resolution CMN 4.893 requires the cybersecurity policy to be compatible with the size, risk profile and business model of the institution, with the nature of its operations and with the sensitivity of the data (article 2, § 1). The continuity tests in the annual report have no exemption by size in that text (article 8, § 1, IV) [@cmn4893]. Size changes the *how*.

**The Pix target follows the volume.** The monthly availability required is 99.5% for those above 2% of the system's transactions, 99.0% between 0.5% and 2%, 98.5% between 0.1% and 0.5% and 95.0% for the rest [@bcbtempos, p. 20]. The same design may be more than enough in one category and too little in another. And the category changes each year, with the volume.

**The partner counts in your figure.** The index must reflect everything that affects the service to the end user and is under the responsibility of the participant *or of its partners*, including the technology provider and the settlement agent, whatever the origin of the stoppage. Failures in the central bank's own infrastructure are left out [@bcbtempos, p. 18]. Contracting takes the work away from you, and not the target.

**Some duties have no bands.** Handling repeated requests by returning the same answer is a duty of direct and indirect participants in the system that settles Pix, with no distinction by size (article 17, IV) [@bcb195]. It is the core in writing.

**There is a front door.** Since 1 January 2025, only institutions authorised by the central bank may apply to join Pix (article 3, § 8). Those that offer accounts have needed at least R\$ 5 million in capital and in net worth since January 2026, with the exception of credit co-operatives (article 3-A) [@bcb1]. For the co-operative in the lesson, which is neither a credit co-operative nor an authorised institution, "becoming a participant" is not a technology task. That gives the option of contracting a partner its strongest argument.

**In data protection, there is relief with a condition.** Small-scale processing agents may keep a simplified record and a simplified security policy, are not required to appoint a data protection officer and have some deadlines doubled. The relief does not, as a rule, apply to those who carry out high-risk processing, which combines a general criterion, such as large scale, with a specific one, such as fully automated decisions or the use of sensitive data (articles 3, 4, 9, 11, 13 and 14) [@anpd2]. Notice the design: what removes the benefit is the *load*, and not the size of the company. It is the comparison of the book and the organ, in legal text.

# quebre
## The dashboard's average has relatives in maturity models
The lesson's dashboard takes the average of five availabilities and presents a number that describes nothing. The same mistake, in other clothes, appears when someone says "our maturity is 3.2".

Maturity levels are *ordinal*: 4 comes after 3, and nothing says that the distance between them equals the distance between 1 and 2. The program compares two teams, assessed in three areas, changing only the labels of the levels. The order of the levels never changes.

```python rodar
teams = {"Aurora": [1, 5, 3], "Brisa": [3, 3, 3]}
labels = {
    "1 to 5": [1, 2, 3, 4, 5],
    "doubles each level": [1, 2, 4, 8, 16],
    "jump at level 3": [1, 2, 9, 10, 11],
}
for name, values in labels.items():
    averages = {e: sum(values[n - 1] for n in ns) / 3 for e, ns in teams.items()}
    print(
        f"{name:19}",
        "  ".join(f"{e} {m:.2f}" for e, m in averages.items()),
    )
print(
    f"{'lowest level':19}",
    "  ".join(f"{e} {min(ns)}" for e, ns in teams.items()),
)
```

The teams tie, then Aurora wins, then Brisa wins. No fact has changed. Whoever chose the labels chose the winner.

::: teorema When an average of levels means something
Two teams were assessed at levels from 1 to $K$. For each $j$, let $F_X(j)$ be the share of areas in which team $X$ is at level $j$ or above. Then $X$ has an average greater than or equal to that of $Y$ for *all* increasing labels if, and only if, $F_X(j) \ge F_Y(j)$ for every $j$. If neither dominates the other in this sense, there are labels that hand the win to each of them.
:::
::: demonstracao
Let $r_1 < r_2 < \dots < r_K$ be a choice of labels. An area at level $n$ contributes $r_n = r_1 + \sum_{j=2}^{n} (r_j - r_{j-1})$. Adding up the areas and dividing by the total, the average of $X$ is
$$ M_X = r_1 + \sum_{j=2}^{K} (r_j - r_{j-1})\, F_X(j). $$
So $M_X - M_Y = \sum_{j=2}^{K} (r_j - r_{j-1})\,(F_X(j) - F_Y(j))$, and every step $r_j - r_{j-1}$ is positive. If all the differences in $F$ are greater than or equal to zero, so is the sum.

For the converse, suppose that $F_X(i) < F_Y(i)$ for some $i$. Choose an enormous step $i$ and make the others equal to 1. The negative term dominates, and $M_X < M_Y$. If there is also a $j$ with $F_X(j) > F_Y(j)$, an enormous step at $j$ hands the win to $X$.
:::

There is an honest use: show the profile, area by area. When the areas depend on one another, like the protections in this lesson, the *lowest* level tells you more than the average, because that is where the failure gets in.

## What the evidence on maturity supports
A maturity model promises two things: to say where you are and to indicate the next step. The most useful criticisms test each promise.

::: debate Does maturity help?
**In favour, with Brazilian data.** The iMPS project followed companies that adopted MPS.BR, a national model designed with small companies in mind too. In the 2009 round, with 135 questionnaires, customer satisfaction and median productivity were higher at the higher levels, and more than 98% of the companies said they were at least partly satisfied with the model [@travassos2009, p. 19].

**The same data, read again.** Among the 43 companies followed from 2008 to 2009, the report was of more revenue, more customers and more return, but also of a higher average project cost and *lower* productivity. Only 25 of the 43 answered on productivity [@travassos2009, p. 22]. The authors warn that unidentified context variables may be influencing the results [@travassos2009, p. 26].

**How the two readings fit together.** Comparing companies at different levels, in the same year, mixes the effect of the model with the kind of company that reaches the high levels, as in the program about the famous ones. Following the same company separates them better, and shows an entry cost. And the satisfaction of those who invested in a certificate measures, in part, the investment.
:::

The second promise, the next step, was examined in 2026 by Wolf and colleagues in three maturity models used to prepare for the replacement of cryptographic algorithms. They failed systematically to give criteria that two assessors would apply in the same way, and to link the result to a path for improvement [@wolf2026, p. 16]. It is another subject, with only three models. The test, however, serves for any model you are offered: *would two people give the same mark? Does the mark say what to do on Monday?*

## Small companies are not large ones in miniature
Durmuş and colleagues reviewed 61 articles on process improvement in small and medium-sized companies, from 2007 to 2020, and found **28 different models** [@durmus2021, p. 411]. The difficulty cited most often, in 34 articles, was lack of resources: time, money, and people who hold several roles [@durmus2021, p. 416]. The two numbers together tell a story. Creating a lighter model is the usual reply to "the model is heavy", and the supply of models has overtaken the demand.

Silva shows the path from the inside, in a dissertation at the Federal University of Goiás, in Brazil. Starting from a Brazilian testing model with 108 practices in five levels [@silva2015, p. 18], she considers adoption costly and complex for micro and small companies, and proposes a version that begins with the first two levels, divided into stages [@silva2015, p. 82]. The abstract and the conclusion we read describe the building of the model, and not a measurement of results in companies. That gap is common in the subject: proposing the light version is far more frequent than testing whether it works.

Barranqueiros interviewed six Brazilian start-ups about adopting agile methods. He found quite different profiles: most knew the practices and sought out specialists, and some had several shortcomings [@barranqueiros2016]. "Start-up" and "small" are labels too broad to decide a design with. Use the columns of the table, and not the name of the category.

## The partner fails too, and the sum has known limits
The lesson's fix multiplies the availabilities and warns: "if the failures are independent". And if they are not? You can know how far the result may go without assuming anything.

::: teorema Bounds on availability in series
If a payment needs $n$ parts, with availabilities $a_1, \dots, a_n$, the availability of the whole $A$ satisfies
$$ \max\Bigl(0,\; 1 - \sum_{i} (1 - a_i)\Bigr) \;\le\; A \;\le\; \min_i a_i. $$
:::
::: demonstracao
The whole stops when at least one part stops. The time during which some part is down is at most the sum of the times down, $\sum_i (1-a_i)$, with equality if they never coincide. That gives the lower bound. And the whole only works when part $i$ works, for each $i$, so $A \le a_i$ for every $i$. Equality occurs when all the stoppages fit inside the longest one.
:::

```python rodar
from math import prod


def bounds(parts):
    worst = max(0, 1 - sum(1 - a for a in parts))
    return worst, prod(parts), min(parts)


for name, parts in [
    ("five services", [0.995] * 5),
    ("three services", [0.995] * 3),
    ("two and the partner", [0.995, 0.995, 0.97]),
    ("one and the partner", [0.995, 0.97]),
]:
    worst, independent, best = bounds(parts)
    print(f"{name:19} worst {worst:.2%}  indep. {independent:.2%}  best {best:.2%}")
```

The assumption of independence hardly matters on the bad side: 97.52% against 97.50%. What changes everything is the good side. If the five services go down *together*, because they sit on the same database or the same machine, availability stays at 99.5%. Put another way, splitting into services that depend on one another swaps one shared stoppage for five scattered ones.

The last two rows bring in the partner, at 97%. No internal effort gets past that ceiling. A participant in category C, with a target of 98.5%, does not meet it with that contract, and the manual counts the partner's stoppage as its own. Before optimising what is yours, read the availability clause of what is not.

## When the missing piece is integrity
Cutting too much has been studied as well. Laigner and colleagues analysed nine open microservice applications and heard from more than 120 practitioners. On separating the data, many teams lose the checking that the database did between tables, and the applications studied showed no sign of having replaced it. The result is orphaned records [@laigner2021, p. 7]. The team adopted the visible part of the practice, the separate services, and left behind what the databases did in silence. It is the "doing it by halves" from the part "The idea".

# agora
## Exercises
::: exercicio Adjustment, simplification or half?
Classify each change to an outbox with an idempotent consumer: (a) replacing the table with a column `notified` in the payments table itself; (b) deleting delivered notices after 30 days; (c) deleting the keys seen by the consumer after 1 hour; (d) publishing in batches of 200.
:::
::: solucao
(a) Adjustment, if there is a single notice per payment: fact and notice remain in the same transaction. With two notices per fact, one column is not enough to say which one went out. (b) Adjustment: the notice has done its job. (c) Half: a repeat that arrives two hours later looks new. The life of the key has to exceed the longest possible delay, manual reprocessing included. (d) Adjustment, at a price: a crash at the end of the batch repeats up to 200 notices, and the consumer's memory starts to work for its living.
:::

::: exercicio Does the loss fit in the cash?
A company holds 30 thousand in cash, has a surplus of 2 thousand a month and faces a loss of 45 thousand with a 0.5% chance per month. The protection costs 300 a month. What does the average say? After how many months does it stop running the risk of closing with *one* occurrence? What is the chance of closing before that?
:::
::: solucao
The average loss is 225, less than 300: by the average, do not protect. With a surplus of 2 thousand, the cash in month $k$ is $30 + 2k$ thousand, and the occurrence is paid with that month's surplus already added. The company closes if $30 + 2k < 45$, that is, for $k \le 7$. The chance of at least one occurrence in 7 months is $1 - 0.995^7 \approx 3.4\%$. The protection can then be *temporary*: buy it for seven months, for 2,100, and review. Adapting includes adapting over time.
:::

::: exercicio Read the ruler
An authorised institution has 0.3% of Pix transactions and uses a provider with 98.9% contracted availability. Its own system stays at 99.4%. Does it meet the category's target? What changes if the volume doubles?
:::
::: solucao
At 0.3%, it is in category C, with a target of 98.5%. The whole lies between $1 - 0.011 - 0.006 = 98.3\%$ and 98.9%. If the stoppages are independent, $0.989 \times 0.994 \approx 98.31\%$: it does not meet the target. If the volume doubles to 0.6%, it moves to category B, with a target of 99.0%, above the provider's ceiling. No internal improvement solves that: the contract has to change before July, the month in which the new category starts to count.
:::

::: exercicio Take an average apart
Three areas of the Cedro team are at levels 2, 2 and 5. Those of the Ipê team, at 3, 3 and 3. Show labels under which each one wins. Is there a change to *one* area that makes Ipê win under any labels?
:::
::: solucao
With labels from 1 to 5 the averages tie at 3. With 1, 2, 3, 4, 20, Cedro has $(2+2+20)/3 = 8$ and Ipê, 3. With 1, 2, 10, 11, 12, Cedro has $16/3 \approx 5.3$ and Ipê, 10. For Ipê to dominate, $F$ has to be greater or equal at every $j$. Cedro has a third of its areas at level 5, so Ipê needs at least one area at 5. With 3, 3 and 5, the shares are: level 2 or above, 1 against 1; level 3, 1 against 1/3; levels 4 and 5, 1/3 against 1/3. Ipê now always wins or ties.
:::

::: exercicio Prove that the adaptation is safe (qualifying-exam level)
An outbox publishes every $T$ minutes. The reconciliation between the two sides runs every $C$ minutes and treats as missing any payment without a credit that is older than $m$ minutes. Assume that a delivery takes at most $e$ minutes and that there are no crashes. Find the condition for there to be no false alarm. Then show that, with up to $q$ consecutive crashes of the publisher, the condition changes in a predictable way, and say what this teaches about touching $T$ on its own.
:::
::: solucao
A fact committed right after a read waits almost $T$ for the next one, plus up to $e$ for the delivery. The maximum age without a credit is less than $T + e$. There is no false alarm if $m \ge T + e$. The condition is also necessary if every delay up to $T+e$ can happen: with a smaller $m$, a fact at the worst instant, seen by a reconciliation at the wrong moment, sets off the alarm.

With $q$ consecutive crashes, each one loses a whole round. The maximum age becomes $(q+1)T + e$, and the condition becomes $m \ge (q+1)T + e$.

$T$ appears multiplied by $q+1$. Going from 1 to 60 minutes with $m = 10$ breaks the condition even without a crash. The change was "an adjustment" as far as the money was concerned, and not as far as the *alarm* was: whoever receives a hundred false ones a day stops looking, and the reconciliation dies without anyone switching it off. Every adaptation of $T$ has to come with one of $m$. The value of $C$ does not enter the condition; it only sets how long a *real* gap goes unseen, up to $m + C$.
:::

## A research plan for one semester
**Question.** In companies with up to 50 people, which part of the distributed-systems protections they adopted has lost some element of the core?

**Method.** A multiple case study with 8 to 12 companies, chosen by flow (payment, stock, bookings), and not by fame. In each, a reading of the code with a closed list of core elements, defined and published before data collection. Then an interview based on the questions from Stirman and colleagues, to learn whether the loss was decided or accidental.

**Measure.** For each element: present, absent by decision, absent without anyone knowing. The third category is the main result.

**Threats.** Companies that open their code may be the most careful ones. Two independent readers should classify each case, with the agreement reported. Twelve cases do not estimate a national proportion; they serve to discover *which* elements get lost and why.

**What would change the conclusion.** If almost every absence turns out to be decided and recorded, the problem is not copying by halves, and the lesson's advice loses force.

# lembrar
## The short version of the decision
1. Is the failure possible in this flow? If it does not cross systems, stop at the transaction.
2. Does a rule decide for you? Read its ruler before doing any sums.
3. Does the loss, a single time, fit in the cash? If not, reduce the size of the worst day.
4. Only then compare averages, with the real cost of looking after the piece.
5. Choose the smallest *whole* piece. Write down what you adjusted and what would make you go back.

The order matters. Whoever starts with the fourth question, the one that fits best in a spreadsheet, gives a precise answer to a problem that may not be theirs.

## Where the discussion goes on
::: debate Context or general rule
Briand and colleagues defend research in a declared context and consider generalisation overrated [@briand2017]. The experiment by Bloom and colleagues shows a set of plain practices that helped on average, in companies that thought they could do without them [@bloom2013]. The two positions speak of different things. A practice may have a positive average effect and *still* vary a great deal. The practical question is which mistake costs more in your case: adopting something useless, or refusing something useful by saying "things are different here". For deadlines and idempotency keys, refusing costs more. For saga, it tends to be the opposite. That judgement is the lesson's, not the studies'.
:::

::: aberto Which features of the context really matter
The list of 44 factors by Clarke and O'Connor was assembled from the literature, and the authors themselves call it a starting point [@clarke2012, p. 18]. What is missing is which of them change the *effect* of each practice. **How to investigate:** repeat the same change in many teams, with the context measured beforehand, and test interactions declared in advance. **Threat:** with 44 factors and few teams, some interaction will appear by chance. **What would change the conclusion:** finding three or four factors that explain nearly all the variation would turn the lesson's table into a tool, instead of a suggestion.
:::

::: aberto Do light versions work?
There are 28 improvement models for small companies in the review by Durmuş and colleagues [@durmus2021, p. 411], and the question of which part of each one produces results remains without an answer that we found in this search. **How to investigate:** remove one element at a time in companies that already use the model and measure rework and defects for some months. **Threat:** those who agree to take part are already motivated.
:::

::: aberto When to go back
Only four documented cases of return entered the review by Su and colleagues [@su2023, p. 2]. It is not known whether going back is rare or whether *telling* is rare. **How to investigate:** follow for some years open repositories that adopted microservices and measure how many join services without announcing it. That would be a measure that does not depend on anybody's willingness to write about a retreat.
:::

## What would make this lesson change its answer
A contracted service that delivered a ready-made saga, with operation included and an availability contract, would bring down the cost of looking after it and would move the threshold. A change in the rules would move another. And a study that measured the effect by company size would replace the invented numbers with real ones. Until then, treat the program's thresholds as what they are: a place to write your own.
