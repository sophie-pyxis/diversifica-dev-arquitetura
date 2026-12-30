# ideia
## Four claims share one name
The first pass ended with a sum: it depends on what is left and on who arrives. Outside the lesson the conversation tends to be more muddled, because "Brooks's law" has become a label for four different claims. Each needs its own evidence, and one can be true while the others are false.

::: definicao The four claims
**Delay.** Putting people on a project that is already late makes the end come later.

**Cost.** Putting people on a project that is already late makes the whole job use more paid hours.

**Yield.** In larger teams each person produces, on average, less.

**Ceiling.** Beyond a certain size the whole team produces less than it did with fewer people.
:::

The first two describe a **change**: what happens to this project if somebody joins now. The last two describe a **comparison**: what you see when teams of different sizes are set side by side. Swapping one for the other is the most common mistake in this subject. A study that compares a thousand teams does not say what will happen to yours on Monday. And a project that got worse after a round of hiring does not prove that large teams yield less.

Notice too the distance between yield and ceiling. If each person yields 25% less when the team doubles, the doubled team still produces 50% more: $2 \times 0.75 = 1.5$. The yield fell and the total rose. Anyone who reads "productivity falls with size" and concludes "a bigger team delivers less" has skipped a multiplication.

## Where it came from: an operating system in trouble
Frederick Brooks led the development of IBM's System/360 family of computers and, later, of the operating system that went with it. In a 2020 interview for the Turing Award archive he recalled that the compilers were going well, that the operating system was in deep trouble, and that he therefore agreed to put off his move to a university by a year [@brooks2020, p. 22].

The book grew out of a question asked at the end of that period. The head of the company wanted to know the difference between running a large hardware project and a large software project, since Brooks was the only person there who had run both. He found the question too hard to answer on the spot, went home to think, and the result was *The Mythical Man-Month* [@brooks2020, p. 25].

That origin matters for two reasons. The first is scale: the sentence was born of an enormous systems software project in the 1960s. The second is the kind of knowledge involved. In the same interview Brooks says the book rested on experience and not on new research [@brooks2020, p. 26]. An observation from someone who was there is worth a great deal as a hypothesis. It becomes a law only after testing, and the test took more than ten years to arrive.

## The three causes Brooks gave, and a fourth
Lucas Gren, of the University of Gothenburg, sums up the book's three explanations: the time a new person needs to understand the work, the cost of extra communication, and the fact that some tasks cannot be divided [@gren2019, p. 2-3]. Joana's sheet, in the first pass, holds the first two. The third was left out, and it appears further on.

Gren proposes a fourth. Groups go through phases before they work well: people first look for safety, then argue over roles and goals, then agree on a structure, and only then really yield. When somebody joins, the group slips back through those phases and has to redo part of what it had agreed [@gren2019, p. 2-3].

The practical difference is useful. The three original causes concern the **task**: a better manual and a better division reduce them. The fourth concerns **people with one another**, and no manual removes it. A team that takes in three colleagues in a month goes through the conversation about who decides what all over again, without noticing. Gren's text is an argument resting on group theory, four pages long and with no data of its own. Treat it as a well-stated hypothesis.

## The first test separated cost from delay
In 1987 Tarek Abdel-Hamid and Stuart Madnick, of MIT, observed that the law was quoted everywhere, for projects of every size and type, without ever having been formally tested [@abdelhamid1987, p. 25-26]. They had built a simulation model from 27 interviews with managers in five organisations and from the literature of the day, and they used it to ask what happens when people are added to a late project of medium size.

The answer separates the first two claims on our list. Adding people always made the project **more expensive**. Adding people did **not always** make it finish later. For the date to suffer, the fall in yield has to be so large and so late that the new person's total contribution, from the day they arrive to the end, is negative. In the model this happened only with very aggressive hiring kept up until the last moments of testing [@abdelhamid1987, p. 25-26].

That condition is the best short sentence there is on the subject, and the next part of the lesson turns it into a proof. Márcio Barros, in a doctoral thesis at COPPE in Rio de Janeiro, puts the same idea another way: Brooks's law holds locally, in the short term, and not globally, because after training the former newcomers start to contribute [@barros2001, p. 18].

::: debate Law, tendency or warning?
**Brooks** wrote a warning based on experience. **Abdel-Hamid and Madnick** found cost always higher and delay only in extreme conditions. **Craig Caulfield and colleagues**, in Australia, built a smaller model with eight people of varied experience, and added four more in the eighth month. The finish moved forward only a little, and they suggested rewriting the sentence: more people may not cause delay, but the help will be marginal [@caulfield2004, p. 7-8].

All three can be right at once. The first speaks of a gigantic project. The second, of medium-sized applications. The third, of a small team in which not everyone needs to talk to everyone else. What changes is how much time is left, how much teaching costs and how the work is divided. The short sentence erases all three conditions.
:::

## Economics had got there first, by another door
Ten years before Brooks's book, the economist Mancur Olson studied groups that try to produce a common good, such as unions and associations. Schweik, English and colleagues point out the family resemblance: Olson argued that large groups pay more to organise themselves, in communication, bargaining and upkeep of the structure, and so find it harder to act in their own interest [@schweik2007, p. 6-7].

The two ideas meet in the cost of agreeing things and part ways over motivation. For Olson, each person in a large group also has less reason to contribute, because the result reaches them anyway. Joana's sheet contains nothing of the kind: it assumes that everyone wants to deliver and that the loss comes from time.

The psychologist Ivan Steiner named both losses, and Abdel-Hamid and Madnick used his formula inside their model: actual productivity is potential productivity **minus** process losses, which are losses of communication and of motivation [@abdelhamid1987, p. 14]. Keep the distinction. If your team yields less after growing, the remedy for lost communication is a different division of the work. The remedy for lost motivation is a different conversation, about purpose, recognition and responsibility. Applying the first to the second problem costs a reorganisation and solves nothing.

## Neighbours it gets confused with
| Idea | What it claims | What it lacks to be Brooks's law |
|---|---|---|
| Ringelmann effect | In larger groups each person contributes less | Says nothing about delay or about people arriving midway |
| Diseconomy of scale | Doubling the product more than doubles the effort | Concerns the size of the product and not who joins |
| The part that cannot be divided | One stretch is done by one person at a time | Holds even with people who already know everything |
| Diminishing marginal returns | Each extra person adds less than the one before | Does not require the total to fall |

The **Ringelmann effect** is named after a French agricultural engineer whose original article was located and presented in English by David Kravitz and Barbara Martin in 1986 [@kravitz1986]. It is research on groups doing the same physical task together. The likeness to software is an analogy and not a proof.

**Diseconomy of scale** appears in estimating models. In COCOMO II, from the University of Southern California, effort grows with product size raised to an exponent, and the manual attributes an exponent above 1 to two factors: more paths of communication between people and more integration work [@cocomo2, p. 15]. The cause is a relative of Brooks's, and the question is a different one. Estimating itself is covered in [aula:estimativa] and [aula:faixa].

# imagine
## What the kitchen teaches and what it hides
**Where it is right.** Help arrives with three prices attached: the question about the sieve, the recipe explained in the middle of service and the crowded passage. They are learning, teaching and coordination. And the date rules: the same three helpers would have saved Saturday had they arrived on Monday.

**Where it misleads.** The crowded passage is a **physical** limit. Construction studies it under that name: too many people in the same space, tools running short, supervision spread thin [@hanna2004, p. 11]. In software the passage is made of agreements, and agreements can be redesigned. Work can be divided so that two people hardly ever need to speak. A kitchen cannot be divided in the middle of dinner.

**What it hides.** In the story the cooks stop to explain, and nobody asks what that costs them. Teaching in the middle of a delay is extra work that seldom shows on the spreadsheet and almost always lands on the same hands. The part on what goes wrong returns to this.

# preveja
## People know there is a loss and still underestimate it
If you got the lesson's prediction wrong, you are in good company. Bradley Staats, Katherine Milkman and Craig Fox gave the mistake a name, the **team scaling fallacy**: the larger the team, the more people underestimate the hours of work a project will use [@staats2012, p. 132].

In the first experiment, 267 executive MBA students assembled a 50-piece figure in teams drawn at random, of two or of four people. Another 178 people, at a different university, predicted how much work would be spent and earned a bonus for accuracy.

| | Actual work | Average prediction | Error |
|---|---|---|---|
| Teams of 2 | 36.33 person-minutes | 22.93 | 13.40 |
| Teams of 4 | 52.64 person-minutes | 30.07 | 22.58 |

The figures are in table 1 of the article [@staats2012, p. 135]. The forecasters knew that the team of four would use more in total. What they did not know was **how much** more: the error grew along with the team.

The second experiment repeated the result with another toy and asked each person for both predictions. The team of four used 54% more work than the team of two. Among people looking on from outside, 84% predicted a smaller difference than that. Among those about to do the building, 75% [@staats2012, p. 136-137]. Taking part in the task did not cure the error.

## Why we get it wrong: the gain speaks louder
The authors asked people to explain their predictions. Gains from dividing the work appeared in 54.3% of the answers. Losses from coordination, in 37.6%. And those who dwelt most on gains were the most wrong [@staats2012, p. 137].

It makes sense. Division of labour is visible: you can point to each person's piece. Coordination exists only later, in questions nobody has asked yet. In the meeting with Americo, the three names fit on the board. The 18 new conversations do not.

The study also has a field section. Across 1,118 projects at a software company, larger teams went together with effort that was more underestimated, even though the estimates came from trained professionals who received feedback on their own errors [@staats2012, p. 138-139]. The effect was small: one standard deviation more in team size, 3.5% more optimism. And the model explained less than 10% of the variation between projects.

::: limite The detail that changes the reading
Divide the actual work by the number of people. In the first experiment the team of two took about 18 minutes and the team of four about 13. In the second, 36 and 28. The larger team used **more work** and finished **sooner**. The sum is ours, on the published averages, and in the first experiment 20 teams were stopped at 30 minutes, which makes the average imprecise.

The experiment therefore supports the claim about cost and contradicts the hasty reading that more people always take longer. And there is a deeper difference: there, everybody started together, knowing the same things. Nobody arrived midway.
:::

## The right chart gets read the wrong way
Even with the larger team's line drawn on the wall, many people miss the question "when does it catch up with the other?". The reason has been studied with a problem that looks like a puzzle.

Matthew Cronin, Cleotilde Gonzalez and John Sterman showed 173 graduate students at MIT a chart of how many people entered and left a shop each minute. Almost everyone could say when most people entered, 96%, and when most people left, 95%. Asked in which minute there were **most people inside the shop**, only 44% were right. For the minute with fewest people, 31% [@cronin2009, p. 10-11 of the authors' version].

The commonest mistake was to point at the moment when the **difference** between entries and exits was largest. People looked at the speed and answered about the accumulated total. Other experiments in the article replaced the chart with a table and with text, and offered motivation and feedback, and the difficulty remained.

Joana's sheet is the same problem. In the fifth week the team of eight starts to produce **more per week**. That is when Americo smiles and says "see?". But the accumulated total draws level only at week 10.3. Between the fifth week and the tenth there is a stretch in which the dashboard shows a faster team and the project is still behind. Anyone judging the hiring in that period will celebrate early, or give up early if they look only at the total. Agree beforehand **which** of the two lines you will look at, and on what date.

## Three wrong predictions heard in meetings
**"One more person, a fifth more work."** True of bricks laid by someone who knows the site. Here the sixth person takes the team from 4.5 to 5.1 a week after learning: 13% more, and not 20%.

**"If three people cause delay, never hire."** The same sum, read backwards. With 120 to do, the three people brought the finish forward by three weeks.

**"I will hire someone experienced and skip the learning."** Experience elsewhere shortens one part and leaves the rest. In eight Microsoft product groups, people hired with more experience took slightly **longer** than new graduates to reach the house's median pace in lines and files changed: 6% to 22% longer at the median [@rastogi2015, p. 8]. One possible explanation is that they are given harder tasks. The study did not test it.

# rodar
## Joana's sheet, written as a model
The sum in the first pass has a structure that works for any team. It uses three speeds, all in person-weeks per week.

::: definicao The three speeds
$r_0$ is **today's** speed, with nobody new.

$r_1$ is the speed **at the start**, while the new people learn and part of the team teaches.

$r_2$ is the speed **afterwards**, with everybody producing.

$L$ is the length of the start, in weeks. $W$ is the work that is left.
:::

With $n$ people there are $\binom{n}{2} = n(n-1)/2$ pairs. If each pair uses a fraction $c$ of capacity, if $m$ new people join a team of $n_0$, and if each of them takes up a fraction $s$ of somebody's time, then:

$$ r_0 = n_0\left(1 - c\tbinom{n_0}{2}\right) \qquad r_1 = (n_0 - s\,m)\left(1 - c\tbinom{n}{2}\right) \qquad r_2 = n\left(1 - c\tbinom{n}{2}\right) $$

with $n = n_0 + m$. In the lesson's case $n_0 = 5$, $m = 3$, $c = 0.01$ and $s = 0.5$. Out come $r_0 = 4.5$, $r_1 = 2.52$ and $r_2 = 5.76$, the numbers on the sheet.

Now the whole movement is visible. In the first four weeks the team fails to do $(4.5 - 2.52) \times 4 = 7.92$ person-weeks. That is a **debt**. From the fifth week on it gains $5.76 - 4.5 = 1.26$ a week over what it would have done. The debt takes $7.92 / 1.26 \approx 6.3$ weeks to pay off. Added to the four at the start, that makes 10.3.

```svg alt="Two lines of cumulative work: the team with three new people stays below until week 10.3, when it crosses the line of the team of five" legenda="The yellow bar is what the team did not do while it was teaching. If the work ends before the green point, bringing people in delays it. If it ends after, it helps."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M50 20V250H385" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50.0 250.0L379.0 42.1" stroke="#6aaeff" stroke-width="3.5" fill="none"/><path d="M50.0 250.0L144.0 216.7L367.2 36.2" stroke="#f472b6" stroke-width="3.5" fill="none" stroke-dasharray="9 5"/><path d="M144.0 216.7V190.6" stroke="#facc15" stroke-width="4"/><circle cx="291.7" cy="97.2" r="7" fill="#34d399"/><path d="M291.7 105.2V250" stroke="#34d399" stroke-width="2" stroke-dasharray="4 4"/><text x="152.0" y="221.0" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">the debt</text><text x="279.721" y="91.24300000000002" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">the two draw level</text><text x="144.0" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">4</text><text x="291.721" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">10.3</text><text x="50.0" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">0</text><text x="215" y="294" font-size="15" text-anchor="middle" fill="#a9b7c6">weeks after they arrive</text><path d="M20 312h34" stroke="#6aaeff" stroke-width="4"/><text x="60" y="317" font-size="15" text-anchor="start" fill="#6aaeff">today's 5</text><path d="M210 312h34" stroke="#f472b6" stroke-width="4" stroke-dasharray="9 5"/><text x="250" y="317" font-size="15" text-anchor="start" fill="#f472b6">5 + 3 new</text><text x="56" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">work completed so far</text></svg>
```

The green point in the drawing is the complete answer to "when is it worth it?". If the work ends before 10.3 weeks, the debt has not been paid and the hiring delayed the finish. If it ends after, the hiring brought it forward. In terms of work, the point sits at $4.5 \times 10.3 \approx 46$ person-weeks. This explains what the first pass found by trial: at 40 it does not pay, at 50 it does.

## Change the numbers before you believe them
The program below works out the turning point, in weeks and in work remaining. Swap in the values for your own team. When the answer is `None`, the larger team never overtakes the smaller one, however long you wait.

```python rodar
def pairs(n):
    return n * (n - 1) // 2


def turning(team, new, learning, pair=0.01, teaching=0.5):
    n = team + new
    today = team * (1 - pair * pairs(team))
    share = 1 - pair * pairs(n)
    start = (team - teaching * new) * share
    after = n * share
    if after <= today:
        return None
    weeks = learning * (after - start) / (after - today)
    return round(weeks, 1), round(weeks * today, 1)


print("lesson:", turning(5, 3, 4))
for weeks in (1, 2, 4, 12):
    print("learning in", weeks, "->", turning(5, 3, weeks))
for pair in (0, 0.005, 0.01, 0.015, 0.018):
    print("cost per pair", pair, "->", turning(5, 3, 4, pair))
```

Two readings come out of it.

**Learning time multiplies everything.** Double the learning and the turning point doubles. In this model it always sits at 2.57 times the learning time. If people take 12 weeks to start producing, you need almost 31 weeks of work ahead of you.

**The cost per pair has a cliff.** From zero to 1%, the turning point goes from 6 to 10 weeks. At 1.5% it jumps to almost 27. At 1.8% it vanishes. An assumption nobody measured, which can drift from 1% to 1.8% without anyone noticing, separates "good idea" from "never". When a decision hangs like this on a guessed number, either the number has to be measured or the decision has to be a different one.

**The two numbers together say more than either alone.** The table shows how many weeks the arrival of the three people adds to the finish (+) or takes off it (−), according to what is left and the learning time.

| Left | Learning in 1 | In 4 | In 8 | In 12 |
|---|---|---|---|---|
| 20 | −0.4 | +1.3 | +3.5 | +3.5 |
| 30 | −0.9 | +0.8 | +3.0 | +5.2 |
| 50 | −1.9 | −0.2 | +2.1 | +4.3 |
| 80 | −3.3 | −1.6 | +0.6 | +2.9 |
| 120 | −5.3 | −3.6 | −1.3 | +0.9 |

Read down the columns before you read across the rows. Someone who learns in a week always helps, at every size in the table. Someone who learns in twelve gets in the way even with 120 left. Learning time separates the cases more strongly than the size of the work does, and it is the very number the board never asks for. Notice the asymmetry too: near the end, the mistake of bringing people in costs whole weeks; far from the end, getting it right earns whole weeks. In the middle the decision barely moves the date, and other reasons can settle it.

## The lesson's model breaks in large teams, and it helps to know where
Take the same formula further. At 1% per pair, the team's capacity rises up to 8 or 9 people, is equal at those two sizes, and then falls.

```svg alt="Bars of capacity by team size, from 1 to 14 people: they rise to 8 and 9 and then fall" legenda="Work per week when each pair uses 1% of capacity. The descent follows from the formula, and not from a measurement."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M30 220H390" stroke="#94a3b8" stroke-width="2"/><rect x="34" y="192.0" width="19" height="28.0" rx="3" fill="#475569"/><text x="43.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><rect x="59" y="164.6" width="19" height="55.4" rx="3" fill="#475569"/><rect x="84" y="138.5" width="19" height="81.5" rx="3" fill="#475569"/><rect x="109" y="114.7" width="19" height="105.3" rx="3" fill="#475569"/><rect x="134" y="94.0" width="19" height="126.0" rx="3" fill="#6aaeff"/><text x="143.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><text x="143.5" y="88.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">4.5</text><rect x="159" y="77.2" width="19" height="142.8" rx="3" fill="#475569"/><rect x="184" y="65.2" width="19" height="154.8" rx="3" fill="#475569"/><rect x="209" y="58.7" width="19" height="161.3" rx="3" fill="#34d399"/><text x="218.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">8</text><text x="218.5" y="52.72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5.76</text><rect x="234" y="58.7" width="19" height="161.3" rx="3" fill="#34d399"/><text x="243.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">9</text><rect x="259" y="66.0" width="19" height="154.0" rx="3" fill="#475569"/><rect x="284" y="81.4" width="19" height="138.6" rx="3" fill="#475569"/><rect x="309" y="105.8" width="19" height="114.2" rx="3" fill="#475569"/><rect x="334" y="139.9" width="19" height="80.1" rx="3" fill="#475569"/><rect x="359" y="184.7" width="19" height="35.3" rx="3" fill="#475569"/><text x="368.5" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">14</text><text x="210" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">people on the team</text><text x="34" y="30" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">peak: 8 or 9 people</text><text x="34" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">At 15, the formula goes negative.</text></svg>
```

At 15 people there are 105 pairs, and the formula charges 105% of capacity: the team would produce less than nothing. It is absurd, and the absurdity teaches the same thing as the line about 30 people in the first pass's spreadsheet. There, the division assumed no conversation. Here, the formula assumes that **everyone talks to everyone**, for ever, at the same cost.

Real teams do not do that. When conversation becomes expensive, people form subgroups, write documents and choose someone to speak for the group. The number of possible pairs grows with the square of the team, and the number of pairs that actually need to talk depends on how the work was cut. Eric Raymond used this argument against the law, in defence of open source, and Schweik and colleagues summarise it: the sum assumes that everybody talks to everybody, whereas in open projects the full cost is paid only inside the small central group [@schweik2007, p. 7].

So use the pairs formula for small teams and for intuition. Do not use it to claim that a department of 60 people is impossible.

## Does simulating help people decide? A Brazilian test
An honest doubt: does this kind of sum improve decisions or only decorate them? Márcio Barros tested something close to it at COPPE. Eighteen people ran the same software project in an emulator. One group received training and tools to simulate scenarios before deciding, and the other decided from its own experience [@barros2001, p. 8 and 105].

Those who simulated finished the project in less time, on average. On cost, the test allowed no conclusion. And one detail stands out: earlier experience of leading projects seemed to have little relation to the result [@barros2001, p. 120-122].

The study is small, and that matters. After extreme values were removed, the comparison of times was left with 13 people. Those who used the tool had also received training, so the two effects are mixed. And the project was an emulator built by the author himself. The result supports the technique as viable, as the thesis says. It does not support the idea that a spreadsheet replaces a conversation with those who know the work.

## Do it with your own team in an hour
::: experimento Measure before you argue
1. Write down what is left, in person-weeks, as a range: the smallest and the largest value the team believes in.
2. Find the last two people who joined. In which week did each deliver the first useful thing alone? And in which week did they stop needing daily help?
3. For five days, each person notes the hours spent agreeing things and explaining things. Do not note who spoke to whom: the aim is the total and not to watch anyone.
4. Put the three results into the program and work out the turning point for the smallest and the largest value in the range.
5. If the decision is the same at both ends, decide. If it changes, the next step is to narrow the range and not to argue about hiring.

With two people observed, step 2 is an anecdote and not a statistic. It is still better than "about four weeks", said from memory in the meeting.
:::

# linhas
## The proof: what decides is the contribution added up to the end
The drawing of the two lines hides a theorem. It holds for any shape of learning and not only for the step on Joana's sheet.

Let $A(t)$ be the work accumulated by week $t$ with nobody new, and $B(t)$ the work accumulated with the new people. Both functions start at zero and grow. The difference $D(t) = B(t) - A(t)$ is the total contribution of the change: everything it added, minus everything it cost, up to $t$.

::: teorema The change delays the finish if, and only if, the account is still in the red
Let $T_A$ be the week in which the work $W$ ends with nobody new, with $A$ and $B$ continuous and strictly increasing. Then the enlarged team finishes **after** $T_A$ if $D(T_A) < 0$, **before** it if $D(T_A) > 0$, and at the same time if $D(T_A) = 0$.
:::

::: demonstracao
By definition, $A(T_A) = W$. So $B(T_A) = W + D(T_A)$.

If $D(T_A) < 0$, then $B(T_A) < W$: in week $T_A$ the enlarged team has not finished. Since $B$ increases, it reaches $W$ only later.

If $D(T_A) > 0$, then $B(T_A) > W$: it has already passed $W$. Since $B$ is continuous, starts at zero and increases, it reached $W$ at some earlier moment.

If $D(T_A) = 0$, both reach $W$ together.
:::

This is the condition Abdel-Hamid and Madnick described in words: the accumulated net contribution has to be negative [@abdelhamid1987, p. 25-26]. Writing it in symbols is this lesson's work. The gain lies in what the theorem does **not** ask for. It assumes no pairs, no 1%, no step. If you have your own way of estimating $D$, use it.

For the step, the sum closes into a formula. If $r_1 < r_0 < r_2$, the debt is $(r_0 - r_1)L$ and the weekly gain is $r_2 - r_0$. The crossing happens at:

$$ T^{*} = L + \frac{(r_0 - r_1)L}{r_2 - r_0} = L\,\frac{r_2 - r_1}{r_2 - r_0} \qquad\qquad W^{*} = r_0\,T^{*} $$

With the lesson's numbers, $T^{*} = 4 \times 3.24 / 1.26 \approx 10.29$ and $W^{*} \approx 46.3$. If $r_2 \le r_0$, the denominator is zero or negative and there is no crossing.

## "Four weeks" means two things, and the answer depends on which
Joana's sheet says that a new person takes four weeks **to start producing**. That is a step: nothing until the fourth week, everything from the fifth. Now suppose another reading, equally natural in speech: four weeks **until they are fully productive**, with output rising gradually and teaching falling at the same rate.

In that case the average speed at the start is halfway between $r_1$ and $r_2$: $(2.52 + 5.76)/2 = 4.14$. The debt falls from 7.92 to $(4.5 - 4.14) \times 4 = 1.44$. The turning point comes at $4 + 1.44/1.26 \approx 5.1$ weeks, or about 23 person-weeks.

With 30 left, the team of eight would finish in 6.3 weeks and the team of five in 6.7. The answer in the first pass is reversed by a whisker, and in whole weeks the two tie at 7.

This does not make the sheet wrong, because it stated the assumption it used. It shows that the question "how long before the person is productive?" is badly put. Ask two things: **when do they deliver the first useful thing?** and **when do they stop needing daily help?** The first date tells you when the curve leaves zero. The second tells you when the debt stops growing.

## What has been measured about learning time
The model multiplies learning time by 2.57. It is worth knowing how long that time tends to be.

Minghui Zhou and Audris Mockus studied the history of industrial projects. The number of tasks completed per month rose with time in the project and levelled off after about 6 to 7 months in three small and medium projects, and after 12 months in a large one. The managers they interviewed gave similar answers, 2 to 6 months in the smaller projects and about 12 in the large one [@zhou2010, p. 2 and 5].

The same managers said something else that is curious: they would not hand critical tasks to anyone who had been there for less than a few years [@zhou2010, p. 5]. When the research adjusted output for task difficulty, the curve went on rising through all three years observed [@zhou2010, p. 1]. "Productive" is therefore at least two milestones: doing the expected quantity, and being trusted with what is hard. In a late project, what is left for the end tends to be the hard part.

The number can change. One manager in the study said that the time fell from 6 to 8 months to about 3 once there were enough experienced people to mentor new arrivals [@zhou2010, p. 9]. It is a single account, and it points to the cheapest lever in the formula.

At Microsoft, Ayushi Rastogi and colleagues analysed eight product groups. Poor documentation greatly increased the time to a first contribution in five of the seven groups that replied, and obtaining access and permissions increased it too. Having a mentor and already knowing the tools appeared as a help in most groups [@rastogi2015, p. 6-9]. The authors published the times as a percentage of the maximum and not in weeks, so the study is good for comparing causes and not for copying a deadline.

Igor Steinmacher, in a thesis defended at the University of São Paulo, organised 58 barriers faced by people trying to contribute to open source for the first time. They fall into six groups: cultural differences, newcomers' characteristics, reception, orientation, technical hurdles and documentation [@steinmacher2015]. Only part of it is technical. The thesis warns that volunteers give up more readily than employees, and that the result therefore does not transfer directly to companies.

::: limite Six months do not go into the formula without care
If you put $L = 26$ weeks into the step formula, the turning point goes to 67 weeks. That is an exaggeration: nobody spends six months producing nothing. Zhou and Mockus's six months are the time until the curve **stops rising**. Use the gradual version, or estimate the two dates from the previous section.
:::

## Pairs, teams and how the work is cut
Go back to the factor $1 - c\binom{n}{2}$. There are two ways to improve it: to converse better, which lowers $c$, or to need fewer conversations, which lowers the number of pairs.

Split the eight people into two teams of four, with a single pair forming the link. The pairs fall from 28 to $6 + 6 + 1 = 13$. Redo the sum with the same 1% and the same teaching:

$$ r_1 = 3.5 \times 0.87 = 3.045 \qquad r_2 = 8 \times 0.87 = 6.96 \qquad T^{*} = 4 \times \frac{3.915}{2.46} \approx 6.4 $$

The turning point falls from 46 to about 29 person-weeks. Nobody learned faster and nobody worked more. The way the work was cut made the difference.

There is a hidden condition: the work has to **accept** the cut. If both halves change the same parts of the system, the pairs that left the organisation chart still exist, now without a time to talk. The relationship between the shape of the team and the shape of the system is the subject of [aula:conway], and team shapes are in [aula:topologies].

The available data point the same way. Christoph Gote and colleagues examined 201 open projects, from 2 to 1,711 people. Output per person fell as the share of changes made to **other people's** code rose [@gote2022, p. 14]. Team size alone explained less than 15% of the variation. With two measures of how people collaborated, the model came to explain close to half. Anyone who asks only "how many are we?" is looking at the smaller part of the story.

## All at once, or one a month?
If teaching is what hurts most at the start, it seems better to take people in one after another. The model gives a less obvious answer. Compare the three arriving together with one arriving every four weeks, all with the same step-shaped learning.

| | Lowest speed | Finish with 30 left | Finish with 120 left |
|---|---|---|---|
| Nobody new | 4.50 | 6.7 weeks | 26.7 weeks |
| Three together | 2.52 | 7.5 weeks | 23.1 weeks |
| One every 4 weeks | 3.83 | 7.4 weeks | 23.9 weeks |

Staggering hardly changes the date for a team near the end, and delays a little a team that is far from it, because the third person starts learning two months later. What it buys is a shallower trough. The team drops 15% at the start instead of 44%.

That is worth money when something cannot stop: support for users, a security fix, an obligation with a date. And it fits the finding on quality that appears in the part on failures, where growing faster and faster came before worse periods. The model has no quality in it, so it cannot say how much. If the three people can learn **together**, with one explanation for the group, the cost of teaching falls, and arriving together wins again.

## The stretch that cannot be divided sets a floor
Brooks's third cause is still missing. Suppose that, of the 30 person-weeks, 6 form a sequence: a migration that starts only after the test, which starts only after the fix, with each stage taking one person at a time. No team finishes in under 6 weeks.

::: teorema Two floors for the finish date
If the total work is $W$, the team's top speed is $r$ and the longest sequence of dependent stages lasts $S$, then the time $T$ satisfies $T \ge \max(S,\; W/r)$.
:::

::: demonstracao
The stages in the sequence do not overlap, because each waits for the one before. Their durations add up to $S$, so $T \ge S$. In $T$ weeks the team produces at most $rT$, and it has to produce $W$, so $T \ge W/r$. Since both inequalities hold, so does the maximum.
:::

The consequence is direct. If $S$ is the larger of the two, raising $r$ does not change the date. Hiring for a project stuck in a sequence buys capacity that will wait in the queue. So before this lesson's sum comes the question in [aula:critico]: is the date held back by a shortage of hands or by a fixed order? Who waits for whom is in [aula:dependencia].

COCOMO II treats the limit by another route. The manual's schedule compression table starts at 75% of the nominal schedule, rated very low, and offers no value below it [@cocomo2, p. 38]. The manual does not say it is impossible. It says that the model was not calibrated to promise it.

## The cost rises even when the date improves
The first pass compared weeks. Now compare paid person-weeks, with finish dates rounded up.

| Left | With 5 | With 8 | Finish | Cost |
|---|---|---|---|---|
| 30 | 7 weeks, 35 paid | 8 weeks, 64 paid | 1 later | 83% more |
| 50 | 12 weeks, 60 paid | 11 weeks, 88 paid | 1 sooner | 47% more |
| 120 | 27 weeks, 135 paid | 24 weeks, 192 paid | 3 sooner | 42% more |

In the last row the hiring "worked": three weeks gained. Each one cost 19 person-weeks. That may be excellent business, if three weeks of delay cost more than that, and dreadful business if nobody is waiting. The model says what it costs. What it is worth is the sum in [aula:atrasocusto].

It is Abdel-Hamid and Madnick's result in miniature: more expensive in all three cases, later in only one. If the three people stay on after this project, part of the cost is an investment, because the learning does not vanish. If they leave on delivery day, all of it is this project's cost.

## Cutting work and adding people, in the same currency
Joana offered to take items out of the delivery. How much has to go? The model answers, and the answer tends to surprise those who had thought only about people.

Suppose the date is fixed, 6 weeks from now. The team of five delivers $4.5 \times 6 = 27$ person-weeks in that time. There are 30 left, so 3 must be cut, or **10%** of what remains.

With the three new people, the team delivers $2.52 \times 4 + 5.76 \times 2 = 21.6$. It would have to cut 8.4, or **28%**. Accepting the help, with that date, almost triples what has to leave the delivery.

The comparison changes the tone of the meeting. "I will not take people" sounds stubborn. "With more people we drop 28% of the delivery; without them, 10%" is a choice between two losses, which a board knows how to make. And it makes clear that the fixed date, and not a shortage of people, is what forces the cut. Which items go is a decision for those who know the value of each, and not a sum of hours: ten per cent of the work can be half of what matters to users.

## Leaving has a curve too
The sum for arrivals has a mirror image. When someone leaves, the team loses that person's output at once and also loses whoever answered the questions they used to answer. The number of pairs falls, which gives a little capacity back.

In the lesson's model, going from five to four people takes the speed from 4.5 to $4 \times 0.94 = 3.76$, a fall of 16%. The formula sees only hands and pairs. It does not see that, if the person who left was the only one who understood the month-end close, the work remaining has **grown**, because somebody will have to rediscover it.

This joins two problems that tend to be handled separately. Abdel-Hamid and Madnick note that deadlines kept too tight for too long increase departures, and that turnover lowers a project's productivity [@abdelhamid1987, p. 6-7]. The circle closes: delay creates pressure, pressure makes someone leave, the vacancy is filled, and those who stayed stop producing in order to teach. Seen this way, the best hire for a late project may be the one that never had to happen, because nobody left. The capacity lost to ordinary absences and surprises is the subject of [aula:capreal].

## The number most often wrong is the work remaining
The whole sum depends on $W$. And a late project is precisely one in which $W$ has already been estimated wrongly once.

Abdel-Hamid and Madnick describe the mechanism. At first, progress is measured by what has been spent, and the report becomes an echo of the plan. Near the end the gap between spent and done appears all at once, and the project sits at "90% complete" [@abdelhamid1987, p. 21-22]. In the real case they used, a NASA system to control a satellite, the estimate was 1,100 person-days and 320 days. It took 2,220 person-days, twice as many, and 380 days [@abdelhamid1987, p. 28].

Return to the lesson's case with that lens. Joana says 30 are left. Suppose the team has been wrong before and that, with probability $p$, the true figure is 60.

- If 30 are left, bringing in the three people costs one week.
- If 60 are left, bringing in the three people saves one: 13 weeks instead of 14.

Looking only at weeks, bringing them in pays when $p > 0.5$. There is an irony here. The stronger the team's habit of underestimating, the more sense the hiring makes, and the more confidently the sheet says the opposite. **Before you discuss who joins, re-estimate what is left**, preferably from what was delivered in recent weeks, as in [aula:previsao].

::: exemplo The value of waiting a week
Americo agrees to wait five days. In that time the team closes two small items and finds that each took twice as long as planned. The probability of "60 left" rises. Another possibility: the items close on time, and it falls. Either way, a week's wait bought information that changes the decision. The price is real as well: if the answer turns out to be to hire, the three people start learning a week later.
:::

# quebre
## A government website that called for people twice
The best documented case we found has two waves of staffing on the same late project, with opposite results. It is HealthCare.gov, the federal website where residents of some US states buy health insurance. The inspectorate of the country's health department interviewed 86 people, examined thousands of documents and published the chronology [@oig2016].

**First wave, August 2013.** The launch was less than two months away. The agency in charge had 51 people from its technical area on the project and moved in 60 more from other work: 117% more. Some of those who lived through it told the inspectorate that it felt too late to involve others, given how much there was to learn, and that it was embarrassing to add people to a mess [@oig2016, p. 25]. The site opened on 1 October and failed the same day. The agency and its contractors went on adding people, before and after the opening, with no person or system coordinating the whole. Teams in different places ran separate command centres, each seeing only its own part [@oig2016, p. 34].

**Second wave, October and November.** Three weeks after the opening, the government announced new leadership. A group of outside specialists joined the work, most of the additional people arrived within about three weeks, and one of the companies became the integrator of the whole. Tasks were given out by skill and availability, regardless of the badge people wore [@oig2016, p. 34-36 and 45]. Within two months the site could take heavy use.

```svg alt="Two panels: in August, 60 people added to 51 with no coordination and the site fails; in October, a new wave with one leadership and the site recovers" legenda="Both waves brought people into a late project. Compare the second line of each panel: that is where they differ most. Source: inspectorate of the US health department."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="20" width="376" height="138" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="26" y="46" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">August 2013: 51 + 60 people</text><circle cx="34" cy="70" r="6" fill="#fb8b8b"/><text x="50" y="75" font-size="15" text-anchor="start" fill="#e6edf3">under 2 months to launch</text><circle cx="34" cy="100" r="6" fill="#fb8b8b"/><text x="50" y="105" font-size="15" text-anchor="start" fill="#e6edf3">nobody coordinates the whole</text><circle cx="34" cy="130" r="6" fill="#fb8b8b"/><text x="50" y="135" font-size="15" text-anchor="start" fill="#e6edf3">site fails on 1 October</text><rect x="12" y="176" width="376" height="138" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="26" y="202" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">October 2013: the second wave</text><circle cx="34" cy="226" r="6" fill="#34d399"/><text x="50" y="231" font-size="15" text-anchor="start" fill="#e6edf3">specialists arrive within 3 weeks</text><circle cx="34" cy="256" r="6" fill="#34d399"/><text x="50" y="261" font-size="15" text-anchor="start" fill="#e6edf3">one leadership, one command centre</text><circle cx="34" cy="286" r="6" fill="#34d399"/><text x="50" y="291" font-size="15" text-anchor="start" fill="#e6edf3">site stable in about 2 months</text></svg>
```

A sentence from someone at the agency opens the chapter on the recovery: what was missing was not a surge of technology but a surge of organisation [@oig2016, p. 32].

What does the case allow us to say? The second wave contradicts the absolute version of the law: new people, on a very late project, helped. And it shows the conditions in which they helped. Those who arrived had experience of that exact kind of problem. There was an early decision to repair the existing code instead of starting again [@oig2016, p. 36]. And there was clear authority to decide the order of work. Months later, for the next stage, the agency cut about half of the functions requested [@oig2016, p. 46].

::: limite What the case does not prove
The two waves differ in almost everything: urgency, money, presidential attention, the quality of the people, the type of work. Building new functions and repairing measured bottlenecks are different tasks. The second wave also found a system that was already running and showed where it hurt. And the inspectorate wrote after the outcome, when it is tempting to think that whatever came before success caused it. The report attributes the initial failure mainly to the lack of clear leadership. It did not test Brooks's law, and the link to it is this lesson's reading.
:::

## The same projects, two opposite conclusions
The claim about yield has been tested many times in open source, where the history is public. The results quarrelled.

Didier Sornette, Thomas Maillart and Giacomo Ghezzi analysed open projects and concluded that the group produces more than the sum of its parts: doubling the group would multiply output by about 2.5 [@sornette2014]. Ingo Scholtes, Pavlin Mavrodiev and Frank Schweitzer, with another 58 projects, found the reverse: the larger the team, the lower the output per person [@scholtes2016]. They were two groups linked to the same university, in Zurich, with the same type of data.

Sornette and Maillart replied that Scholtes had chosen only large projects, with more than 50 people, where the positive effect would already have faded, and that averages mislead when a few people do almost everything [@maillart2019, p. 10-12]. The explanation seemed to settle it: different samples, different answers.

Christian Gut and Alfredo Goldman, of the University of São Paulo, went to check. They rebuilt both methods and applied them **crosswise**, each to the other group's projects.

```svg alt="Two bars: with one method, 58 of 58 projects lose productivity as they grow; with the other, 55 of 58 gain" legenda="No project changed between one bar and the next. The way of measuring did. Source: Gut and Goldman, 2024, table 2."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">The same 58 projects, two methods</text><text x="20" y="64" font-size="15" text-anchor="start" fill="#a9b7c6">the Scholtes group's method</text><rect x="20" y="76" width="350.0" height="36" fill="#f472b6"/><text x="20" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">the Sornette group's method</text><rect x="20" y="190" width="18.1" height="36" fill="#f472b6"/><rect x="41.1" y="190" width="331.9" height="36" fill="#6aaeff"/><text x="195" y="100" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">58 projects</text><text x="210" y="214" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">55 projects</text><rect x="20" y="256" width="16" height="16" fill="#f472b6"/><text x="42" y="269" font-size="15" text-anchor="start" fill="#e6edf3">yields less</text><rect x="215" y="256" width="16" height="16" fill="#6aaeff"/><text x="237" y="269" font-size="15" text-anchor="start" fill="#e6edf3">yields more</text></svg>
```

In Scholtes's 58 projects, his method found a loss in every one. Sornette's method, on the same 58, found a gain in 55 [@gut2024, p. 7]. The choice of projects explained only a small part of the quarrel. The rest was in the instrument.

On one side, the method that saw a gain threw out the periods in which the result was not statistically significant. That deletes precisely the slopes close to zero and pushes the average up. On the other, the method that saw a loss included the first days of the project, when one person alone publishes in one go code written earlier. It looks like enormous productivity from a tiny team, and everything afterwards looks like a decline [@gut2024, p. 7-8].

A second study from Scholtes's group, with 201 projects chosen to cover every size, kept the negative conclusion: doubling the team went with 22% to 30% less output per person [@gote2022, p. 14]. Notice what this says about the **ceiling**. Twice as many people, each with 22% to 30% less, produce 1.4 to 1.56 times the total. The large team produces more. Anyone who quotes this study to say that a bigger team delivers less is quoting something else.

## The paradox that turns loss into gain
Gote's study contains a statistical trap that applies to any management dashboard. In the data, people who collaborate with more others produce more. And larger teams have, on average, more collaboration. If the analysis pools everything without separating, the larger team looks more productive, even though **within each level of collaboration** size reduces output [@gote2022, p. 15]. It is a case of **Simpson's paradox**: the trend of the whole points one way and the trend of each group the other.

::: exemplo With invented numbers
Twenty teams. Each cell gives output per person.

| Collaboration | Small team | Large team |
|---|---|---|
| Low | 10 (nine teams) | 8 (one team) |
| High | 20 (one team) | 16 (nine teams) |

In each row the large team loses 20%. Now ignore the collaboration column and take the average: the small ones get $(9 \times 10 + 20)/10 = 11$, and the large ones $(8 + 9 \times 16)/10 = 15.2$. The large team "wins" by 38%. Both sums are correct. Only one answers the question "what happens if this team grows?".
:::

Schweik, English and colleagues offer another example of a number that misleads. Across more than 46,000 SourceForge projects, each additional developer went with odds of success 1.24 times higher, and the text concludes that Brooks's law was rejected in that context [@schweik2007, p. 18-19]. Its own conclusion recognises the chicken-and-egg problem: do more people make the project succeed, or does a successful project attract more people? The picture is of a single moment and does not separate the two [@schweik2007, p. 20]. And none of those projects had a deadline. The word "late" is missing.

## When haste becomes a defect
The lesson's model measures quantity. Someone who arrives in a hurry can produce and spoil at the same time.

Andrew Meneely, Pete Rotella and Laurie Williams followed a Cisco networking product for five years. According to the article's abstract, steady team growth was followed by periods of **better** quality. **Accelerating** growth, faster than in earlier months, was followed by periods of worse quality [@meneely2011]. It is a correlation in a single product, and the review in which we read the abstract points out that the product matured over the period, which would improve quality in any case.

The distinction is precious for planning. The problem may not be growing, but growing faster than the team can receive people. In our model, taking in three people at once occupies 1.5 people out of a team of five. Taking in one occupies half a person.

## The building site has the same law and a motive to inflate it
Construction studies the subject under another name, **overmanning**, and for another reason: money. When the owner of the works demands a shorter schedule, the contractor adds people, loses productivity and wants to be paid for the loss.

Awad Hanna, of the University of Wisconsin, measured this in sheet metal and ductwork firms. He counts it as overmanning when the peak number of workers exceeds 1.6 times the project average. In the report's example the peak was 15 and the average 6.7. The equation estimated a loss of 14.65% of the hours in the compressed period: 1,713 hours [@hanna2004, p. 11-13]. Among the causes are old acquaintances: congested space, diluted supervision and the time newcomers take to find their feet, until the second or third week.

Read the small print. The study was published by a foundation linked to the contractors themselves, and one of its stated uses is to help them recover losses. That does not make it false. It makes it compulsory to ask who gains if the number is high. The same goes when a software supplier quotes Brooks to explain a delay that has another cause.

## Knowing one another matters more than years of service
If Gren's fourth cause exists, teams that have already worked together should suffer less. There is evidence in that direction.

Robert Huckman, Bradley Staats and David Upton studied an Indian software services company. Teams whose members had worked together more often performed better. Years at the company showed no consistent relationship with the result [@huckman2009]. Outside software, Emmanouil Avgerinos and Bilal Gokpinar analysed 6,206 heart operations at a European hospital. Beyond average familiarity, its distribution mattered: teams with very uneven pairs were less productive, and a single pair who barely knew each other could hold back the whole team [@avgerinos2017].

This suggests an amendment to Joana's sheet. The question "does anyone already know the system?" has a sister: "has anyone already worked **with you**?". A person lent by the team next door, who knows half the group, may have a shorter start than someone brilliant and unknown. Both studies are observational, from one sector each, and we read only the abstracts.

## Who pays for the teaching
Olga, in the first pass, asked the question the board had not: "who is going to teach the three of them? Me, again?". There is research on the "again".

Linda Babcock and colleagues studied tasks that everybody wants done, and that each person would rather someone else did, because they do not count towards promotion. In laboratory experiments with mixed groups, women volunteered 50% more than men. They were also asked more often and accepted more often. When the groups were all men or all women, the difference disappeared [@babcock2017, p. 717]. The authors' interpretation is that what weighs is the **expectation** that women will accept, and not a taste for this work.

The study is not about teaching colleagues in software teams, and applying the result there is this lesson's inference. It is strong enough for a cheap check: list who took in the last five people to join. If two names keep recurring, there is a decision to make. Either teaching goes into the plan, with hours and recognition, or it rotates among more people. Someone who teaches three people in a month shows up on the dashboard as someone who produced little.

On the other side is the person who arrives. In Brazil, a probationary contract lasts at most 90 days, under the sole paragraph of article 445 of the country's labour code [@clt445]. Zhou and Mockus's industrial projects took 6 to 12 months for the output curve to level off. Judging someone at 90 days by volume delivered measures mainly the speed of learning and the quality of the welcome. In a late project, where nobody had time to welcome anyone, it measures the delay. Judge what makes sense at that point: whether the person asks good questions, whether they act on what is pointed out, whether the second task came out better than the first. Questions about contracts are for the legal department or a lawyer.

## Why boards offer people
One question remains that the sum does not answer: if the risk has been known for half a century, why does the offer keep coming?

Part of it is the fallacy in the section on predictions. Another part is what the offer **communicates**. Hiring is visible, has a date and shows that somebody acted. Cutting items is also acting, and looks like giving up. Someone who offers three people can present that at Thursday's meeting. Someone who proposes dropping two reports has to explain the loss to those who asked for them. This explanation is the lesson's and not a study's.

There is also the calendar of the money. Americo said the budget expires at the end of the month. When a budget is lost unless spent, hiring at the wrong time is a rational response to a bad rule. The repair, in that case, is not in the team. It lies in negotiating for the budget to follow the next piece of work.

That is why the answer "no, because of Brooks's law" tends to fail. It knocks down the only help the person knew how to offer and puts nothing in its place. Always bring the exchange: "with that budget, what helps us on **this** date is something else". How to hold that conversation is the subject of [aula:renegociar].

## Yuri's first week on a project that was already late
The sums in this lesson look at the team from above. Now look from below, through the diary of someone who is arriving. The company runs toll roads and is fictional. Nine weeks are left to replace the barrier system. There were six people; Mirian, the director, secured four more. Yuri is one of them.

| Day | What Yuri wrote down |
|---|---|
| Monday | Eleven questions. Socorro answered nine, in a hurry and kindly. |
| Tuesday | Seven questions. Leandro, the coordinator, came past and said: "folks, Socorro needs to get things done". |
| Wednesday | Four. Found out that the manual is out of date. Told nobody. |
| Thursday | Two. Broke the test environment and mended it alone. It took all day. |
| Friday | None. Leandro praised me: "flying solo already". |

Leandro reads the fall as learning. Yuri has indeed learnt something: **asking has a price there**. The manual is still out of date, and next week someone else will break the same environment.

### Four people of good will
Mirian fought the board for those posts and wants them to help. Leandro promised the date and protects Socorro in the only way he knows. Socorro teaches all four, five hours a week each. That is 20 of her 36 hours, more than half, and the card with her name on it doesn't move. Yuri left a steady job, is on probation, and doesn't want to be the proof that hiring was a mistake.

Nobody told Yuri that the project was late before he came. He heard it in the corridor: "you're the help that slows us down". The line is a joke on this lesson's law. The person who hears it in the first week doesn't laugh.

John Kammeyer-Mueller and colleagues followed 264 newcomers through 14 measurements in their first 90 days. Support from colleagues and managers **falls** over that period. And the support, or the undermining, at the start was more closely related to later results than the changes that came afterwards. When the manager was the one undermining, leaving the company became more likely [@kammeyermueller2013]. I read the abstract. It is an association, and the research wasn't about late projects. The direction is enough for one precaution: the first week can't be recovered in the tenth.

### What to do on the second Monday
Leandro calls Socorro over, and the two put three ways out on paper.

**Share the teaching among all six.** Nobody drowns, and everyone stops a little. With ten people, though, there are 45 pairs, against 15 before, and four beginners will hear six versions of the same system.

**Leave it all with Socorro, and take her deliveries away.** She teaches well. The project loses the person who best knows the critical part.

**Take them in two waves.** Two stay, each with a fixed partner, and Socorro is only one of the two. The other two go to a part with no date, the toll plaza reports, with the team that already looks after it. Two items leave the delivery to pay for the teaching hours. The sheet that shows those hours is the one in [aula:capreal].

They took the third. Leandro added a rule born from Yuri's table: whoever arrives repairs the manual, and each repeated question becomes a line in it. A question stopped being a nuisance and became a delivery.

And he apologised for the Tuesday: "I said that to protect Socorro, and I did it badly. The delay is older than you are here".

**The price of the choice.** The two who went to the reports felt pushed aside, and one of them said so. Mirian had to go back to the board and explain why half the extra help wasn't on the project that justified it. And two items promised to the plazas were put off.

::: exercicio Read the fall in questions
A new person asked ten questions a day in the first week and one a day in the second. Write two possible explanations, what you would look at to tell them apart, and what you would say to her, in up to four sentences, without it sounding like an appraisal.
:::
::: solucao
Explanations: she learnt the way around, or she learnt that asking is a bother. To tell them apart: how long she stays stuck before speaking, whether other new people trip in the same place, whether what she delivers comes back for lack of information. The conversation: "Last week you were asking more. Sometimes that's a good sign, and sometimes we were the ones who seemed rushed. What did you have to find out alone this week that someone could have told you? I want to put it in the manual".

**Marking, from 0 to 5.** Gives two plausible explanations, one of them about the team (1). Chooses signs that can be observed (1). The words own part of the cause (1). Asks for a fact, and not for a feeling (1). Uses the answer to improve something beyond that one person (1).
:::

**One step up.** A principal designs the arrival before accepting the post: who teaches, what leaves the plan, what the first complete task is. A director looks at the date on which she asked for help. Mirian was refused the money in March and granted it in July, and she used it in July because it was that or lose it. Nobody went wrong alone, and Yuri paid with his first week. Her board approves chairs; she can ask it to approve the month of teaching as well.

## A script for when the answer is yes
Sometimes the sum says hire, and sometimes the decision has already been taken. The script below goes after each term of the model. The right-hand column says where the idea comes from.

| When | What to do | Why |
|---|---|---|
| Before the first day | Request access and a computer, write down how to run the system | Access and documentation delayed the first delivery [@rastogi2015, p. 6-7] |
| First day | Say who the go-to person is and how many hours they have for it | Having a mentor shortened the path in most groups [@rastogi2015, p. 8-9] |
| First week | One small, genuine task that reaches users | It shows the whole path and reveals what the documentation lacks |
| Second week onwards | A part of the system with a clear owner | Changing other people's code went with lower output [@gote2022, p. 14] |
| Fourth week | A 30-minute conversation with the whole team about agreements | The group redoes its roles when someone joins [@gren2019, p. 2-3] |
| Every two weeks | Check the debt: what failed to ship, what has come back | It is the sign of $D$, and it changes slowly |

The rows without a citation are the lesson's recommendation. None of the studies tested this script as a set. Use it as a checklist, cut what does not fit and note what worked: that note is the measured $L$ of your next hire.

## What else three salaries can do
If new people do not help now, the money still can. The list below is this lesson's proposal, in order of what tends to require least learning.

- **Take work off the team.** Someone takes over support, the weekly report, the stalled purchase. These are tasks that need no inside knowledge of the system.
- **Unblock waiting.** Pay for the missing test environment, the licence, the approver's hour. If the date is stuck in a sequence, only this moves it.
- **Bring in a specialist for a bounded problem.** It is what worked in the second wave of the case above: somebody who had already solved that bottleneck, with a team member alongside.
- **Hire for later.** The three people join, calmly, on a part that is not in the path of the date.
- **Start preparing the arrival.** Access, environment, three small starter tasks. It shortens next time's $L$.

# agora
## Exercises, from counting to deciding
::: exercicio 1. Pairs and bridges
A team has 12 people. How many pairs are there? And if it becomes three teams of four, with one person from each forming a linking trio? At 1% of capacity per pair, what fraction is left in each design?
:::

::: solucao
With 12 together: $12 \times 11 / 2 = 66$ pairs. What is left is $1 - 0.66 = 34\%$ of capacity, or $12 \times 0.34 = 4.08$ a week.

In three teams: each has 6 pairs, which makes 18, and the linking trio adds 3. That is 21 pairs. What is left is 79%, or $12 \times 0.79 = 9.48$ a week.

The second design yields more than twice as much. It holds only if the work accepts being cut in three. Otherwise the 45 pairs that vanished from the sum come back as a surprise.
:::

::: exercicio 2. Learning cut in half
The team of five prepared access and starter tasks, and the three people now take two weeks, not four, to produce. Work out the turning point in weeks and in work. With 25 person-weeks left, what do you recommend?
:::

::: solucao
$T^{*} = 2 \times 3.24 / 1.26 \approx 5.1$ weeks, and $W^{*} = 4.5 \times 5.14 \approx 23.1$ person-weeks.

With 25 left, we are past the point by very little. The team of five takes $25/4.5 = 5.6$ weeks. The team of eight takes $2 + (25 - 5.04)/5.76 = 5.5$. In whole weeks, 6 and 6.

A defensible recommendation: do not hire **because of this date**, since the gain is smaller than the error in any estimate. Hiring for what comes next is a separate decision, and the preparation already done makes it cheaper.
:::

::: exercicio 3. The swapped claim
A presentation says: "A study of 201 projects proves that doubling the team cuts productivity by up to 30%. So if we double ours, we will deliver less." Point out two errors.
:::

::: solucao
**It confused yield with ceiling.** The study speaks of output **per person**. With 30% less each, twice the people produce $2 \times 0.7 = 1.4$ times the total. They deliver more, at a higher cost per unit.

**It confused a comparison with a change.** The study compares periods of open projects of different sizes. It did not follow a team that doubled on purpose because it was late. The word "proves" is also too much: these are regressions on observed data, in open source projects, where people come and go freely.

If you found a third error, treating a code change as a synonym for value delivered, you are right as well.
:::

::: exercicio 4. Derive the limit on the cost per pair
A team of $n_0$ people takes in $m$. Show that the larger team will only ever overtake the smaller one if the cost per pair is below
$$ c^{*} = \frac{m}{n\binom{n}{2} - n_0\binom{n_0}{2}}, \qquad n = n_0 + m $$
and work out $c^{*}$ for the lesson's case.
:::

::: solucao
The crossing exists when $r_2 > r_0$, that is:

$$ n - c\,n\tbinom{n}{2} > n_0 - c\,n_0\tbinom{n_0}{2} $$

Move the terms in $c$ to the right: $n - n_0 > c\left[n\binom{n}{2} - n_0\binom{n_0}{2}\right]$. The bracket is positive, because $n > n_0$ and $\binom{n}{2} > \binom{n_0}{2}$. Dividing by it, and recalling that $n - n_0 = m$, gives $c < c^{*}$.

In the lesson's case, $c^{*} = 3 / (8 \times 28 - 5 \times 10) = 3/174 \approx 1.72\%$. It is the cliff the program showed between 1.5% and 1.8%. Notice that neither $L$ nor $s$ appears: learning fast shortens the debt and does not save a team in which conversation consumes everything.
:::

::: exercicio 5. The debt under any learning curve
Suppose that the enlarged team's speed, at the start, is an increasing function $v(t)$, with $v(0) < r_0$ and $v(t) = r_2$ for $t \ge L$. Show that, if $r_2 > r_0$, there is a single $T^{*} > 0$ at which the two teams draw level. What changes in the argument if $v$ can fall along the way, for example because someone resigned?
:::

::: solucao
The accumulated difference is $D(t) = \int_0^t \left(v(u) - r_0\right)du$. At first the integrand is negative, so $D$ starts at zero and goes down. Since $v$ is increasing and ends at $r_2 > r_0$, there is an instant $t_0$ from which $v \ge r_0$ and before which $v < r_0$. So $D$ goes down until $t_0$ and does not go down again afterwards.

For $t \ge L$, $D$ grows at the constant rate $r_2 - r_0 > 0$, so it goes to infinity and crosses zero somewhere. After $t_0$, $D$ never decreases, and on the stretch where it crosses zero it is genuinely increasing, because it has to pass from a negative value to a positive one. If $D$ stood still at exactly zero for an interval, we would have $v = r_0$ there, with $D = 0$. But $D(t_0) < 0$, and leaving negative territory requires $v > r_0$. Since $v$ is increasing, it stays above $r_0$ from then on. The crossing is unique.

If $v$ can fall, uniqueness is lost. $D$ can become positive, return to negative and cross zero several times. The lesson's theorem still holds, because it looks only at the sign of $D$ on the final date. What ceases to exist is **one** turning point. In practice: if the person who did the teaching resigns in the third month, the question "has it paid off yet?" may be answered yes in March and no in May.
:::

## A document ready to use: the reply to the board
The first pass ends with a sentence for the board. This is the whole note Joana could send to Americo, with the numbers of the case. Copy the structure and change the content.

::: exemplo One page, six blocks
**Request.** Decide by Friday what to do with the budget for three people.

**Recommendation.** Do not take the three on for this delivery. Drop two items now and take the three on for the next piece of work.

**The sum.** With the current team, 7 weeks. With three more, 8, because in the first four the team produces little more than half its normal output. The cost of this delivery would rise from 35 to 64 paid person-weeks.

**What we assumed.** There are 30 person-weeks left. A new person takes four weeks to produce. Each pair uses 1% of capacity. None of the three numbers has been measured.

**What would change the recommendation.** If 50 or more are left, taking people on already pays. If someone from the neighbouring team can come, with a week to adapt, so does that.

**What we ask.** That the budget follow the next piece of work, which starts in seven weeks. If it cannot wait, we would rather take on **one** person now, without promising that this brings the date forward.
:::

The fourth block is what gives credibility to the rest. It says where the sum may be wrong before anyone finds out. And the fifth turns a "no" into a condition, which the board can help to meet.

## A qualifying case: the network of health centres
::: exercicio 6. The reception desk that cannot stop
The fictional town of Vila Serena is replacing the appointments system in 14 health centres. The numbers are invented. The contract for the old system ends in 9 weeks.

- Lídia, who coordinates, estimates that 48 person-weeks are left. In the last four weeks the team of six delivered 17, and the plan had 24.
- A third of what is left is migrating each centre's data, one by one. A centre's migration can only be done at night, by two people, and has been done in two centres so far.
- The health department offers four people from a contractor, for three months. Two worked on the old system. None knows the new one.
- Bento, the most experienced person on the team, now handles support for the two migrated centres alone. He reckons it takes half his week.
- The last person to join took five weeks to deliver something alone.
- The old supplier will extend for two months, for a sum equal to the pay of the four people over the same period.
- A news story has already announced the changeover date. The head of the department does not want to retreat.

Write a one-page recommendation: what to do with the four people, with the date and with the extension. Say which number you would measure before signing and what would change your answer.
:::

::: solucao One defensible answer, with comments
**First, the size of the problem.** The team delivered 17 in four weeks, or 4.25 a week. At that rate, 48 person-weeks take 11.3 weeks. The 9-week date does not close unless something changes. If the team underestimates in the proportion by which it missed last month, what is left may be larger: $48 \times 24/17 \approx 68$, or 16 weeks. The honest range runs from 11 to 16.

**Second, the sum for the four people as developers.** With five weeks until they are productive, and a team of six already overloaded, the debt would be charged in the weeks the team most needs. Four weeks would remain to pay it off. It is the worst possible use of the offer.

**Third, the use that needs no learning of the new system.** Two people know the **old** system, and the migration starts right there. Twelve centres are still to go. If they form the night pair, with someone from the team for the first two nights, a third of the work changes hands. The other two can take on first-contact support for the migrated centres, with a script written by Bento. That gives back up to half a person, and the most experienced one.

**Fourth, the date.** Even so, 9 weeks is optimistic. The recommendation splits the changeover into waves: the centres already migrated and a few more on the announced date, the others during the extension. The department keeps a truthful public milestone, and no centre changes system without support.

**What to measure before signing.** How many nights the migration of the first two centres took, and how many corrections were needed afterwards. If each centre takes three nights, 12 centres need 36 nights from one pair, and the sequence decides the date, not the size of the team.

**What would change the answer.** If there can be two pairs, because migrating different centres does not compete for the same resource, the sequence shortens. If the extension is impossible by law or contract, the cut in functions has to be much larger. If the two people who "know the old system" only used it, without ever touching the data, the plan loses its best piece.

**Marking criteria.** More credit goes to those who recalculated the pace from what was delivered, treated the four people separately instead of as a block, found the night sequence, looked after Bento and wrote down what would change their mind. Less credit goes to "Brooks's law forbids it" or "accept, because the deadline is political". Refusing the four people and paying for the whole extension is also defensible, provided the answer explains what to do about Bento's overload. A decision to extend a public contract needs a legal opinion.
:::

## A research project that fits in a semester
**Question.** In Brazilian software teams, how much does the output of those who take in a new person fall, and for how many weeks?

**Why it is worth doing.** This lesson's model depends on $s$, the fraction of time of those who teach, and almost everything we read measures those who arrive. The review by Santos and colleagues, of 32 studies on onboarding tools, shows that evaluation happens mostly in the laboratory [@santos2024, p. 1].

**Method.** An event study. For each arrival, compare the eight weeks before and the sixteen after for the people already on the team, with teams in the same organisation that took nobody in over the period.

**Data.** Items completed per week, with each person's joining date. Ask also for a short record, over five days, of hours spent explaining. Twenty arrivals in five organisations already allow an exploratory result.

**Threats to validity.** Teams are given people when they are late, and lateness alone brings output down. Comparison with similar teams reduces this problem and does not remove it. An item completed is not value. And measuring people individually can do harm: publish only the team total, ask for consent and agree in writing that the data will not enter any appraisal.

**What would change the conclusion.** If the fall for those already there cannot be told apart from zero, the teaching part of the model is overstated, and the explanation of the law would have to rest on coordination and on learning itself.

# lembrar
## What is in dispute today
**Whether size does the harm, or changing other people's work does.** Gote and colleagues found the two effects separately: size, and changing someone else's code [@gote2022, p. 14]. If the second is the main cause, the right question when hiring is "which part will be theirs?" and not "how many will we be?". Observed data do not settle it, because teams choose how to divide the work.

**Whether years of repository studies measured what they thought.** Gut and Goldman showed that details of method reverse the conclusion, and point out that hardly anyone in this field repeats other people's studies [@gut2024, p. 7-10]. The lesson goes beyond Brooks. When someone says "a study of thousands of projects proved it", ask how output was measured, over what window of time and what was left out.

**Whether the law holds for artificial intelligence agents.** Yubin Kim and colleagues tested 260 combinations of one or several language-model agents on six sets of tasks. On a financial task that divides well, several coordinated agents yielded up to 80.8% more than one. On sequential planning, every form of group made the result worse, by 39% to 70% [@kim2025, p. 1 and 4]. The cost of coordination ranged from 58% to 515% relative to the single agent [@kim2025, p. 12].

The resemblance to Brooks is tempting: what decides is whether the work divides. The causes are different. An agent does not take six months to learn the system, nor does it feel awkward about asking. It receives only the piece of context that fits in the message, and the rest is lost. The preprint is recent, the numbers hold for those models and tasks, and the tasks have a right answer. If an agent joins your team, the missing sum is another one: how many of people's hours go into checking what it did?

## Three open questions and how to investigate each
::: aberto How much does teaching cost, in the hours of those who teach?
**Why it is open:** onboarding tools are evaluated mostly in the laboratory, and many barriers still have no proposed solution [@santos2024, p. 1]. In this search we did not find a field measurement of the time of those who receive.
**Method:** the event study described in the previous part, with hours recorded for a sample.
**Data:** weekly output and hours of explanation from those already on the team.
**Threat:** a good teacher may be chosen because they are less busy.
**What would change the conclusion:** if the cost falls a great deal when two people arrive together, taking them in pairs becomes better than one by one.
:::

::: aberto Does size cause the fall in yield?
**Why it is open:** the studies compare projects that grew for reasons of their own, and the chosen method changes the sign of the result [@gut2024, p. 7-9].
**Method:** make use of changes nobody on the team chose, such as a general reorganisation or a recruitment freeze decided elsewhere.
**Data:** output and quality before and after, in affected and unaffected teams.
**Threat:** a reorganisation changes a great deal besides size.
**What would change the conclusion:** if teams shrunk by an outside decision do not gain output per person, size is a symptom and not a cause.
:::

::: aberto Does the group slip back when someone joins?
**Why it is open:** Gren proposes the explanation through group phases and does not test it [@gren2019, p. 3-4].
**Method:** apply a group development questionnaire before the arrival and every four weeks afterwards, in teams that take people in and in stable teams.
**Data:** the measured phases, the output, and how many people the newcomer already knew.
**Threat:** answering the questionnaire makes the team talk about itself, and that is already an intervention.
**What would change the conclusion:** if output falls and the phases do not change, Brooks's three causes are enough to explain the fall.
:::

## Take this into Monday
When someone offers more people for late work, reply with six questions, in this order:

1. How much is left, measured by what was delivered last month and not by the plan?
2. Is the date held back by a shortage of hands or by a sequence nobody can shorten?
3. Which part of the work can be handed over whole to someone who arrives?
4. In which week did the last person to join deliver something alone?
5. Who will teach, and what does that person stop doing?
6. What else would this budget buy that helps on **this** date?

The rule of thumb that comes out of the model: if the work left lasts less than two and a half times the learning time, the help probably arrives too late. It comes from assumptions invented for the lesson. It serves to open the conversation, and your own sum should replace it.

**When not to use it.** If the person arriving already knows the system and the team, the debt is almost nil: accept. If the work is separate pieces, such as checking records or translating screens, divide it and carry on. If the team is falling ill from exhaustion, the question is not about the date, and one more person may be necessary even if it causes delay. And do not use the law to refuse all hiring: a team that never takes anyone in is also left with nobody to replace it.
