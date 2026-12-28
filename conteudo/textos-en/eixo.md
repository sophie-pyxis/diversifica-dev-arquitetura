# ideia
## "Always start at zero" is four rules with one name
The sentence circulates like a law. Ask why, and four different reasons turn up, each of them valid somewhere.

1. **Proportion.** The size drawn has to grow in the same ratio as the number. If 98 is 2% larger than 96, the bar has to be too.
2. **Impression.** Readers should not come away thinking the difference is larger than it is.
3. **Context.** Zero recalls how much there is in all, and not only the part that changed.
4. **Honesty.** Whoever cuts the axis wants to mislead.

The first is geometry, and can be proved. The second is psychology, and can be measured. The third is an editorial choice: it depends on what the person is going to decide. The fourth is a judgement about someone, and Débora's case shows how it goes wrong. The program cut the axis on its own.

Separating the four settles much of the quarrel. There are proportional charts that hide what matters, like the bar that does not show the penalty. There are cut charts that inform well. And there are charts that start at zero and mislead, which is the subject of "Break it on purpose".

::: definicao Cut axis and exaggeration
An axis is **cut** when it starts at a value $t$ other than the natural reference point of the measure, which is usually zero. The **exaggeration factor** is how many times larger the relative change **as drawn** is than the relative change **in the data**. A factor of 1 means a faithful drawing in this respect. It speaks of the drawing, not of what the person understands.
:::

## The exaggeration factor fits in one sum
Two bars are worth $a$ and $b$. The axis starts at $t$. On the screen, their heights are proportional to $a-t$ and $b-t$.

::: teorema How much the cut exaggerates
With $0 \le t < a$ and $b \ne a$, the relative change as drawn is the true relative change multiplied by $\dfrac{a}{a-t}$.
:::

::: demonstracao
The change as drawn is $\frac{(b-t)-(a-t)}{a-t} = \frac{b-a}{a-t}$. The true one is $\frac{b-a}{a}$. Dividing the first by the second gives $\frac{a}{a-t}$.
:::

Three things follow. The factor does not depend on $b$: it is already settled when the start of the axis is chosen. It is 1 only when $t = 0$. And it shoots up as $t$ approaches $a$.

| Start of the axis | Factor, for 96% | What the 98% bar looks like |
|---|---|---|
| 0 | 1 | 2% larger |
| 50 | 2.1 | 4% larger |
| 80 | 6 | 12.5% larger |
| 90 | 16 | 33% larger |
| 95 | 96 | three times the size |

The factor has distinguished relatives. Edward Tufte called the ratio between the effect in the drawing and the effect in the data the "lie factor". Vivien Beattie and Michael Jones turned the idea into an index for auditing company reports: the factor minus one, as a percentage [@beattie1992, p. 294-295]. On their index, a faithful drawing scores zero, and Débora's chart, 9,500%.

## What the cut destroys and what it spares
The cut does not spoil everything. It is worth knowing exactly what.

::: teorema What survives a cut axis
Draw every value $y$ at height $k(y-t)$, with $k > 0$. The order of the values is kept. Equality is kept. The comparison between **differences** is kept: if $a$ to $b$ changed twice as much as $c$ to $d$, the drawing shows twice as much. The **ratio** between two different positive values is kept only if $t = 0$.
:::

::: demonstracao
The difference between two heights is $k(b-t) - k(a-t) = k(b-a)$. The $t$ has vanished. As $k > 0$, the sign of the difference is the same, which proves order and equality, and ratios between differences do not change, because $k$ cancels out.

For the ratio between values: $\frac{k(b-t)}{k(a-t)} = \frac{b}{a}$ requires $a(b-t) = b(a-t)$, that is, $t(b-a) = 0$. As $a \ne b$, what remains is $t = 0$.
:::

Here is the centre of the lesson. **Zero is compulsory when the question is "how many times?" or "what per cent more?".** It can be left out when the question is "which is larger?", "how many points more?" or "did it change more in the North or in the South?", in points. The rule depends on the question before it depends on the type of chart.

```svg alt="Six questions: larger, equal, how many points and where it changed more in points survive the cut; how many times and what per cent require zero" legenda="Green: the answer from the drawing stays right with a cut axis, if the scale is read. Red: only an axis at zero keeps the answer."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">What a cut axis still lets you answer</text><rect x="16" y="42" width="368" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="28" y="64" font-size="15" fill="#e6edf3" text-anchor="start">Which is larger?</text><text x="372" y="64" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">yes</text><rect x="16" y="82" width="368" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="28" y="104" font-size="15" fill="#e6edf3" text-anchor="start">Are they equal?</text><text x="372" y="104" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">yes</text><rect x="16" y="122" width="368" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="28" y="144" font-size="15" fill="#e6edf3" text-anchor="start">How many points more?</text><text x="372" y="144" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">yes</text><rect x="16" y="162" width="368" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="28" y="184" font-size="15" fill="#e6edf3" text-anchor="start">Where did it change more, in points?</text><text x="372" y="184" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">yes</text><rect x="16" y="202" width="368" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="1.5"/><text x="28" y="224" font-size="15" fill="#e6edf3" text-anchor="start">How many times larger?</text><text x="372" y="224" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">zero only</text><rect x="16" y="242" width="368" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="1.5"/><text x="28" y="264" font-size="15" fill="#e6edf3" text-anchor="start">What per cent more?</text><text x="372" y="264" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">zero only</text></svg>
```

## The rule was born with exceptions, and the exceptions got lost
The version that reached the meeting rooms is stricter than the one in the old books. Correll and colleagues, reviewing the debate, cite Willard Brinton's handbook of 1939. It asks for the scale to include zero **or another principal point of reference**, and allows it to be left out when the interest lies in the absolute change, not the relative one, as long as the omission is plain to see [@correll2020, p. 1-2]. It is almost this lesson's table, eight decades before the experiments.

Darrell Huff, in 1954, made the complaint popular. In his example, cutting the lower part of an income chart turns a modest rise into a climb. The finest remark is that nothing has been falsified, except the impression [@correll2020, p. 1]. His target was a **line**, not a bar. The exemption for lines came later.

Today four positions live side by side. Long and Kay sort them by the question each one favours [@long2024, p. 9-10]:

- **the drawing has to mirror the data**: a bar has length, so zero; a line has position, so it makes no difference;
- **what matters is how the person decodes it**: if they read a line by its height above the base, the risk is the same;
- **it depends on the data**: with an arbitrary zero, or a small change that matters, cut;
- **it depends on the task**: relative or absolute change.

Notice that the four groups may agree about a particular chart and quarrel about the rule. When the discussion gets stuck in your team, swap "is it allowed?" for "for which question?".

## Why the bar in particular
If the rule depends on the question, why does everyone tie it to the bar? Because the bar **asks** "how many times?" without permission. It is a solid object, it rises from a base and it has a size. Faced with two objects, we compare sizes.

The visualisation manual of the British statistical office, the ONS, writes the rule in this way: charts that use a filled area or line coming out of the axis, such as bars and areas, always start at zero. In those where the points are not connected to the axis, such as lines and scatter plots, crop if it helps [@ons]. The reason is geometrical, not a matter of taste: in a bar, the start of the axis is part of how the number is drawn. In a dot, only the position matters.

It is a good design rule. What the research adds, and the next section shows, is that **the eye does not obey the distinction as well as the manual supposes**.

## A lone average is another kind of cut
The title of this lesson joins two things. A cut axis hides the lower part of each number. A lone average hides the numbers. In both cases what remains is a clean drawing, with a true value and a false impression.

The case of the eight calls is the smallest example. The average, 8, is exact. The sentence "a typical call lasts 8 minutes" is false. What left the frame was the shape: six short and two long.

The two cuts add up in the most common chart in meetings: the **bar of averages**. It draws a solid object, from zero to the average, where no data lives. The research on how people read that bar is in "Line by line", and the result is not good.

What belongs to other lessons: the order of precision of the forms is in [aula:precisaovisual]; choosing the chart by the question, in [aula:grafico]; the text of the title, in [aula:titulografico]; the slow cases hidden by the average, in [aula:percentil]; and what a number does when the mix changes, in [aula:lermetrica]. Two questions stay here: where the axis starts and what the average hid.

# imagine
## What the wall teaches and what it hides
**Where it is right.** The wall takes the same height from both people. It is a fair cut, and it changes the comparison. Whoever looks from the street is not careless: they judge what is in view.

**Where it misleads.** The rule of the wall seems to say that seeing the whole person is always better. Imagine the question is "who can reach the top shelf?". The feet do not help. What matters is the last few centimetres, and looking from afar, with the feet on show, makes the difference vanish. A doctor following a fever does not want a thermometer that starts at zero.

**What it hides.** Somebody chose the height of the wall. In the picture, it was already there. In a report, it is a factory setting of the program or a decision by whoever made the slide, and there is hardly ever a sign stating the height.

**And the average?** It would be the sentence "behind the wall there are people 1.70 m tall, on average", said about a very tall adult and a child. True, and useless for choosing shirt sizes.

# preveja
## Everyone predicts that the cut exaggerates, and they are right
Brenda Yang and colleagues tested the prediction in five studies. They showed each person forty bar charts, twenty cut and twenty starting at zero, on a range of subjects. The question: from 1 to 7, how different are these two values?

In the first study, with 24 people, the average ratings were 3.70 with the full axis and 4.78 with the cut one. All 24 gave higher ratings to the cut charts. Across the five, 83.5% of people showed the effect [@yang2021]. The cuts were strong: a discrepancy index of 500. By the sum in the previous section, that is a factor of 6, or an axis starting at 83% of the value of the first bar.

## We predict that a warning solves it, and it solves only part
Here intuition fails. In studies 2 to 5, the researchers **taught** the trick first: they explained the cut, showed the same chart in both versions and asked the person to point to the misleading one. Then came the forty charts.

The exaggeration shrank and carried on. In study 3, with 119 people, the gap between cut and full charts fell from 0.79 to 0.63 points. In study 4, with 157, from 1.08 to 0.55, and the protection was still there the next day. In the fifth, with 330 PhD students, from 0.62 to 0.25 [@yang2021]. Between a fifth and three fifths of the effect vanish with a lesson given one minute before. In a meeting there is no such lesson.

And people who study numbers? Half the PhD students came from statistics, psychology and economics. With no warning, they exaggerated a little less than those from history and English. With a warning, the difference between the groups disappeared, and **both** went on exaggerating [@yang2021]. The mark each person gave their own skill with charts did not predict who would fall for it.

```svg alt="Three pairs of bars: no warning 0.79, 1.08 and 0.62; warned 0.63, 0.55 and 0.25" legenda="Difference, in points on a scale of 1 to 7, between ratings of cut and full charts. Zero would be no exaggeration. Studies 3, 4 and 5 by Yang and colleagues."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Exaggeration left after teaching the trick</text><text x="16" y="56" font-size="15" fill="#a9b7c6" text-anchor="start">119 people</text><rect x="16" y="64" width="167.48" height="23" rx="3" fill="#fb8b8b"/><text x="191.48" y="81" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0.79 no warning</text><rect x="16" y="92" width="133.56" height="23" rx="3" fill="#facc15"/><text x="157.56" y="109" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0.63 warned</text><text x="16" y="140" font-size="15" fill="#a9b7c6" text-anchor="start">157 people</text><rect x="16" y="148" width="228.96" height="23" rx="3" fill="#fb8b8b"/><text x="252.96" y="165" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1.08 no warning</text><rect x="16" y="176" width="116.6" height="23" rx="3" fill="#facc15"/><text x="140.6" y="193" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0.55 warned</text><text x="16" y="224" font-size="15" fill="#a9b7c6" text-anchor="start">330 PhD students</text><rect x="16" y="232" width="131.44" height="23" rx="3" fill="#fb8b8b"/><text x="155.44" y="249" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0.62 no warning</text><rect x="16" y="260" width="53" height="23" rx="3" fill="#facc15"/><text x="77" y="277" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0.25 warned</text></svg>
```

Hence the first pass's refusal of a "truncated axis" note in the footer. If a whole lesson cuts the effect by half, a line in small print does less.

::: limite What a rating from 1 to 7 measures
It measures impression. It does not measure whether the person would read the wrong value, or decide differently. The participants in the first four studies were workers on an online platform in the United States, and the charts had no consequences. The study supports "the difference looks larger", not "the company will cut the bonus".
:::

## We predict that the line escapes, and one experiment says it does not
The ONS manual lets the line off. Yang's own study limits its recommendation to bars. Michael Correll, Enrico Bertini and Steven Franconeri put the exemption to the test. They showed the same data in bars and in lines, with the axis starting at 0, 25 or 50%. Forty people judged how strong the change was.

The cut increased the impression in both. **There was no detectable difference between bar and line** [@correll2020, p. 6]. In a second experiment, bars with a visibly broken axis, or with a faded base, exaggerated as much as ordinary ones. In the third, people first typed in the value of each bar. They read the values without inflating the slope, and the exaggerated impression carried on [@correll2020, p. 8-9].

That last result is the most uncomfortable. Those who exaggerate **did not misread**. They know it is 96 and 98, and still feel a large difference. The impression is visual, and the number beside it does not undo it.

The samples are small, of 40, 32 and 25 people, and "we detected no difference" does not prove equality. Even so, anyone who wants to say "lines are allowed" needs a better argument than "lines do not exaggerate". There is one, and it is in the next section.

## We predict that zero is neutral, and it pushes too
Jessica Witt asked the opposite question: what if zero **hides** things? She simulated results from two groups with no difference, or a small, medium or large one, measured in standard deviations, the size of the usual wobble in the data. She drew each with three axes: from 0 to 100, only the minimum that would fit, and a range around the average of one to two standard deviations. The students classified the effect.

With the full axis, 86% of effects were called null or small, the large ones included. With the minimal axis, 49% were called large. The range tied to the standard deviation gave the most accurate and least biased judgements [@witt2019, p. 4]. Zero is not the point without bias: it is a bias towards "nothing happened".

::: limite How far to take that range
There were five experiments with 9 to 20 students each. The author warns that the recommendation assumes a field in which effects are measured in standard deviations, and that she does not know whether the cut bar gave the impression of "twice as much" [@witt2019, p. 6]. For test scores, it makes sense. For service deadlines with a penalty at 97%, the ruler that matters is the contract.
:::

## And the average? We predict it lives in the middle of the data
Ask someone to draw the data behind a bar of averages. Sarah Kerns and Jeremy Wilmer did so with 149 people of varied ages and schooling. About one in five drew every point **inside** the bar, as if the tip were the ceiling [@kerns2021]. That is the right reading of a count bar and an impossible one for a mean bar: if every value lies below, the average cannot be at the tip.

George Newman and Brian Scholl had seen a gentler version: faced with a mean bar, people find a value inside it more likely than another, at the same distance, outside it [@newman2012]. The ink seems to contain the data.

Keep the three predictions that fail together: a warning corrects, the line is immune, the mean bar shows where the cases are.

## One minute in front of other people's charts
Predicting your own mistakes is good for creating a habit. This one takes a minute and follows the order in which the eye fails.

1. **Cover the drawing with your hand and read the numbers.** Is it 96 and 98? Form the impression from the numbers first. Correll showed that reading the values afterwards does not undo what the drawing said; the reverse order is this lesson's bet, not a result.
2. **Read the base.** Where does it start? Is a number written there?
3. **Say the difference in points and in people.** Two points; twenty calls in a thousand.
4. **Look for the size of the group.** Two points out of how many?
5. **Ask what each bar is.** A count, a percentage or an average? If it is an average, ask for the shape.
6. **Only then look at the colour, the title and the arrow.**

If step 2 has no answer, stop. A chart without a scale is an illustration. It may be beautiful and useful, and it is no good for deciding.

::: experimento Test it on yourself
Ask a colleague to pick ten charts from old reports, without saying which have a cut axis. Give each one a mark from 1 to 7 for the size of the difference, in five seconds. The next day, do it again with the steps above. Compare the marks of the cut charts in the two rounds. It is a test with one person and no random draw: it helps you know your own eye, not prove the steps.
:::

# rodar
## Four questions before choosing where the axis starts
Débora had twelve charts to review and a one-line rule. The rule is nearly always right for bars. For the other cases, these steps are the lesson's own and bring together the studies cited.

1. **What will the person compare?** "How many times" or "what per cent": zero is compulsory. "How many points": a cut is possible.
2. **Does the form have a body?** Bars, areas and stacked columns do. Zero, or swap the form for dots.
3. **Which difference matters, and who said so?** A contract, a target, the normal wobble of the series. The axis should make that difference visible, and a smaller one discreet.
4. **Does zero exist in this measure?** Money and calls have a zero. Degrees Celsius, dates and marks from 1 to 5 have no zero that means "nothing".

Only the third question calls for a conversation with someone. It is the most forgotten and the one that settles the hard cases.

## The bonus chart, redrawn four times
Apply the steps to the case: 96% and 98%, with a bonus on the table.

| Drawing | What you see | In favour | Against |
|---|---|---|---|
| Bars from zero | Two equal bars | Right proportion | The 2 points vanish |
| Dots, from 90 to 100 | Two separate dots | Shows the 2 points without faking size | The distance still impresses |
| Bars of what **failed**: 4% and 2% | One is twice the other | Starts at zero and the ratio is true | It may alarm those who do not see the total |
| Sentence: "A is late for 40 in every 1,000; B, for 20" | People | There is no axis | It does not show time |

The third line deserves attention. The same data, with **honest bars from zero**, show double. Nothing was cut. What changed is what is counted: from successes to delays. A difference of 2 points is 2% of the successes and 100% of the delays.

So the zero rule does not elect a single drawing. It guarantees the proportion **of whatever you chose to draw**. If the decision is about customers who wait too long, delays are the subject, and the bar of delays is the most direct. If the decision is about punishing a team, show both measures together and state the total. Whoever shows only the one that favours their own argument misleads with a full axis.

## How much of the height should the difference that matters take up?
If a cut is allowed for dots and lines, it remains to say by how much. "Enough to see" does not help Débora. A sum does: a difference $\delta$, on an axis covering the range $R$, takes up the fraction $\delta/R$ of the height of the frame.

| Range of the axis | 1 point takes up | Likely impression |
|---|---|---|
| 0 to 100 | 1% of the height | Nothing happened |
| 90 to 100 | 10% | You can see it |
| 95 to 99 | 25% | A step |
| 96.5 to 98.5 | 50% | A crisis |

Witt offers an anchor. In her recommendation, with a range of 1.5 standard deviations, an effect that psychology calls large, 0.8 of a deviation, takes up a little more than half the height. A small one, 0.3, takes up a fifth [@witt2019, p. 2 and 5]. Large looks large; small looks small.

Carry the idea over to the phone company, with care: the transfer is this lesson's. First, the room decides what is a **large difference for them**. Suppose: falling 4 points below the contract, which triggers an exit clause. Make that difference take up half the frame, and the range comes out on its own: 8 points, say from 92 to 100. The point of the penalty will take up an eighth of the height, visible and with no drama. The decision was taken **before** looking at the month's data, and that is what makes it honest. Whoever picks the range after seeing the line always finds one that tells the story they want.

## Are two points a difference or chance?
Before discussing the drawing, one sum is missing. The percentages came from how many calls?

| Calls per team | Difference | 95% range |
|---|---|---|
| 100 | 2 points | from −2.7 to 6.7 |
| 1,000 | 2 points | from 0.5 to 3.5 |
| 5,000 | 2 points | from 1.3 to 2.7 |

The sum uses the normal approximation and assumes independent calls. With a hundred calls, the 2 points fit within chance, and the best chart in the world would only decorate a lottery. With five thousand, the difference is real. **Real does not yet mean important.** Sample size answers the first question; the contract and the people, the second. When the series runs over months, the normal wobble is read with [aula:controle].

## When the cut reverses the story
So far, the cut has exaggerated without changing the winner. In charts with two groups of bars, it can. Two shops grow. The Centre one goes from 60 to 72. The Port one, from 40 to 47.

```python rodar
def growth(before, after, base=0):
    return 100 * (after - before) / (before - base)


shops = {"Centre": (60, 72), "Port": (40, 47)}
print("how much each bar seems to grow, in %")
print("base  Centre  Port  which seems to grow more")
for base in (0, 10, 12, 20, 35):
    a = growth(*shops["Centre"], base)
    b = growth(*shops["Port"], base)
    which = "tie" if abs(a - b) < 1e-9 else ("Centre" if a > b else "Port")
    print(f"{base:4}{a:8.1f}{b:6.1f}  {which}")
```

The Centre grew more, in units and in percentage. With the axis at 20 or 35, the Port's bars seem to grow more. The switch happens at an exact point, 12.

::: teorema The point where the cut reverses things
Two values rise, from $a$ to $a + \Delta_a$ and from $b$ to $b + \Delta_b$, with $a > b > 0$, $\Delta_a > \Delta_b > 0$ and a larger true relative growth in the first. With an axis starting at $t < b$, the second seems to grow more, in proportion, exactly when
$$ t > \frac{a\,\Delta_b - b\,\Delta_a}{\Delta_b - \Delta_a}. $$
:::

::: demonstracao
The second seems to grow more when $\frac{\Delta_a}{a-t} < \frac{\Delta_b}{b-t}$. The denominators are positive, so this is equivalent to $\Delta_a(b-t) < \Delta_b(a-t)$, or $b\Delta_a - a\Delta_b < t(\Delta_a - \Delta_b)$. As $\Delta_a - \Delta_b > 0$, divide by it: $t > \frac{b\Delta_a - a\Delta_b}{\Delta_a - \Delta_b}$. Changing the sign above and below gives the statement.
:::

In the example: $(60 \times 7 - 40 \times 12)/(7 - 12) = 12$. The condition comes from the work of Sheng Long and Matthew Kay, who called a cut that goes past that point **non-monotonic**. They tested the idea with 122 people, and the results close the discussion better than any rule [@long2024, p. 4-9]:

- saying which difference is larger, in units: the cut did no measurable harm;
- comparing growth in percentage, with a cut **before** the point: performance similar to that with the full axis;
- comparing growth in percentage, with a cut **after** the point: 12.5 percentage points fewer right answers, with a 95% interval from 5.5 to 19.5;
- estimating the percentage by eye: every cut tended to increase the error, with a lot of uncertainty.

A cut that reverses the relation between the groups does measurable damage. A cut that only enlarges lets people find the answer, although it increases the impression, as Yang and Correll show. **These are two different questions about the same chart**: "does the person get it right?" and "what does the person feel?". Much of the quarrel among experts is people answering one and being criticised for the other.

## Twelve charts in one afternoon
Débora took the list home and came back with a method. It works like this.

**First, the ones that decide.** Of the 12, four go to meetings where someone may lose money or a post. They come first.

**Then, sorting by form.** A bar or area with a cut axis: it goes back with no discussion. A line with a cut axis: it goes to question 3.

**Then, the sentence.** For each chart, one sentence with number and unit, written **without looking** at the drawing: "A is 1 point below the contract, which affects 40 people in 1,000". Next, she shows the chart to a colleague for three seconds and asks for their sentence. If the two do not match in size, the drawing is wrong, even if it follows every rule.

**Finally, the factory setting.** She changes the program's template so that bars are born at zero. It is the cheapest measure on the list. Yang and colleagues recorded, at the time of their study, that Excel cut the axis of bars with small differences of its own accord [@yang2021]. Check your program, in your version: the behaviour changes.

## The house rule, on half a page
The one-line rule became a short agreement. It is filled in with the case; adapt the values.

| Item | Agreement |
|---|---|
| Bars, columns and areas | Start at zero, with no exception. If the difference vanishes, switch to dots |
| Lines and dots | The range covers the wobble of the last two years and the target, with the scale written |
| Recurring chart | Same range and same shape every month; whoever changes it says so in the title |
| Title | States the difference, the unit and out of how many cases |
| Average | Comes with the median and with the count of long cases |
| Two axes in one figure | No; use two charts, one above the other |
| People who do not see it or do not tell colours apart | Reading only the title, they understand the main point |
| Who checks | Someone who did not make the chart, for three seconds |
| Exception | Allowed, with the reason written beside it |

The last line keeps the rule from becoming an alibi. The one before it keeps the rule from becoming a rubber stamp. And the line on bars is the only one with no negotiation, because there an exception is expensive and the alternative exists.

# linhas
## What the most cited study showed, and what it never tested
Every discussion about charts arrives at William Cleveland and Robert McGill, 1984. They proposed a list of elementary tasks for the eye and tested it. In the main experiment, 55 people saw grouped bars and stacked bars, each on its own sheet, and said what percentage the smaller was of the larger. Four were removed for not following the instructions. Comparing **positions on a common scale** was more precise than comparing loose **lengths**: for lengths, the average error was 40% to 250% larger [@cleveland1984, p. 539-541].

Read slowly what that says. The ordinary bar, with an aligned base, was classed as a judgement of **position**, not of length. The lengths were the middle pieces of the stacked bar, with no common base. And the experiment did not vary the start of the axis. Whoever cites the article to prove "bars start at zero" is citing a work that did not ask that question.

What it supports is something else, also useful: put the important comparison on the same baseline. The zero rule comes from the geometry in the section "The idea", and the tests of it came decades later.

## The replications confirmed the ranking and took away its crown
A result that becomes a worldwide rule deserves to be repeated. This one was.

**In 2010**, Jeffrey Heer and Michael Bostock redid the experiment over the internet, with 50 judgements per chart. The ranking held: position better than length. The distance between the two shrank a little. And angle did no worse than length, contrary to what the theory predicted [@heer2010, p. 205-206].

**In 2014**, Justin Talbot, Vidya Setlur and Anushka Anand looked into why stacked and distant bars are worse. They confirmed the ranking in general [@talbot2014].

**In 2022**, Caitlyn McColeman and colleagues changed the task. Instead of stating the ratio between two values, people saw a chart for under a second and redrew it from memory, with 2, 4 or 8 values. The classic ranking **did not hold**, not even with two values. The number of marks weighed far more than the form [@mccoleman2022, p. 1].

**In 2024**, Russell Davis and colleagues repeated the original task with 109 people and 130,800 judgements, and looked at each person separately. The ranking holds for the average. Some people have, with good statistical confidence, another ranking [@davis2024]. It is the second half of this lesson applied to the first: the famous rule was a lone average.

| Study | What changed | What was left standing |
|---|---|---|
| Heer and Bostock, 2010 | The place: the internet | The order of position and length |
| Talbot and colleagues, 2014 | The question: why? | The ranking, in general |
| McColeman and colleagues, 2022 | The task: remembering | Little |
| Davis and colleagues, 2024 | The analysis: person by person | The average, and not everyone |

What to take to work: the precision list is a good start when the task is to compare two values. It is not a law of the human eye. The lesson [aula:precisaovisual] shows the list in use.

## The task changes the winner
Before all these replications, David Simkin and Reid Hastie had given the clue, in 1987. They varied the question, and not only the chart. For comparing two values, the classic ranking appeared: simple bar, then divided bar, then pie. For estimating **what part of the whole** a piece represents, the pie tied with the simple bar and beat the divided one [@simkin1987].

Ian Spence and Stephan Lewandowsky came close to the same point in 1991. With few numbers, there was little difference between pie and bar, with a slight advantage for the pie on complicated questions, and both forms were better than the table [@spence1991]. It is the opposite of what training courses repeat.

We read both studies in the abstract, and neither deals with cut axes. They are here for one reason: since the 1980s they have shown that **there is no good chart without a question**. The zero rule is a special case of that sentence.

## The map of the rule: where there is support and where there is not
Now the lesson's question can be answered with the studies on the table.

```svg alt="Grid: for bars, strong support on size and percentage and weak on points; for lines, split, little and weak; for measures with no zero, none" legenda="Each box says how far the research read here supports starting at zero. Columns: what the person will judge. The rating is this lesson's."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Support changes with form and question</text><text x="166" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">size</text><text x="256" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">% more</text><text x="346" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">points</text><text x="16" y="96" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">bar</text><rect x="124" y="68" width="84" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="166" y="96" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">strong</text><rect x="214" y="68" width="84" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="256" y="96" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">strong</text><rect x="304" y="68" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="346" y="96" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">weak</text><text x="16" y="150" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">line</text><rect x="124" y="122" width="84" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="166" y="150" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">split</text><rect x="214" y="122" width="84" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="256" y="150" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">little</text><rect x="304" y="122" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="346" y="150" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">weak</text><text x="16" y="204" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">no zero</text><rect x="124" y="176" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="166" y="204" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">none</text><rect x="214" y="176" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="256" y="204" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">none</text><rect x="304" y="176" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="346" y="204" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">none</text></svg>
```

| Situation | What the research shows | Advice |
|---|---|---|
| Bar, impression of size | Exaggeration in 83.5% of people, even when warned [@yang2021] | Zero |
| Bar, comparing growth in % | A cut beyond the reversal point does harm [@long2024] | Zero |
| Bar, comparing points | The cut did not harm the answer [@long2024] | Zero out of prudence; dots are better |
| Bar with a drawn break | Exaggerates like the ordinary one [@correll2020] | Do not count on the break |
| Line, impression of change | Exaggerates like the bar [@correll2020] | Choose the scale by the difference that matters |
| Line, in a news story | No clear effect on opinion [@driessen2022] | The text weighs more |
| Effect in standard deviations | Zero hides it; a range of 1 to 2 deviations was better [@witt2019] | Do not use zero out of habit |
| Measure with no natural zero | The rule does not apply | Mark the reference that has a meaning |

Read the table from top to bottom. Support is strong where there is a body and a proportion. It vanishes where the question is about points. And it turns inside out where the effect is small next to zero and large next to what matters.

The classic example is the temperature of the planet. A magazine published the annual average on an axis that included zero Fahrenheit and went past a hundred degrees. The line came out straight, and the warming vanished. Correll and colleagues use it beside a cut bar about taxes: two opposite deceptions, one with a cut axis, the other with a "complete" one [@correll2020, p. 1-2]. Zero Fahrenheit, besides, is not an absence of temperature. It is a mark somebody chose.

## On a line, not even zero solves it
Why is it hard to give a rule for lines? Because a line shows a **slope**, and the slope also depends on the width of the drawing.

::: teorema Any rise can have almost any slope
A series rises by $\Delta y$ over a period. The chart has height $H$ and width $W$, and the axis covers the range $R$. For every angle $\theta$ between 0° and 90°, extremes excluded, there is a width $W$ with which the rise is drawn at that angle, **without touching the start of the axis**.
:::

::: demonstracao
The rise takes up $\frac{\Delta y}{R} H$ vertically and, if it covers the whole period, $W$ horizontally. So $\tan\theta = \frac{\Delta y\,H}{R\,W}$. Given $\theta$, the tangent is a positive number, and $W = \frac{\Delta y\,H}{R\tan\theta}$ is the width we want.
:::

An axis from zero in a narrow frame looks like a wall. The same axis on a long dashboard looks like a desert. Whoever wants to dramatise an honest line need cut nothing: they drag the corner of the window.

```svg alt="Two lines with the same values, from 60 to 72, on axes from 0 to 100: in the narrow frame the rise is steep; in the wide one, almost flat" legenda="No axis was cut. The shape of the frame changed, and the 12-point rise looks different."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The same data, both axes at zero</text><path d="M50 44V194H106" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50.0 104.0L59.3 101.0L68.7 102.5L78.0 96.5L87.3 95.0L96.7 89.0L106.0 86.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><text x="44" y="199" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="44" y="54" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><path d="M170 124V194H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M170.0 152.0L205.7 150.6L241.3 151.3L277.0 148.5L312.7 147.8L348.3 145.0L384.0 143.6" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="164" y="199" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="164" y="134" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="78" y="220" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">narrow</text><text x="277" y="220" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">wide</text></svg>
```

Cleveland faced the problem with a criterion: adjust the proportions of the frame so that the segments are, on average, close to 45 degrees, where slopes are told apart best. Heer and Maneesh Agrawala extended the technique to series with several time scales [@heer2006]. That helps you **see** variations. It does not say whether they matter.

For meetings, this lesson's way out is more modest. Always use the same shape for the same series. Lock the scale from one month to the next. Draw the target line. With a fixed frame, the eye learns what a normal month is, and today's slope has something to be compared with.

## When there is no zero to start from
There are three cases where the rule has nothing to stand on.

**Interval scales.** Twenty degrees is not "twice" ten. Zero Celsius is the freezing point of water. Draw dots or a line, with a reference that says something: the historical average, the temperature of a healthy body.

**Rating scales.** In a satisfaction survey from 1 to 5, a bar that starts at zero already enlarges the base: nobody can give a zero. A bar that starts at 1 draws 4.2 as "3.2 high". Better than either: show how many people gave each mark. The average of marks hides the group that gave 1.

**Logarithmic scale.** Here, every step multiplies. Zero does not fit, because no number of divisions reaches it. It is the right axis when the question is about proportional growth. And it is the axis that confuses most: in an experiment with some 2,000 people in the United States, in April 2020, those who saw Covid-19 deaths on a logarithmic scale understood the trend less well, predicted the following week less well and held different policy preferences from those who saw the ordinary scale [@romano2020]. The authors cite another study, with Canadians, that found no effect. The ONS manual recommends avoiding it, unless there is no other way to show the data [@ons].

## When people correlate by eye
The cut has a cousin in clouds of dots. Cleveland, Persi Diaconis and McGill showed the same cloud in frames with different scales. When the scales were increased and the cloud became small in the centre of the frame, people judged the two measures to be **more** strongly linked [@cleveland1982]. The data and the correlation were the same.

Empty space, which soothes in bars, convinces here. "Showing more context" is not neutral anywhere.

## What an average guarantees
The second half of the lesson has its theorem too. The eight-minute average describes nobody. Does it guarantee anything?

::: teorema The median never strays from the mean by more than one standard deviation
For any set of numbers, with mean $\mu$, median $m$ and standard deviation $\sigma$, $|\mu - m| \le \sigma$.
:::

::: demonstracao
Write $E$ for "average of". We have $|\mu - m| = |E(X - m)| \le E|X - m|$. The median is the point that makes the average distance smallest, so $E|X - m| \le E|X - \mu|$. Finally, the square of an average never exceeds the average of the squares: $(E|X-\mu|)^2 \le E(X-\mu)^2 = \sigma^2$. Putting the three together, $|\mu - m| \le \sigma$.
:::

On the dashboard, the mean is 8, the median, 4 and the standard deviation, 6.9. The distance, 4, fits. The theorem has a practical use: **a mean and a standard deviation of similar size are an alarm**. If the deviation is almost as large as the mean, in a measure that cannot be negative, the median may be far away, and "typical" has become a dangerous word.

The standard deviation, though, does not tell the shape either.

```python rodar
from statistics import mean, median, pstdev

queues = {
    "the lesson": [4, 4, 4, 4, 4, 4, 20, 20],
    "half and half": [1, 1, 1, 1, 15, 15, 15, 15],
    "spread out": [0, 2, 2, 5, 7, 11, 17, 20],
    "a single case": [5, 5, 5, 5, 6, 6, 6, 26],
}
print("queue              mean  spread   median  over 10")
for name, f in queues.items():
    long = sum(x > 10 for x in f)
    print(f"{name:16}{mean(f):7.1f}{pstdev(f):8.1f}{median(f):9.1f}{long:8} of 8")
```

Four queues, the same mean and almost equal deviations. In the first, two long cases. In the second, half finish in 1 minute and half take 15. In the fourth, a single case pulls everything. Each calls for a decision: handling the long ones separately, splitting two services, understanding an exception. A dashboard saying "8 ± 7" would order the same thing for all of them. Justin Matejka and George Fitzmaurice, cited in the first pass, took this to the extreme: they created a method that makes datasets like these with whatever drawing you want [@matejka2017].

## The bar of averages joins the two problems
A bar is good for counts. The stack of boxes has eight boxes, and the bar goes up to eight. A bar of averages uses the same object to say something else: the tip is a balancing point, and the data lie on both sides. That is what one person in five drew wrongly in the study by Kerns and Wilmer [@kerns2021].

```svg alt="On the left, a bar made of eight stacked boxes; on the right, a mean bar with height 8, six dots at 4 and two at 20" legenda="Both bars are worth 8. On the left, the tip is the end of the stack. On the right, the cases, in yellow, sit below it and far above it."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="100" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">count</text><text x="300" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">mean</text><path d="M30 206H170" stroke="#a9b7c6" stroke-width="2"/><path d="M230 206H370" stroke="#a9b7c6" stroke-width="2"/><rect x="72" y="189" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="172" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="155" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="138" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="121" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="104" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="87" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="70" width="56" height="15" rx="3" fill="#6aaeff"/><text x="140" y="82" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">8</text><rect x="272" y="153.2" width="56" height="52.8" rx="3" fill="#6aaeff" opacity="0.4"/><circle cx="280" cy="179.6" r="5" fill="#facc15"/><circle cx="288" cy="179.6" r="5" fill="#facc15"/><circle cx="296" cy="179.6" r="5" fill="#facc15"/><circle cx="304" cy="179.6" r="5" fill="#facc15"/><circle cx="312" cy="179.6" r="5" fill="#facc15"/><circle cx="320" cy="179.6" r="5" fill="#facc15"/><circle cx="290" cy="74.0" r="5" fill="#facc15"/><circle cx="310" cy="74.0" r="5" fill="#facc15"/><text x="340" y="158.2" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">8</text><text x="340" y="184.6" font-size="15" fill="#facc15" text-anchor="start">4 min</text><text x="340" y="79" font-size="15" fill="#facc15" text-anchor="start">20 min</text><text x="100" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">all of it fits inside</text><text x="300" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">nobody is at the tip</text></svg>
```

The habit is strong even where it ought to be weak. Tracey Weissgerber and colleagues read the 703 articles published over three months in the leading physiology journals. In 85.6% there was at least one bar chart for continuous data. Only 13.4% showed the points, 8% a histogram and 5.3% a box plot [@weissgerber2015]. The samples were small, and showing every point would have fitted in the same figure.

And the zero rule? For a bar of averages, it settles the proportion and leaves the main deception in place. The way out is to swap the bar for dots: one dot per case, and a stroke at the median. With eight calls, it fits. With eight thousand, use bands, such as "half end within 4 minutes; one in four goes past 15".

## The little stroke on top of the bar says two opposite things
Many bars of averages carry a vertical stroke at the tip, the error bar. It seems to solve the problem of shape. First, ask **what** it measures.

The **standard deviation** says how much the cases vary. The **standard error** says how much the average would change if the data were collected again. The second is the first divided by the square root of the number of cases. With the eight calls, the estimated deviation is 7.4 minutes and the standard error, 2.6. With eight hundred calls of the same shape, the deviation stays close to 7, and the standard error falls to 0.25.

The little stroke shrank almost thirtyfold. The calls are still as unequal as before: a quarter of them take 20 minutes. Whoever reads the short stroke as "all close to 8" has understood the opposite.

In Weissgerber's survey, of the articles with bars, 77.6% used the standard error and 15.3%, the standard deviation [@weissgerber2015]. The choice gives the shorter stroke and the cleaner figure. For a meeting, avoid either on its own. If the question is "is the average reliable?", write the range in words. If it is "what awaits the next person who calls?", show the cases.

## When the average does not move and everyone moved
There is an even deeper cut than that of the average: the **change in the average**. Ten people took on average 10 minutes over a task. After a new screen, the average is still 10. The report says "no effect".

| | Before | After | Change |
|---|---|---|---|
| Five people who use a keyboard | 12 | 8 | −4 |
| Five people who use a screen reader | 8 | 12 | +4 |
| Average of the ten | 10 | 10 | 0 |

The screen helped half and hindered half. Two bars of averages, from zero, of the same height, say that nothing happened. The numbers are invented. Weissgerber and colleagues show the same problem with paired data: the bar makes the measurements look independent and does not say whether the change was the same in each case, while one stroke per person, joining before and after, reveals at once who improved and who got worse [@weissgerber2015].

One stroke per person is the cheapest and most forgotten drawing in internal evaluations. It requires the data to keep track of **who is who** before and after, so it has to be requested at the start of the project, with the care owed to data about people. Splitting by group without knowing the people is the subject of [aula:lermetrica].

# quebre
## The Treasury that started inflation at 8%
In February 2023, the British Treasury published on social media a bar chart of annual inflation from October 2022 to January 2023. The axis started at 8%. Twelve days later, the director general of the body that oversees official statistics wrote to the Treasury: the figure gave a misleading impression of the size of the slowdown [@osr2023].

By this lesson's sum, for inflation of around 10%, an axis at 8% multiplies the drop as drawn by five. The figure of 10 is ours, for the illustration.

The letter has a second argument, less quoted and more interesting. The government had promised to **halve inflation** over the year. With the axis at 8%, the target lay **outside the frame**. The chart was of little use for showing progress towards it. The zero rule was not defended as etiquette: the part that was cut held the information that the text itself was using.

A few months earlier, the chair of the statistics authority had replied to a member of parliament about a line chart from the Department of Health with nurses' pay, on an axis starting at around £20,000. He called the figure a poor and misleading representation. Besides the axis, the lines looked hand-drawn, and the rise for those starting their careers came out larger than the data allowed [@uksa2022]. And he turned down part of the complaint: using values without discounting inflation is a debatable choice, not an error in the drawing.

::: exemplo What the two letters teach anyone who reviews
**Say what the drawing does, not what the person wanted.** Neither letter accuses anyone of lying.
**Keep the axis apart from the rest.** The choice of period, cash or real values and the drawing are three conversations.
**Point to what was left outside the frame.** It is more convincing than quoting the rule.
**Call in those who know beforehand, not afterwards.** Both letters recall that communications teams should consult the head of statistics before publishing.
:::

The case also shows a limit. The letters went out because there is a body with that role. In a company, who writes to the director to say that his chart misleads? The steps in "Saying it without accusing", further down, were made for that.

## Annual reports err in the house's favour
Beattie and Jones examined the 1989 reports of 240 large British companies. Of the 465 graphs of the main financial figures, 142, or 30%, had distortion above 5%. Of the distorted ones, 103 enlarged the trend and 39 reduced it. On average over all of them, the exaggeration was 10.7% [@beattie1992, p. 291 and 298]. Companies with good results used more graphs.

The most common cause is a surprise: **it was not the cut axis**. It was columns with heights out of proportion, for no visible reason, nearly always in graphs with no scale or gridlines [@beattie1992, p. 298]. Whoever looks only at the start of the axis misses the most frequent case. Before asking where the axis starts, ask whether there is an axis.

In Brazil, Beatriz López Nuñez collected by hand the graphs in the reports of 57 companies on the stock exchange index in 2014. She found distortions that favoured the companies and a higher chance of distortion where performance and governance were worse [@lopeznunez2016]. It is an association in one year. It does not show that anyone ordered the exaggeration. It shows that the error is not random: it leans towards whoever publishes.

A 2026 thesis from PUC-Rio looked at the other side, that of the reader. With eye tracking, Emanuelle Avila showed news stories with the title and the chart on a proportional or a manipulated scale. The effects on the gaze were subtle. Even so, readers judged the proportional charts more consistent with the title, above all when the title was neutral [@avila2026]. It is a sign that something is noticed, and that an emphatic title may cover up what was noticed.

## The study that says "less misleading than expected"
Jannetje Driessen and colleagues ran an experiment with 247 people, drawn at random to see a normal line or a cut one, about a fictional bird. Half read that the bird was endangered; half, that it was a pest. The abstract's conclusion: only the story mattered for opinion; the cut had no effect, not even on the estimate of the increase [@driessen2022].

The title is a relief for those who cut axes. It is worth opening the tables.

| Estimated increase (the right one, according to the analysis, was about 16%) | Full axis | Cut axis |
|---|---|---|
| Pest story | 21.5% | 29.2% |
| Endangered bird story | 17.3% | 28.4% |

With the cut axis, people estimated 8 to 11 points more. In the plain statistical model, the difference is 9.1 points, with an interval from 5.9 to 12.4. It "disappears" only when the authors add the level of graph literacy and its combination with the type of axis.

Why would it disappear? This reading is the lesson's, not the study's. When a model includes the combination of two variables, the number on the "type of chart" line comes to mean the effect **for someone who scored zero on the literacy test**. Its interval widens a great deal, from −6.9 to 18.2, because almost nobody is at that point. Finding no significance there is different from there being no effect. On opinion, the difference was small even in the plain sum: 0.25 on a scale from 1 to 5.

What the study supports well: the **story** weighed far more than the axis on opinion, 1.86 points against 0.25. What it does not support: "you may cut". The authors themselves end by saying so.

::: debate Who exaggerates the problem of axes?
**For Yang and colleagues**, the effect is persistent, appears in almost everyone and calls for a norm: bars are not to be cut [@yang2021]. **For Correll and colleagues**, the exaggeration exists in every form, so there is no neutral drawing: whoever makes the chart is responsible for the size they chose to show [@correll2020, p. 10]. **For Driessen and colleagues**, in a real context the story dominates [@driessen2022]. **For Witt**, zero is what tends to mislead in science [@witt2019].

The four fit together once you say what each one measured: impression of size, impression in bars and lines, opinion about a news story, classification of standardised effects. The real disagreement is about advice. Yang wants a rule, because a rule protects the distracted reader. Correll wants judgement, because the rule gives an alibi to those who mislead without cutting.
:::

## The most common deception may lie outside the drawing
Leo Yu-Ho Lo and colleagues gathered 1,143 images reported on the internet as misleading and classified 74 types of problem. The cut axis was **first** on the list [@lo2022, p. 4]. It seems to close the matter.

Maxim Lisnic and colleagues started somewhere else. Instead of charts already accused, they took 9,958 posts with charts about Covid-19. Only 1.2% had a cut axis. And drawings that broke the rules were as common in posts with misinformation as in neutral ones. What misled was the reasoning: hand-picking the period, setting an arbitrary threshold, concluding a cause [@lisnic2023, p. 1-5].

The two studies measure different things. The first says what people **complain** about. The second, what **circulates**. We learnt to look for cut axes, and we find cut axes. Where you look decides what you count, and [aula:taxabase] shows how much that weighs.

This changes Débora's routine. After checking the axis, three questions remain that no charting program asks: why does the series start in this month? Who was left out of the count? Does the title claim more than the drawing shows?

## How to mislead with the axis starting at zero
This list is for reviewing charts, not for making them. Every case below passes the rule.

- **Flattening.** A failure that rose from 0.1% to 0.4% on an axis from 0 to 100%. The fourfold rise vanishes.
- **Stretching.** An honest line in a long frame, so that the fall looks like a plain.
- **Swapping the measure.** Showing the 98% that went well when the conversation is about the 2% who waited.
- **Accumulating.** A total that only goes up, even in the month when nobody bought anything.
- **Summarising.** A bar of averages, from zero, with two opposite publics inside it.
- **Using two axes.** Two lines, each with its own scale. Both start at zero, and whoever draws them chooses where they cross.

If the zero rule becomes the only test, it approves all six. For that reason Débora's method ends with the colleague's sentence, not with the check on the axis.

## Does teaching suspicion work, and how much?
If a warning does not remove the exaggeration, is training worthwhile? The right question is: training **in what**?

Lily Ge, Yuan Cui and Matthew Kay built a test to measure whether a person notices traps in charts, with 45 questions and 497 participants. The traps run from the cut axis to the hand-picked period and the sum that forgot the population. In the open answers of the preliminary study, the vast majority of those who fell for them explained their own reasoning **without noticing** the trap [@ge2023, p. 10]. Asking "did you understand?" would have revealed nothing. The test was designed so that people could answer "it cannot be known", an option that hardly any company dashboard offers.

In Pernambuco, Carlos Lopes's thesis took another route: instead of a list of tricks, ten hours of discussion, over seven sessions, about controversial news and charts, with two classes in the second year of upper secondary school. Students had to defend and contest readings. The thesis reports signs of progress in identifying distortions of scale and omissions, and records that not every argument reached complex levels [@lopes2026]. It is qualitative research, with no comparison group.

The two works point to the same place. Recognising a cut axis is a reflex that is learnt in a minute and fails under pressure. Asking "what was left out?" is a habit, and a habit is trained by discussing real charts with someone who disagrees. The design of such a programme is the subject of [aula:letramento]; here is the advice for one meeting: before commenting on an important chart, give everyone thirty seconds to write down what it does **not** show.

## Nobody fits the average cockpit
In 1950, the United States Air Force measured more than 4,000 airmen. Lieutenant Gilbert Daniels chose ten measures that are useful for clothing and asked how many men were "approximately average" in all of them. He was generous: he counted as average anyone close to the middle 30% of each measure.

Of the 4,063, 1,055 were of average height. Of those, 302 also had an average chest. Then 143, 73, 28, 12, 6, 3, 2. On the tenth measure, **zero** [@daniels1952, p. 3]. The 1952 report concludes that the average man is a misleading concept for designing anything, above all when there is more than one dimension.

```svg alt="Shrinking bars: 4,063 men, 1,055 of average height, 302, 143, 73, 28 and, with ten measures, zero" legenda="Each row keeps only those who are also average on the next measure. Four measures between 28 and zero are left out. Data from Daniels, 1952."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">How many are still average in everything</text><text x="140" y="58" font-size="15" fill="#a9b7c6" text-anchor="end">everyone</text><rect x="150" y="40" width="190" height="24" rx="3" fill="#6aaeff"/><text x="348" y="58" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">4,063</text><text x="140" y="90" font-size="15" fill="#a9b7c6" text-anchor="end">height</text><rect x="150" y="72" width="49.3355" height="24" rx="3" fill="#6aaeff"/><text x="207.335" y="90" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">1,055</text><text x="140" y="122" font-size="15" fill="#a9b7c6" text-anchor="end">and chest</text><rect x="150" y="104" width="14.1226" height="24" rx="3" fill="#6aaeff"/><text x="172.123" y="122" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">302</text><text x="140" y="154" font-size="15" fill="#a9b7c6" text-anchor="end">and sleeve</text><rect x="150" y="136" width="6.68718" height="24" rx="3" fill="#6aaeff"/><text x="164.687" y="154" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">143</text><text x="140" y="186" font-size="15" fill="#a9b7c6" text-anchor="end">and crotch height</text><rect x="150" y="168" width="3.41373" height="24" rx="3" fill="#6aaeff"/><text x="161.414" y="186" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">73</text><text x="140" y="218" font-size="15" fill="#a9b7c6" text-anchor="end">and torso</text><rect x="150" y="200" width="2" height="24" rx="3" fill="#6aaeff"/><text x="159.309" y="218" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">28</text><text x="140" y="250" font-size="15" fill="#a9b7c6" text-anchor="end">ten measures</text><text x="158" y="250" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0 people</text></svg>
```

The result does not depend on airmen. If each measure picks out a quarter of the people, and the measures do not move perfectly together, each new requirement cuts the group. The "typical customer", of average age, average income, average use and average time, is probably not in your database. A service designed for that person ends up slightly wrong for everyone.

Daniels's remedy serves too: design for a **range**. He gives the example of a door. Made for average height, it forces half the people to stoop. Made for 95%, almost everyone gets through. Waiting time, type size and card limits are doors.

::: limite What this report is
A short technical note, with men from a single force, in 1950. The author himself says that the definition of "approximately average" is arbitrary. The figure of zero would change with another range. The direction would not.
:::

## A target on the average punishes those who take longer
The dashboard wants to bring the average down from 8 to 7 minutes. There are two arithmetical routes. The first cuts the six short calls from 4 to under 3 minutes. The second cuts the two long ones from 20 to 16. Both take 8 minutes off the total of 64.

The second is more tempting: it touches two people, not six. They are the very ones with the hard case. Whoever answers learns to wind up, to transfer, to ask people to ring again. The case comes back as **one more short call**, and the average falls again. The dashboard celebrates. How a number changes meaning when it becomes a target is in [aula:goodhart].

Show the shape, and the target changes subject. "Two in every eight cases go past 15 minutes: what do they have in common?" is a question about the work. "The average is 8" is a question about haste.

And planning the team by the average errs on the low side. Queues also depend on how much the times vary: with the same 8-minute average, very unequal calls form longer queues than equal ones. The sum is in [aula:littleproc].

## Who pays for the exaggeration
In the phone company's case, the drawing almost cost a team its bonus. It is worth following who gains and who loses, because that explains why the mistake survives. This section is the lesson's own reading.

**Whoever presents** gains attention. A difference that looks threefold holds the room; two equal bars send people to their phones. The exaggeration is rewarded on the spot, and the correction, if it comes, comes by email.

**Whoever decides** receives a false clarity and likes it. Ivo laughed when he saw the full axis. In another room, someone would have defended the decision already made.

**Whoever is measured** pays. And, in their own defence, they seem to make excuses, as Sônia did. The number was on her side, and the drawing, against her. The disadvantage is greater for those with less of a seat at the table: the outsourced team, the night shift, whoever was not invited and will learn about the chart from its result.

**Whoever could check** does not always feel authorised to. Beattie and Jones ended their study by asking for the responsibility of auditors and directors over graphs to be made explicit [@beattie1992, p. 291]. In 1992, the figures on the balance sheet were audited, and the drawing of them was no man's land.

Hence a rule of fairness, more important than the rule of zero: **whoever will be judged by a chart should see it before the room does**. It costs an email. It would have spared the whole meeting.

## Saying it without accusing
The message from the first pass has four pieces, and the order matters. A version for bosses:

1. **The effect on the reader.** "I showed the figure to two people for three seconds. Both said that A is much worse."
2. **The number.** "It is 2 points, 20 calls in every 1,000."
3. **The way out, ready made.** "I made this version. The title already states the difference."
4. **The risk for whoever presents.** "If someone asks about the axis in the meeting, the conversation becomes the axis."

Notice what was left out: "misleading", "manipulated", "rule". It is nearly always the program's default or haste. When it is not, the sentence still serves, because it makes the person choose between the good version and an explanation.

# agora
## Exercises, from the factor to the proof
::: exercicio 1. A chart's factor
Two bars are worth 40 and 44, and the axis starts at 36. How many times the first does the second look? What is the exaggeration factor? Where should the axis start for the second to look 25% larger?
:::

::: solucao
The heights are 4 and 8: the second looks double. The factor is $40/(40-36) = 10$: a real rise of 10% becomes 100%. To look 25% larger, $\frac{4}{40-t} = 0.25$, so $40 - t = 16$ and $t = 24$. Notice that "25%" would be an exaggeration too, by 2.5 times.
:::

::: exercicio 2. Is zero compulsory?
Decide and justify in one sentence: (a) bars of sales in four shops; (b) a line of the temperature of a vaccine in the fridge, which must stay between 2 °C and 8 °C; (c) dots with the race times of twenty women runners; (d) bars with a course's average mark, from 1 to 5; (e) an area with the number of pupils per year.
:::

::: solucao
(a) Yes: the bar asks "how many times?". (b) No: what matters is the band from 2 to 8, and it should be drawn. (c) No: what matters is who came first and by how much; write the scale. (d) Zero does not exist on the scale, and the average hides those who gave 1; show how many people gave each mark, in bars starting at zero **people**. (e) Yes: an area is a body, and cutting the base changes its size.
:::

::: exercicio 3. Who grew more?
Course A went from 80 to 92 pupils. Course B, from 50 to 56. Which grew more in pupils and in percentage? From which start of the axis do B's bars seem to grow more?
:::

::: solucao
A grew by 12 pupils and 15%. B, by 6 pupils and 12%. The point is $t = \frac{80 \times 6 - 50 \times 12}{6 - 12} = \frac{-120}{-6} = 20$. Check: at 20, the bars grow by $12/60$ and $6/30$, both 20%. Above that, B seems to win. An axis at 40, which many programs would choose to "make use of the space", shows 30% against 60%.
:::

::: exercicio 4. The same fact, two honest starts
A filter cut faulty parts from 3% to 1.5%. Write two true titles, one that makes the result look enormous and another that makes it look like nothing. Then write what you would publish.
:::

::: solucao
"Faults fall by half." "Good parts go from 97% to 98.5%." Both fit in bars starting at zero. To publish: "Of every 1,000 parts, faulty ones fell from 30 to 15". It carries both sizes, the relative and the absolute, and lets the person multiply by their own output. It still has to say how many parts were counted.
:::

::: exercicio 5. Be wary of "typical"
Ten deliveries took 2, 2, 2, 2, 2, 2, 2, 30, 30 and 30 minutes. Work out the mean, the median and the standard deviation. Check the median theorem. Write the sentence for the dashboard.
:::

::: solucao
Mean: $104/10 = 10.4$. Median: 2. Standard deviation: about 12.8. The distance, 8.4, is less than 12.8, as the theorem requires. A deviation larger than the mean was already the alarm. Sentence: "seven in every ten deliveries take 2 minutes; three take 30". None took close to 10.
:::

::: exercicio 6. Prove it: every exaggeration has its axis
Two bars are worth $0 < a < b$. Show that, for every $r > b/a$, there is a single start of the axis $t$ between 0 and $a$ with which the second bar looks $r$ times the first. Use the result to find the axis of Débora's slide.
:::

::: solucao
We want $\frac{b-t}{a-t} = r$, that is, $b - t = ra - rt$, or $t(r-1) = ra - b$. As $r > b/a > 1$, we can divide: $t = \frac{ra - b}{r-1}$, and the solution is unique. It is positive, because $ra > b$. And it is less than $a$, because $ra - b < ra - a = a(r-1)$, since $b > a$.

For $a = 96$, $b = 98$ and $r = 3$: $t = (288 - 98)/2 = 95$. The moral: choosing the axis **is** choosing the ratio the person will see. There is no such thing as a cut "only to make use of the space".
:::

::: exercicio 7. Prove it: what an average forbids
A measure cannot be negative and has mean $\mu$. Show that at most a fraction $\mu/c$ of the cases reaches $c$ or more. Apply it to the dashboard with $c = 20$ and say why the result does not replace the count.
:::

::: solucao
Let $q$ be the fraction of cases worth $c$ or more. The mean adds up every case. Those that reach $c$ contribute at least $qc$, and the others, zero or more. So $\mu \ge qc$, and $q \le \mu/c$.

With a mean of 8 and $c = 20$, at most 40% of calls reach 20 minutes. On the dashboard it was 25%. The limit holds for any shape, and is loose for that reason: it says what is impossible, not what happened. It is an inequality known by the name of Markov.
:::

## A qualifying case: the bus poster
The case is invented. The council of Serra Alta hires two bus companies. "On time" means up to 5 minutes late, and the contract fines anyone below 85% in the month. On Friday, a poster goes up at every stop. You receive the draft.

**Figure 1.** Bars with the axis starting at 80: Blue, 88%; Green, 84%. Title: "Blue is twice as punctual".

**Figure 2.** One bar per company, with the average delay: 6 minutes for both. Title: "Delays are the same at both".

**Figure 3.** A line of the town's punctuality over 12 months, with the axis from 80 to 90, rising from 84 to 86. Title: "Historic improvement".

**From the spreadsheet.** Of every 100 Blue trips, 88 were 3 minutes late and 12 were 28 minutes late. Of every 100 Green trips, 84 were 5 minutes late, 12 were 11 minutes late and 4 were 12 minutes late. Blue ran 4,000 trips in the month; Green, 1,000. All of them were recorded. Over the last two years, the town's punctuality varied between 82% and 87%.

**From those who asked.** The councillor wants to show results. Green threatens to go to court if the poster harms it. A residents' association says the problem is Blue's night route.

Write the opinion: what is wrong in each figure, the poster you would publish and what cannot be claimed.

::: solucao A defensible answer, with comments
**Figure 1.** The heights are 8 and 4, and that is where "twice" came from. The factor is 21. The true ratio is 1.05. The title repeats the drawing, not the data. With zero, the difference vanishes; and there is a difference that matters, the one with the contract: Green is 1 point below 85%. Use points relative to 85, with the limit written: Blue +3, Green −1.

**Figure 2.** The number is right and the title, wrong. The averages are equal and the experiences, opposite. At Green almost everyone is a little late, and the worst case is 12 minutes. At Blue, most wait 3 minutes, and **12 in every 100 trips** are almost half an hour late. Zero on the axis did not help at all. Show the trips: a hundred dots per company, with colour and shape marking more than 10 minutes.

**Figure 3.** A line with an axis from 80 to 90 and a written scale may be published. The title may not: 86% is inside the wobble from 82% to 87%. "Historic" does not stand. An honest title: "Punctuality at 86%; over the last two years, it stayed between 82% and 87%".

**The poster.** One sentence per company, in people's terms. "Green: 84 in every 100 buses on time; the contract asks for 85. When late, they arrive within 12 minutes." "Blue: 88 in every 100 on time. When late, the wait goes past 25 minutes." Whoever is at the stop needs that to decide whether to wait or to walk.

**What cannot be claimed.** That the night route is the cause: the spreadsheet received does not give the time of day. It is worth asking for, because the residents' hypothesis is specific and cheap to check. That Blue is better: it depends on whether you weigh the frequency or the size of the delay more. That Green "will improve" or get worse.

**The fine.** The trips were all counted. The 84% is not a sample of anything: it is the month. For the contract, it is below. If the question is "is Green, in general, a company under 85%?", a thousand trips leave a margin of some 2.3 points, and the answer is "we cannot tell". Those are two questions, and the legal team answers the first.

**Where a good answer may differ.** Someone may refuse a poster with company names, thinking that it punishes in the public square what the contract punishes through a process. That is defensible, provided the information useful to passengers does not disappear. Someone may keep bars from zero for both, as the best-known drawing, with the contract line on top. That works too, if the title says "1 point below".
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Axis | "It has to start at zero" | Works out the factor and redraws | Shows that zero hides the contract and changes the reference |
| Average | Accepts "the same" | Shows the distribution | Says who waits and how long, in people |
| Title | No comment | Corrects the exaggeration | Separates what the drawing says from what the title claims |
| Chance | Ignores it | Uses the historical range | Tells a full count from a sample |
| People | Writes for the councillor | Writes for the passenger | Treats the residents' complaint as a hypothesis to test |

## A research project that fits in a term
**Question.** In the charts of a real company, does locking the scale from month to month reduce the meetings called over normal variation?

**Why it is missing.** The studies in this lesson measure impression or reading right after the figure is seen. Correll and colleagues leave the decision for future work [@correll2020, p. 10].

**Method.** Six monthly dashboards, drawn at random into two groups. In one, the program adjusts the scale every month, as today. In the other, the scale is locked to a range covering two years, with the target drawn. After three months, the groups swap.

**Data.** Requests for an explanation per dashboard and per month, and how many matched variation outside the historical wobble, judged by someone who does not know the group.

**Threats to validity.** Six dashboards are few. People talk to each other. The novelty draws attention in the first months. Record beforehand the difference that would matter.

**What would change the conclusion.** If the needless requests do not fall, the problem was not in the axis: it was in the culture of asking for an explanation at every dip.

# lembrar
## Where the rule has support, in six lines
**Proved.** Only an axis at zero keeps the ratio between values. The cut keeps order, equality and the comparison between differences. The relative exaggeration is $a/(a-t)$.

**Well measured.** Cut bars increase the impression of difference in almost everyone, and a warning reduces it without removing it [@yang2021].

**Measured in few people.** Cut lines exaggerate as much as bars, and a drawn break does not help [@correll2020]. Zero hides effects measured in standard deviations [@witt2019].

**Measured and disputed.** In a news context, the story weighs more than the axis [@driessen2022]. In tasks with a right answer, only a cut that reverses the relation brings the score down [@long2024].

**Without support.** "Every chart starts at zero", for lines, temperatures, marks and logarithms. And "with lines anything goes", too.

**This lesson's opinion.** For bars, keep the rule with no exception: it is cheap, it protects the hurried reader and it has a way out, which is switching to dots.

## Three open questions and how to investigate each one
::: aberto Does the exaggeration change decisions?
Yang and Correll measured impression; Driessen, opinion about a fictional case. We did not find in this search a study with work decisions, real money and a company's own charts. **Method:** a random draw of versions on a dashboard in use. **Threat:** those who decide also know the numbers by heart. **What would change it:** if the decision is the same, the cut is a problem of clarity and trust, not of outcome.
:::

::: aberto Why does the line mislead like the bar?
The theory of the "body" predicted that the line would escape, and Correll's experiment saw no difference [@correll2020]. Long and Kay cite those who hold that both are read by the distance to the base [@long2024, p. 9]. **Method:** track the gaze over bars and lines with the same data, with and without a baseline. **Threat:** looking at a place does not prove thinking about it. **What would change it:** if the base guides both readings, the exemption for lines loses its foundation.
:::

::: aberto What serves the person who strays from the average?
Davis and colleagues show that the ranking of precision varies between people [@davis2024]. **Method:** let each person choose between two drawings and compare how well they do with the chosen one and with an imposed one. **Threat:** people choose what they know, not what is best. **What would change it:** if the choice is right, the dashboard should offer two forms, and that would also help those who use a screen reader or cannot tell colours apart.
:::

## What would make this lesson change its advice
A large study showing cut bars, with the difference written in the title, read with the same impression as full ones would make the rule for bars negotiable. A study showing lines from zero leading to better decisions on business series would give zero back to lines. Today we have neither.

## For Monday morning
1. Open the last report. On each bar, read the number at the base. If there is no number, that is the first repair.
2. Write the question beside each chart: "how many times?", "how many points?" or "did it pass the limit?".
3. Do the three-second test with someone from outside and compare their sentence with yours.
4. Swap one bar of averages for dots or for two sentences with counts.
5. Compare the deviation with the mean. If they are similar, look for the groups.
6. Lock the scale of the charts that recur every month and draw the target.
7. Look for "typical", "average" and "in general" in the text. Swap them for "so many in every ten".

**When not to use this.** To explore data on your own, cut, enlarge and turn as you please: the axis is a magnifying glass, and the only person who can be misled is you. For two or three numbers, a sentence or a table makes the chart unnecessary. And, if the deadline is five minutes away, do one thing only: write the difference, with its unit, in the title.
