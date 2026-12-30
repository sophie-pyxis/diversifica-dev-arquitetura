# ideia
## Four words the meeting mixes up
In the first pass, the milestone was the fact and the gate was the decision. Two more words need separating, because confusion among the four is what turns a gate into a ceremony.

::: definicao Wave, phase, milestone and gate
**Wave**: a piece of the whole that goes into real use. At the co-operative, the first 6 farms.
**Phase**: a kind of work, such as researching, designing or building. A phase can end without anyone using anything.
**Milestone**: a fact with a date that anyone can check with a yes or a no.
**Gate**: a decision with an owner, taken from milestones, in which **at least one possible result leads to not continuing**.
:::

The last condition belongs to this lesson, and it is the centre of it. If every result leads to continuing, the meeting may be useful for informing or celebrating. It isn't a gate.

The difference between a wave and a phase changes what you learn. At the end of a phase, you know whether the work was done. At the end of a wave, you know whether it was any use. Raul doesn't use the alert because it goes off at milking time. No project document would have told you that: it took a sensor in his tank.

## The space agency has already written the four decisions
The co-operative's sheet has four exits: continue, continue with a condition, fix, stop. The list wasn't born in this lesson. NASA's systems engineering handbook divides the life of a project into phases separated by **decision points**. At each one, a designated authority determines whether the project is ready for the next phase. The handbook foresees the same four paths. The project passes. It passes with outstanding items, which must be cleared within an agreed time. It doesn't pass, deals with what was missing and tries again. Or it is ended [@nasa2024].

Notice two demands hidden in that text. The outstanding item has a **deadline**. And whoever decides **is settled beforehand**, and isn't "the meeting".

In the world of products, the best-known version is Robert Cooper's. The 1990 article carried the name of the stage-gate system [@cooper1990]. Eighteen years later he returned to the subject to list what companies had got wrong with the idea. The abstract speaks of weak governance, too much bureaucracy and gates that hold nobody back, and asks for gates with teeth, with named gatekeepers and rules for them [@cooper2008]. When the author most closely linked to a method spends almost twenty years and then asks for it to have teeth, it is fair to suppose that losing them is the usual fate.

The British government publishes its own version for digital services. The discovery phase ends with a decision, and the manual says that stopping there is not a failure [@govukdisc]. The next phase exists to test the riskiest assumptions, and the manual warns the team to expect to throw away the code and many of the ideas [@govukalpha]. The co-operative did the same without knowing it: the riskiest assumption was that anyone would use the alert.

## A milestone is worth as much as it is hard to argue with
"Integration 90% complete" is not a milestone. It is an opinion with a number. The proof lies in a phenomenon with a name of its own, the **90% syndrome**.

David Ford and John Sterman describe the pattern. The project reaches about 90% on schedule, stalls and finishes after about twice its original duration [@ford1999, p. 3]. They built a model of development with overlapping stages, supported by a real company, to find out where this comes from. Two causes make it worse: overlapping too many stages, and the habit of **hiding from other groups what needs redoing** [@ford1999, p. 1]. The work was done and wrong, and those who knew didn't say.

A good milestone closes that door because it doesn't ask how much is left. It asks whether a fact happened. Compare:

| Looks like a milestone | Becomes one when |
|---|---|
| Sensors 80% installed | Six tanks sent readings for 14 days in a row |
| Team trained | Each farm recorded one milking without help |
| Fallback plan ready | Two farms spent a whole day on the paper logbook |
| Costs gathered | The figure per tank is published, with who worked it out |
| Users satisfied | Four of the six farms reacted to an alert in the last week |

The right-hand column has three properties. An outsider can check it. The answer is yes or no. And whoever did the work isn't the only person who can give the answer.

## A gate buys a better decision, and buying isn't free
A gate costs money: the team waits, someone measures, the final date moves further away. What you buy with it is the chance to **change your mind in time**. Decision economics uses the name value of information for the difference between what you expect to gain by deciding with the data and what you expect to gain by deciding without it. The concept is widely used in assessing health technologies, where the question is whether to fund one more study before adopting a treatment [@heath2015].

Two consequences appear before any sums. If no result would change the decision, the value is zero, however handsome the measurement. And if a result can change the decision, the gate has a maximum price: nobody should pay more for the wait than the wait can save. The part that shows the meeting does the sum for the co-operative.

## Stages are not options in themselves
Anyone who works in finance will recognise the idea: invest a little now to have the right to invest more later. That is real options reasoning, covered in [aula:opcoes]. What matters here is a dispute between specialists, because it is about gates.

Ron Adner and Daniel Levinthal gave a warning in 2004: a sequence of investments is not, on its own, an option [@adner2004, p. 74]. The flexibility only exists if you can **abandon**. And abandoning is hard for a logical reason. You can prove that an initiative works. You can't prove that it never will. There is always one more month, another audience, one more adjustment. The test shows that it didn't work this way, so far [@adner2004, p. 77-78]. The way out they propose is to constrain the project on purpose, with milestones, strict deadlines and a closed scope. The price, they say, is wasting the discoveries that would turn up along the way [@adner2004, p. 81].

Rita McGrath, Walter Ferrier and Aubrey Mendelow replied in the same issue of the journal. They agree that there are forces pushing projects to go on. They disagree that everything depends on abandoning. Changing the scale, deferring and redirecting are flexibility too, and the criteria for abandoning change as people learn [@mcgrath2004, p. 89-91].

The co-operative shows where each side is right. On going back to paper, Adner and Levinthal: it is a safety criterion, it was written beforehand and it shouldn't move. On the alert at milking time, McGrath and colleagues: what Raul taught them fits neither "continue" nor "stop"; it fits changing the time of the alert. A good gate has fixed criteria **and** a place to record what nobody had foreseen.

## The gate's neighbours
| Practice | What it decides | Where it is covered |
|---|---|---|
| Wave gate | Continue, fix or stop the project | This lesson |
| Criterion for moving on in production | Raise the traffic with the service live | [aula:gateonda] |
| Canary release | Go back a version within minutes | [aula:canario] |
| Definition of done | Accept a task | [aula:dod] |
| Control of an improvement | Close an improvement project | [aula:dmaic] |
| Renegotiation | What to do when the date no longer fits | [aula:renegociar] |
| Recorded decision | Keep the reason | [aula:raid] |

# imagine
## What the stream shows and what it hides
**Where it is right.** You test the stone **before** putting your whole body on it. And the test is done with weight, not with your eyes. A small wave is that: real weight, in a place you can still come back from.

**Where it misleads.** Each stone in the stream shows at once whether it is firm. A great deal in a project only appears months later. The sensor that fails in winter passes comfortably in a summer wave. The analogy also makes it seem that the next stone is like the last one. The first six farms may be the ones closest to the road, with the best signal.

**What it hides.** In the stream, the person testing the stone is the one who would fall in. In a project, the person deciding to continue is often on the bank, and the one with a foot on the stone is Raul. An honest gate asks whoever gets wet.

# preveja
## Two passes and two misses look like a draw
Faced with the sheet, many people answer "continue with a condition". The reasoning is an average: half passed, half were missed, so settle in the middle. The co-operative's rule takes no average. It takes the most serious consequence among the misses. The difference looks like a detail and changes everything, because an average lets a good criterion pay for a bad one. Readings at 97% teach nobody how to go back to the logbook.

The part that shows the meeting proves that the most-serious rule has guarantees an average doesn't have.

## "Five out of six" sounds stronger than it is
Another prediction that fails: 5 out of 6 is 83%, so about 50 of the 60 farms will use it. The number is right for the six. For the sixty, it says little.

If the six had been drawn at random, and if each farm decided for itself, a result of 5 in 6 would be compatible, at 95% confidence, with any real use between 36% and almost 100%. The sum is this lesson's, using the exact method for proportions. Thirty-six per cent of sixty is 22 farms. Almost a hundred per cent is all of them. The gate passed, rightly, and the second wave is still full of doubt.

And they weren't drawn at random. Someone chose the six, and people tend to choose those who are willing.

## The nearer the end, the harder to stop
Intuition says that money spent is what holds people. Something else holds them as much or more: **the feeling that there is only a little to go**.

Mark Keil, Joan Mann and Arun Rai asked information systems auditors about projects they had followed. They received 579 responses. Between 30% and 40% of projects showed some degree of persistence on a path that was going badly [@keil2000, p. 631]. They tested four theories to separate the projects that persisted from those that didn't. The one that separated them best was the **completion effect**: motivation grows near the goal. It classified more than 70% of both groups correctly [@keil2000, p. 632]. The theory about money already spent was right about those that persisted and wrong about a good share of those that didn't [@keil2000, p. 654].

That explains why "90% complete" is such a dangerous sentence. It informs badly, as the syndrome showed, and it also pushes.

::: limite Who answered
The response rate was 26%. Those who replied were auditors, remembering finished projects and giving an opinion about someone else's motives. The authors themselves list this as a limitation [@keil2000, p. 653]. The study supports "persistence is common and being close to the end goes with it". It doesn't support "the completion effect causes 40% of failures".
:::

::: experimento Predict before the next gate
A week before the meeting, ask each person to write on a piece of paper what the decision will be and which result would change their mind. Keep the papers. If nobody can write the second part, you don't have a gate in the diary. You have a presentation.
:::

# rodar
## Why the most serious miss wins
The sheet's rule can be written precisely. Put the decisions in order: continue (0), condition (1), fix (2), stop (3). Each criterion $i$ has a consequence $c_i$ if it is missed. If $F$ is the set of misses, the decision is

$$ D(F) = \max_{i \in F} c_i, \qquad D(\varnothing) = 0 $$

::: teorema Three guarantees of the most-serious rule
1. The order in which the criteria are read doesn't change the decision.
2. One more miss never makes the decision milder.
3. Adding a criterion that was met never changes the decision.
:::

::: demonstracao
(1) The maximum of a set doesn't depend on the order of its elements. (2) If $F \subseteq F'$, every $c_i$ with $i \in F$ is also in $F'$, so $\max_{F'} \ge \max_{F}$. (3) A criterion that was met doesn't enter $F$, and $D$ only looks at $F$.
:::

Now compare it with a points average, very common in gate spreadsheets. Give 10 to each pass and 0 to each miss, and require an average of 7.

::: teorema The average can be bought
For any pass mark $m < 10$ and any number of misses $k$, there is a number of criteria met that takes the average above $m$.
:::

::: demonstracao
With $k$ misses and $n$ criteria met, the average is $\dfrac{10n}{n+k}$. It grows with $n$ and approaches 10. It exceeds $m$ when $n > \dfrac{mk}{10-m}$.
:::

With one miss and a pass mark of 7, three undemanding criteria are enough. If going back to the logbook was missed, someone can add "logo approved", "kick-off meeting held" and "folder created", and the project passes with 7.5. Nobody has to lie. The spreadsheet grows, and the criterion that mattered disappears in the middle.

The most-serious rule has its price. It is hard on badly written criteria. An exaggerated demand with the consequence "stop" holds everything up. That is why the good argument happens over the consequences column, before the wave.

## A good total can hide a bad tank
Before applying the rule, check that the measure can see what matters. "Out of every 100 readings, 97 arrived" is a total. Suppose five tanks delivered everything and the sixth delivered 82%. The average is $(5 \times 100 + 82)/6 = 97$. The criterion passed. The milk on the sixth farm spent almost a fifth of the time with nobody watching.

The same total also comes from six tanks losing 3% each, a mild fault spread evenly. They are two different problems, with two different repairs, and one number.

The remedy is in how the minimum is written. "95% of readings" protects the system. "95% of readings **in each tank**" protects the farm. The second sentence is stricter, and for the same wave it fails the first situation and passes the second. Always ask: does the criterion apply to the sum or to each one? When the harm falls on a person, a farm or a school, it applies to each one.

The same care applies to time. If the 3% that went missing all fell between two and four in the morning, when nobody is awake to notice, the alert failed at the hour it was most needed.

## What "4 of 6" can tell apart
The use criterion asks for 4 of the 6. What does it protect against? Suppose each farm uses the alert with the same chance, independently of the others. The program works out how often the criterion passes, for each level of real use, in a wave of 6 and in one of 18.

```python rodar
from math import comb


def passes(n, minimum, use):
    cases = range(minimum, n + 1)
    return sum(comb(n, i) * use**i * (1 - use) ** (n - i) for i in cases)


print("real use  4 of 6  12 of 18")
for use in (0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
    small, large = passes(6, 4, use), passes(18, 12, use)
    print(f"{use:.0%}       {small:4.0%}     {large:4.0%}")
```

```svg alt="Two rising curves. The curve for the wave of 6 rises slowly and reads 34% when real use is 50%. The curve for the wave of 18 rises more sharply and reads 12% at the same point" legenda="The horizontal axis is true use, which nobody knows. The vertical axis is how often the criterion passes. A perfect test would be a step. The larger wave comes closer to the step: at 50% use it lets the idea through 12% of the time, against 34% for the smaller one."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M52 32V206H384" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="46" y="128.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><path d="M52 123H380" stroke="#334155" stroke-width="1"/><text x="46" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M52 40H380" stroke="#334155" stroke-width="1"/><text x="52.0" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">20%</text><text x="132.0" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">40%</text><text x="212.0" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">60%</text><text x="292.0" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">80%</text><text x="372.0" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><path d="M52.0 203.2L60.0 202.0L68.0 200.6L76.0 198.8L84.0 196.8L92.0 194.3L100.0 191.5L108.0 188.3L116.0 184.7L124.0 180.6L132.0 176.3L140.0 171.5L148.0 166.3L156.0 160.8L164.0 155.0L172.0 148.9L180.0 142.6L188.0 136.0L196.0 129.3L204.0 122.5L212.0 115.6L220.0 108.8L228.0 102.0L236.0 95.3L244.0 88.7L252.0 82.4L260.0 76.5L268.0 70.8L276.0 65.6L284.0 60.7L292.0 56.4L300.0 52.6L308.0 49.3L316.0 46.5L324.0 44.3L332.0 42.6L340.0 41.4L348.0 40.6L356.0 40.2L364.0 40.0L372.0 40.0" fill="none" stroke="#facc15" stroke-width="4"/><path d="M52.0 206.0L60.0 206.0L68.0 206.0L76.0 205.9L84.0 205.9L92.0 205.8L100.0 205.6L108.0 205.2L116.0 204.7L124.0 203.8L132.0 202.6L140.0 200.9L148.0 198.5L156.0 195.4L164.0 191.3L172.0 186.3L180.0 180.0L188.0 172.6L196.0 164.1L204.0 154.5L212.0 143.9L220.0 132.6L228.0 120.8L236.0 108.9L244.0 97.3L252.0 86.2L260.0 76.0L268.0 67.1L276.0 59.4L284.0 53.3L292.0 48.5L300.0 45.1L308.0 42.8L316.0 41.3L324.0 40.6L332.0 40.2L340.0 40.1L348.0 40.0L356.0 40.0L364.0 40.0L372.0 40.0" fill="none" stroke="#6aaeff" stroke-width="4" stroke-dasharray="9 5"/><path d="M172 206V149" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 4"/><circle cx="172" cy="149" r="6" fill="#facc15"/><circle cx="172" cy="186" r="6" fill="#6aaeff"/><text x="162.0" y="139.6" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">34%</text><text x="184.0" y="197.7" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">12%</text><text x="178.0" y="89.80000000000001" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">4 of 6</text><text x="276.0" y="119.67999999999999" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">12 of 18</text><text x="12" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">chance the criterion passes</text><text x="218" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">real use across the 60 farms</text></svg>
```

Read the 50% line. If only half of the farms were going to use it, the 4-in-6 criterion still passes 34% of the time. A small wave lets a mediocre idea through one time in three. Now the 80% line: a good idea is held back 10% of the time. With 18 farms, both errors fall, to 12% and 5%.

That helps you choose the size of the wave for a better reason than "what the budget allows". Ask what real use would be unacceptable, and how often you accept letting it through. If 34% is too much, six farms are too few, or the minimum has to go up.

The independence assumption deserves suspicion. Neighbouring farms talk. If one gives up, the other hears about it. In that case the six count as fewer than six, and the table is optimistic.

## A small wave doesn't see the rare fault
The use criterion is about the majority. Another kind of question is about the exception: is there a fault that shows up on one farm in every ten? A wave of $n$ farms, chosen at random, has a chance of $1-(1-q)^n$ of showing at least once a fault that affects a share $q$ of them.

| The fault affects | Wave of 6 | Wave of 12 | Wave of 20 |
|---|---|---|---|
| 1 farm in 20 | 26% | 46% | 64% |
| 1 farm in 10 | 47% | 72% | 88% |
| 1 farm in 5 | 74% | 93% | 99% |

Six farms with no problems don't mean "there is no problem". If the fault affects one in ten, a wave of six comes through clean more than half the time, and the full installation meets about six cases.

The table helps to design the sequence. The first wave answers "does anyone use it?", and six are enough to hold back the worst. The second answers "what breaks?", and it needs to be larger. At the co-operative, 6, then 18, then 36 is a defensible order: each wave is larger than the last, because each looks for something rarer. The gain in information has a price that grows with it. If the second wave finds a fault, it will be in up to 24 places.

## How much is it worth waiting for the gate
Now for the money. The amounts are invented, in thousands. The co-operative thinks there is a 60% chance that the idea is good, with real use of 80%, and a 40% chance that it is bad, with use of 40%. If it is good, taking it to the other 54 farms brings in 300. If it is bad, it loses 200.

**With no gate**, it is worth continuing: $0.6 \times 300 - 0.4 \times 200 = 100$.

**With a gate**, you continue only when the first wave passes. The program tries every possible minimum, from 0 to 6.

```python rodar
from math import comb


def passes(minimum, use, n=6):
    cases = range(minimum, n + 1)
    return sum(comb(n, i) * use**i * (1 - use) ** (n - i) for i in cases)


def payoff(minimum, chance_good):
    good = chance_good * passes(minimum, 0.8) * 300
    bad = (1 - chance_good) * passes(minimum, 0.4) * 200
    return good - bad


for chance in (0.6, 0.9):
    print("chance the idea is good:", f"{chance:.0%}")
    for minimum in range(7):
        print("  minimum", minimum, "->", round(payoff(minimum, chance)))
```

At 60% confidence, the best minimum is 4 of 6, the same one the group chose, and the expected return rises from 100 to 148. **The gate is worth 48.** If waiting costs more than that, in an idle crew and delay, it is better to continue without it.

Look at the second block. Someone who is already 90% sure gains almost nothing from the wave: at best, 256 against 250. With a minimum of 4, the gate even makes the result **worse**, because it holds back good ideas more often than it prevents bad ones. The sum supports whoever says "we've done this a hundred times, it doesn't need a pilot". It also asks for something in return: 90% sure on what basis?

::: teorema A gate that changes nothing is worth zero, and no free gate is worth less
Let $V_0 = \max_a \mathbb{E}[g(a, \theta)]$ be the best expected return without looking at the data, and $V_1 = \mathbb{E}_x\big[\max_a \mathbb{E}[g(a,\theta) \mid x]\big]$ the return of someone who looks at the data $x$ and then chooses the best action $a$. Then $V_1 \ge V_0$. If the same action is best for every $x$, then $V_1 = V_0$.
:::

::: demonstracao
Let $a^{*}$ be the best action without the data. For each $x$, $\max_a \mathbb{E}[g(a,\theta)\mid x] \ge \mathbb{E}[g(a^{*},\theta)\mid x]$. Averaging over $x$, the right side becomes $\mathbb{E}[g(a^{*},\theta)] = V_0$. So $V_1 \ge V_0$. If $a^{*}$ is best for every $x$, the inequality is an equality at each $x$, and the averages coincide.
:::

The theorem seems to clash with the second block, where the gate at 4 makes the result worse. It doesn't: there, the person is **bound** to stop at 3 of 6, even when the best action would be to continue. The theorem speaks of someone who decides freely after looking. This brings the tension of the whole lesson into view. Deciding freely is better on paper. In practice, people who decide freely after seeing the result invent reasons to continue, and that is why the fixed rule exists. The price of the rule is holding back a good idea now and then.

## Trying the gate again changes the test
Suppose use came out at 3 of 6, and someone says: "let's measure again next month". It sounds fair. If nothing changed on the farms and real use is 40%, the chance of passing by luck is 18% at the first attempt. In two, 33%. In three, 45%. In four, 55%. The sums assume independent measurements.

Repeating is legitimate when something was **fixed** between measurements. The time of the alert changed, and you measure again. With no fix, the second measurement is one more ticket in the same raffle. Write on the sheet how many attempts there are and what has to change between them.

## One wave ran 50% late. How much of that is a warning?
In the challenge in the first pass, wave 1 took 6 months instead of 4. Projecting 1.5 onto the other two gives 25.5 to 36 months. Assuming it won't repeat gives 19 to 26. The two sums are extremes: the first believes the data entirely, and the second not at all.

There is a middle way with a name, **shrinkage**. Choose a weight $w$ between 0 and 1, which says how much a single wave convinces you, and use the deviation $1 + w \times 0.5$.

| How much the wave convinces you | Deviation used | Total, in months |
|---|---|---|
| Not at all ($w=0$) | 1.00 | 19 to 26 |
| Half ($w=0.5$) | 1.25 | 22.3 to 31 |
| Entirely ($w=1$) | 1.50 | 25.5 to 36 |

How do you choose $w$? By the cause. If the delay came from buying the sensors, which happens once, $w$ is close to zero. If it came from each installation taking longer than people thought, it is close to one. The gate is there to ask that question while two thirds of the project are still to come. Ranges and confidence belong to [aula:faixa] and [aula:cone].

# linhas
## The whole sheet, with the columns that were missing
The sheet in the first pass had a measure, a minimum and a consequence. To survive a difficult meeting, it needs more columns. Here is the co-operative's, complete.

| Criterion | Minimum | Who measures | By when | If missed | Attempts |
|---|---|---|---|---|---|
| Readings that arrive | 95% over 14 days | Tomé, with a copy of the log for Zilda | day 20 | Fix | 2, with a repair in between |
| Farms that use the alert | 4 of 6 reacted in the last week | Janaína, by visiting | day 22 | Stop | 1 |
| Going back to the logbook | One whole day on each farm | Each farmer | day 22 | Fix | 2 |
| Cost per tank | Published, with the working | Finance | day 25 | Condition | until day 40 |

And three loose lines at the foot:

- **Who decides:** Zilda. If she is away, the vice-chair. Tomé doesn't decide about the sensors he installed.
- **What is in none of the criteria and came up:** the alert goes off at milking time.
- **What was changed after signing:** nothing. If it changes, write what, who and why.

Compare who measures with who did the work. Use of the alert is measured by visiting, and by someone else, because it is the most serious criterion and the one most open to embellishment. The readings are measured by the person who installed them, with the log open for checking.

## Writing it first changes the result you find
Why insist on writing the criterion first, if everyone is honest? Medicine offers the clearest evidence.

Robert Kaplan and Veronica Irvin gathered the large clinical trials on cardiovascular disease funded by a public institute in the United States. Of the 30 published before 2000, 17 found a benefit on the main outcome: 57%. Of the 25 published later, 2 did: 8%. Around that date, it became compulsory to register in public, before starting, what the main outcome would be. Prior registration was what most closely accompanied the fall. Industry involvement and the use of a placebo didn't explain it [@kaplan2015].

You can't conclude that registration caused the change: the authors say it may have contributed. Other things changed over the same period, such as the usual treatment that new ones are compared with. The most uncomfortable explanation is the one that applies to the gate: when you can choose afterwards which measure counts, some measure has almost always done well. Nobody has to lie. The person looks at ten numbers, and the one that went up seems to have been the important one all along.

The sheet signed beforehand is the co-operative's prior registration. Tomé wanted to decide "when we see the result". With 97% of readings in his hand, the readings criterion would have become the main one.

## A rule you write for yourself holds little
Here research corrects an idea that the first pass left hanging. Writing the criterion first helps. Who writes it makes a difference.

William Boulding, Ruskin Morgan and Richard Staelin ran experiments with senior executives, who had to decide whether to withdraw a product that was doing badly. The tendency to persist was strong. They tested five aids [@boulding1997]:

- Improving the quality of the information helped little.
- Asking the person to commit, at launch, to a rule **they had written themselves** helped little.
- Committing to a rule **set beforehand by others** helped a good deal more.
- Bringing in **another person** to decide when it was time to stop helped a good deal more, slightly ahead of the rule.
- None of them removed the persistence completely.

For the co-operative, the reading is direct. If Tomé wrote the criteria for his own sensors alone, the sheet would have little strength. What protects it is that Janaína insisted, Zilda signed and the decision doesn't belong to whoever did the installing. A gate needs two signatures of different kinds: from the person doing the work and from the person who answers for the money or the risk.

::: limite The laboratory and life
The people came from the trade, and the situation was simulated. No team was watching, and there were no years of work behind them. The relative strength of the five aids may change in a real project. We read the abstract of the study, not the full text.
:::

## Where to place the gate on the calendar
A gate in the wrong place delays without teaching. Alberto Cividanes, in a master's thesis at MIT, studied where to place reviews in a development process, using a simulation model and a real case at a car maker. In that case, a badly placed review was identified as the reason the project was months behind [@cividanes2002, p. 110].

The reason is that some tasks go round in a loop: the design changes the cost, the cost changes the design. A review in the middle of that loop catches everything half done, fails it, and the team loses time preparing for a test it couldn't pass. The recommendation is to place the gate **after** the loop closes, with a margin before it [@cividanes2002, p. 3].

At the co-operative, measuring use of the alert in the first week would be that. The farmers would still be learning the screen. Two questions settle most cases:

1. What is still going to be redone because of what we have found out? Wait for that loop to finish.
2. What becomes expensive to undo straight afterwards? Put the gate before it.

## Planning only the next one in detail isn't leaving the rest blank
The co-operative's architecture details one wave at a time. The people paying often hear that as "we don't know what we're going to do". The way out is to show that each distance has its own kind of commitment.

| Distance | What is closed | What is open | Money |
|---|---|---|---|
| Current wave | Tasks, dates, names, gate criteria | How to solve each task | Released |
| Next wave | Goal, size, draft criteria | Which farms, in what order | Reserved, not released |
| Later waves | The question each one answers | Almost everything | A range, with the reason for its width |
| Whole project | The outcome that justifies it and what would make it stop | The final date | A maximum limit |

The last line is the reassuring one. Saying "never more than this much, and we stop if that happens" is a firmer commitment than a date nobody believes.

The British Treasury did something like this with the welfare programme that appears in the next part. After the 2013 halt, it went on funding in small instalments until the plan became realistic [@nao2014, p. 7].

## The first wave should look like the difficult ones
Whoever chooses the first six farms chooses what the wave can teach. There are three possible motives, and they pull in different directions.

| Motive | Who goes in | What you learn |
|---|---|---|
| Show that it works | Those who are willing and have a good signal | That it is possible |
| Find out what breaks | The most remote farm, the oldest, the doubter | What stands in the way of the other 54 |
| Serve first those in need | Those who lose most milk | How much it is worth |

The first row is the most common and the least informative. A documented case shows the size of the trap.

In Kenya, hiring one extra teacher on a temporary contract had improved test scores in earlier studies, run with non-governmental organisations. The government decided to take the idea nationwide. Tessa Bold and colleagues used the occasion to run an experiment inside the expansion: they drew schools at random to receive the programme from a non-governmental organisation or from the government itself. Through the organisation, scores rose by about 0.18 of a standard deviation, similar to the earlier studies. Through the government, the effect could not be told apart from zero [@bold2018, p. 4].

The idea was the same. What changed was who carried it out. Salaries were late, there were fewer monitoring visits, and expansion to 18,000 contracts provoked a reaction from the union, which a small pilot never does [@bold2018, p. 4-5]. **The pilot tested the idea. It didn't test the organisation that would have to repeat it.**

The question for the sheet is: "in this wave, are the people who install, support and pay the same ones who will do the next?". If Tomé personally installed the six sensors and a contractor will install the other 54, the first wave tested Tomé.

## Drawing the order by lot turns waves into an experiment
If everyone is going to receive it, and you can't serve everyone at once, the order can be drawn by lot. Health research has a name for this: the **stepped wedge trial**. Groups are randomly assigned to different starting times, and each one moves from the old way to the new at its own step [@hemming2018].

The gain is large. In every month there are farms with the sensor and farms without. If spoiled milk falls in both groups at the same time, it was the weather and not the sensor. Without the comparison, the co-operative would credit the project with a mild winter.

The guideline for these studies warns about the design's weakness. Measurements of the old way are, on average, earlier than those of the new. Time gets mixed up with the effect, and the analysis has to allow for it [@hemming2018].

```svg alt="A grid of four groups over five months. Group 1 gets the sensor in month 2, group 2 in month 3, group 3 in month 4 and group 4 in month 5. Month 3 is outlined" legenda="Each row is a group of farms, in an order drawn by lot. The green area comes down in steps. In the outlined month there are groups with and without the sensor at the same time: that comparison is what separates the effect of the sensor from the effect of the weather."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="90" y="73" font-size="15" fill="#e6edf3" text-anchor="end">group 1</text><rect x="104" y="52" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="160" y="52" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="186" cy="68" r="7" fill="#34d399"/><rect x="216" y="52" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="242" cy="68" r="7" fill="#34d399"/><rect x="272" y="52" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="298" cy="68" r="7" fill="#34d399"/><rect x="328" y="52" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="354" cy="68" r="7" fill="#34d399"/><text x="90" y="113" font-size="15" fill="#e6edf3" text-anchor="end">group 2</text><rect x="104" y="92" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="160" y="92" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="216" y="92" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="242" cy="108" r="7" fill="#34d399"/><rect x="272" y="92" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="298" cy="108" r="7" fill="#34d399"/><rect x="328" y="92" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="354" cy="108" r="7" fill="#34d399"/><text x="90" y="153" font-size="15" fill="#e6edf3" text-anchor="end">group 3</text><rect x="104" y="132" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="160" y="132" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="216" y="132" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="272" y="132" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="298" cy="148" r="7" fill="#34d399"/><rect x="328" y="132" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="354" cy="148" r="7" fill="#34d399"/><text x="90" y="193" font-size="15" fill="#e6edf3" text-anchor="end">group 4</text><rect x="104" y="172" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="160" y="172" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="216" y="172" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="272" y="172" width="52" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="328" y="172" width="52" height="32" rx="5" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><circle cx="354" cy="188" r="7" fill="#34d399"/><text x="130" y="40" font-size="15" fill="#a9b7c6" text-anchor="middle">mth 1</text><text x="186" y="40" font-size="15" fill="#a9b7c6" text-anchor="middle">mth 2</text><text x="242" y="40" font-size="15" fill="#a9b7c6" text-anchor="middle">mth 3</text><text x="298" y="40" font-size="15" fill="#a9b7c6" text-anchor="middle">mth 4</text><text x="354" y="40" font-size="15" fill="#a9b7c6" text-anchor="middle">mth 5</text><rect x="212" y="46" width="60" height="164" rx="8" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><rect x="30" y="228" width="16" height="16" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="54" y="241" font-size="15" fill="#a9b7c6" text-anchor="start">the old way</text><circle cx="196" cy="236" r="7" fill="#34d399"/><text x="210" y="241" font-size="15" fill="#34d399" text-anchor="start">with the sensor</text></svg>
```

Drawing lots also solves a problem of fairness. When the order is chosen, those at the back of the queue ask why. A draw is an answer you can defend. It doesn't suit cases where someone is at risk while they wait: there, those who need it most go first, and you learn less.

## A ramp with fixed dates is useful, and it isn't a gate
Brazil has a large example of entry by stages. In August 2020 the Central Bank approved the rules for Pix, the country's instant payment system, with three dates. The directory of keys would open on 5 October, in restricted operation. Pix would start on 3 November, also restricted. Full operation would come on 16 November [@bcb2020, p. 2]. In the restricted phase, transactions were real, in the live environment, with shorter hours and a smaller public than in the full phase [@bcb2020, p. 9].

It is a wave by this lesson's definition: real money, real people, limited reach. Notice the order too. The directory came a month earlier, because nothing else works without it.

Now for the part that almost always goes unnoticed. The date of full operation was set **in the same document** as the restricted one. The text we read doesn't say which result of the first would postpone the second. On paper, then, it is a ramp: the load goes up on fixed days. That doesn't prove there was no internal criterion for postponing. It shows that it wasn't there.

A ramp and a gate serve different purposes. A ramp gives you time to repair what comes up and limits each day's damage. A gate gives someone the power not to go up. When a whole country is waiting for a date, a ramp may be the right choice. Don't call one by the other's name, though, because people who hear "there will be a gate" believe that a "no" is possible.

## "Continue with a condition" needs four parts
The exit most used in meetings is also the most dangerous. NASA speaks of outstanding items that should be cleared within an agreed time [@nasa2024]. A condition without that is a "yes" dressed as caution. Write four things:

1. **What is missing**, as a milestone: "cost per tank published".
2. **Who delivers it**, by name.
3. **By when.**
4. **What happens on its own if it expires.** For example: "on day 40, installation of new sensors stops, with no meeting needed".

The fourth part is the one almost nobody writes. Without it, on day 40 someone needs the courage to interrupt work in progress. With it, the person who needs courage is the one who wants to go on. The part about what goes wrong has the best-known case of a condition waived six times in a row.

And set a ceiling: with two conditions open at once, the decision becomes "fix". The number is this lesson's proposal. Conditions pile up in silence.

## When a milestone pays, it will be met
Contracts often tie payment to milestones. The idea is a good one, because money only goes out when something exists. It also changes what the milestone measures. "Sensors delivered", with a payment attached, produces boxes of sensors in the shed. The milestone was met, the invoice was paid, and no milk was watched over.

The reasoning belongs to this lesson and follows from the "who measures" column. Whoever is paid by the milestone will look for the shortest route to it, and that isn't bad faith: it is what the contract asked for. Three defences:

- **Pay for use, not for delivery.** "Six tanks with readings for 14 days" is harder to shortcut than "six sensors installed".
- **Keep part of it until after the gate.** If the wave's whole value goes out before the decision, the supplier has no reason to help with the fix.
- **Pay for the "no" as well.** A fixed sum for testing the way back and reporting what failed makes bad news as well paid as good. The part about what goes wrong shows what it costs not to.

The last defence is the strangest to a purchasing department and the cheapest of the three. Explain it with the sum: finding out on 6 farms that the way back doesn't work costs far less than finding out on 60.

## Stopping has a sum of its own
The rule "ignore what you have already spent" is true and incomplete. Stopping costs money, and the list of what to add up exists in law.

Brazil's public procurement law deals with what to do when an irregularity is found in a public contract. Before suspending or annulling it, the authority has to weigh the public interest, and article 147 lists eleven aspects [@lei14133]. Translated for a gate sheet, the ones that serve any project are:

- what is lost by delaying the benefit;
- social, environmental and safety risks of the delay;
- how much of what has been done will deteriorate;
- what it costs to look after what stands idle;
- what it costs to dismantle and, later, to come back;
- how far the work has got, physically and financially;
- jobs that are lost;
- what it costs to contract again;
- what the idle money would fail to earn.

Read the second item with the co-operative in mind. If six farms have already thrown away the logbook, stopping the project without helping them go back leaves the milk with no control at all. The decision to stop includes the way back.

Notice what is **not** on the list: "how much has already been spent" as a reason to go on. The stage the work has reached is there, because it says how much is left and how much would be lost. Regret isn't.

::: exemplo The sum for the co-operative's other project, redone
There were 40 thousand still to spend to receive 25 thousand. Balance of continuing: −15. The other column is missing. Suppose a penalty of 6 thousand and 3 thousand for dismantling. Balance of stopping: −9. Stopping is still better, by 6 thousand and not by 15. If the penalty were 20 thousand, stopping would cost 23, and **continuing** would become the lesser evil. The numbers are invented. The right comparison is between two columns, and never between one column and zero.
:::

```svg alt="Two columns. On top, across both, the 90 already spent. Under continue: spend 40 and receive 25, balance minus 15. Under stop: a penalty of 6 and dismantling for 3, balance minus 9" legenda="The dashed band is the past: it covers both columns, so it doesn't help you choose. What decides is the difference between the two balances at the bottom. Comparing −15 with zero exaggerates the advantage of stopping."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="110" y="26" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">continue</text><text x="292" y="26" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">stop</text><rect x="24" y="40" width="352" height="42" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="66" font-size="15" fill="#a9b7c6" text-anchor="middle">already spent: 90, same in both</text><rect x="24" y="94" width="168" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="108" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">spend 40 more</text><rect x="24" y="134" width="168" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="108" y="155" font-size="15" fill="#e6edf3" text-anchor="middle">receive 25</text><rect x="208" y="94" width="168" height="32" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="292" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">pay a penalty of 6</text><rect x="208" y="134" width="168" height="32" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="292" y="155" font-size="15" fill="#e6edf3" text-anchor="middle">dismantle for 3</text><path d="M200 90V214" stroke="#94a3b8" stroke-width="2"/><text x="108" y="204" font-size="20" fill="#6aaeff" text-anchor="middle" font-weight="700">−15</text><text x="292" y="204" font-size="20" fill="#f472b6" text-anchor="middle" font-weight="700">−9</text><text x="200" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">in thousands; compare one column with the other</text></svg>
```

That is why the best time to deal with the cost of stopping is before you sign. Ask for payment by wave, a penalty that shrinks with each accepted delivery, and ownership of the data and equipment if you leave. The wording is for a lawyer.

## Stopping well is a job with a beginning and an end
When the decision is to stop, the custom is haste: nobody wants to be in the room. A badly done stop costs twice, because it leaves the service half finished and makes the next group repeat the mistake. Five items, which are this lesson's proposal:

1. **Go back first.** Before anything is switched off, the old way is working again, and someone has checked.
2. **Give the reason by the criterion.** "We stopped because 2 of 6 were using it, and the minimum was 4." The sentence protects those who did the work, because the criterion came before the result.
3. **Keep what was learned on one page.** What was true about the farms and still is, with or without the project. The alert at milking time holds for any future device.
4. **Return people to a job.** A team that doesn't know where it will go after the stop defends the project to the end, and with good reason.
5. **Say what would reopen it.** "If all 60 farms get a mobile signal, it is worth another look." Without that, stopping sounds like never.

The fourth item is the one most forgotten by those who decide from a distance. A good deal of the persistence the studies describe is people protecting their own place. Taking that fear off the table before the gate is worth more than any speech about courage.

## Forty-five minutes, in this order
A script for a gate meeting. The timings are this lesson's suggestion.

1. **Silent reading (8 min).** The sheet with the measurements, and no presentation.
2. **Checking (7 min).** Someone who didn't do the work says, criterion by criterion: passed, missed, don't know. "Don't know" counts as missed.
3. **The rule applied (2 min).** The decision the sheet requires is read aloud.
4. **Whoever uses it speaks (8 min).** Raul, before any manager.
5. **What came up outside the sheet (8 min).** Nothing here changes today's decision. It changes the next sheet.
6. **An exception, if anyone wants one (7 min).** Whoever asks to go against the rule gives the reason, and whoever decides signs underneath.
7. **Next sheet (5 min).** Criteria for the following wave, while nobody has a result to defend.

Step 6 matters. Forbidding exceptions makes people hide data. Requiring a signature leaves the exception possible and costly.

# quebre
## Money already spent weighs on people, and it isn't always foolish
"We have spent too much to stop" convinced the co-operative. Is the effect real, or is it business school folklore?

Stefan Roth, Thomas Robbert and Lennart Straus pooled 98 measures of the effect in a meta-analysis. It shows up clearly, and its size depends on the kind of decision. They also found that older people fall for it less than younger ones [@roth2014]. In Brazil, Nelson Monteiro repeated at the Federal University of Minas Gerais an experiment carried out earlier in three countries, about projects that receive bad news. Comparing with Singapore, the Netherlands and Finland, he found similar relationships, and a country's culture didn't seem to change the effect of past spending on how risk is perceived [@monteiro2014].

Now the other side. Preston McAfee, Hugo Mialon and Sue Mialon argue that taking past spending into account can be rational. It carries information, it affects the reputation of someone who always gives up, and it changes the money and time that are left [@mcafee2010].

All three arguments are valid at a gate, as long as they appear under their own names:

- **Information.** "We spent 90 and learned that the hard part is done" is a good reason. The reason is the hard part, and the 90 is what it cost.
- **Reputation.** "If we give up, the farmers won't trust the next project" goes in the column for the cost of stopping.
- **Budget.** "We spent 90, 40 is left" goes into what is still to come.

In the right sum, then, the past appears **through what it changed in the future**. The sentence in the minutes is still wrong, because it used the 90 as a reason without saying what it changed.

## The gate process itself can push things forward
It would be comforting to believe that having gates is enough. Ronald Klingebiel and Peter Esser examined Sony Ericsson, which made mobile phones and had a gate process designed to commit little money at the start. They observed three things, and found them again in a second company [@klingebiel2020]:

1. **At the start, nothing can be disproved.** There is so much uncertainty that no data brings the plan down. Everything passes.
2. **At the end, nobody wants to know.** When the information that would bring the plan down finally exists, attention has already turned to finishing, and the plan isn't updated.
3. **When the plan gets worse on paper, the organisation pays more attention, and stopping becomes less likely.**

It is an uncomfortable picture. The early gate can't stop, and the late gate doesn't want to.

```svg alt="Two curves that cross in the middle. What is known rises from start to end; willingness to stop falls. A band at the crossing marks the gate's window" legenda="At the start, nobody knows enough to stop. At the end they do, and nobody wants to any more. The useful gate sits in the middle, where there is still willingness and already some information. Small waves pull the blue curve to the left."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M40 28V196H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M44 186C130 180 190 120 250 74S340 44 380 42" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M44 46C140 50 210 84 260 130S340 182 380 186" fill="none" stroke="#f472b6" stroke-width="4" stroke-dasharray="10 5"/><rect x="196" y="34" width="60" height="158" rx="8" fill="#facc15" opacity=".14"/><rect x="196" y="34" width="60" height="158" rx="8" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="382" y="68" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">what is known</text><text x="52" y="108" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">willingness to stop</text><text x="226" y="216" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">the gate's window</text><text x="44" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">start</text><text x="382" y="216" font-size="15" fill="#a9b7c6" text-anchor="end">end</text><text x="200" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">illustrative drawing, with no measured data</text></svg>
```

The co-operative escaped the first problem because it wrote criteria that a wave of 6 farms was able to disprove. "The sensor market will grow" would not be disproved by any wave.

Rajesh Sethi and Zafar Iqbal found another kind of harm. Gate criteria applied with great rigour make the project inflexible. Inflexibility makes the team learn less, and that harms the **most novel** products, above all when technology is changing fast [@sethi2008]. The rigour that protects the installation of the sixtieth sensor gets in the way of inventing the first.

The rule that reconciles the two studies is this lesson's inference: **rigour on safety and use, freedom along the way**. The criterion says what has to be true. It doesn't say how to get there.

## Rewarding only success makes bad news disappear
Gates depend on someone telling what they saw. Duncan Simester and Juanjuan Zhang, from MIT, show why that person may keep quiet without being dishonest by nature. The company rewards success so that the team makes an effort. The reward makes whoever leads carry on while there is any chance at all. For the person to give warning that it is going badly, the company would have to reward the warning too, and that weakens the first reward [@simester2010]. Their interviews show four ways for bad news to disappear: withholding it, distorting it, discrediting whoever measured, or **not measuring** [@simester2010, p. 2].

A small model, made for this lesson, shows the size of the problem.

::: exemplo What it costs to hear the truth
Making an effort costs the leader 10. With effort, the project turns out good with a chance of 1/2 and, if good, succeeds. If it turns out bad, it still succeeds by luck with a chance of 0.2. The bonus for success is $B$.

**If everyone can see when the project is bad**, the company stops it unaided. For the effort to be worthwhile, $\tfrac12 B \ge 10$, so $B = 20$. Expected payment: 10.

**If only the leader can see**, they only give warning if they receive $K \ge 0.2B$ for it. And they only make the effort if $\tfrac12 B + \tfrac12 K - 10 \ge K$. With $K = 0.2B$, that gives $0.4B \ge 10$, so $B = 25$ and $K = 5$. Expected payment: $12.5 + 2.5 = 15$.

The difference, 5, is the price of bad news held by one person alone. A measurement everyone can see, taken by someone else, is worth up to 5.
:::

That gives an economic reason for the "who measures" column. More importantly, it shows that silence can be manufactured by the reward, and not by a flaw of character. If Tomé is only praised when the second wave starts on time, the co-operative is paying not to know about the way back to paper.

## The green that everybody knew was red
The dashboard of a phone company, fictional, shows 14 milestones for its mast replacement: 13 green and 1 amber. One of the greens is "test migration complete". The criterion, written in January, asked for 5,000 lines moved. The number moved is 300, which is 6%.

Solange leads the project and painted it green. The whole team knows. The supplier knows. In the kitchen, the milestone has a nickname.

### Why she doesn't paint it red
The last person to do so was Dagoberto, on another project. He got an extra report every week, a meeting with audit on Fridays and six fewer hours to mend what he had warned about. His red went away in two months; the reputation stayed. The quarterly bonus of Solange's team depends on milestones. And she believes, in good faith, that in three weeks the 5,000 lines will have moved and nobody will have been hurt.

Péricles, from audit, sees something else. Over the past year he watched three greens turn red on the eve. Each time, he was the one who had to explain. So he asks for more evidence, and earlier. Solange reads the requests as distrust and answers with less detail. Péricles reads the lack of detail as a sign that there is something there.

Mark Keil and colleagues described this spin with almost the same pieces. They studied nine technology projects in the agencies of one American state, with 118 interviews. In some of them, the team found the scrutiny unfair and began to report defensively. The auditors saw deceit or incompetence in that, and pressed harder. The authors speak of a cycle of distrust that feeds itself [@keil2014]. And a survey of 561 project managers linked rosy reporting to the power of the person receiving it and to how far that person is trusted [@iacovou2009]. I read the abstracts. These are interviews and questionnaires: they describe the pattern and don't prove the cause in each case.

One consequence can be drawn. Telling Solange to be brave treats half of the cycle. The other half is **what happens the day after a red**.

### Tuesday, two days before the dashboard
Solange thinks of three ways out. Changing the criterion to "300 lines" would make the green true, and would be the worst of them: it erases the question the milestone was asking. Painting it alone, in the meeting, is honest and repeats Dagoberto's story. The third begins with a phone call to the person she avoids.

"Péricles, on Thursday I'm changing a green to red. It is 300 lines out of 5,000. I want to tell you first. And I want to propose something: that a red comes with 48 hours for me to bring the plan, before any new report. Would you agree to test it on mine?"

He goes quiet. Then he says what he had never said: "If I knew before the eve, I wouldn't even ask half the questions".

The two of them take one line of rule and one of fact to Vicente, the vice-president.

| Colour | Means | What happens the next day |
|---|---|---|
| Green | The written criterion was met, and someone from outside checked | Nothing |
| Red | The criterion was not met | Within 48 hours, the owner brings cause, request and new date; only then is closer follow-up decided |
| Criterion changed | The milestone is asking a different question | Whoever authorised it signs, and the dashboard shows both versions |

**The price of the choice.** Vicente learnt of the delay three weeks before the board met, and had to report it. The team lost the quarter's bonus, and two people didn't hide their irritation with Solange. The 48-hour rule was tested by two more projects. In one of them, the time went into inventing a better excuse, and Péricles tightened his grip there again.

::: exercicio Paint the milestone and write the next day
Your project has a green milestone that wouldn't survive a check. Write: the fact, with the criterion and the number; the message to whoever will be surprised, in up to four sentences; and what you ask for in the next 48 hours. Then say why you didn't change the criterion.
:::
::: solucao
Fact: "the criterion asked for 40 shops with a recorded sale; there are 9". Message: "On Thursday the shops milestone turns red. It is 9 of 40, for lack of training. I'm telling you today so that you can adjust what you will say to the board. I'll bring cause and a new date by noon on Friday". Request: two days without a new report, and one person from training. The criterion stays because it was written before the result; changing it now would hide that 31 shops aren't selling.

**Marking, from 0 to 5.** Criterion and number in the same sentence (1). Warns in advance the person who would be exposed (1). Asks for something concrete and short (1). Brings a date for the plan, without promising the result (1). Defends the criterion, or changes it with a signature and both versions in view (1).
:::

**One step up.** A principal asks how long it has been since a red appeared, and what happened to whoever painted the last one. A director, or a vice-president, finds the answer in his own diary. Vicente called Dagoberto to his office on a bad-tempered day, and has received green dashboards ever since. He told nobody to lie. He showed the price, and people did the sum.

## The milestone was met, and more people died
A gate's worst fault is measuring the wrong thing perfectly. Medicine has the example nobody forgets.

After a heart attack, irregular beats are linked to sudden death. There were drugs that got rid of them. The reasoning seemed complete: if the drug removes the arrhythmia, it prevents the death. A large American trial set out to check. It only took in people for whom the drug **had already worked**, that is, whose arrhythmia went away. The intermediate milestone was met in 100% of them. Half received the drug and half a placebo.

Use of two of the drugs was halted because of excess deaths. On average ten months after entry, 63 of the 755 people on the drug had died, and 26 of the 743 on placebo [@echt1991]. That is 8.3% against 3.5%. The arrhythmia vanished from the test, and people died at more than twice the rate.

The case teaches two things to anyone writing a sheet:

- **A reading that arrives is the arrhythmia. Milk that doesn't spoil is the life.** The 97% of readings is an intermediate milestone. At some gate, the co-operative has to measure the milk that was lost.
- **The study had someone who could stop it.** The harm was found because there was a comparison, a count of deaths and the power to interrupt. Without the placebo group, each death would have looked like one more heart attack.

The question that reveals the fault is: "if this criterion passes and the project is a failure, how will that have happened?". If the answer comes within ten seconds, the criterion is too intermediate.

## A condition waived six times in a row
On 28 January 1986, the space shuttle Challenger was destroyed 73 seconds after launch [@rogers1986c]. The seven people on board died. The presidential commission that investigated described the failure of a rocket's sealing rings, and it also described a gate.

In July 1985, after a flight came back with a worn secondary ring, the programme imposed a **launch constraint**. By the internal definition, the problem prevented further flights until it was resolved or until there was sufficient reason to fly. The management of the booster rockets waived the constraint for every flight that followed [@rogers1986b]. There were six consecutive waivers before the accident. The two highest levels of decision knew nothing of the constraint, the reason for it or the waivers [@rogers1986a].

The commission looked for the constraint in the papers of the readiness meetings. It found no mention of it or of the waivers. The physicist Richard Feynman, one of its members, compared the process to Russian roulette: it flies, nothing happens, and people conclude that the risk is lower than they thought, so the standard can come down a little [@rogers1986b].

The evening before, engineers at the company that made the rockets opposed the launch because of the cold. One of them said that the meeting had reversed the usual question: instead of proving that it was safe to fly, they had to prove, beyond a shadow of a doubt, that it was **not** [@rogers1986a].

The parallel with a dairy co-operative has an obvious limit in its gravity. The mechanism is the same, and it appears in any list of outstanding items:

| What happened | What the sheet needs |
|---|---|
| The waiver belonged to one office alone | An exception signed by someone above whoever asks |
| Those who decided last didn't know | Every open condition appears at the next gate, on the first line |
| Each flight without an accident became proof | "It has worked so far" doesn't close a condition; only the repair does |
| The burden was reversed | The question in writing: "what proves that we can continue?" |

## A programme that was warned several times
Universal Credit brought six British welfare benefits into one. The original plan was to reach the whole country in October 2013. The national audit office told the story in September 2013, and it is useful because there **were** external reviews, and they saw the problem.

The department could not explain to the auditors how the date had been chosen [@nao2013, p. 7]. It was warned repeatedly that a detailed design of how the service would work was missing [@nao2013, p. 8]. In 2012, it failed to carry out in full two thirds of the recommendations made by internal audit and the major projects authority [@nao2013, p. 9]. The reviews found a team closed off like a fortress and a culture of reporting only good news [@nao2013, p. 8].

In early 2013, the major projects authority brought about a 13-week halt to redo the plan [@nao2013, p. 6]. By April, 425 million pounds had gone out. In May, the department identified 34 million of new systems that would be of no use, 17% of those assets [@nao2013, p. 5, 7]. The forecast had been for 184,000 people on the service by April 2014 [@nao2013, p. 4]. In October 2014, there were 17,850 [@nao2014, p. 4].

Three observations for anyone setting up a gate:

- **A review with no consequence is reading matter.** The 2012 reviews pointed to what the 2013 one pointed to. The difference, in this lesson's reading, was that the last one led to a halt.
- **The date came before the evidence.** If you don't know where the date came from, no measurement can disprove it.
- **A small wave can mislead too.** The pilot, opened in April 2013, handled only the simplest claims, with limited systems and manual work behind them [@nao2013, p. 6]. A thousand claims like that say little about families with children and rent.

After the halt, the programme went on with a longer plan, and the next audit saw progress along with risk [@nao2014, p. 5-8]. Stopping to redo it was not the end. The reports come from a body independent of the government. The team's own version appears in them at second hand.

## In Brazil, stopping often happens without anyone deciding
The fear of stopping has a quieter sibling: stopping without a gate.

Brazil's Federal Court of Accounts counted 38,412 contracts for public works with federal money in 2018. Of those, 14,403 were stalled, or 37.5%, with a planned value of 144 billion reais [@tcu2019, p. 8]. About 10 billion had already been spent on them. Of the 2,914 stalled works in the main federal programme of the time, six had been flagged for stopping by the court itself. The most common reasons were technical, 47%, and abandonment by the contractor, 23%. The three main causes the court identified were an inadequate basic design, the missing share of money from the state or municipality, and difficulty in managing the funds [@tcu2019b].

Think of this as gates. An inadequate basic design is a first gate that let something through. The missing share of money is a criterion nobody checked before starting. The court points out that a stalled project consumes what was invested, wears away and deprives people of the service [@tcu2019, p. 15, 17]. Nobody chose that result. It happened because **there was no decision to stop with a plan**, only money that ran out.

The number is per contract, and one project may have several. The definition of "stalled" varied between the databases [@tcu2019, p. 5]. The exact size is open to argument. The pattern isn't.

## When everything is a pilot, nobody stops and nobody grows
There is a way of dodging the gate that looks like prudence: running another pilot. In digital health the habit earned the nickname pilotitis.

Fei Huang, Sean Blaschke and Henry Lucas tell how Uganda went as far as suspending new mobile health projects in 2012. The government began to require that future initiatives talk to existing systems, be able to sustain themselves and follow the country's data rules. The authors note that the success of pilots was described in technical terms, with little about people's health, and with costs understated [@huang2017].

What escapes pilotitis, in their account, is what is born with a route to full size. A message-based reporting system was approved during the suspension and reached all 112 of the country's districts in about a year [@huang2017]. One of the authors worked for the agency that supported that system, and the story deserves to be read with that in mind.

The people who take part still need a word. The six farms changed their routine, opened their doors and taught what they knew. If the project stops, they are left with a silent device on the wall and no logbook. A gate that is able to stop owes this to those who went in first. Before the wave, put a line on the sheet called **"if we stop, the first ones receive"**: the logbook back with a month's help, the device removed, their data handed over, a visit to tell them what was learned. The line is this lesson's proposal. It costs little and changes who agrees to be first next time.

::: debate A rigid gate or a gate that learns?
**For the rigid one.** People who decide after seeing invent reasons. A rule set by others and a new person in the decision were what helped most in Boulding's experiment. The signed sheet protects whoever brings bad news.

**For the one that learns.** A fixed criterion punishes the new idea and throws away what nobody foresaw. Sethi and Iqbal measured that harm. McGrath and colleagues remind us that redirecting is a good way out too.

**Where each side is right.** Rigid when a mistake hurts someone, when it is repeated many times, or when whoever decides is whoever did the work. Open when you are inventing and mistakes are cheap. If in doubt, use both on the same sheet: fixed criteria for safety and use, and a line for what came up, which only counts for the next wave.
:::

# agora
## Exercises, from the milestone to the best rule

::: exercicio 1. Milestone or opinion?
Say which sentences are milestones and rewrite the others: (a) "The website is nearly ready." (b) "Twelve people using a screen reader completed enrolment without help by 10 May." (c) "The team is confident." (d) "The data has been migrated." (e) "The backup was restored on another machine, and the totals matched."
:::

::: solucao
(b) and (e) are milestones: an outsider can check them, and the answer is yes or no.

(a) "The five enrolment screens are published at the test address." (c) There is no milestone hidden here. Ask what would raise or lower the confidence, and measure that. (d) It looks like a fact and leaves the door open: how many records, checked by whom? "The count and the sum of the balances are the same in both systems, checked by accounts."

Notice that (e) is the technical sibling of going back to the logbook. Having a copy isn't the milestone. Being able to go back is.
:::

::: exercicio 2. The average against the most serious
A gate has five criteria. Four passed. The one missed is "no patient data exposed", with the consequence "stop". The spreadsheet gives 10 to a pass and 0 to a miss, with a pass mark of 7. What does each rule decide? How many undemanding criteria would it take to pass with two misses?
:::

::: solucao
The average is $40/5 = 8$, above 7: the spreadsheet says to continue, with patient data exposed. The most-serious rule says to stop.

With two misses, you need $n > \dfrac{7 \times 2}{10-7} = 4.67$. Five criteria met give $50/7 \approx 7.14$, and it passes. If your organisation insists on a spreadsheet with an average, ask for a column of knock-out criteria. It is the most-serious rule under another name.
:::

::: exercicio 3. The wave of four
A school tests an app in 4 classes and requires 3 of them to use it. If half of the classes across the network were going to use it, how often would the criterion pass? Compare with 4 of 6.
:::

::: solucao
Passing means having 3 or 4 classes. With a chance of 1/2 each, there are $\binom43 + \binom44 = 5$ cases in 16, or 31%. The 4 of 6 passes in $15+6+1 = 22$ cases in 64, or 34%.

They are almost the same. Requiring 75% in four classes protects as much as requiring 67% in six. What both lacked was size: neither holds the mediocre idea back more than 70% of the time. The cheap way out is another measure, not another class: observing **how** they use it tends to teach more than counting how many do.
:::

::: exercicio 4. Compare the two columns
200 thousand has already been spent. 80 is still to go. If it is finished, the expected return is 60. Stopping costs a penalty of 15 and 10 to go back to the old way. What is the decision? And if, on stopping, 30 thousand of equipment can be resold?
:::

::: solucao
Continuing: $60 - 80 = -20$. Stopping: $-15 - 10 = -25$. Continuing loses less, by 5 thousand, although the project is bad in both columns. Anyone comparing continuing with zero chooses to stop and loses 5 thousand more.

With the resale, stopping is worth $-25 + 30 = +5$. Now stopping is better, by 25 thousand.

The 200 didn't go in anywhere. A difference of 5 thousand is smaller than the error in any estimate, and the mature answer to the first question is: "the two are nearly level; what would make one of them change?".
:::

::: exercicio 5. The maximum price of waiting
An idea has a 50% chance of bringing in 100 and a 50% chance of losing 80. A test reveals for certain which it is, and costs 25. Is it worth it? And if the test is right 80% of the time, in both cases?
:::

::: solucao
Without the test: $0.5 \times 100 - 0.5 \times 80 = 10$, so continuing is worthwhile. With the perfect test, you continue only in the good case: $0.5 \times 100 = 50$. The value is $50 - 10 = 40$, more than 25. It is worth it.

At 80% accuracy, continuing when the test says "good": $0.5 \times 0.8 \times 100 - 0.5 \times 0.2 \times 80 = 40 - 8 = 32$. The value falls to 22, less than 25. It isn't worth it.

A test that is wrong one time in five lost almost half its value. Before enlarging the wave, see whether you can measure better.
:::

::: exercicio 6. Why a minimum is the right shape for the rule (a proof)
In the co-operative's sum, show that the best rule for deciding between continuing and not continuing always has the form "continue if at least $k$ farms use it", and find $k$ for confidence levels of 60% and 90%.
:::

::: solucao
With $x$ farms using it, the ratio between the chance of seeing $x$ if the idea is good and if it is bad is

$$ \Lambda(x) = \frac{0.8^{x}\,0.2^{6-x}}{0.4^{x}\,0.6^{6-x}} = 2^{x}\left(\tfrac13\right)^{6-x} $$

Continuing pays when $\pi\,\Lambda(x) \times 300 > (1-\pi) \times 200$, where $\pi$ is the initial confidence. That is, when $\Lambda(x) > \dfrac{2}{3}\cdot\dfrac{1-\pi}{\pi}$.

The function $\Lambda$ grows with $x$: each extra farm multiplies by 2 and removes a division by 3, so it multiplies by 6. So, if continuing pays at $x$, it pays at $x+1$. The set of results in which you continue is "from $k$ upwards".

For $\pi = 0.6$, the cut-off is $0.444$. $\Lambda(3) = 8/27 \approx 0.30$ and $\Lambda(4) = 16/9 \approx 1.78$. So $k = 4$. For $\pi = 0.9$, the cut-off is $0.074$. $\Lambda(2) = 4/81 \approx 0.049$ and $\Lambda(3) \approx 0.30$. So $k = 3$. Both match what the program found by trying.
:::

## A qualifying case: school meals in forty schools
::: exercicio 7. The gate for the second wave
A fictional city council is introducing a stock system for school meals in 40 schools. The first wave had 5, all volunteers. The sheet was written by the supplier and signed by the head of education. Invented data:

- **Criteria.** System stock equal to shelf stock for 90% of items (it was 92%; if missed, fix). Kitchen staff recording every day in 4 of the 5 schools (it was 4; if missed, stop). Return to the spreadsheet tested in all 5 (tested in 2; if missed, "continue with a condition"). No day without a meal because of the system (there was one day with a changed menu; if missed, stop).
- **Who measured.** The supplier itself.
- **Money, in thousands.** Spent: 260. Still to spend: 300. If it is used, it saves 90 a year for 5 years. Stopping: a penalty of 120 and 15 to go back to spreadsheets. Fixing for two months: 20.
- **Pressure.** The head of education announced on the radio that all 40 schools will be ready in August. The supplier says it is "95% complete".
- **A letter.** Dona Célia, a school cook, wrote that recording takes 40 minutes after her shift, unpaid, and that in the school that doesn't record, the manager told colleagues "not to make trouble".

You advise the head of education. Write the recommendation on one page: the decision by the sheet, what is wrong with the sheet, the sum, what to do about the announcement and the letter, and the criteria for the next gate.
:::

::: solucao A defensible answer, with comments
**By the sheet.** The day with the changed menu is the key. The meal was served, so the criterion, read to the letter, passed: there was no day **without** a meal. The untested return asks for a condition. The sheet says to continue with a condition.

**What is wrong with the sheet.** The seller wrote it, measured it and chose the mild consequence for the gravest miss. If the system goes down on a Monday, children without food are not a matter for a condition. The five schools were volunteers. And the daily recording, which barely passed, depends on unpaid work. The measurement says "they use it". The letter says "for now".

**The sum.** Continuing yields $450p - 300$, where $p$ is the chance that use is kept up. Stopping costs $-135$. Continuing beats stopping when $p > 165/450 \approx 37\%$. Continuing only has a positive balance with $p > 67\%$. Between 37% and 67%, the project loses money, and stopping loses more. The 260 already spent stays out. The sum doesn't discount for time; with discounting, both limits go up. Fixing costs 20 and can change $p$ and reveal how large it is. It is the best use of the money.

**Recommendation.** Fix for two months, and open no new schools. Test the return in all five, one whole day each. Bring the recording inside the shift, and time it. For the second wave choose five schools that are **not** volunteers, one of them without a stable internet connection.

**The letter.** Protect the person who wrote it: the report speaks of "accounts of work outside the shift in more than one school", with no name or school. The unpaid work goes to whoever handles staff matters today, because it is a problem even if the project stops. The school that doesn't record may be the most honest of the five.

**The announcement.** Correct it in public, soon and with a number: "five schools tested, ten by August, and the others when nobody is at risk of going without a meal". A date that changes in May costs less than one that fails in August.

**Next sheet.** The school nutrition team measures. Return tested: if missed, stop. Recording within the shift in 10 minutes at most: if missed, fix. Menu changed because of the system: zero; one case, fix; two, stop. An open condition appears on the first line of the next gate.

**Another answer also stands.** Stop now, if the council can't take the measuring away from the supplier or if the contract forbids changing the criteria. It costs 135 and avoids committing 300 to something nobody independent has measured. It is preferable when the contract removes the gate's power, which is the third limit named in the decision in the first pass.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Reading the sheet | "Passed" or "failed" | Applies the rule and sees the condition | Notices the ambiguous criterion and the consequence that is too mild |
| Sum | Uses the 260 | Compares continuing with zero | Compares with stopping and shows both limits of $p$ |
| Evidence | Accepts the numbers | Notices the volunteers | Links who wrote, who measured and who gains |
| People | Ignores the letter | Mentions the letter | Protects its author and handles the unpaid work separately |
| Way out | "Monitor" | Fix with a deadline | Gives the next sheet and says when stopping would be better |

## A small study that fits in one term
**Question.** In public digital projects, how often does a phase assessment end in anything other than "continue"?

**Why it matters.** If it almost never does, either the projects are excellent or the gates have no teeth. The two cases call for opposite things.

**Method.** A documentary study. Gather assessments published by a government, such as the British service assessment reports. Code the decision, the criteria that were missed and, a year later, whether the service exists. Two people code separately, and their agreement is reported.

**Analysis.** The proportion of each decision, with an interval. Compare those told to redo with those told to continue: are they still live? Did they change what was missing?

**Threats to validity.** Projects that give up before the assessment don't appear, and they may be the best examples of a gate that worked. Criteria change over the years. Those told to redo were worse from the start, so the comparison doesn't show an effect of the gate.

**Ethics.** The reports are public. Even so, don't expose people by name.

# lembrar
## What is firm and what is a bet
**Proved, within the assumptions.** The most-serious rule doesn't depend on order and can't be bought with undemanding criteria. A gate that changes no decision is worth zero. Four of six lets a mediocre idea through one time in three.

**Measured, elsewhere.** People who start down a path tend to persist with it, in the laboratory and in auditors' accounts. A rule the person writes for themselves holds little. Pilots that worked with one organisation came to nothing with another.

**A reasonable bet.** That the fuller sheet improves decisions in an ordinary team. That a ceiling of two conditions is a good one. That drawing the order of waves by lot is acceptable to those who wait. They are this lesson's proposals, and each can be tested.

## What is still argued about
**Whether gates help innovation or smother it.** Cooper defends the method and puts the problems down to misuse [@cooper2008]. Sethi and Iqbal found the harm in the rigour itself [@sethi2008]. Klingebiel and Esser see persistence growing inside the process [@klingebiel2020]. All three study product companies. For internal systems, like those of the co-operative or a bank, we did not find in this search a direct comparison between projects with and without gates.

**How much is psychology and how much is the reward.** One line of work explains persistence by the mind of whoever decides. Simester and Zhang show that it appears even with rational people, if the reward is badly designed [@simester2010]. The practical consequence differs. In the first case, you change who decides. In the second, the new person will do the same, because the reward is the same.

**Who has the right to stop.** Almost all the research looks at whoever pays. Whoever uses it can stop on their own, like Raul, and that usually gets recorded as "low take-up". A sheet that gives users a criterion with the consequence "stop" recognises that power.

## Three open questions and how to investigate each
::: aberto Does an outsider in the decision work in real projects?
**Why it is open:** in the experiment it was the strongest aid, and none removed the persistence [@boulding1997].
**Method:** in a portfolio with many projects, draw by lot which gates will have an outsider with a vote.
**Data:** decisions taken, written reasons and the result a year later.
**Threat:** the outsider may depend on the same information from whoever defends the project.
**What would change the conclusion:** if the decisions are the same, the problem lies in the information, and the "who measures" column matters more than "who decides".
:::

::: aberto How large should the first wave be?
**Why it is open:** this lesson's sum assumes independent farms chosen at random. The guideline on stepped wedge roll-outs deals with how to randomise and report, and not with the cost of being wrong [@hemming2018].
**Method:** gather past roll-outs and simulate what waves of different sizes would have shown.
**Data:** use per unit and the date each fault was found.
**Threat:** there is only a record of faults someone reported.
**What would change the conclusion:** if costly faults almost always appear in the first units, small waves are enough in most cases.
:::

::: aberto Are conditions really met?
**Why it is open:** the British case shows two thirds of recommendations not carried out in full within a year [@nao2013, p. 9]. It is one programme.
**Method:** follow every open condition in one organisation for twelve months.
**Data:** date promised, date met, who chased it and what happened when it expired.
**Threat:** an organisation that agrees to be observed chases more.
**What would change the conclusion:** if the automatic stop doesn't raise compliance, the ceiling on conditions matters more than the deadline.
:::

## Take this into Monday
Pick the next gate in your diary and answer in writing:

1. Which result would make us stop? If none, cancel the meeting and send a summary.
2. Who wrote the criteria, who measures and who decides? Are they different people?
3. If everything passes and the project fails, how will it have happened?
4. Has anyone already tried going back to the old way, for a whole day?
5. Which conditions are open, whose are they and what happens when they expire?
6. What does it cost to continue and what does it cost to stop, from here on, in two columns?
7. If we stop, what do the first ones who agreed receive?

**A sentence for the minutes.** "Decision: fix. Reason: return to the logbook not tested. Who decides: Zilda. Who delivers: Tomé, by day 30. Open condition: cost per tank; if it expires on day 40, installation stops. Back at this table on day 31."

**When not to use it.** If the change is small and can be undone in minutes, make it and watch. If it has been done many times, an ordinary schedule is cheaper. And if whoever pays has already decided not to stop, say so kindly and swap the gate for a conversation about how to limit the damage.
