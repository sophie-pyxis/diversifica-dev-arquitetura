# ideia
## Three stages, three questions that cannot stand in for one another
The first pass gave each stage a question: shadow asks whether it works, canary asks whether it is safe, and the A/B test asks whether it makes a difference. What is missing is why one stage cannot answer another's question. There is a single cause: **what you are able to observe changes**.

Call $f(x)$ the current model's decision for case $x$, and $g(x)$ the new one's. Both are 0 or 1: visit or not, check or not. Call $Y(1)$ what would happen if somebody acted on the case, and $Y(0)$ what would happen if nobody did. Only one of the two ever takes place.

::: definicao What each stage measures
- **Shadow.** For every case, you see $f(x)$ and $g(x)$. You see only the result of $f$, because $f$ is the one that acts.
- **Canary.** In a small share of the cases, $g$ acts. You see whether something breaks or gets much worse there.
- **A/B test.** A draw decides who acts, $f$ or $g$. You see the average difference in results between the two sides.
:::

The definition already holds the main warning. In shadow, the new model **speaks and does not act**. Anything that depends on somebody having acted is left out.

Eighteen people who put models into production were interviewed by Shreya Shankar and colleagues. Each company had its own names for the stages (canary, shadow, A/B) and usually had between one and four. The paper records the same limit: in products where the person reacts to the prediction, such as recommendations, the model cannot be evaluated in shadow, because nobody interacts with an answer they do not see [@shankar2022, p. 6].

## When the shadow answers everything, and when it does not
There are problems where the result arrives anyway. A model predicts tomorrow's rain. Wet or dry, the answer turns up, whatever the model said. In that case the shadow is almost a complete examination.

There are problems where the action **creates** the label. A crew only finds out whether there was a leak in the street by going there. A bank only finds out whether the person would pay by lending. The lesson on shadow traffic, [aula:sombra], introduces this second group by the name Himabindu Lakkaraju and colleagues gave it, selective labels [@lakkaraju2017]. Here we are going to measure the size of the hole.

| question about your problem | if yes | if no |
|---|---|---|
| does the result appear even when nobody acts? | the shadow measures correctness | the shadow measures disagreement |
| does the action change the result? | you have to act to find out | the label serves both models |
| does the person see the prediction and react? | only canary and A/B will show it | the shadow covers more |
| does the model compete for a slot, a crew or stock? | one case interferes with another | each case counts on its own |

Answer all four before you set the dates of the shadow. They tell you what you will be able to claim at the end.

## One case for the whole lesson
Águas do Cerro is a **fictional** water company, and all its numbers are invented. Its field crews make 200 visits a week looking for hidden leaks. The list of addresses comes from an old rule that looks at pressure and complaints. Naíma has trained a new model, which looks at consumption in the small hours, when hardly anyone is using water.

The model ran in shadow for four weeks. It wrote its own list of 200 addresses a week, and the crews went on following the old one.

| addresses in 4 weeks | how many | leaks found |
|---|---|---|
| on both lists | 520 | 182 (35%) |
| only on the old list | 280 | 58 (20.7%) |
| only on the new list | 280 | nobody visited |

That last cell is the lesson. The new model may be excellent or dreadful, and **no line of the table says which**.

```svg alt="Two lists of 800 addresses. 520 are shared, with 35 per cent right. 280 are only on the old list, with 20.7 per cent. 280 are only on the new one, and nobody visited them" legenda="The shared part does not help you choose. The decision depends on the two outer blocks, and one of them is empty."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="20" y="52" width="250" height="62" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="130" y="130" width="250" height="62" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="130" y="40" width="140" height="164" rx="8" fill="#34d399" opacity=".14"/><path d="M130 40V204M270 40V204" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="20" y="32" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">old list</text><text x="380" y="222" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">new list</text><text x="75" y="80" font-size="20" text-anchor="middle" fill="#6aaeff" font-weight="700">280</text><text x="75" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">20.7% right</text><text x="200" y="80" font-size="20" text-anchor="middle" fill="#34d399" font-weight="700">520</text><text x="200" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">35% right</text><text x="200" y="158" font-size="20" text-anchor="middle" fill="#34d399" font-weight="700">520</text><text x="200" y="180" font-size="15" text-anchor="middle" fill="#e6edf3">35% right</text><text x="325" y="158" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">280</text><text x="325" y="180" font-size="15" text-anchor="middle" fill="#fb8b8b">nobody went</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">in green, addresses on both lists</text></svg>
```

## What stays in the neighbouring lessons
Copying requests between systems, side effects that leak out and the comparison with an old program are in [aula:sombra]. The rule that says go forward or go back when somebody checks the result all the time is in [aula:gateonda]. Who should come first is in [aula:coorte]. The price of waiting has its own sums in [aula:atrasocusto]. Why a laboratory score vanishes in production belongs to [aula:offon]. Three questions remain here: what a shadow can prove, how long it needs and what to say to the person who wants to skip the stage.

# imagine
## What the wings show and what they hide
**Where it is right.** In the wings, the understudy speaks the lines at the same time as the lead. If she forgets a scene, the company finds out without spoiling anyone's evening. That is the best use of a shadow: finding the gross defect, cheaply and early.

**Where it misleads.** In the theatre, both have the same script. From the wings you can tell which line was right. In many systems, when the two models disagree, nobody knows who was right. It is as if the understudy were following another play, and the audience had only seen the first.

**What it hides.** The lead **shares the stage** with other people. They fit their step, their pause and their voice to hers. The understudy may know everything and still bump into everybody on her first night. The shadow does not show that bump. In a service, it looks like a crew that cannot make sense of the new list, a longer drive between two visits or a phone that rings more often.

The wings teach one more detail. If the lead overhears the understudy and changes a line, the rehearsal has stopped being a rehearsal. The people who work with the current model should not see the new one's answer while the comparison lasts.

# preveja
## "They agree 99% of the time" can hide half the finds
Ask a room: the two models agree in 99.1% of cases, can we switch? Almost everybody says yes. Do the sum for a rare case.

There are 10,000 addresses, and only 300 have a leak. The current model points to 180 of them, all correct. The new one points to 90 of those 180 and to nothing else. The two disagree on 90 addresses in 10,000, or 0.9%. Agreement is **99.1%**, and the new model has lost **half** of what the old one used to find.

Agreement is high because both say "no" almost all the time. When the case that matters is rare, count the disagreement **inside** it: of the 180 that one pointed to, how many does the other point to as well? The answer, 50%, ends the conversation. What rarity does to any percentage is in [aula:taxabase], and the table with the four kinds of right and wrong is in [aula:confusao].

## "More time will settle it" holds for some doubts only
The second guess is that every doubt shrinks if you wait. At Águas do Cerro, after four weeks, nobody knows how many of the 280 addresses on the new list had a leak. After twelve weeks, nobody will know how many of the 840 did. The number of cases triples, and the ignorance stays whole.

The reason is that there are two kinds of uncertainty. One comes from having seen few cases: it shrinks with time. The other comes from **never looking in a certain direction**: it does not shrink. The next part demonstrates this, and the proof can be checked on paper.

Before you ask for more weeks, say out loud: "what will we know in week six that we do not know today?". If the answer is "the same thing, with more rows", the shadow is over.

## "The model is getting it wrong" is often the plumbing
The third guess is about the cause. When the score falls in production, the team blames the model and asks to train it again.

At the University of California, San Francisco, a model for predicting kidney injury after surgery had been right in 88.4% of stored cases. In January 2025 it began a silent evaluation, with 1,108 operations. It was then right in 82.9%. The team compared the data and saw that **17 of the 30 variables** were arriving with many blanks. The program that fetched the data had been badly specified. Once that was corrected, in February, the figure rose to 87.2% [@elia2026, p. 9].

One piece was still missing. The false alarms were concentrated in a small group. Reading 31 patient records, one by one, the team saw that 21 of those patients should never have entered the prediction [@elia2026, p. 10]. Nobody retrained the model: they mended the data fetch and the rule about who goes in.

It is one hospital, described by the people who built the method. Even so, it shows what a shadow does best. **It examines the whole path of the data, with today's data.** A test on stored data never travels that path.

# rodar
## Only the disagreement decides
Go back to the Águas do Cerro table. Each list has 800 addresses over four weeks, and 520 appear on both. Those 520 yield the same with either model. They are 65% of the work and do not help you choose.

::: teorema The difference lives in the disputed cases
Two models choose $n$ cases each, and $d$ cases on each list are not on the other. If $p_g$ is the hit rate in the cases only the new one chose, and $p_f$ the rate in those only the old one chose, the difference between the hit rates of the two lists is
$$ \frac{d}{n}\,(p_g - p_f). $$
:::

::: demonstracao
Let $c$ be the hits in the $n-d$ shared cases. The new list is right in $c + d\,p_g$ of $n$ cases, and the old one in $c + d\,p_f$. Subtract and divide by $n$: the $c$ terms cancel, and $d\,(p_g - p_f)/n$ remains.
:::

Two practical consequences. If the lists almost coincide, the switch changes little and does not deserve a long debate. If they differ a lot, the whole question fits in one sentence: **do the addresses only the new one chose have more leaks than those only the old one chose?**

## What four weeks of shadow entitle you to say
The program works out the worst and the best possible case for the new model, without inventing anything about the addresses nobody visited.

```python rodar
both = {"visits": 520, "leaks": 182}
only_old = {"visits": 280, "leaks": 58}
only_new = 280
total = both["visits"] + only_old["visits"]

old = both["leaks"] + only_old["leaks"]
print(f"old: {old / total:.1%}")
for name, found in [("worst case", 0), ("best case", only_new)]:
    new = both["leaks"] + found
    print(f"new, {name}: {new / total:.1%}")
cut = only_old["leaks"] / only_old["visits"]
print(f"the new one wins if it is right in over {cut:.1%}")
print("of the addresses nobody visited")
```

The old one is right 30% of the time. The new one is right between 22.8% and 57.8% of the time. The shadow cannot say whether it is better. The program does hand over something valuable, though: the **cut-off**. The question "is the model any good?" has become "does it beat 20.7% on the disputed addresses?".

```svg alt="Ruler from 0 to 60 per cent. The old model is a line at 30 per cent. The new one is a band from 22.8 to 57.8 per cent, which contains the line" legenda="While the band contains the blue line, the shadow cannot choose. More weeks do not narrow it."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><path d="M40 150H372" stroke="#94a3b8" stroke-width="2"/><path d="M40 146v8" stroke="#94a3b8" stroke-width="2"/><text x="40" y="174" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><path d="M144 146v8" stroke="#94a3b8" stroke-width="2"/><text x="144" y="174" font-size="15" text-anchor="middle" fill="#a9b7c6">20%</text><path d="M248 146v8" stroke="#94a3b8" stroke-width="2"/><text x="248" y="174" font-size="15" text-anchor="middle" fill="#a9b7c6">40%</text><path d="M352 146v8" stroke="#94a3b8" stroke-width="2"/><text x="352" y="174" font-size="15" text-anchor="middle" fill="#a9b7c6">60%</text><rect x="158.3" y="92" width="182" height="26" rx="6" fill="#facc15" opacity=".35"/><path d="M158.3 86v38M340.3 86v38" stroke="#facc15" stroke-width="4"/><text x="269.15" y="111" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">new: unknown</text><text x="152.3" y="111" font-size="15" text-anchor="end" fill="#facc15">22.8%</text><text x="346.3" y="111" font-size="15" text-anchor="start" fill="#facc15">57.8%</text><path d="M196 44V146" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><text x="196" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">old: 30%</text><text x="200" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">leaks per visit</text></svg>
```

::: teorema More shadow does not narrow the band
If the cases only the new model chose never receive action, the new model's hit rate, given any amount of shadow data, lies in a band of width $d/n$. There are two worlds with the same shadow data, one where the new model is the better and one where it is the worse, whenever $0 < p_f < 1$.
:::

::: demonstracao
The shadow data are the lists and the results of the cases the old model chose. Build world A, where every case chosen only by the new model is a hit, and world B, where none is. In both, the lists and the observed results are identical, because nobody acted on those cases. In world A, $p_g = 1$; in B, $p_g = 0$. The new model's rate is $(c + d)/n$ in A and $c/n$ in B, and the distance between them is $d/n$. By the previous theorem, the difference between the models is positive in A, because $1 > p_f$, and negative in B, because $0 < p_f$. No method that uses only the shadow data can tell the worlds apart, because the data are the same.
:::

The width is $280/800 = 35$ points. It depends on the disputed **fraction**, and not on the number of weeks. Run the shadow for a year and the band will still be 35 points wide, if the lists go on differing in the same proportion. This is the sum the director is about to enjoy, and rightly so.

## When the label comes on its own, shadow is the cheapest examination there is
The other side of the coin deserves the same attention. Take a problem where the result appears anyway, such as predicting whether a delivery will arrive on time. Both models answer the **same** cases. That is worth a lot.

::: teorema Why comparing on the same cases saves effort
Let $\delta$ be the true difference between the rates of correct answers, and $d$ the fraction of cases where one model is right and the other wrong. With $n$ cases drawn at random and answered by both, the variance of the observed difference is $(d - \delta^2)/n$.
:::

::: demonstracao
In each case, define $D = 1$ if only the new model is right, $-1$ if only the old one is right, and $0$ otherwise. The mean of $D$ is $\delta$. The square $D^2$ is 1 exactly in the cases where one is right and the other wrong, and its mean is $d$. The variance of $D$ is $d - \delta^2$, and that of the mean of $n$ independent cases is this quantity divided by $n$.
:::

Quinn McNemar published in 1947 the formulas for judging the difference between two proportions measured on the same cases [@mcnemar1947]. Put numbers in: the old one is right 85% of the time, the new one 88%, and in 7% of cases one is right and the other wrong. To have an 80% chance of noticing the difference, with a 5% risk of a false alarm, you need about **600 cases** in the shadow. In a test with two separate groups of people, it would be about **2,030 in each group**.

Evan Miller recommends the same care for language models: compare question by question, and not one average against another, because the extra precision comes for free [@miller2024, p. 7 and 8].

## The green week always looks worse
There is a trap in the calendar. Some leaks are confirmed on the day, and some need digging. Suppose 40% are confirmed in the same week, 30% in the next and 30% in the one after. The program shows what you can see in week six, with a true rate of 30% in every week.

```python rodar
VISITS, TRUTH = 100, 0.30
CONFIRMS = [0.4, 0.3, 0.3]


def seen(age):
    part = sum(CONFIRMS[: age + 1])
    return VISITS * TRUTH * part


today = 6
for week in range(1, today + 1):
    found = seen(today - week)
    print(f"week {week}: {found:.0f} in {VISITS}")
fresh = seen(0) + seen(1)
print(f"last two weeks: {fresh / 200:.1%}")
ripe = sum(seen(today - w) for w in range(1, 5))
print(f"mature weeks: {ripe / 400:.1%}")
```

The rate **appears** to fall to 16.5%, and nothing has changed. Anyone comparing the new model, recently switched on, with the full history of the old one will reject a good model. In advertising the problem is known as delayed feedback: a click that has not yet become a purchase goes in as a negative, and the mix of labels in training is no longer the one in use [@yasui2020, p. 1].

The defence is a rule of hygiene: **compare equal ages**. Either wait for the week to mature, or look at both models with labels of the same age. And never end a test in the week it began to look bad, or good, without checking the age of the data.

# linhas
## How long to wait: four clocks, and the slowest one counts
"One week in shadow" appears in the shop's decision because it needed a number. Where should the number come from? From four clocks running at the same time.

| clock | question | at Águas do Cerro |
|---|---|---|
| **sample** | how many disputed cases do I need to see? | 150 per side |
| **cycle** | which unusual week has not turned up yet? | a month end and a heavy rain |
| **label** | how long until the result matures? | 2 weeks |
| **rare** | which serious case may not appear? | hospital and school: 3 a month |

The wait is the label plus the longer of sample and cycle:
$$ T = \max(T_{\text{sample}},\ T_{\text{cycle}}) + T_{\text{label}}. $$

```svg alt="Four bars in weeks. Sample, 4.3. Cycle, 5. Label, 2, starting after the cycle. Rare, dashed, does not fit" legenda="The decision comes in week 7: the longer bar between sample and cycle, plus the time for the label to mature. The rare case needs another route."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M112 24V206" stroke="#263241" stroke-width="1.5"/><text x="112" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M150 24V206" stroke="#263241" stroke-width="1.5"/><text x="150" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><path d="M188 24V206" stroke="#263241" stroke-width="1.5"/><text x="188" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><path d="M226 24V206" stroke="#263241" stroke-width="1.5"/><text x="226" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><path d="M264 24V206" stroke="#263241" stroke-width="1.5"/><text x="264" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><path d="M302 24V206" stroke="#263241" stroke-width="1.5"/><text x="302" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><path d="M340 24V206" stroke="#263241" stroke-width="1.5"/><text x="340" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><path d="M378 24V206" stroke="#263241" stroke-width="1.5"/><text x="378" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="100" y="54" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">sample</text><rect x="112" y="34" width="163.4" height="28" rx="6" fill="#6aaeff" opacity=".75"/><text x="100" y="98" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">cycle</text><rect x="112" y="78" width="190" height="28" rx="6" fill="#c084fc" opacity=".75"/><text x="100" y="142" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">label</text><rect x="302" y="122" width="76" height="28" rx="6" fill="#facc15" opacity=".75"/><text x="100" y="186" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">rare</text><rect x="112" y="166" width="266" height="28" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="245" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b">waiting will not do</text><text x="245" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">weeks</text></svg>
```

The fourth clock is left out of the formula on purpose. If a serious case appears three times a month, collecting 60 of them would take twenty months. **A rare case is not solved by waiting.** Set aside the rare cases from the past, build others by hand and run the model on them before you switch anything on. The set of critical cases belongs to [aula:golden], and the rule that gives them no forgiveness is in [aula:promoverml].

The usual mistake is to use the first clock alone. A shop with a lot of traffic collects 600 cases in an hour. One hour on a Tuesday contains no Saturday, no payday and no sale.

## The 150 per side, step by step
Where did the 150 come from? The old list is right in 20.7% of the disputed addresses. Naíma thinks the new one is right in some 35% there. To have an 80% chance of noticing that difference, with a 5% risk of being fooled:
$$ n = \frac{(1.96 + 0.84)^2\,\bigl[0.35 \times 0.65 + 0.207 \times 0.793\bigr]}{(0.35 - 0.207)^2} \approx 150. $$

The number in charge is the one underneath, and it is squared. If the expected difference halves, the sample size quadruples. So the most useful question for the person deciding is: **what difference would make you switch?** Whoever answers "any" is asking for a test without an end.

## The way out: draw lots for the disputed slots
The shadow has stopped teaching, and switching everything on Monday is frightening. There is a road in between. The 130 addresses a week that are on both lists carry on as usual. That leaves 70 disputed slots. A draw gives 35 to the new list and 35 to the old one.

::: teorema The draw repairs what the shadow could not see
Draw each disputed case to receive action with probability $e > 0$, looking at nothing else. Add up the hits among the drawn cases and divide by $e$. On average, that sum is the total number of hits there would be if all of them received action.
:::

::: demonstracao
Let $y_i$ equal 1 if case $i$ has a leak, and $S_i$ equal 1 if it was drawn. The sum is $\sum_i S_i\,y_i / e$. Since the draw does not look at $y_i$, the mean of $S_i$ is $e$, and the mean of each term is $e\,y_i/e = y_i$. Adding them gives $\sum_i y_i$. If $e = 0$, the division does not exist: that is the shadow.
:::

The last sentence of the proof is the mathematical definition of the blindness. Léon Bottou and colleagues use the same idea, with weights that vary from case to case, to answer what would have happened in an advertising system under another policy. Their condition is the one here: you can say nothing about a choice the real system would never make, and precision collapses when that choice is too rare [@bottou2013, p. 19 and 20].

The program simulates five weeks of the draw in three worlds. The draw has a fixed seed, so your output will be the same.

```python rodar
from random import Random


def draw(new_hit_rate, weeks=5, per_side=35):
    r = Random(12)
    n = weeks * per_side
    new = sum(r.random() < new_hit_rate for _ in range(n))
    old = sum(r.random() < 0.207 for _ in range(n))
    a, b = new / n, old / n
    error = ((a * (1 - a) + b * (1 - b)) / n) ** 0.5
    low, high = a - b - 1.96 * error, a - b + 1.96 * error
    if low > 0:
        return a, b, low, high, "switch"
    if high < 0:
        return a, b, low, high, "stay"
    return a, b, low, high, "cannot tell"


for truth in [0.35, 0.21, 0.08]:
    a, b, low, high, verdict = draw(truth)
    print(f"truth {truth:.0%}: {a:.0%} against {b:.0%}")
    print(f"  from {low:+.0%} to {high:+.0%}: {verdict}")
```

Look at the second line. When the two models are equivalent, the right answer is "cannot tell", and the team needs to have agreed beforehand what it does in that case. Here, the old one stays, because switching has a cost too.

Notice also that the old model, with a true rate of 20.7%, came out at 18% in this sample. That is chance, and it is a warning against taking one percentage point seriously.

## What the shadow does not show, item by item
| what stays invisible | why | who shows it |
|---|---|---|
| hits in the cases only the new model would choose | nobody acted on them | a draw for the disputed slots |
| longer drives, tired crews, queues | the list was never carried out | a canary in one region |
| the reaction of the person on the receiving end | nobody received anything | canary, then A/B |
| what people do with a poor explanation | nobody read it | watching the people who use it |
| the effect on the next training data | the data still come from the old model | following up after the switch |

The second item knocks down handsome sums. Suppose the new list is right 35% of the time and the old one 30%. With 200 visits, that would be 70 leaks a week against 60. Now suppose the new addresses are scattered, and the crews manage 170 visits instead of 200. That gives 59.5. **The better model found fewer leaks**, and the shadow had no way of warning you, because it assumed the drive would be free.

## When one side of the test gets in the way of the other
An A/B test assumes that one person's treatment does not change another person's result. If the two models compete for the same crew, the same stock or the same buyers, the assumption fails.

David Holtz and colleagues measured the damage at Airbnb. They randomised fees listing by listing, and in another arm randomised clusters of similar listings. They estimated that **32.6%** of the effect seen in the listing-by-listing draw was interference: what one listing gained came out of its neighbour [@holtz2020, p. 1]. It is one specific market and one kind of change, a change of price. The direction of the error is worth remembering: a test like this **exaggerates** the gain.

There are two defences. Randomise whole **groups**, such as a town or a region. Or randomise **periods**: one model today, the other tomorrow, for everybody. The second arrangement is called a switchback, and Iavor Bojinov and colleagues show that its design depends on how long the effect of one period spills into the next [@bojinov2020, p. 1]. At Águas do Cerro, the draw is by slot, inside the same day and the same crew. That is why it answers about **leaks per visit** and does not answer about **visits per day**. The second sum needs a whole region on the new list.

## The first week lies about the tenth
People who receive something new react to the novelty. Some explore and then stop. Others find it odd and then get used to it. Soheil Sadeghi and colleagues, at Microsoft, separate the two cases and propose comparing people who joined early with people who joined late, to estimate how much of the effect is learning [@sadeghi2021, p. 1].

The same holds for the people who work with the model. The field crews will take some weeks to trust the new list, or to stop trusting it too much. Write down the date on which you will measure again, with everybody used to it.

## The director wants to skip the stage
**The scene.** A Friday meeting. Marisa Teles, director of operations, has the reservoir at 38% and the dry season ahead. Naíma presents four weeks of shadow and asks for eight more, "to be safe". Marisa replies: "You have a better model sitting in the garage, and I have water running away. Switch it on on Monday." Ubiratan, who coordinates the field crews, looks at the table. Nobody has asked him anything.

**What each person is defending.** Marisa will answer for the rationing, if it comes, and knows that "eight more weeks" tends to become sixteen. Naíma remembers that, in the first week, the shadow found an area whose meters were sending litres instead of cubic metres. She is afraid of what she has not found yet, and also of being the name people remember if it goes wrong. Ubiratan knows that the new list sends crews up three hills on the same day. He did not say so, because the meeting was "about the model".

**What is true on both sides.** Marisa is right on the main point: eight weeks of shadow add nothing about the disputed addresses. Naíma is right on another: switching everything at once wipes out the comparison. The day after the switch, nobody visits the addresses only the old model would choose, and the blindness changes sides.

**The sum Naíma brings on Monday.** She imagines two worlds. In the good one, the new list is right in 35% of the disputed slots. In the bad one, 10%. There are 70 slots a week, and the critical period lasts 10 weeks.

| option | in the good world | in the bad world |
|---|---|---|
| switch everything on Monday | +100 leaks | from −38 to −75 |
| eight more weeks of shadow, and then decide | 0 until then, and the same doubt | 0 until then, and the same doubt |
| draw lots for the 70 slots; decide in week 7 | +65 | −26 |

In the good world, switching everything brings 10 extra leaks a week, and the draw brings 5 until the decision. In the bad one, the loss is 7.5 a week with the full switch and 3.75 with the draw. The −38 assumes that somebody splits the results by origin, becomes suspicious in week three and waits two more for the labels to mature. The −75 is what happens if nobody looks.

**The choice and its price.** They settle on the draw. If the model is good, the company will have missed some **35 leaks**, and Marisa will be able to say she warned them. In exchange, in week seven there will be an answer that does not depend on whether the rain helped or on somebody remembering to look. The choice is not clear-cut. Had Marisa said "I will look at that table every Friday, by origin", switching everything would be defensible, and anyone who thinks the good world very likely may prefer it. Say so out loud. A recommendation that hides the other side's good argument loses trust the first time the argument turns up.

**What changes in the conversation.** Compare two replies to "switch it on on Monday".

| reply | what Marisa hears |
|---|---|
| "We do not have statistical significance yet." | "I have not understood your problem." |
| "On Monday, half of the disputed slots go to the new model. In week seven I will tell you whether the rest should too. It costs up to 35 leaks. May I start?" | a beginning, a date and a price |

The second reply gives the director what she needed, which was movement, and keeps what the technical side needed, which was a comparison. It became possible because Naíma stopped defending **the stage** and started defending **the question**.

## What research says about warning and about asking
**People who know about the risk often keep quiet.** Jeff Smith and Mark Keil proposed a model of the reluctance to carry bad news upwards in software projects: the information exists lower down and does not arrive, or arrives distorted [@smith2002]. Ubiratan is that case in miniature: he knew about the hill, and the agenda had no room for the hill. The link with the scene is the lesson's. We read the abstract, and the paper proposes a theory; it does not measure how many people keep quiet.

**How the matter reaches the board makes a difference.** Jane Dutton and colleagues collected 82 accounts from people who tried to bring an issue to top management. How it is packaged, who is involved and the timing appear as decisive moves in the eyes of those who told the story [@dutton2001]. These are accounts of attempts, and not a measure of what works. We read the abstract.

**The other side has guidance on its side too.** It would be convenient to say that skipping the stage is always wrong. The guidance on model risk that the United States banking regulators published in April 2026 says that validation generally comes before first use, and accepts that an urgent need may lead to using the model before it is finished. In that case, it asks for greater attention to the limits, for informing those who depend on the model and for controls, such as restricting its use or watching it more closely [@sr262026, p. 8]. The text is for banks, creates no obligation and leaves generative AI out of its scope [@sr262026, p. 2 and 3]. Even so, it sums up what Marisa and Naíma agreed: **urgency buys limits, and not silence**.

::: exercicio Answer "switch it on on Monday"
A director of a library network wants to switch on today the model that suggests which books to buy. The shadow ran for two weeks. The purchase order goes out monthly, and the loans of a new book take some two months to show whether people liked it. Write your reply in up to six sentences, and say what you would first ask the people at the desk.
:::
::: solucao
One version: "I agree that more weeks of shadow will not tell us whether people like the books, because nobody buys what only the model suggested. I propose we start now, in this month's order, with half of the slots where the two disagree. The rest follow the current list, by lot. In two months we compare loans of the same age. If the model is good, we will have taken two extra months to use all of it, and that is the price. The person who signs the final switch is you, with the number we agree today." At the desk: "which requests from readers never make it into the system?".

**Marking, from 0 to 5.** Acknowledges what the director is right about (1). Proposes a beginning with a date, and not a wait (1). Compares books with loans of the same age (1). States the price of its own proposal (1). Asks the people at the desk before closing the design (1).
:::

**One step up.** A principal hears "let us skip the shadow" and asks which decision the shadow could still change; if none, she argues for ending it. A director notices something else: the room had the person with the deadline and the person with the model, and the third one, who knew the hill, only spoke in the corridor. She changes the agenda, so that the people who carry out the work speak before the people who decide.

# quebre
## Flint: the paper said 40%, and the spade said 96%
In 2014 and 2015, people living in the city of Flint, in the United States, were exposed to lead in their water. The lead pipes joining the street to each house had to be replaced, and nobody knew which houses had them. The city's records were old paper cards and maps annotated by hand.

Jacob Abernethy and colleagues, who helped the city, describe what happened when the first houses were dug up. According to the records, 40% of them would have lead somewhere. The digging found lead in the public part in **165 of 171**, or 96% [@abernethy2018, p. 4].

Read it with care, because the case teaches twice. First: only the spade gave the label. No comparison between lists, however long, would have revealed that the cards were wrong. Second: those houses were not drawn at random. They were chosen by signs of risk, such as high lead in the water, pregnant women and small children [@abernethy2018, p. 4]. The 96% holds for them and not for the city.

The team then proposed setting aside some of the inspections in order to **learn**, with a guided draw, instead of digging only where the model was already sure. In a simulation with the city's data, unnecessary replacement visits would fall from 18.8% to 2.0% [@abernethy2018, p. 9]. It is the authors' own simulation, on the past. It is not the result of a test with two groups.

## A model in hundreds of hospitals, and few people checking
A commercial model that predicts sepsis, a severe infection, was in use in hundreds of hospitals in the United States. Andrew Wong and colleagues examined it at the University of Michigan's hospital, over 38,455 admissions. On a measure where 0.5 is a coin toss and 1 is perfect, it scored **0.63**, well below what the developer had reported. It failed to flag 67% of the sepsis cases and still raised an alert in 18% of admissions [@wong2021].

The study looked backwards, with the score the system was already calculating. It is, in essence, the silent evaluation each hospital could have run on its own patients before switching on the alarm. The general conclusion needs care: one health system, one version of the model.

The case also shows a better question than "is it right?". Among the patients with sepsis, the model pointed to only 7% whom the staff had **not** already treated in good time [@wong2021]. The value of a model lies in what it adds to the people already working there. It is the disagreement theorem, seen from the ward.

## The clinic has poor light
A Google system that looks for eye disease in people with diabetes was observed for eight months in 11 clinics in Thailand. The researchers stayed beside the nurses. Lighting changed from clinic to clinic and affected the quality of the photographs. Out of caution, the system refused some of them. By the rules, a person whose photograph was refused was sent to a specialist, which meant a journey and a lost day of work. The team changed the protocol: a specialist began to look at those photographs before sending anyone [@beedeblog2020].

The published study says in its abstract that environmental and social factors affect performance, nursing work and the experience of the people being cared for [@beede2020]. The account we read is the company's own, and we read only the abstract of the paper.

A shadow would have seen the refused photographs. It would not have seen the **journey**. The cost of a refusal exists only when somebody obeys the system.

## When the shadow stops being silent
One dashboard left open in the wrong room spoils everything. If Ubiratan receives the new list "to get to know it", he drops by one of those addresses when he is nearby. The results of the disputed cases improve on the old model's side, and the comparison is ruined without anyone having lied.

There is a serious reason for this care. A review of 74 studies on decision support describes the tendency to rely too much on the machine, and names workload, complexity and time pressure among the things that increase it [@goddard2012]. We read the abstract. A tired person follows the suggestion on the screen, even when it is "only a test".

The remedy is to agree who sees what, and until when. Hiding it for ever does not work either: the crews have a right to know that they are being compared with a model, and what for. Explain the design beforehand, show the results afterwards.

## Who pays for the draw
The draw sends 35 visits a week to addresses the current model would not choose. If the new one is bad, those are hours of work and water lost. Three precautions make this acceptable.

**The possible harm has a ceiling.** Swapping one visit for another is reversible. Denying a medicine or a benefit is not. If the decision touches rights, health or livelihood, drawing lots among people calls for an ethical and legal assessment first, and the answer may be no.

**The draw does not pick whoever complains least.** The old rule depends on complaints. A neighbourhood that has given up phoning hardly appears in it. Here the draw **corrects** an injustice: it takes the crew to places nobody asked for. Look at the result by neighbourhood, and not only at the total.

**The people who carry it out get a voice and time.** Ubiratan proposed grouping the drawn slots by region, so that nobody is sent up three hills. That changes the sums, because the draw is now by region. The right reply is to redo the sums, and not to turn the idea down.

## Few people watch what they release
Eduardo Zimelewicz, Marcos Kalinowski and colleagues collected answers from 188 professionals in 25 countries. A third said that **fewer than 20%** of the projects that reach production have their model monitored in any way [@zimelewicz2024, p. 1 and 12]. It is what people say about their own work, and the sample was not drawn at random.

The number explains why the shadow cannot be the only stage. If nothing measures the model after the switch, the canary becomes a ceremony: one day at 5%, nobody looks, 100%.

## When skipping the shadow is the right decision
- **The new one returns the same numbers.** A machine or a library was changed. Compare the outputs on a stored batch and move on.
- **There is no current model.** There is nothing to compare with. A small group, with people reviewing everything, teaches more.
- **The harm of waiting is large and known, and the harm of being wrong is small and reversible.** Go straight to the canary, with the way back ready.
- **The shadow cannot change the decision.** If both results lead to the same action, it is pure cost.

Outside these cases, a short shadow still tends to pay for itself through the plumbing. We found no study comparing projects with and without one. What exists are accounts from people who used it.

# agora
## The stage sheet, filled in
**Model:** visit list, version 3. **Who decides:** Marisa Teles. **Who measures:** Naíma. **Who can call a halt on the same day:** Ubiratan.

| field | what was written before starting |
|---|---|
| question | on the disputed addresses, does the new list find more leaks per visit? |
| shadow, week 1 | all variables arrive; units checked in each area |
| end of the shadow | when week 1 is over; it will not be stretched |
| draw | 70 disputed slots a week, half to each list, for 5 weeks |
| label | count only visits that are 2 weeks old |
| go forward if | the interval for the difference lies wholly above zero |
| go back if | the interval lies wholly below zero, or visits per day fall by more than 10% |
| if you cannot tell | the old list stays, and the model returns to the bench |
| critical cases | 40 hospital and school addresses, built from the past; none may vanish from both lists |
| decision date | week 7, Friday, 10 am |

Notice three things. The shadow has a plumbing question and ends quickly. The line "if you cannot tell" exists. And the person who knows the streets can stop it without asking permission.

## Six questions for Monday
1. What will we know at the end of this stage that we do not know today?
2. In what fraction of the cases do the two models disagree? How many of those have a label?
3. How long does a label take to mature? Are we comparing equal ages?
4. What difference would make you switch? And what difference would make you go back?
5. Have the people who carry out the model's decision seen the new list and said what gets in the way?
6. What does each week of waiting cost, in the unit used by the person asking for speed?

## Exercises
::: exercicio 1. Does the shadow answer?
Say, for each case, whether the shadow measures correctness or only disagreement: (a) predicting tomorrow's demand for bread; (b) choosing which CVs to call for interview; (c) estimating a bus journey time; (d) deciding which pupils get extra support.
:::
::: solucao
(a) Almost correctness. Demand turns up anyway, with one caution: if the bread runs out, you see the sales and not the demand. The quantity baked by the current model cuts the label short. (b) Disagreement. You only know how the people who were called performed. (c) Correctness, as long as the model does not change the route. If people switch buses because of the forecast, the action starts to affect the result. (d) Disagreement, and with harm: the pupil without support shows what happens without action, and nobody sees what would happen with it.
:::

::: exercicio 2. Work out the band
In one month of shadow, each model chose 1,000 tickets for checking. They coincide on 900. Of the 900, 270 had a problem. Of the 100 only the current one chose, 12 did. What is the new model's band? What rate on the disputed ones makes it a draw? Is a long test worth it?
:::
::: solucao
The current one is right in $282/1{,}000 = 28.2\%$. The new one lies between $270/1{,}000 = 27\%$ and $370/1{,}000 = 37\%$. The width is the disputed fraction, 10 points. A draw needs 12% on the disputed ones. In the worst case, the switch costs 12 hits a month; in the best, it gains 88. The largest loss is small, and the direct route is to draw lots for the 100 slots, with no more shadow.
:::

::: exercicio 3. Half and half, or 50 and 20?
Marisa asks: "instead of 35 and 35, why not 50 slots for the new model and 20 for the old?". Use the expected rates, 35% and 20.7%. How many weeks does each split need? What do you answer?
:::
::: solucao
The variance of the difference, over $w$ weeks, is $\frac{0.35 \times 0.65}{a\,w} + \frac{0.207 \times 0.793}{b\,w}$, with $a$ and $b$ slots a week. The precision that 150 per side would give is $\frac{0.2275 + 0.1642}{150} = 0.00261$.

With 35 and 35: $\frac{0.2275}{35} + \frac{0.1642}{35} = 0.01119$; divided by 0.00261, that is **4.3 weeks**. With 50 and 20: $0.00455 + 0.00821 = 0.01276$, or **4.9 weeks**. Both fit inside five full weeks.

The honest answer is: "yes, and it costs hardly any time". In the good world, it brings about 7 extra leaks a week instead of 5. In the bad one, it loses more. The director's question improved the design.
:::

::: exercicio 4. The switch that backfired
The new model is right in 35% of visits, and the old one in 30%, with 200 visits a week. How many visits a week can the crews lose before the new one stops paying off? How would you find out without switching everything?
:::
::: solucao
The old one finds $0.30 \times 200 = 60$ a week. The new one draws level at $60 / 0.35 = 171.4$ visits. If the crews make 171 or fewer, it loses. The draw by slot does not show this, because the crew's day mixes both lists. One way out is to give the whole new list to one region for two weeks, then go back, and repeat in another, counting visits per day. Ask the crew as well: they may know the answer in five minutes.
:::

::: exercicio 5. Prove that high agreement guarantees nothing about the rare cases
Positive cases are a fraction $r$ of the total. The current model points to all of them and to nothing else. Show that the new one can agree with the current one in $1 - r$ of the cases and find no positive at all.
:::
::: solucao
Take the model that always says "no". On the negatives, a fraction $1 - r$, the current one also says "no": they agree. On the positives, a fraction $r$, the current one says "yes": they disagree. Agreement is $1 - r$, and the new one found zero positives. With $r = 1\%$, that is 99% agreement with a useless model. That is why you measure agreement **inside** the positives.
:::

## A case with more than one defensible answer
::: exercicio 6. Qualifying question: outreach for vaccination
**The case, fictional.** The town of Lagoa Mansa has 12 health workers who visit families with overdue vaccinations: 300 visits a week. A new model was put in shadow next to the current list. You were given:

1. The lists coincide on 60%.
2. Among visited families on both lists, 40% were vaccinated within 30 days. Among those only the current list chose, 38%.
3. Families who are not visited also get vaccinated on their own: 25% last year, on average.
4. The new model prefers families who are **more likely to agree**, according to the person who trained it: "it predicts who will get vaccinated".
5. The secretary for health wants everything switched on before the campaign, two weeks from now. An outbreak in the neighbouring town worries everybody.
6. One health worker wrote: "the new list drops the whole of Vila Barreiro. Nobody there answers the phone".

In up to one page, say what you recommend for the next six weeks, which number you would use to compare and what cannot be known yet.
:::
::: solucao
**The target is wrong.** Item 4 is the centre. A family that will get vaccinated anyway does not need the visit. What matters is how much the visit **changes**: $Y(1) - Y(0)$. Among families on the current list, 38% to 40% were vaccinated after the visit, against an average of 25% among those not visited. The difference looks like some 13 to 15 points, and even that is not safe, because the two groups are different. A model that picks families with a 70% chance of their own would look excellent and change nothing.

**The shadow does not solve it.** The 40% of families only the new one chose are missing, 120 a week, and so is something no shadow provides: similar families **without** a visit.

**One recommendation.** Do not switch the whole new list on. Keep the 180 shared addresses. For the disputed slots, draw lots between the lists. Keep a small group without a visit **only if** the health team and the ethics side accept it. With an outbreak nearby they may not, and the answer becomes comparing with families who went without a visit because no worker was available. Guarantee a quota for Vila Barreiro outside the draw, because the risk there is higher and the model cannot see it.

**Another defensible recommendation.** Suspend the new model until its training target is changed, and spend the two weeks on visits from the current list, with extra effort in the vila. It is better if the outbreak is close. It is worse if the current list is weak too, which nobody has measured.

**What to tell the secretary.** "The model is right about who will get vaccinated. The campaign needs the people who only get vaccinated if we go there. Today I cannot say whether it helps with that, and the health worker has a concrete reason to think it gets in the way."

**Marking, from 0 to 10.** Notices that the model's target is the chance of vaccination, and not the effect of the visit (3). Does not read 38% against 40% as a result (1). Uses the 25% with the caveat that the groups differ (1). Treats the vila as a risk, and not as a complaint (2). Gives a plan that respects the outbreak, with the ethical question of the group without a visit (2). Says what remains unanswered (1).
:::

## A research project that fits in one semester
**Question.** How many shadow stages end with an answer different from the one the team already had at the start?

**Method.** Invite teams from three or four organisations. Before the shadow, each person writes the decision they would take today and the chance they give each result. At the end, record the decision, the planned length, the real one, the defects found per week and the reason for stopping.

**Measure.** The fraction of decisions that changed; the week in which the last new defect appeared; the fraction of disputed cases without a label.

**Threats.** Writing the forecast already changes the team's behaviour. Organisations that agree to take part are more careful than average. Thirty shadows allow you to describe, and not to prove cause.

**What would change practice.** If almost every defect appears in the first week, long shadows are pure cost, and the effort should go into the draw.

# lembrar
## What is firm and what is a bet
| statement | where it comes from |
|---|---|
| the difference between two models lives in the disputed cases | demonstrated here |
| without action on the disputed ones, more shadow does not narrow the band | demonstrated here |
| comparing on the same cases needs far fewer cases | demonstrated here; the classic test is McNemar's [@mcnemar1947] |
| data defects show up in a silent evaluation | documented cases [@elia2026; @kwong2022] |
| competing for the same resource distorts the test | measured in one market [@holtz2020] |
| a short shadow pays for itself | the lesson's judgement |
| the draw convinces the board | the lesson's judgement, from an invented scene |

## Always shadow, or straight into use?
::: debate The stage that protects and the stage that delays
**In favour of always running a shadow.** The Toronto hospital described in [aula:sombra] and the one in San Francisco found defects that the test on stored data had not shown, and nobody was treated on the basis of the predictions [@kwong2022; @elia2026]. The cost is machine time and a few weeks.

**In favour of going to a small exposure.** The shadow does not see the effect of acting, and many of the problems live there: the light in the clinic, the journey, the crew. A small share, with the way back ready, teaches more per week. And delay hurts somebody too, somebody who is not in the room.

**When each side is right.** If the result appears without action, or if the harm of being wrong is serious and cannot be undone, start with the shadow and let it run. If the action creates the label and the error is reversible, run a short shadow, for the plumbing alone, and move on to the draw. What does not hold up is the long shadow for comfort. This last judgement is the lesson's.
:::

## Open problems
::: aberto What does a report of a silent evaluation need to contain?
**Question.** A 2026 review found 75 studies of this kind in medicine, with uneven terms and reporting and no formal guideline [@tikhomirov2026]. How long did they run, why, and what fraction of the cases had no label? **How to investigate.** Extract those three facts from the 75 and see how many give them. **Threat.** What was not written may have been done. **It would change the conclusion** to find that the length is hardly ever justified.
:::

::: aberto Can you learn from cases nobody would choose?
**Question.** Maria De-Arteaga and colleagues use the situation where human experts are very consistent and assume that, there, they are right [@dearteaga2018, p. 2]. When is consistency a habit rather than correctness? **How to investigate.** In a field where errors are cheap, draw action for a small share of the cases everybody refuses, and compare. **Threat.** In the fields where it matters most, the draw is not acceptable.
:::

::: aberto Testing when one side gets in the way of the other
**Question.** Designs by group and by period reduce interference and cost precision [@holtz2020; @bojinov2020]. How do you choose between them before you know the size of the problem? **How to investigate.** Run both designs on the same change, in an operation with field crews. **Threat.** The effect of one period spills into the next, and the size of that spill is part of what you want to measure.
:::

## What would make this lesson change its advice
A set of projects, randomised between a long shadow and a short one, in which the long one had prevented more harm per week spent. We found nothing like it in this search. It would also change if somebody showed that teams, in practice, cannot keep a draw clean for five weeks.

## If you keep five sentences
**The shadow examines the plumbing and the disagreement.** It measures correctness only when the result appears without action.

**The choice between two models lives in the cases where they disagree.** Count how many have a label.

**Wait for the slowest clock, and only while there is something to learn.** A rare case is built, not waited for.

**Compare equal ages.** The newest week always looks worse.

**When they ask you to skip the stage, defend the question, and not the stage.** And first listen to the people who will carry it out.
