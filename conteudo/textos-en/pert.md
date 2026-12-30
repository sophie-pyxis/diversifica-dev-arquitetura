# ideia
## Three different things answer to the same name
When someone says "we did a PERT", they may be talking about three objects. It pays to separate them before arguing about whether the technique works, because each one fails in its own way.

1. **The network.** A drawing of the tasks and of who waits for whom. The final date is the length of the longest path.
2. **The three-point guess.** For each task, the best case, the most likely and the worst.
3. **The probability sum.** A recipe that turns the three points into a mean and a deviation, adds both along the longest path and reads the chance of meeting a date off the normal curve.

The 1959 paper that presented the technique already contains all three: a network of events linked in sequence, times supplied by people with technical responsibility and the translation of those times into probability [@malcolm1959]. Aroeira Clinic used the second and the third. Its network is a straight line, which is why it hardly showed.

::: definicao The PERT model, in full
A project is a set of tasks with an order of precedence. Task $i$ takes $X_i$, an uncertain quantity between $a_i$ (best case) and $b_i$ (worst case), with most likely value $m_i$. PERT makes six choices:

1. the curve of $X_i$ is a **beta** between $a_i$ and $b_i$, peaking at $m_i$;
2. the mean is $\mu_i = (a_i + 4m_i + b_i)/6$;
3. the standard deviation is $\sigma_i = (b_i - a_i)/6$;
4. the durations are independent;
5. the project lasts as long as the path with the largest sum of means, called critical;
6. the sum along that path follows the normal curve.
:::

The drawing of the task, the three numbers and the six choices have different owners. The team answers for the numbers. The six choices come ready-made, and whoever uses the formula signs underneath them without having been told. This lesson examines them one by one: what they say, when they hold and what a mistake costs.

## Why the beta curve and not another
Richard Nicholson, in work done at the University of Maryland with Nasa support in 1971, summed up the three reasons that led to the beta. It has a single peak. It is continuous, with no jumps. And it has a beginning and an end: the task takes some time, and there is a maximum it doesn't exceed, short of catastrophe [@nicholson1971, p. 7]. The normal curve, which runs from minus infinity to plus infinity, loses on the third point. The bus never takes minus twenty minutes.

These are reasons of convenience. None of them is a measurement. Nobody had timed research tasks and found betas. There is also a gap that Nicholson himself points out: minimum, peak and maximum **do not determine** a beta. Infinitely many share the same three values, and only the formulas for the mean and the deviation pick one of them [@nicholson1971, p. 7].

```svg alt="Three curves with the same minimum 6, the same peak 10 and the same maximum 26, with different concentrations and means of 10.7, 12 and 14" legenda="All three curves give the same answers to PERT's three questions. The sharpest, in green, has a mean of 10.7; the middle one, yellow, 12; the most spread out, purple, 14. The formula picks the yellow one for you."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M40.0 210.0L45.3 175.4L50.7 170.8L56.0 168.1L61.3 166.2L66.7 164.9L72.0 163.9L77.3 163.1L82.7 162.6L88.0 162.2L93.3 162.0L98.7 161.8L104.0 161.8L109.3 161.8L114.7 161.9L120.0 162.1L125.3 162.4L130.7 162.7L136.0 163.0L141.3 163.4L146.7 163.9L152.0 164.3L157.3 164.9L162.7 165.4L168.0 166.0L173.3 166.6L178.7 167.3L184.0 168.0L189.3 168.7L194.7 169.5L200.0 170.2L205.3 171.1L210.7 171.9L216.0 172.8L221.3 173.6L226.7 174.6L232.0 175.5L237.3 176.5L242.7 177.5L248.0 178.5L253.3 179.6L258.7 180.6L264.0 181.7L269.3 182.9L274.7 184.0L280.0 185.2L285.3 186.5L290.7 187.7L296.0 189.0L301.3 190.3L306.7 191.7L312.0 193.1L317.3 194.6L322.7 196.1L328.0 197.7L333.3 199.3L338.7 201.0L344.0 202.8L349.3 204.8L354.7 207.0L360.0 210.0" fill="none" stroke="#c084fc" stroke-width="3" stroke-dasharray="6 5"/><path d="M40.0 210.0L45.3 189.8L50.7 176.7L56.0 166.4L61.3 158.1L66.7 151.4L72.0 146.1L77.3 141.9L82.7 138.7L88.0 136.4L93.3 134.8L98.7 134.0L104.0 133.7L109.3 133.9L114.7 134.7L120.0 135.8L125.3 137.3L130.7 139.1L136.0 141.2L141.3 143.4L146.7 145.9L152.0 148.6L157.3 151.3L162.7 154.2L168.0 157.1L173.3 160.0L178.7 163.0L184.0 166.0L189.3 168.9L194.7 171.8L200.0 174.7L205.3 177.5L210.7 180.2L216.0 182.8L221.3 185.3L226.7 187.7L232.0 190.0L237.3 192.2L242.7 194.2L248.0 196.1L253.3 197.9L258.7 199.5L264.0 201.0L269.3 202.4L274.7 203.6L280.0 204.7L285.3 205.7L290.7 206.5L296.0 207.3L301.3 207.9L306.7 208.4L312.0 208.9L317.3 209.2L322.7 209.5L328.0 209.7L333.3 209.8L338.7 209.9L344.0 210.0L349.3 210.0L354.7 210.0L360.0 210.0" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray=""/><path d="M40.0 210.0L45.3 209.3L50.7 204.9L56.0 195.0L61.3 180.0L66.7 161.4L72.0 141.1L77.3 121.2L82.7 103.3L88.0 88.6L93.3 78.0L98.7 71.8L104.0 69.8L109.3 71.6L114.7 76.8L120.0 84.6L125.3 94.4L130.7 105.4L136.0 117.1L141.3 128.9L146.7 140.3L152.0 151.1L157.3 161.0L162.7 169.8L168.0 177.6L173.3 184.2L178.7 189.8L184.0 194.5L189.3 198.2L194.7 201.2L200.0 203.6L205.3 205.4L210.7 206.7L216.0 207.7L221.3 208.5L226.7 209.0L232.0 209.3L237.3 209.6L242.7 209.7L248.0 209.8L253.3 209.9L258.7 209.9L264.0 210.0L269.3 210.0L274.7 210.0L280.0 210.0L285.3 210.0L290.7 210.0L296.0 210.0L301.3 210.0L306.7 210.0L312.0 210.0L317.3 210.0L322.7 210.0L328.0 210.0L333.3 210.0L338.7 210.0L344.0 210.0L349.3 210.0L354.7 210.0L360.0 210.0" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 4"/><path d="M30 210H372" stroke="#94a3b8" stroke-width="2.5"/><path d="M104 60V216" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="3 4"/><text x="40" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="104" y="232" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">10</text><text x="360" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">days for the move (same ends, same peak)</text><text x="192" y="56" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">mean 10.7</text><text x="192" y="82" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">mean 12</text><text x="192" y="108" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">mean 14</text></svg>
```

Stay with the drawing for a moment. The three workshop questions, "best, likely, worst?", received the same answers in all three curves. The mean runs from 10.7 to 14 days. The difference lies in a fourth piece of information, which nobody asked the team for: **how confident are we in the likely value?** PERT answers for you, with the weight of 4.

Colleagues at the time found it odd too. In 1962 Charles Clark, one of the four authors of the original paper, published a two-page note to answer the question he was asked most: where did the statements about the curve of a task come from? The note's abstract admits that the analytic details of the first paper confused many analysts [@clark1962]. In the same year, Frank Grubbs showed that the conditions for PERT's mean and variance to hold are rather restrictive, and discussed the subjective nature of the problem [@grubbs1962]. Further on, "Line by line" proves exactly what those conditions are: three shapes of curve are left in an infinite universe.

## What "a 52% chance" means for something that happens once
The clinic will change its diary once. There won't be 5,000 changes. So what does it mean to say that 52 in every 100 would finish by day 25?

There are two readings, and they are not equivalent.

**Frequency.** The chance is the share of times something happens when the experience is repeated. It is the reading for the bus, which runs every day. It needs a set of similar cases.

**Degree of belief.** The chance measures how much an informed person would bet on it. It is the only reading that fits a project with no precedent. It isn't "mere opinion": it can be held to account, provided the same person gives many chances about many things and somebody checks how many happened.

PERT was born for the second case. Nicholson reserves the critical path with fixed durations, CPM, for projects with plenty of accumulated experience, and PERT for unique tasks in which, in his words, creativity has to be estimated [@nicholson1971, p. 2]. The sum, however, is done with the tools of the first case: adding variances, the normal curve, percentages. **The final number looks like a frequency and contains a belief.** Whoever receives it is rarely told about the switch.

This has a practical consequence. A percentage of belief only deserves trust if someone checks it afterwards. The clinic needs to keep the nine numbers and write down what happened. Without that record, the second change of system will start from zero, with the same appearance of method.

## What each discipline sees in the same three numbers
PERT is taught as a management topic. Those who studied it seriously came from at least four places, and each one sees a problem of its own.

**Statistics** sees an approximation. It asks how far the calculated mean and variance are from the true ones. This is the tradition of Grubbs, of Keefer and Bodily and of nearly all of "Line by line".

**The psychology of judgement** sees a questionnaire. For it, the three numbers are answers to questions, and answers change with the wording, the order and who is in the room. The error in the formula is small beside the error in the input. This is the tradition of Connolly, Dean and Jørgensen.

**Computing** sees a counting problem on a network, hard in the general case. It doesn't even discuss where the curves came from. Curiously, this is the part of PERT that has travelled furthest: predicting whether an electrical signal crosses a circuit in time, when each stretch of the chip has an uncertain delay, is the same longest-path sum [@ando2026].

**Political science** sees an instrument of power. It asks who gains when a plan comes out with a probability beside it. This is Sapolsky's tradition.

The four rarely cite one another. The result is that each improves its own part by assuming the others are settled. The statistician fine-tunes the weight of 4 with "perfect" points. The psychologist improves the points and hands them to the same formula. This lesson tries to keep all four at the table, because the clinic needs all four answers on the same day.

## Neighbours that get confused with PERT
| Technique | What goes in per task | What comes out | When it fits |
|---|---|---|---|
| Critical path (CPM) | one duration | one date and the slack | repeated work, with measurements |
| PERT | three points | a mean date and a chance | new work, one dominant path |
| Triangular mean | three points | mean and deviation | same as PERT, with more weight on the ends |
| Network simulation | three points or a curve | the distribution of the date | parallel paths, shared causes |
| The team's history | finished items | the distribution of the date | work that resembles the past |

The last row belongs to [aula:previsao]. Choosing the range and how to put it to whoever decides are in [aula:faixa]. Where to keep the margin is the theme of [aula:buffer] and [aula:critico]. Here we stay with the formula, the network and what they hide.

Look at the third row. The triangular mean divides by three: $(a+m+b)/3$. For the clinic it gives 14, 8 and 7 days, 29 in total. PERT gives 25. The nine guesses are the same, and the choice between two textbook formulas moves the deadline by four days. It is the same distance that separated Helena's 21 from Tomas's 25. The discussion in the room was about the first difference. Nobody noticed the second.

## The technique made famous by a project that didn't use it
PERT was created for Polaris, the United States navy programme that put missiles in submarines at the end of the 1950s. The original paper describes a system for informing management about progress, the validity of plans and the effect of changes [@malcolm1959]. Polaris worked, and the technique kept a good share of the credit.

Harvey Sapolsky, a political scientist at MIT, interviewed people who took part and published a different version in 1972. The book's official presentation sums it up: PERT, which gave the programme a worldwide reputation for innovation in management, served to protect the programme from outside interference as much as it served as a management tool [@sapolsky1972]. Forty years later, Mats Engwall reread the study and was more direct: PERT never played the role in Polaris that is usually claimed for it. Engwall asks why research on project management ignored this for so long [@engwall2012].

The story doesn't prove that the sum is wrong. It proves that **the success of Polaris is no evidence in its favour**. The distinction applies to almost every management method with a heroic origin story.

Engwall also offers a way out for those who wonder why the technique survived. A plan has three functions besides forecasting: it coordinates groups that don't speak the same language, it lends legitimacy to whoever presents it, and it helps people to imagine a future together [@engwall2012]. The meeting at Aroeira fulfilled the first. Tomas's question got Lia to talk about the duplicate records. That result didn't depend on the weight of 4.

::: debate Conversation or calculation?
**For one side,** the value of PERT lies in the question about the worst case. The formula is a pretext, and any other would do.
**For the other,** without the sum the conversation never reaches the contract. Someone has to say a number, and a number with a known rule can be audited.
**This lesson's position:** both are useful and should be judged separately. A workshop that reveals a hidden risk was worth it even with the wrong formula. A 95% probability has to defend itself on its own, however pleasant the meeting was.
:::

# imagine
## What the bus teaches and what it hides
**Where it works.** The journey time has a floor and almost no ceiling. Clear traffic saves five minutes; an accident costs forty. A quantity that can get much worse than it can get better has its mean above the usual value. That is why adding the likely values misleads.

**Where it misleads.** You know the bus. You have made the journey hundreds of times, and the "usual" came from the memory of many days. The clinic has never changed its diary. Tomas's "most likely" is a picture of what he expects, not the peak of a chart of measurements. The two sentences use the same word for things of very different quality.

**What it hides.** Sixty minutes is the worst day you remember. The worst possible day is another matter: the strike, the flood, the route withdrawn. PERT asks for the **maximum**, and people reply with the worst they can recall. The distance between the two is one of the technique's greatest defects, and the next section shows how large it is.

There is one more detail. The bus arrives and that is that. In a project, whoever is running late reacts: cuts scope, asks for help, works at night. The duration of a task is partly a decision. No beta curve knows that.

# preveja
## Three intuitions that fail in the same way for almost everyone
The question in the first pass catches the first one: **adding the likely values looks neutral**. Each term is reasonable, so the total ought to be reasonable too. The flaw is that the peak of a sum is not the sum of the peaks. Means add up; most likely values don't.

The second: **the range of the total looks like the sum of the ranges**. If each task can reach its worst case, the project could reach the sum of the worsts: 26 + 14 + 13 = 53 days. It could, and it almost never will. To get there, all three tasks have to go wrong at once. Tomas's colleague made a mild version of this mistake by adding deviations.

The third goes the other way: **if each branch has 52%, the whole seems to have 52%**. This is the challenge of the two branches. The chance for the whole falls below 30%, with nothing having become harder.

People who miss all three tend to be left with a coherent and false picture: a plan in which deviations pile up in line and parallel work costs nothing. Reality is almost the reverse.

## "Worst case" and "90% sure" come out too narrow
The formula divides the range by six. If the range supplied is short, everything that follows shrinks with it. Research has measured how short it tends to be.

Terry Connolly and Doug Dean asked people who were programming to estimate their own working time. Almost **half** of the outcomes fell in the 1% tails of the curves they gave, where 2 in every 100 should have landed. The tightness didn't improve with splitting into parts, with a different order of questions or with training. It improved when the procedure led people to think of generous limits [@connolly1997].

Magne Jørgensen, Karl Halvor Teigen and Kjetil Moløkken went to real projects. They looked at more than 100, in 6 organisations, and found records that allowed the interval to be compared with what happened in only 3. In those three, the minimums and maximums, which the teams had said were very unlikely to be exceeded, contained the actual effort in 33%, 44% and 21% of the 49 activities [@jorgensen2004, p. 7-8]. That is only three projects, and the authors warn that it is too few to measure the size of the problem in industry. The direction matches the other studies.

The same work contains a figure that is almost never quoted and matters a great deal to this lesson. The **total** of the three projects deviated from the estimate by 15%, 6% and 13% [@jorgensen2004, p. 7]. The parts were badly wrong and the sums came out reasonable. This is offsetting between tasks at work: an excess here, something left over there. The sum forgives what the terms get wrong, as long as the errors don't all point the same way.

::: exemplo What a short range costs in the formula
Suppose a task whose duration follows the normal curve with a deviation of 10 days. Someone gives the "best" and the "worst" and, without knowing it, supplies the points that leave 10% outside on each side. The distance between them is 25.6 days. PERT works out 25.6 ÷ 6 = 4.3 days of deviation. The true figure is 10. **The formula sees less than half of the uncertainty.**
If the person gives the points that leave 5% on each side, the calculation comes to 5.5. It is still close to half.
:::

That is why later manuals changed the divisor. When the points supplied leave 5% on each side, you divide by something near 3.25; when they leave 10%, by something near 2.65 [@keefer1983, p. 597]. The repair asks for no extra work from the team. It asks for the question to say what it wants: "a value that only 1 in 10 changes would exceed" instead of "the worst case".

## Changing the question helps more than asking for care
Jørgensen tested a change in how the question is put. In the traditional mode, the person receives the confidence and supplies the limits: "give a minimum and a maximum with 90% certainty". In the inverted mode, the person receives the limits and supplies the confidence: "what is the chance of exceeding twice the estimate?". In 70 projects at two Norwegian companies, assigned at random, the traditional mode promised 90% and got 74% right. The inverted one promised 88% on average and got 87% right [@jorgensen2004b, p. 7-13].

The paper names PERT as an example of the traditional mode [@jorgensen2004b, p. 3]. There are limits to respect: the inverted group had 23 projects, against 47 in the other, and both modes were equally weak at telling more uncertain projects from less uncertain ones. The change corrects the overall level of confidence. It doesn't teach anyone to see where the danger is. Training that skill belongs to [aula:faixa].

At the clinic, the inverted version goes like this. Instead of "what is the worst case for the move?", Tomas says: "imagine that 26 days have gone by and it isn't finished. In 10 changes like this one, in how many would that happen?". If Lia answers "about two", then 26 is not the worst case. It is the value that leaves 20% outside, and the PERT sum needs a different divisor.

# rodar
## The same clinic, forty thousand times
The program below redoes Tomas's sum by drawing durations at random instead of adding means. Each task gets a curve; each change adds three draws; the result is sorted, and the 95% position is read straight from the list. Run it and compare the three rows.

```python rodar
from random import Random

TASKS = [(6, 10, 26), (4, 6, 14), (3, 5, 13)]


def beta(s, a, m, b):
    f = (m - a) / (b - a)
    return a + (b - a) * s.betavariate(1 + 4 * f, 5 - 4 * f)


def triangular(s, a, m, b):
    return s.triangular(a, b, m)


def changes(curve, branches=1, n=40_000):
    s = Random(2026)
    return sorted(max(sum(curve(s, *t) for t in TASKS) for _ in range(branches)) for _ in range(n))


def summary(name, days):
    mean = sum(days) / len(days)
    by25 = sum(d <= 25 for d in days) / len(days)
    p95 = days[int(0.95 * len(days))]
    print(f"{name:<22}{mean:5.1f}{by25:7.0%}{p95:7.1f}")


print(f"{'':<22} mean  by 25   95%")
summary("PERT beta", changes(beta))
summary("triangular", changes(triangular))
summary("two branches, beta", changes(beta, branches=2))
```

**The first row confirms the formula.** With the beta that PERT assumes, the mean is 25 days and the 95% deadline falls at 32.5. The sum on the board gave 31.7. The difference, under a day, has two causes. The true deviation of that beta is 4.2, not 4.1. And the sum of three lopsided tasks still leans a little to the right, which the normal curve can't represent. Tomas called the approximation rough. In this case it is rather good.

**The second row shows the price of an invisible choice.** The nine numbers are the same. Swap the curve for a triangle and the mean goes to 29 days, the chance of finishing by day 25 falls from 53% to 25%, and the 95% deadline passes 38. Neither curve was observed. Anyone who presents the 32 with conviction should be able to say why they didn't use the triangle.

**The third row is the challenge of the two branches.** The same tasks, done twice at the same time. The chance by day 25 falls to 28%, and the mean rises by 2.4 days. The formula would go on writing 25.

What the simulation does **not** do is check the guesses. If the 26 for the move is wrong, all three rows are wrong to many decimal places. Drawing forty thousand times reduces the error of the draw and leaves the error of the input untouched.

## What changes when the tasks have something in common
The list of assumptions in the first pass said that "none influences another". Suppose Lia takes part in all three tasks. If she falls ill, everything slips. The measure of this is **correlation**, a number between −1 and 1. Zero means that knowing about one delay doesn't help to predict the other. One means that the deviations move in lockstep.

With the same correlation $\rho$ between all pairs, the variance of the total is
$$ \sigma^2 = \sum_i \sigma_i^2 + 2\rho \sum_{i<j} \sigma_i \sigma_j $$

For the clinic, the first sum is 16.7 and the second is 13.9. The rest is arithmetic.

| Correlation | Deviation of the total | 95% deadline by the normal curve |
|---|---|---|
| 0 | 4.1 | 31.7 |
| 0.2 | 4.7 | 32.8 |
| 0.5 | 5.5 | 34.1 |
| 0.8 | 6.2 | 35.3 |
| 1 | 6.7 | 36.0 |

The mean stays at 25 in every row. **Correlation moves the width, not the centre.** That is why it goes unnoticed in meetings that only look at the mean, and turns up as a surprise for whoever needs a safe deadline.

The cost guide from the United States government's audit office gives an example that behaves the same way. In a programme with a central value of 2.611 billion dollars, including correlation took that centre to 2.612. The value that covers 80% of cases rose by 24 million [@gao2020, p. 157]. The guide recommends putting in some correlation, even an approximate one, rather than leaving zero by omission [@gao2020, p. 158]. It is sensible advice because **zero is an estimate too**, and usually the hardest to defend: people, environments and suppliers tend to be shared.

```svg alt="Four horizontal bars with deadlines of 31.7, 34.1, 36.0 and 42.8 days, all above the mean of 25" legenda="Four answers to the same question: which day gives 95% confidence? The three tasks and the nine numbers are the same. Only the assumptions about them change."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#e6edf3" text-anchor="start">normal curve, independent tasks</text><rect x="20" y="38" width="159" height="20" rx="4" fill="#34d399"/><text x="187.1" y="54" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">31.7</text><text x="20" y="82" font-size="15" fill="#e6edf3" text-anchor="start">normal curve, correlation of 0.5</text><rect x="20" y="90" width="190" height="20" rx="4" fill="#6aaeff"/><text x="218.3" y="106" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">34.1</text><text x="20" y="134" font-size="15" fill="#e6edf3" text-anchor="start">normal curve, all late together</text><rect x="20" y="142" width="215" height="20" rx="4" fill="#facc15"/><text x="243.0" y="158" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">36.0</text><text x="20" y="186" font-size="15" fill="#e6edf3" text-anchor="start">no curve assumed, independent</text><rect x="20" y="194" width="303" height="20" rx="4" fill="#fb8b8b"/><text x="331.4" y="210" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">42.8</text><path d="M92 38v20" stroke="#0f1419" stroke-width="3"/><path d="M92 90v20" stroke="#0f1419" stroke-width="3"/><path d="M92 142v20" stroke="#0f1419" stroke-width="3"/><path d="M92 194v20" stroke="#0f1419" stroke-width="3"/><path d="M92 218v14" stroke="#e6edf3" stroke-width="3"/><text x="92" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">mean: 25</text></svg>
```

The bottom bar answers those who refuse to assume any curve. The sum behind it is in the next section.

## How to ask: half an hour per large task
The first pass charges half an hour per task. Here is a guide for it. The order matters more than the minutes, which are this lesson's suggestion.

1. **Define the end (5 min).** Does "move finished" mean data copied or data checked? Half of the disagreements about time are disagreements about what counts as finished.
2. **Start with the bad side (10 min).** Ask about delay before talking about the likely value. A number said first pulls the others towards it, and people adjust little from there.
3. **Ask for the story before the number.** "Tell me how this could take twice as long." The number comes afterwards and already carries its cause.
4. **Translate it into a chance (5 min).** "In 10 changes like this one, how many would exceed that value?" Write the answer beside it. It sets the divisor.
5. **Go to the good side (3 min).** "What would have to go right to finish in 6 days?" If the answer has four conditions, the 6 is a dream.
6. **Only then, the likely value (2 min).**
7. **Look for what is shared (5 min).** "What problem would delay this task and the others too?" Each answer is a correlation with a name.

Step 7 is the one most often missing in practice. It is also the one that yields most: a shared cause found in conversation can be dealt with, and a correlation of 0.5 in a spreadsheet can't.

## Nasa rehearses with the journey to work
Anyone following this guide for the first time should practise on something familiar. In a 2013 workshop, Nasa's cost analysis division used the same example as this lesson: the time of the journey to work. Marc Greenberg takes the person through two rounds of up to half an hour each, with a break in between [@greenberg2013, slides 11-24].

In the first round, the person says 42 minutes in the best case, 55 most likely and 80 in the worst. Then comes the question that PERT leaves out: *what is the chance of falling outside this?* The answer is 30% below 42 and 10% above 80. If so, 80 is not the worst case. For a triangle to leave 10% above 80 and 30% below 42, the maximum has to be at 101 minutes and the minimum below 2. That minimum is absurd, and the absurdity is useful: it shows that the answers don't fit together.

Between rounds, the two of them list causes (rain, an accident, roadworks, time of departure) and give each a weight. In the second, the person moves to 40, 55 and 90, and admits a 30% chance of exceeding 90. The consistent maximum becomes 144 minutes. **The most likely value didn't move, and the worst case nearly doubled compared with the first guess.**

The material ends with advice that sheds light on the choice between the two formulas. With the same three corrected points, the triangular mean gives 78 minutes and PERT gives 67. Greenberg prefers PERT when overconfidence has already been dealt with in conversation. He prefers the triangle when it hasn't, because it exaggerates the mean and partly makes up for the optimism [@greenberg2013, slide 24]. It is a rule of experience, with no statistical test beside it. Its merit is that it ties the formula to the quality of the conversation that came before.

## Checking afterwards: the step almost nobody takes
The clinic noted 25 and 32. Suppose the change finishes on day 34. Was the forecast wrong? With a single case there is no way to know: the plan expected to exceed 32 in 6 of every 100. The answer comes from many forecasts taken together.

The record is a table with four columns: the item, the 50% deadline, the 90% deadline and the actual day. After 20 items, count.

- Of the 20, about 10 should have finished by the 50% deadline.
- About 18 should have finished by the 90% one.

How close is "about"? If the 90% deadlines are honest, seeing 15 or fewer met out of 20 happens only about 4% of the time. Finding 13 is a strong sign of short deadlines. Finding 17 means nothing. The test is crude and free, and it answers the only question that interests management: when this team says 90%, is it 90%?

Until the record exists, use the proportion from research as a caution. In the Norwegian projects, people who said 90% were right 74% of the time [@jorgensen2004b, p. 13].

## A Brazilian case, from contract to delivery
Felipe Campos Vieira describes, in a postgraduate monograph at the Federal University of Minas Gerais, what happened to an overhead crane ordered by a steelworks in 2008 [@vieira2011, p. 34-41]. The supplier signed on 18 February and promised operation by 15 August: six months, from engineering to start-up. Each hour of delay would cost about a thousand dollars.

The project office examined the schedule, with 434 activities, and picked out 122 critical ones. For each, the group gave the best and the worst case, based on experience and on earlier deadlines. As the most likely value, it used the supplier's. It swapped the beta for the triangle and ran 10,000 simulations on 4 March.

```svg alt="Timeline from August 2008 to February 2009: contract on 15 August, simulated range from 15 September to 2 February with a mean on 8 November, and operation on 5 December" legenda="The contract date sits to the left of everything the simulation produced. What happened fell inside the light bar. Dates from Vieira (2011), as day/month."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><path d="M24 130H376" stroke="#94a3b8" stroke-width="2.5"/><rect x="86" y="118" width="280" height="24" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="136" y="118" width="132" height="24" rx="5" fill="#6aaeff"/><path d="M24 84V146" stroke="#fb8b8b" stroke-width="4"/><text x="24" y="56" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">contract</text><text x="24" y="75" font-size="15" fill="#fb8b8b" text-anchor="start">15/08</text><path d="M248 84V152" stroke="#facc15" stroke-width="4"/><text x="248.0" y="56" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">started operating</text><text x="248.0" y="75" font-size="15" fill="#facc15" text-anchor="middle">05/12</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 130H248"/></circle><text x="86.0" y="168" font-size="15" fill="#a9b7c6" text-anchor="middle">15/09</text><text x="194.0" y="168" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">08/11</text><text x="372" y="168" font-size="15" fill="#a9b7c6" text-anchor="end">02/02</text><text x="194.0" y="188" font-size="15" fill="#6aaeff" text-anchor="middle">simulated mean</text><text x="200" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">Light bar: 90% of the simulations.</text></svg>
```

The earliest date among the 10,000 was 15 September, a month after the one promised. The mean fell on 8 November. The reaction, the author writes, was bewilderment, and the analyses **fell into disrepute** [@vieira2011, p. 40]. The crane went into operation on 5 December, close to the 90% point of the simulation.

The case deserves four readings.

- **The order of events.** The simulation was ready two weeks after the contract. It couldn't change the promise, only announce that it would fail. Three points are useful before signing.
- **Where the "likely" came from.** From the supplier, who won the tender and stated the six months. The group added only the ends, and that alone moved the mean by almost three months. The ends carried the information that the central number was hiding.
- **The disbelief.** A correct and unwelcome forecast was rejected for being unwelcome. Mathematics doesn't solve that. Whoever commissions an analysis should say, beforehand, what they would do if the result were bad.
- **The size of the evidence.** It is one project, told by someone who knew the company from inside, and published after the forecast had come true. Forecasts that failed rarely become monographs. The case shows that the technique can be right. It doesn't measure how often it is.

# linhas
## Where "plus four times the likely" comes from
The recipe for the mean looks arbitrary. It can be derived, and the derivation shows what was assumed.

Put the task on a ruler from 0 to 1: the best case at 0, the worst at 1, and the likely value at $f = (m-a)/(b-a)$. A beta has two knobs, $\alpha$ and $\beta$. Call their sum $s$. For $\alpha, \beta > 1$, theory gives
$$ \text{mean} = \frac{\alpha}{s}, \qquad \text{peak} = \frac{\alpha - 1}{s - 2}, \qquad \text{variance} = \frac{\alpha\beta}{s^2(s+1)} $$

The sum $s$ measures concentration: the larger it is, the more tightly the curve hugs its peak. It is the fourth piece of information that nobody asked for.

Fix $s = 6$. The peak is $f$, so $\alpha = 1 + 4f$ and $\beta = 5 - 4f$. The mean becomes
$$ \frac{\alpha}{6} = \frac{1 + 4f}{6} $$

Back in days, multiplying by $b-a$ and adding $a$, you get exactly $(a + 4m + b)/6$. **The weight of 4 is the same as decreeing $s = 6$.** With $s = 3$, the formula would be the triangle's, $(a + m + b)/3$, and the weight of the likely value would fall to 1. With $s = 10$, it would rise to 8. A team that is very sure of its central value and a team that guessed use the same 4.

## Only three curves obey both formulas
The mean assumes $s = 6$. The deviation assumes one sixth of the range. These are two demands on the same curve. When are they compatible?

::: teorema The shapes for which PERT is exact
Among betas with $\alpha, \beta > 1$, both formulas hold at once in exactly three cases: $(\alpha, \beta) = (4, 4)$, $(3-\sqrt2,\ 3+\sqrt2)$ and $(3+\sqrt2,\ 3-\sqrt2)$. The likely value sits in the middle of the range, at 14.6% of it or at 85.4% of it.
:::

::: demonstracao
**Step 1, the mean.** The formula requires $\dfrac{\alpha}{s} = \dfrac{1}{6}\left(1 + 4\,\dfrac{\alpha-1}{s-2}\right)$. Multiply both sides by $6s(s-2)$:
$$ 6\alpha(s-2) = s(s-2) + 4s(\alpha - 1) $$
Collect the terms: $2\alpha s - 12\alpha = s^2 - 6s$, that is, $(s-6)(2\alpha - s) = 0$. The mean holds when $s = 6$ or when $\alpha = s/2$, the symmetrical curve.

**Step 2, the variance with $s = 6$.** We need $\dfrac{\alpha\beta}{36 \cdot 7} = \dfrac{1}{36}$, so $\alpha\beta = 7$. With $\alpha + \beta = 6$, the solutions are $3 \pm \sqrt2$.

**Step 3, the variance with $\alpha = \beta$.** It becomes $\dfrac{1}{4(2\alpha+1)} = \dfrac{1}{36}$, so $\alpha = 4$.

**Step 4, the peaks.** In the cases of step 2, $\dfrac{\alpha-1}{4} = \dfrac{2 \pm \sqrt2}{4}$, which gives 0.146 and 0.854. In step 3, the peak is 0.5.
:::

The proof is this lesson's. The general conclusion, that the conditions are restrictive, belongs to Grubbs [@grubbs1962]. Outside the three points, one of the formulas contradicts the other. It remains to be seen whether the contradiction matters.

With $s = 6$, the true deviation as a fraction of the range is $\sqrt{(1+4f)(5-4f)/252}$. The drawing compares that curve with the line at one sixth.

```svg alt="Arched curve of the deviation relative to the range, crossing the one-sixth line at two points near the ends" legenda="The yellow line is the deviation PERT tells you to use. The blue one is the deviation of the curve that justifies the mean. They agree only at the two green circles. The red dot is the clinic: an error of 4%."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M52 40V210H376" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M52.0 183.9L60.0 171.0L68.0 159.2L76.0 148.3L84.0 138.3L92.0 129.2L100.0 120.9L108.0 113.2L116.0 106.3L124.0 100.0L132.0 94.4L140.0 89.3L148.0 84.9L156.0 81.0L164.0 77.6L172.0 74.8L180.0 72.5L188.0 70.7L196.0 69.5L204.0 68.7L212.0 68.4L220.0 68.7L228.0 69.5L236.0 70.7L244.0 72.5L252.0 74.8L260.0 77.6L268.0 81.0L276.0 84.9L284.0 89.3L292.0 94.4L300.0 100.0L308.0 106.3L316.0 113.2L324.0 120.9L332.0 129.2L340.0 138.3L348.0 148.3L356.0 159.2L364.0 171.0L372.0 183.9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M52 122.0H372" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><circle cx="98.9" cy="122.0" r="7" fill="#0f1419" stroke="#34d399" stroke-width="3"/><circle cx="325.1" cy="122.0" r="7" fill="#0f1419" stroke="#34d399" stroke-width="3"/><circle cx="116.0" cy="106.3" r="5" fill="#fb8b8b"/><text x="212" y="56" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">deviation of the curve</text><text x="212" y="146" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">one sixth of the range</text><text x="121" y="87" font-size="15" fill="#fb8b8b" text-anchor="end">the clinic</text><text x="52" y="232" font-size="15" fill="#a9b7c6" text-anchor="start">likely at the best</text><text x="372" y="232" font-size="15" fill="#a9b7c6" text-anchor="end">likely at the worst</text><text x="212" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">where the likely value sits</text></svg>
```

For peaks between 0 and 1, the true deviation runs from 85% to 113% of what the formula says. The clinic, with $f = 0{.}2$ in all three tasks, has 104%. **Within the family $s = 6$, PERT's internal error is small.** The danger lives in the choice of family, and not in the contradiction between the formulas. It is a conclusion that helps you spend energy in the right place.

## Why it is the squares that add up
The first pass showed the rule. The reason fits in three lines. Let $D_i = X_i - \mu_i$ be the deviation of task $i$. The variance of the total is the mean of the square of the sum of the deviations:
$$ E\left[\Big(\sum_i D_i\Big)^2\right] = \sum_i E[D_i^2] + 2\sum_{i<j} E[D_i D_j] $$

The first block is the variances. The second is the cross products. If the tasks are independent, positive and negative products cancel out on average, and the block is zero. If everything runs late together, each product reaches the largest value possible.

::: teorema Tomas's colleague calculated a ceiling
Whatever the dependences, the deviation of the total never exceeds $\sigma_1 + \sigma_2 + \dots + \sigma_n$.
:::

::: demonstracao
By the Cauchy–Schwarz inequality, $E[D_i D_j] \le \sigma_i \sigma_j$. So the variance of the total is at most $\sum \sigma_i^2 + 2\sum_{i<j}\sigma_i\sigma_j = \left(\sum \sigma_i\right)^2$. Taking the root gives the result.
:::

The colleague's 6.7 days were wrong as an answer to his question and right as an answer to another: *what is the largest deviation these nine numbers allow?* He should have kept the sum and changed the note. Someone who knows nothing about dependences can present both extremes, 4.1 and 6.7, and say that the truth lies between them unless the delays offset one another by design.

## Slicing tasks manufactures precision
Here is a consequence of independence that passes for good practice. Take the move, with its range of 20 days, and divide it into $n$ equal pieces, each with one $n$th of the best, the likely and the worst case. Nothing has been learned. The mean is still 12. The deviation isn't:
$$ \sigma_{\text{total}} = \sqrt{n}\cdot\frac{20/n}{6} = \frac{3{.}33}{\sqrt n} $$

| Pieces | Deviation, if independent | Deviation, with correlation 0.2 | Deviation, with correlation 0.5 |
|---|---|---|---|
| 1 | 3.3 | 3.3 | 3.3 |
| 4 | 1.7 | 2.1 | 2.6 |
| 16 | 0.8 | 1.7 | 2.4 |
| 64 | 0.4 | 1.5 | 2.4 |

A schedule with 64 rows seems to know eight times more than one with a single row. What changed was the number of rows. The pieces of a move share the database, the person and the bad records, so the correlation between them is high by construction. With any $\rho > 0$, the deviation stops falling and settles at $\sqrt{\rho}\cdot 3{.}33$.

The practical rule: **when you split a task, the uncertainty of the total can only fall if the split brought new information.** If the 95% deadline improved and nobody found anything out, it was the formula that was fooled. Distrust enormous plans with tiny ranges.

On the other side, splitting has a good effect that the sum doesn't see. It brings forgotten work to light. Connolly and Dean's experiment warns that the tightness of the ranges doesn't improve with decomposition [@connolly1997]. Splitting is for remembering, not for narrowing.

## A deadline that doesn't depend on the curve
The last assumption, the normal curve, can be dispensed with. The price is a later deadline.

::: teorema Cantelli's inequality
If $T$ has mean $\mu$ and deviation $\sigma$, then for any $k > 0$, $\Pr[T \ge \mu + k\sigma] \le \dfrac{1}{1+k^2}$.
:::

::: demonstracao
Let $D = T - \mu$ and take $u \ge 0$. If $D \ge k\sigma$, then $(D + u)^2 \ge (k\sigma + u)^2$. By Markov's inequality applied to the square,
$$ \Pr[D \ge k\sigma] \le \frac{E[(D+u)^2]}{(k\sigma+u)^2} = \frac{\sigma^2 + u^2}{(k\sigma + u)^2} $$
The choice $u = \sigma/k$ minimises the right-hand side and gives $\dfrac{\sigma^2(1 + 1/k^2)}{\sigma^2(k + 1/k)^2} = \dfrac{1}{1+k^2}$.
:::

For at most a 5% chance of lateness, we need $k = \sqrt{19} \approx 4{.}36$. For the clinic: $25 + 4{.}36 \times 4{.}08 = 42{.}8$ days. That is the red bar in the earlier drawing.

Nobody should promise 43 days because of this. The number is useful as a measure of what is being assumed. From the 32 on the board to 43 there are 11 days, and they rest only on the belief that the curve is bell-shaped. When the deadline involves somebody's health or a large penalty, it is worth knowing how much of the plan leans on a curve that nobody checked.

And why did the normal work so well in the simulation? Because a sum of independent terms, similar in size and without overlong tails, tends towards it. Three terms already leave little asymmetry: 0.39, on a scale where the normal is 0. If one task were much larger than the others, the sum would look like that task, and the normal would be further out.

## Two paths: why the plan loses before it starts
Now the network stops being a line. Each path $j$ has duration $Y_j$, and the project takes $\max_j Y_j$. PERT works out the mean of each path and keeps the largest. The quantity that matters is a different one: the mean of the largest.

::: teorema PERT's date is a floor
$\displaystyle \max_j E[Y_j] \le E\left[\max_j Y_j\right]$, with equality only when one and the same path is the longest with probability 1.
:::

::: demonstracao
Let $c$ be the path with the largest mean. In every realisation, $Y_c \le \max_j Y_j$. Taking means, $E[Y_c] \le E[\max_j Y_j]$, and the left-hand side is $\max_j E[Y_j]$. If they are equal, the difference $\max_j Y_j - Y_c$ is never negative and has mean zero, so it is zero with probability 1: $c$ is always the longest.
:::

The argument follows Rolf Möhring's, who credits Fulkerson with the original observation [@mohring2001, p. 80-81]. It doesn't depend on the beta, on the normal or on independence. Even with perfect guesses, **the date PERT writes down is the most optimistic one compatible with them.** Ernst Roos and Dick den Hertog reached the same point from another direction: among all curves with those means, PERT's value is the best case [@roos2021, p. 920].

Nicholson gives an example you can check on a napkin: two identical paths, each with mean 6. The mean of the larger is 6.89, almost 15% above [@nicholson1971, p. 28-30]. The size of the error grows with the number of similar paths and with the deviation of each. For $n$ independent paths with the same normal curve, the mean of the largest sits above the common mean by 0.56 deviations with two, 0.85 with three, 1.16 with five and 1.54 with ten.

```svg alt="Bars falling from 50% with one path to 25, 12.5, 6.3 and 3.1% with two to five paths" legenda="Chance of everything being ready on the mean day, when each path is symmetrical and independent. The date PERT writes down doesn't change; the chance of meeting it does."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="52" y="50" width="44" height="150" rx="4" fill="#6aaeff"/><text x="74" y="42" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">50%</text><text x="74" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="120" y="125" width="44" height="75" rx="4" fill="#6aaeff"/><text x="142" y="117" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">25%</text><text x="142" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="188" y="162" width="44" height="38" rx="4" fill="#6aaeff"/><text x="210" y="154.5" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">12.5%</text><text x="210" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="256" y="181" width="44" height="19" rx="4" fill="#6aaeff"/><text x="278" y="173.1" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">6.3%</text><text x="278" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="324" y="191" width="44" height="9" rx="4" fill="#6aaeff"/><text x="346" y="182.7" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">3.1%</text><text x="346" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M36 200H384" stroke="#94a3b8" stroke-width="2.5"/><text x="210" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">equal parallel paths</text><text x="248" y="60" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">each path has a 50%</text><text x="248" y="80" font-size="15" fill="#facc15" text-anchor="middle">chance on the mean day</text></svg>
```

Correlation, the villain of the previous section, brings relief here. If the clinic's two branches share the same person and run late together, the chance of opening by day 25 rises from 28% to about 33% when the correlation between the totals is 0.3, and to 38% when it is 0.6. At the limit, with everything in lockstep, it returns to 53%: two paths that are always equal form a single path. **The same shared cause widens the range of a sequence and reduces the waiting between parallels.** Anyone who adjusts the correlation "to be safe" needs to know which of the two effects dominates in their network.

## The exact sum is hard in a precise sense
If the mean of the largest is what matters, why not calculate it? Nicholson tried in 1971, with a program that stores the whole curve of each event and combines curves in series and in parallel. He shows that the result can lose the shape of its parts: two curves with a single peak, in parallel, can produce one with two peaks [@nicholson1971, p. 35-36].

The obstacle has a name. Jane Hagstrom proved in 1988 that calculating the chance of a project finishing by a given date, with independent durations that take finitely many values, is a **#P-complete** problem [@mohring2001, p. 82]. The class #P collects problems of counting solutions. Counting is at least as hard as deciding whether any exists, and no method is known that solves these problems quickly on large networks.

The idea of the proof is beautiful and fits in a paragraph. Imagine a road network in which each stretch may be blocked, with some chance. Calculating the probability that an open route still exists from origin to destination is a problem known to be hard. Now turn each stretch into a task: blocked becomes a duration of zero, open becomes a positive duration chosen so that all complete paths have the same length $L$. The project takes $L$ if, and only if, some path is entirely open. Whoever could quickly calculate the chance of the date could quickly calculate the chance for the roads [@mohring2001, p. 83].

Möhring records one open corner: how hard it is to calculate the **mean**, when tasks can take more than two values, had not been settled [@mohring2001, p. 82]. And research goes on. Ei Ando showed in 2026 that the problem is still hard even when all tasks have the same continuous, independent curve, and that it becomes tractable on networks with a tree-like structure [@ando2026].

For the clinic, the news is reassuring. "Hard" refers to the exact answer on large networks. A simulation with $n$ draws gets a probability wrong by something of the order of $0{.}5/\sqrt n$. With 40,000, that is 0.25 of a percentage point, whatever the size of the network. The theory explains why nobody sells an exact formula, and why drawing at random is a respectable choice and not laziness.

## And if the curve is wrong, what does it cost?
Roos and den Hertog turned the doubt into a sum. Instead of testing another curve, they asked: given the minimum, the mean and the maximum of each task, what is the worst possible mean for the project, among **all** curves? They applied it to 480 test networks with 30 tasks. When each duration could exceed its mean by up to 15%, the worst case was on average less than 1% above PERT, and always below 3% [@roos2021, p. 919 and 925]. They conclude that knowing the mean and the limits matters far more than knowing the shape of the curve.

The result absolves the beta and leaves three caveats, which the authors themselves write down. The tasks are assumed independent. The mean is assumed correct. And the range is narrow: from 95% to 115% of the mean. The clinic's tasks run from 50% to 217%. When the authors widened the range to 85% to 145%, the difference grew in more or less the same proportion [@roos2021, p. 925].

Put that together with what we have seen. **The shape of the curve matters little when the mean is right. The choice of shape matters a lot when it is what produces the mean.** PERT is in the second case: nobody supplies the mean, and the formula invents it from the peak.

## Which day to promise: the right chance comes from the cost of being wrong
The first pass left Helena facing three dates and a question: what costs more, paying for days left over or being without a diary? The question has an answer in the form of a sum.

Let $c_s$ be the cost of each spare day and $c_f$ the cost of each day short. If the promised date is $d$ and the work finishes at $T$, the expected cost is
$$ C(d) = c_s\,E[(d-T)^+] + c_f\,E[(T-d)^+] $$
where $(\cdot)^+$ takes the value inside when it is positive, and zero when it isn't.

::: teorema The best date is a percentile
For continuous $T$, $C(d)$ is smallest when $\Pr[T \le d] = \dfrac{c_f}{c_s + c_f}$.
:::

::: demonstracao
Increase $d$ by a very small amount, $\varepsilon$. With chance $\Pr[T \le d]$, the work has already finished and you pay $c_s\varepsilon$ more. With chance $1 - \Pr[T \le d]$, it hasn't finished and you save $c_f\varepsilon$. The slope of the cost is $c_s\Pr[T\le d] - c_f(1 - \Pr[T \le d])$. It starts negative and only grows with $d$. The minimum is where it equals zero, which gives the expression.
:::

It is the same sum as that of someone deciding how many newspapers to buy in the morning without knowing how many will sell. Applied to Aroeira with invented numbers: each extra day of the old contract costs £400, and each day without a diary, in rebooking and reception hours, £3,600. The right chance is $3600/4000 = 90\%$. In the simulation, that falls near day 31.

| Date promised | Chance of meeting it | Expected cost of the error |
|---|---|---|
| 21 | 18% | £15,600 |
| 25 | 53% | £6,800 |
| 31 | 91% | £3,200 |
| 32 | 94% | £3,300 |
| 36 | 99% | £4,500 |

Promising day 21 costs almost five times the best. Between 31 and 32 the difference isn't worth the argument. The curve is steep on the short side and almost flat on the long side, which is typical when falling short costs more than having some left over. **When in doubt, err on the cheap side.**

The mean, 25, would be the right choice in only one kind of case: when spare days and missing days cost about the same. Using the mean out of habit declares that equality without noticing. The table also leaves out what has no price. If a day without a diary could leave someone without urgent care, the decision stops being about cost, and the clinic needs a plan for the day without a system, whatever the date.

## Where to spend the next half-hour
Variances tell us something else that is useful: where the uncertainty comes from. At the clinic, the move contributes 11.1 of the 16.7, or **two thirds** of the total. The other two share the remaining third.

Suppose an afternoon spent looking at the records shows few duplicates, and the worst case for the move falls from 26 to 16. Its mean goes from 12 to 10.3, and its deviation from 3.3 to 1.7. The project's 95% deadline moves from 31.7 to 28.1 days. The same afternoon spent on the screens would come nowhere near that.

Because contributions enter squared, a task with twice the range weighs four times as much. The list of those that deserve attention is almost always short. In a network with parallels the sum changes: how often the task falls on the longest path matters too, and simulation tells you that. The value of investigating before deciding is the theme of [aula:cone].

## What can be guaranteed when tasks depend on one another
Almost all of the theory above assumes independence. Dimitris Bertsimas, Karthik Natarajan and Chung Piaw Teo tackled the general case: given the means, variances and covariances of the tasks, and nothing else, what is the largest possible mean lateness? They frame the question as an optimisation problem and note that the exact version runs into a computational difficulty. A relaxed version gives bounds that can be calculated, tighter in their examples than earlier ones [@bertsimas2002, p. 1-3].

The number of conditions in the method grows with the number of paths in the network [@bertsimas2002, p. 3], and paths multiply fast. It is a research tool. What it teaches those who won't use it is the question: "what can I promise with what I really know?". PERT answers the opposite one, "what would I promise if six assumptions were true?".

# quebre
## The formula's toughest test, redone here
In 1983 Donald Keefer and Samuel Bodily compared three-point recipes. They took 78 beta curves of varied shapes, gave each recipe the exact points it asks for and measured the error. The original PERT was among the worst: an average error of 41.7% in the mean and 549% in the variance. A new recipe, using the 5%, 50% and 95% points, was wrong by 0.02% and 0.46% [@keefer1983, p. 601-602]. The abstract says that PERT and the triangle fare poorly, and that is how the study tends to be remembered.

A result of such force asks to be redone. The program below uses the closed formula for betas, with no random draws.

```python rodar
SHAPES = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30, 60]


def errors(p, q):
    n = p + q
    mean, var = p / n, p * q / (n * n * (n + 1))
    likely = (p - 1) / (n - 2)
    pert = (0 + 4 * likely + 1) / 6
    return (
        abs(pert - mean) / mean,
        abs(1 / 36 - var) / var,
    )


def table(name, shapes):
    es = [errors(p, q) for p in shapes for q in shapes if p <= q]
    m = sum(e[0] for e in es) / len(es)
    v = sum(e[1] for e in es) / len(es)
    print(f"{name:<22}{len(es):3}{m:9.1%}{v:9.0%}")


print(f"{'':<22}  n     mean  variance")
table("all shapes", SHAPES)
table("shapes up to 6", [f for f in SHAPES if f <= 6])
```

The first row reproduces the paper. The second tells the rest of the story. When only the 15 moderate shapes are considered, with parameters up to 6, the error in the mean falls to 2.6%.

What are the other 63? Shapes such as the one with parameters 2 and 60, in which the whole mass is squeezed near the beginning and the theoretical maximum, at 1, practically never happens. On those curves the exact worst case says nothing about what is likely, and a formula that uses it goes badly wrong. **The study measures the damage done by asking for absolute extremes.** It doesn't show that the weight of 4 is 42% out on an ordinary task.

The two rows teach different things. If the team understands "worst case" as a physical maximum, the first row is the risk. If it understands "pretty bad, but I have seen it happen", the task falls near the second, and the defect becomes another one: the deviation comes out small. The variance is 22% out even on the moderate shapes.

Imran Khan, Eric Bickel and Robert Hammond returned to the subject in 2023, comparing the triangle and PERT with other curves of the same interval and the same peak. They conclude that the errors are significant, and that curves defined by the **median** fit better than those defined by the peak [@khan2023]. The median is also a clearer thing to ask for: "a value such that half of the changes would finish before it and half after".

::: exemplo The recipe that won the comparison
Ask for three values: one that only 5% of cases would fall below ($p_5$), the middle one ($p_{50}$) and one that only 5% would exceed ($p_{95}$). The approximate mean is
$$ 0{.}185\,p_5 + 0{.}63\,p_{50} + 0{.}185\,p_{95} $$
If Lia and Tomas said 7, 11 and 20 for the move, the result would be $1{.}30 + 6{.}93 + 3{.}70 = 11{.}9$ days. The sum is as short as PERT's, and the question has an answer that can be checked later. Keefer and Bodily warn that it also degrades on very lopsided curves [@keefer1983, p. 603].
:::

## What turns up when someone measures real tasks
The beta was chosen without data. There is some today.

**Delays in construction.** Alexei Vazquez and colleagues gathered 180 schedules, with about 300,000 completed activities and 100,000 late ones. The size of the delay grows in proportion to the planned duration. Once four factors are discounted, what is left follows a **lognormal**, the curve in which causes multiply instead of adding up [@vazquez2024, p. 5-9]. With fewer factors, the statistical test rejected the fit; with all four it passed narrowly, and the authors say they couldn't fully rule out overfitting before a further test. They work at a company that sells schedule analysis.

**Reported durations.** Mario Vanhoucke and Jordy Batselier used 83 projects, mainly in construction, with 5,068 activities. The lognormal fitted there too, and only after a revealing precaution: removing activities recorded as "on time". Depending on the criterion, these were 27% to 46% of the total [@vanhoucke2019, p. 20-21]. No continuous curve produces so many things finishing on exactly the planned day.

The authors explain the pile-up by two habits. One is rounding. The other is the **Parkinson effect**: those who finish early don't say so, or use up the time that was left [@vanhoucke2019, p. 5]. Think about what this does to PERT. The sum assumes that one task finishing early makes up for another finishing late. If early finishes vanish from the record and from the diary, only delays travel. The offsetting that held the total together disappears.

**Durations of surgery.** Outside projects, there is a field that has measured duration for decades, because an idle theatre costs a great deal. David Strum, Jerrold May and Luis Vargas examined 40,076 operations at a large teaching hospital, separated into 1,580 combinations of procedure and anaesthesia. The lognormal described the times better than the normal. They also note that rounding, mixtures of different cases and extreme values can make a test reject the right curve [@strum2000].

The resemblance between a building site and an operating theatre suggests a common mechanism. When the causes of delay multiply (a sicker patient *and* equipment that fails *and* an incomplete team), the result has a long right tail. When they add up, the tail is short. PERT treats each task as if there were a wall at the worst case.

::: limite What these measurements don't reach
The first two are building works, with detailed schedules and repeated activities. A clinic changing its diary belongs to another world. And what was measured was the ratio between actual and planned, in which the plan already carries the vices of whoever made it. We did not find, in this search, a public data set in which three points had been collected beforehand and compared with the actual duration of hundreds of software tasks.
:::

Lognormal or beta: does it make a difference? At the ends, yes. The beta has a maximum, and beyond it the chance is zero. The lognormal has none: enormous delays are rare and possible. For the 50% deadline the two almost agree. For the 99% one, the beta reassures too much.

## A thesis that compared PERT with something else
Giuliani Garbi, in a doctorate at Brazil's National Institute for Space Research, proposed a technique in which variation in duration and variation in cost influence each other, and tested it on the assembly, integration and test stage of the CBERS-4 satellite. The plan was 151 days; the actual figure was 189. The new technique pointed to 219 as the most likely value, and PERT to 204. The thesis concludes that the new one was more suitable in this example [@garbi2016, p. 165-175].

Read the method section before accepting it. For PERT, the three points were 151, 204 and 296 days. The text states that the 500 samples were generated from the **optimistic and pessimistic** values, and obtained a mean of 223 and a deviation of 41.6 [@garbi2016, p. 166-167].

Check that against what you have learned. PERT's formula gives a mean of $(151 + 4 \times 204 + 296)/6 = 210{.}5$ and a deviation of $145/6 = 24{.}2$. A curve that treats all values between 151 and 296 as equal has a mean of 223.5 and a deviation of $145/\sqrt{12} = 41{.}9$. The thesis's numbers are those of the second. The most likely value was left out of the draw. **What lost the comparison was a flat curve, not PERT.** This reading is the lesson's, made from the published figures.

The episode doesn't diminish the proposal, which has other tests. It shows two traps for anyone reading comparisons. The first: check whether the defeated competitor was built the way the manual says. The second: a single project can't decide between two distributions. Finishing in 189 is compatible with both, and with many others. Comparing forecasts expressed as chances takes many cases.

## The work that isn't in the network
The six choices speak of the tasks that were drawn. A good share of lateness comes from those that weren't.

Tyson Browning, at MIT, organised the sources of schedule uncertainty in aerospace projects, from the literature and from interviews. The duration of each task is one of them. The others are the number of planned iterations, the number of **unplanned** iterations and how complete the list of tasks is [@browning1998, p. 2-3]. PERT takes care of the first and assumes the rest are settled.

The assumption is in the drawing itself. The network has no cycles: a finished task never reopens. Soo-Haeng Cho dealt with this in a master's thesis at MIT, with a model that takes three points per task, like PERT, and allows the result of one to send another back for rework. In the example of an unmanned aircraft, with 14 tasks, the mean duration was 146.8 days. When the same three points were read as 10% and 90%, instead of minimum and maximum, it rose to 152.2, and the deviation went from 17.0 to 20.1 [@cho2001, p. 86-88].

At the clinic, the loop has a familiar face: reception, during training, finds that the screen doesn't show the insurance details, and the screen reopens. No value between 4 and 14 days represented that, because the question was about *making* the screen. Ask as well: "which finished task could be reopened, and by whom?".

## The number a person can't say
The technique presumes that whoever estimates says what they think. The first pass acknowledges it: "depends on people being frank". That is a power relation, not a detail.

The worst case is a confession. Saying 26 days when the boss expects 10 is admitting that the records are in a bad state, that someone left them like that, that perhaps there aren't enough people. In a place where bad news is costly, the worst case will come in low. In a place where every deadline is cut in half, it will come in inflated, as a defence. Both distortions enter the formula with the same look of data.

The second move is what is done with the answer. The mean of 25 and the deadline of 32 tend to have different fates. Management hears "25" and writes it in the contract. When the date passes, the team is blamed for overrunning "its own estimate", although it had said, on the same sheet, that it would pass almost half the time. **Asking for three numbers and using one transfers the risk to whoever answered honestly.** Anyone who does this once won't receive the worst case a second time.

Three precautions reduce the damage. They are this lesson's proposal.

- The deadline that goes in the contract is chosen by whoever pays the consequence, with the chance written beside it.
- Each person's worst case doesn't leave the workshop with their name on it.
- A result above the mean and below the cautious deadline calls for no explanation from anyone. It was half of what was expected.

## A way of holding people to account that doesn't punish the honest
The statistics of forecasting has a tool for this. A **scoring rule** is proper when a person gets the best expected mark by saying exactly what they believe. Tilmann Gneiting and Adrian Raftery gathered the theory and show that proper rules also exist for percentiles and intervals, and not only for probabilities [@gneiting2007].

For a percentile, the rule is the one Helena used without knowing it. Whoever gives the value that only 10% of cases would exceed loses 1 point per spare day and 9 per missing day. By the percentile theorem in the previous section, the average loss is the smallest possible when the value stated is the true 90% point. Inflating costs. Shrinking costs more. Guessing low to please the boss stops paying off.

The idea has serious limits in a team. Scoring people on forecasts creates a new game, and whoever controls the work can slow it down to hit the number. The safest use is to score the **process**, with the whole year's cases added up and nobody's name on them, to find out whether the organisation's 90% deadlines really are 90%.

## Those who aren't even asked
There is also the distortion from those who don't speak. Lia, from reception, brought the information that changed the plan. In many workshops she wouldn't be in the room, because "it is a technology matter". The range for the move would have come out as 6 to 14, narrow and wrong, with every appearance of consensus.

## "Next time, someone can play the pessimist"
The estimating workshop at a grain terminal, fictional, goes well until it reaches the lorry weighbridge. The room says 12 days if everything helps, 15 most likely, 21 at worst. Noêmia, who looks after maintenance, says 45.

**Adauto, manager:** Forty-five? Noêmia, you are always the pessimist.

**Noêmia:** Two years ago the official calibration took 28 days to be booked. The terminal weighed its lorries next door.

**Adauto:** That was bad luck.

**Renan, who is running the session:** With 21, the average is 15.5 days. With 45, it is 19.5. That is four days. This line deserves a minute.

In the break, Adauto comes to Renan with a kind proposal. He has noticed that his remark came out wrong. "Next time, let's draw lots for who plays the pessimist. That way nobody gets a label."

### What each of them is protecting
Adauto promised the hauliers' cooperative a date before the harvest, and he carries that conversation alone. To him, four days are a queue on the main road. Noêmia has already been chased for the delay two years ago, which wasn't in her hands. A person who goes quiet once out of weariness doesn't tell the story again. Renan wants the next workshop to be full, and knows that nobody returns to a place where they were given a nickname.

Drawing lots has its merits. It takes the weight off one person, gives licence to disagree and lets shy people practise. It is worth holding up against what is known.

Charlan Nemeth and colleagues compared groups with a real dissenter and groups in which someone was assigned to disagree, the devil's advocate. Authentic dissent produced more and better solutions than all three staged versions they tested [@nemeth2001]. In an earlier study, described in the same abstract, the staging even seemed to reinforce the first opinion. I read the abstract, and these were laboratory groups, and not a workshop about dates. The direction makes sense here: a role drawn by lot brings a large number. Noêmia brings a large number **with a reason that can be checked**.

### Renan's choice
| Path | Gains | Loses |
|---|---|---|
| Draw lots for the pessimist | Nobody is labelled | Dissent becomes theatre, and the real kind gains an excuse to stay quiet |
| Collect the numbers without names | Protects people lower in the hierarchy | A 45 with no story looks like a typing error, and someone cuts it |
| Keep Noêmia and change the question | The fact enters the plan | Everybody there knows whose it was |

He takes the third and removes the adjective from the room. The rule becomes: nobody comments on the person, and every worst case comes with "what happened last time". On the sheet that leaves the workshop, the line reads "45 days: the official calibration once took 28 to be booked". With no name, as the precaution you read above asks.

There remains the part that belongs to Adauto. Renan tells him in private: "your date got better today, because we know which phone call to make". Booking the calibration this week is cheap. Adauto rings. Then he reopens the workshop with a short sentence: "Noêmia, I called it pessimism, and it was memory".

**The price of the choice.** Adauto had to tell the hauliers "20 days", and not "16". The cooperative booked another terminal for the first week. If the calibration comes through quickly, caution will have cost that cargo, and somebody will remember it.

::: exercicio The nickname and the number
In a meeting of yours, someone is labelled "the optimist" or "the one who objects" right after giving a number. You are running the session. Write: the sentence you say on the spot, the question you ask about the number, and the line that goes on the sheet.
:::
::: solucao
On the spot: "Let's stay with the number". The question: "what have you seen happen that gives that value?". On the sheet: "best case, 6 days: in March, with clean records, it took 6". If there is no story, the line says "no known case; check with whoever did it last time".

**Marking, from 0 to 5.** Interrupts the label without a public telling-off (1). Asks for an event, and not for a justification (1). Treats the low number and the high one alike (1). Records the reason, without the name (1). Turns the reason into an action or into someone to consult (1).
:::

**One step up.** A principal distrusts a workshop where all the worst cases look alike, and goes to talk to whoever stayed quiet. A director looks for where the label came from. If she was the one who asked, three workshops running, "why is your number always bigger?", Noêmia's nickname was born with her. And the day Noêmia starts to say 21, like the others, will look like progress on the dashboard.

## When the formula becomes a ceremony
There is one use of PERT in which none of this matters, because nobody is going to look. The spreadsheet demands three columns. The person writes the likely value, takes off 20% for the best and adds 20% for the worst. With symmetrical ends, the mean is the likely value itself: $(0{.}8m + 4m + 1{.}2m)/6 = m$. The organisation spent everybody's time recalculating the number it already had.

The sign shows up in one glance at the spreadsheet. **If the three points are always in the same proportion, nobody thought about the worst case.** At Aroeira, the ends for the move are 4 and 16 days away, and the 16 has a story. When the story is missing, the formula adds nothing.

# agora
## Exercises, from the sum to the decision

::: exercicio 1. The sum and what it hides
A library is moving its collection to another building. The three tasks, in sequence and in days: packing (5, 8, 20), transport (2, 3, 10), shelving (10, 12, 20). (a) Work out the sum of the likely values, the PERT mean and the deviation of the total. (b) Redo the mean with the triangle. (c) Which task weighs most in the uncertainty?
:::

::: solucao
(a) Likely values: 8 + 3 + 12 = 23. PERT means: 57/6 = 9.5; 24/6 = 4; 78/6 = 13. Total 26.5. Deviations: 15/6 = 2.5; 8/6 = 1.33; 10/6 = 1.67. Variances: 6.25 + 1.78 + 2.78 = 10.81. Deviation of the total: 3.29.
(b) Triangle: 33/3 = 11; 15/3 = 5; 42/3 = 14. Total 30.
(c) Packing, with 6.25 of the 10.81, or 58%.
The distance between the two formulas, 3.5 days, equals the distance between the sum of the likely values and PERT. Anyone who presents 26.5 with a decimal place is being precise about the least certain part.
:::

::: exercicio 2. Two numbers for the same project
In the same move, a single team does all three tasks. Give the 95% deadline by the normal curve assuming independence and assuming that everything runs late together. What would you write in the notice to the public?
:::

::: solucao
Independent: 26.5 + 1.645 × 3.29 = 31.9. All together: the deviation is 2.5 + 1.33 + 1.67 = 5.5, and the deadline 26.5 + 9.0 = 35.5.
With a single team, independence is hard to defend: tiredness, rain and one person off sick affect all three. An honest sentence: "the library reopens within 36 days; on day 20 we will say whether it will be sooner". The second half of the sentence is worth as much as the number, because it sets when the forecast will be reviewed.
:::

::: exercicio 3. The path that wasn't critical
An event depends on two independent paths with normal durations: the venue's, with mean 20 and deviation 1, and the licence's, with mean 19 and deviation 4. PERT says that the critical path is the venue's and that the chance of finishing by day 20 is 50%. Work out (a) the true chance; (b) how often the licence is the longest path; (c) the chance by day 22.
:::

::: solucao
(a) Both have to finish. Venue by 20: 0.50. Licence by 20: the normal curve at $(20-19)/4 = 0{.}25$ gives 0.599. Product: 0.30.
(b) The difference between licence and venue has mean −1 and deviation $\sqrt{1+16} = 4{.}12$. The chance of its being positive is that of the normal above 0.243: 0.40.
(c) Venue by 22: 0.977. Licence by 22: the normal at 0.75, 0.773. Product: 0.76. PERT would say 98%.
The name "critical" had the team watching the longest path on average. What threatens the date most is the most uncertain one. In 4 out of every 10 cases, that is the one in charge.
:::

::: exercicio 4. Prove the general version of the weight
Show that, for a beta of sum $s > 2$ with best case $a$, likely value $m$ and worst case $b$, the mean is $\dfrac{a + (s-2)m + b}{s}$. Use the result to say what weight PERT should give the likely value when the team has (i) a great deal of and (ii) no confidence in it.
:::

::: solucao
On the ruler from 0 to 1, the peak is $f = (\alpha-1)/(s-2)$, so $\alpha = 1 + (s-2)f$. The mean is $\alpha/s = (1 + (s-2)f)/s$. In days: $a + (b-a)\dfrac{1 + (s-2)f}{s}$. Since $f(b-a) = m - a$, this is $\dfrac{sa + (b-a) + (s-2)(m-a)}{s} = \dfrac{a + (s-2)m + b}{s}$.
The weight of the likely value is $s-2$. With $s=6$, it is 4. (i) As $s$ grows, the mean goes to $m$: total confidence reduces the formula to the guess itself. (ii) As $s$ approaches 2, the weight goes to zero and $(a+b)/2$ is left, the middle of the range. A team with no confidence in the likely value should ignore it. PERT never asks the question.
:::

::: exercicio 5. The best date
A health centre is changing its vaccination system. Each spare day of the old contract costs £200. Each day without a record costs £1,800 in work to be redone. The total roughly follows the normal curve with mean 40 and deviation 6. (a) Which date minimises the expected cost? (b) What if a day without a record cost £200? (c) What does the sum leave out?
:::

::: solucao
(a) The right chance is 1800/2000 = 90%. On the normal, 1.28 deviations above the mean: 40 + 1.28 × 6 = 47.7. Day 48.
(b) 200/400 = 50%: day 40, the mean.
(c) People's safety. A child vaccinated twice, or left unvaccinated because a record failed, doesn't fit into £1,800. Before choosing the date, the health centre needs a tested paper record for the day without a system. The sum ranks acceptable options. It doesn't decide what is acceptable.
:::

## A qualifying case: the spreadsheet that agrees with everyone
::: exercicio 6. The written opinion
A fictional credit union is changing its lending system. The project office gave the board a sheet with this summary:

- 212 tasks, each with three points, collected by form in two days.
- PERT mean of the critical path: 184 days. Deviation: 5.1 days.
- "Deadline with 95% confidence: 192 days. Old system contract: 200 days. Low risk."

You have obtained four further facts. In 171 of the 212 tasks, the best case is 80% of the likely value and the worst is 120%. There are three paths with a mean above 178 days. One person, the only one who knows the interest calculation, appears in 61 tasks spread across all three. The credit union's last two projects, much smaller, finished 30% and 55% later than planned.

The board wants a one-page opinion by tomorrow: renew the old contract or not, at £9,000 a day beyond day 200? Being without a system costs about £150,000 a day. The numbers are invented.
:::

::: solucao A defensible answer, with comments
**What the sheet really shows.** The deviation of 5.1 days in 184 is 2.8%. It didn't come from knowledge. It came from dividing the work into many rows and assuming they are independent. If the critical path has some 70 similar tasks, the same sum with a correlation of 0.3 between them multiplies the deviation by $\sqrt{1 + 69 \times 0{.}3} \approx 4{.}7$, and it goes from 5 to about 24 days. The figure of 70 is my assumption, and the first thing to ask for.

**The three points are one.** In 171 tasks, the ends are ±20%. The mean is the likely value itself, and nobody thought about the worst case. Collection by form, in two days, explains the result.

**The paths.** Three close paths, and only one entered the sum. The date of 184 is a floor. The person who knows the interest calculation links all three: that person's absence delays everything, and that is at once the greatest risk and the one with the shortest treatment.

**The past.** Two projects don't make a statistic. Applied here, overruns of 30% and 55% would point to something between 239 and 285 days. It is the only evidence on the whole sheet that isn't a guess.

**The decision.** Falling short costs about 17 times as much as having days left over. The right chance is $150/159 \approx 94\%$. Nothing on the sheet supports the claim that 200 days cover 94% of cases. I recommend negotiating an extension now, priced per day and with exit at any time, instead of a fixed package. If a number has to be chosen today, 80 more days cost at most £720,000, the equivalent of fewer than five days without a system.

**What would change my mind.** In two weeks: redo the three points for only the 15 tasks with the widest ranges, in conversation; teach a second person the interest calculation; simulate the three paths with a shared cause. If the 94% point falls below 215, the extension is cut.

**Another answer that also stands:** renew for 60 days and prepare an emergency manual operation for the most critical loans. It is preferable if that operation is viable, because it lowers the cost of falling short, and with it the chance required.

**What doesn't stand:** writing "192, low risk" with a caveat in the footnote.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Deviation | "Looks low" | Points to independence | Quantifies the effect of correlation and says what was assumed |
| Inputs | Accepts the three points | Notices the repeated ±20% | Links the pattern to how it was collected |
| Network | Only the critical path | Mentions the three paths | Shows that the shared person changes both effects |
| Decision | "Do more analysis" | Recommends renewing | Uses the cost ratio, gives a price and a review condition |
| People | Blames whoever filled it in | Neutral | Proposes taking the weight off one person, without exposing them |

## A research project that fits in one term
**Question.** In software teams, do three points collected in conversation cover the actual duration more often than those collected by form?

**Method.** In each participating team, assign half of a cycle's tasks at random to each mode. In both, ask for the 10% point and the 90% point, in the same words. Record the criterion for "done" beforehand. Eight teams with 25 tasks each give 200 tasks.

**Measures.** The share of tasks inside the interval, the relative width of the interval and the percentile loss, with weight 1 for days left over and 9 for days short. The third sums up the other two: an enormous interval covers everything and loses on width.

**Analysis.** The difference between modes within each team, with a confidence interval that respects the grouping. With 100 tasks per mode, a coverage of 60% has a margin of some 10 points: only large differences will show. Write that in the protocol.

**Threats.** Whoever estimates also does the work, and may adjust it to the number. The same team learns from the first mode and takes the lesson to the second. Tasks that change scope need a rule set before looking at the data.

**Ethics.** No individual result goes to management. Participation is voluntary, and teams receive their own data.

# lembrar
## What is in dispute today
**Does the beta matter?** Keefer and Bodily say that the formula is among the worst [@keefer1983]. Roos and den Hertog say that the shape of the curve hardly counts [@roos2021]. Both are right about different questions. The first measures the error of *deducing* the mean from the peak and the extremes. The second assumes the mean is known. The quarrel is settled by changing the question put to the team: ask for the median and two percentiles, and the shape goes back to counting for little. The work of Khan and colleagues suggests the same [@khan2023].

**Short tail or long tail?** Measurements in construction and in surgery favour curves with no maximum [@vazquez2024; @strum2000]. A beta with a hard limit is optimistic precisely in the rare cases that break contracts. Against the lognormal is the fact that nobody can explain to a receptionist what the deviation of a logarithm is. A compromise used in practice is to keep three points in the conversation and fit the curve later, away from the table.

**Can dependence be measured?** The United States government guide advises using some correlation [@gao2020]. Almost no team has the data to estimate it. The alternative defended in this lesson is to name the shared causes instead of guessing a coefficient: "if Lia falls ill, all three tasks gain five days". A cause with a name can enter the simulation and, better still, can be avoided.

**Does PERT still make sense when any computer can simulate?** As a calculation, not much. As a guide for a conversation and as a napkin sum for a short sequence, yes. The clinic reached 32 days in ten minutes; the simulation, 32.5.

## Three open questions and how to investigate each
::: aberto How far does the difficulty of the sum go?
**Why it is open:** Möhring recorded that the complexity of calculating the mean duration, in the general case, had not been settled [@mohring2001, p. 82]. Ando extended the difficulty to identical continuous curves and found a class of networks in which the sum is viable [@ando2026].
**Method:** measure, in real schedules, the structural parameter that makes the sum tractable, called treewidth.
**Data:** public precedence networks, without people's names.
**Threat:** schedules exported from tools contain artificial links.
**What would change the conclusion:** if the width of real networks turns out to be small, exact methods can replace random draws.
:::

::: aberto Do the three points improve decisions, or only numbers?
**Why it is open:** the comparisons we read measure the error of the mean, of the variance or the coverage of the interval. In the crane case, the forecast was good and the decision didn't change [@vieira2011, p. 40].
**Method:** an experiment in which managers decide a deadline with the mean, with the range or with the table of costs by date.
**Data:** the cost of the decision taken, worked out later with the duration drawn at random.
**Threat:** laboratory decisions have no boss and no penalty.
**What would change the conclusion:** if the table of costs improves the decision even with poor inputs, the effort should go there and not into the formula.
:::

::: aberto How much of an early finish reaches the end?
**Why it is open:** Vanhoucke and Batselier had to separate from a quarter to almost half of the activities, recorded as exactly on time [@vanhoucke2019, p. 20-21]. It isn't known how much of that is rounded recording and how much is time really spent.
**Method:** compare the declared date with automatic traces, such as the last change to a document belonging to the task.
**Data:** open software projects, where both records exist.
**Threat:** a digital trace doesn't prove that the work ended, and watching people isn't acceptable. Work with totals per project.
**What would change the conclusion:** if early finishes really are lost, adding variances underestimates the deadline even with independent tasks.
:::

## Take this to work on Monday
The next time a three-column spreadsheet appears, bring six questions:

1. What does "worst case" mean? Out of 10 times, how many would exceed it?
2. What is the story behind the worst case of the widest task?
3. What would delay two of these tasks at the same time?
4. How many paths are almost the same length?
5. What does one day too many cost, and what does one day too few? The chance we want comes from there.
6. Where will we write these numbers down, to check them six months from now?

**When not to use it.** When there is a history of similar work, start there. When the ends will be filled in by form, save everybody's time. When the date has already been decided and the sum will serve to justify it, say so out loud: PERT lends decimal places to any answer. And when there are several paths, or one person in every task, use the three points to talk and a simulation to calculate.
