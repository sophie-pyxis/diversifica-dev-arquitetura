# ideia
## Each measure answers a question that the others do not hear
The first pass brought together completion, step, error, time and satisfaction. The list looks like a collection of good indicators from which you pick your favourite. It is something else: a set of different questions, put to different people, at different moments.

| Measure | The question | Whom it speaks about | Whom it leaves out |
|---|---|---|---|
| Completion | Did they reach the end we defined? | Those who started | Those who never started, and what came later |
| Step | Where did they stop? | Those who gave up | Why they stopped |
| Error | What went wrong on the way? | Those the system saw fail | Those who went wrong without the system noticing |
| Time | How long did it take? | Usually only those who finished | Those who struggled and left |
| Satisfaction | How does the person rate it? | Those who answered | Those who did not answer |

The last column is the reason for combining them. A measure earns its place on the dashboard by what it sees and by the silence of another that it covers.

::: definicao A measured digital journey, in this lesson
A sequence of steps with a written **start** and a written **end**, counted by **person**, in which each step records who arrived, who went on and when. The system's end (the success screen) and the person's end (the card at home, working) are two separate records.
:::

The definition belongs to this lesson. The part most argued over in meetings tends to be the second half: where does it end? The British government's service manual treats a transaction as complete when the person finishes the task the service offers, even if the application is later refused [@govukconclusao]. That makes sense for the service team: a "no" is an answer too. For the person who applied for the card, the story goes on. Both counts are good, provided nobody swaps one for the other halfway through the presentation.

What happens when the whole channel fails, or when fraud protection holds an honest person, is in [aula:bancocanais]. Here the question is smaller and finer: how to measure **one** journey without fooling yourself.

## Do effectiveness, efficiency and satisfaction move together?
Research on usability has worked for decades with three dimensions: whether the person manages it (effectiveness), with how much effort (efficiency), and how they rate the experience (satisfaction). The tempting idea is that the three are sides of the same coin. If they were, measuring the cheapest one would be enough.

Erik Frøkjær, Morten Hertzum and Kasper Hornbæk tested the hypothesis in 2000 with data from 87 students and 20 information retrieval tasks. The correlation between time and the grade of the solution was −0.156: knowing the time explained about 2% of the variation in the grade [@frokjaer2000, p. 348]. Satisfaction was a surprise as well. People did not prefer the search mode in which they did best; they preferred the one that kept every option within reach [@frokjaer2000, p. 347]. The authors concluded that the three dimensions should be treated as independent, unless a study from the domain itself says otherwise [@frokjaer2000, p. 345].

Hornbæk and Effie Law widened the question in 2007, with data from 73 studies. The correlations were low: 0.25 between effectiveness and efficiency, 0.20 between efficiency and satisfaction, 0.16 between effectiveness and satisfaction [@hornbaek2007, p. 617]. This is the result cited in the first pass. The same work leaves two warnings for anyone who writes surveys. Standard questionnaires appeared more reliable than homemade ones. And people's perception of a phenomenon did not, in general, follow the objective measure of it [@hornbaek2007, p. 617]. "It felt fast" and "it was fast" are two different pieces of data.

Jeff Sauro and James Lewis disagreed in 2009. They gathered 97 datasets from 90 tests run in companies, with more than 2,000 people. When satisfaction was asked **right after each task**, the correlations between measures rose to between 0.44 and 0.60. When it was asked only at the end of the test, they fell to between 0.16 and 0.24 [@sauro2009, p. 1609].

Who is right? The two groups measured different things, and the 2009 paper itself shows the mechanism. The same data give an average correlation of 0.42 when each observation is a point, and of 0.67 when each point is the average of a task [@sauro2009, p. 1614]. The average erases the differences between people, and what remains is the difference between tasks: a hard task takes longer, fails more and annoys more.

Translate that to the dashboard. In the chart **by screen**, completion, time and rating will seem to say the same thing. In the life **of one person**, one does not predict the other well. Anyone deciding which screen to fix can use any of them as a clue. Anyone who wants to know whether Fábio was all right needs to ask Fábio.

::: limite Low correlation does not prove independence
A correlation of 0.2 can come from noisy measures, from tasks that are too alike or from a relation that is not a straight line. The studies are usability tests and experiments, largely with no money at stake. Carrying them over to a banking app is this lesson's inference. What the research allows you to say is more modest: do not assume that one measure replaces another without checking in your own data.
:::

## The funnel is a counting tool that turned into a theory
The card's funnel counts people by step. Hidden inside it are three claims about human behaviour:

1. People move forward **in one order**.
2. Those who leave **do not come back**.
3. Those who leave **lost interest** or met an obstacle.

In taking out a card, all three fail every day. A person opens the offer on the bus, stops at the document photo because it is at home, and carries on in the evening. The day's funnel records one abandonment at 8 am and one start at 9 pm. Another person opens it twice, and a funnel by session counts two. A third stopped because they compared the rate with a competitor's and made a good decision.

The third claim is the costliest. Some of the exits are a **success for the person**: they read, understood and did not want it. A funnel that treats every exit as a leak pushes the team to lock the door from the inside. The part on what goes wrong returns to this with an experiment.

The first claim has a long history outside apps. For a long time, advertising worked with models in which a person climbs steps until they buy. Demetrios Vakratsas and Tim Ambler reviewed more than 250 papers and books on how advertising works and found little support for a hierarchy of effects in the sense of a **sequence in time** [@vakratsas1999]. The review is about advertisements, not screens. The lesson drawn here is one of caution: an order drawn by the seller does not thereby become the order of the buyer. In the card's funnel, the order exists because the system forces it. It describes the form, not the decision.

## One count with four hidden choices
"58% completion" depends on four choices that need to be written beside the number.

1. **The unit.** Person, session or attempt. The first pass chose the person.
2. **The start.** Opening the offer, or tapping "I want to apply"? The same journey goes from 58% to 68.2% (11,600 out of 17,000) if the start is sending the document.
3. **The window.** How long does the person have to finish? Until the end of the day, seven days, thirty?
4. **Who cannot finish.** Do people who are too young, already have the card or were refused by the credit rule stay in the denominator?

No choice is right in every case. The failure is to change one of them between two months and celebrate the difference. The British manual asks teams to exclude internal tests and robots, to match the start and the end for people who save and return, and to count those who finished with somebody else's help as well [@govukconclusao]. That last rule is rare in banks. Many people finish with a grandchild beside them, and the log shows an independent customer.

```svg alt="Grid of five measures by four moments: completion, time and satisfaction see the last screen; step sees the journey and the last screen; error sees the journey; none sees before the start or after delivery" legenda="A full circle means the measure sees that moment, in its most common use. The marked columns call for new measures: who never started, and what happened to the card."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="148" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">before</text><text x="216" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">during</text><text x="284" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">last screen</text><text x="352" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">after</text><text x="12" y="65" font-size="15" text-anchor="start" fill="#e6edf3">Completion</text><circle cx="148" cy="60" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="60" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="284" cy="60" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="352" cy="60" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="12" y="103" font-size="15" text-anchor="start" fill="#e6edf3">Step</text><circle cx="148" cy="98" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="98" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="284" cy="98" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="352" cy="98" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="12" y="141" font-size="15" text-anchor="start" fill="#e6edf3">Error</text><circle cx="148" cy="136" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="136" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="284" cy="136" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="352" cy="136" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="12" y="179" font-size="15" text-anchor="start" fill="#e6edf3">Time</text><circle cx="148" cy="174" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="174" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="284" cy="174" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="352" cy="174" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><text x="12" y="217" font-size="15" text-anchor="start" fill="#e6edf3">Satisfaction</text><circle cx="148" cy="212" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="216" cy="212" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><circle cx="284" cy="212" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="352" cy="212" r="11" fill="none" stroke="#64748b" stroke-width="2.5" stroke-dasharray="4 4"/><rect x="116" y="38" width="64" height="196" rx="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><rect x="320" y="38" width="64" height="196" rx="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="262" font-size="15" text-anchor="middle" fill="#fb8b8b">nobody looks at the two red columns</text></svg>
```

## The goal comes before the list
If no measure is enough alone, the way out seems to be to measure everything. That is how the dashboard with forty numbers is born. Kerry Rodden, Hilary Hutchinson and Xin Fu, of Google, published an alternative in 2010, used in more than twenty of the company's products and projects. They grouped measures into five families: happiness, engagement, adoption, retention and task success [@rodden2010, p. 2, 4]. The initials form HEART, and the acronym became famous. The more useful part is the other one, quoted less often: three questions asked in order [@rodden2010, p. 3-4].

1. **Goal.** What does the person need to achieve?
2. **Signal.** What behaviour would show that they managed it, or did not?
3. **Metric.** How does that signal become a number that can be followed over time?

Applied to Banco Alameda's card, the exercise looks like this:

| Goal | Signal | Metric |
|---|---|---|
| Decide knowing what it costs | Gives the right figure for the first bill when asked | Share of acceptances that get it right, in a sample |
| Apply without help, if they wish | Finishes without ringing or visiting a branch | Completion with no contact within 24 hours |
| Have a card that works | Unlocks it and buys something | Cards in use after 30 days, per person who opened |
| Be able to give up | Leaves without a telephone call | Minutes between asking to cancel and confirmation |

No line in the first column would appear if the team started from what the analytics tool already shows. The authors also warn that a common number may have a double reading: more page views on a feature can come from interest or from people who are lost, clicking to get out [@rodden2010, p. 2].

The text asks for critical reading. Its authors worked at the company that created the method, the examples are products with millions of users, and there is no comparison with teams that measured in another way. "Engagement" makes sense for a photo network. At a bank, the person who settles everything in one visit a month may be the best served of all. The table above belongs to this lesson. How to link these numbers to the company's result is covered in [aula:arvore], and how to choose a good indicator, in [aula:bomkpi].

# imagine
## The trail shows the loss and hides who designed the path
**Where it fits.** The total of those who reach the water does not say where the group stopped. You need to count at each crossing, and divide by those who reached it.

**Where it misleads.** On the trail, arriving is always good. In a card contract, some of those who arrive should not have: they accepted without understanding, or with a button that said "continue" when it meant "sign". More people at the waterfall can be bad news.

**What it hides.**

- **Those who did not go to the trail.** The ranger counts from the car park. The person who uses a wheelchair saw the photo of the bridge and stayed at home. They do not appear as an abandonment anywhere.
- **Those who were carried.** Some people cross on a friend's shoulders. The count records them as walkers.
- **Time.** At 3 pm, many are still halfway along. Counting now and calling it giving up is the clock's mistake.
- **The owner of the trail.** If they earn per person who reaches the water, they will look after the bridges. They may also hide the sign that warns of the current.

# preveja
## The largest step draws the eye, and the lowest rate governs the result
In front of the sheet, many people point to the first passage, because 3,000 is the largest number. Others point to the third, because 20% is the largest loss. There is a better question than either: **where does one more point yield most at the end?**

Completion is a product: $0.850 \times 0.853 \times 0.800 = 0.58$. The next part proves that, in a product, the same gain in points yields most at the step with the **lowest rate**, whether it sits at the start or at the end. Five points on the third passage bring 725 cards. Five points on the first bring 682. The difference exists, and it is small.

That is the part that goes against intuition. The meeting argued passionately about which step to attack, and all three are worth almost the same per point gained. What separates the options is **how much it costs to gain a point in each**, and no funnel shows that. The conversation with Fábio, which revealed the rate hidden on the last screen, was worth more than the division.

## High satisfaction with few answers fools almost everyone
Another prediction that fails: "a thousand answers is a lot, so the number is good". The margin worked out in "Your turn" measures only the luck of the draw. Suppose the thousand answers came from 12,500 invitations. Eight in every hundred answered.

What could **everyone's** NPS be? Those who answered gave 32. If all the others were detractors, the total would be $0.08 \times 32 - 92 = -89$. If they were all promoters, it would be $0.08 \times 32 + 92 = 95$. With no assumption about those who kept quiet, the survey hardly narrows the answer. The margin of 4.9 points is still correct, and it answers a smaller question: how much the number would swing **among people of the kind who answer**.

The extremes are unlikely. The exercise shows where the large uncertainty lies: in the silence, not in the draw. Doubling the number of invitations reduces the margin and does not touch the silence.

```svg alt="Ruler from minus 100 to 100: the possible range for everyone runs from minus 89 to 95; the sampling margin runs from 27 to 37" legenda="Compare the widths. The green band shrinks with more answers. The red one shrinks only when somebody goes to those who did not answer."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">where everyone's NPS could be</text><rect x="49" y="56" width="313" height="34" rx="6" fill="#4a1f2b" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="78" font-size="15" text-anchor="middle" fill="#fb8b8b">92% did not answer</text><rect x="246" y="122" width="17" height="34" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="235.9" y="144" font-size="15" text-anchor="end" fill="#34d399">sampling margin</text><path d="M22 178H378" stroke="#94a3b8" stroke-width="2"/><path d="M30 172v12" stroke="#94a3b8" stroke-width="2"/><text x="30.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">−100</text><path d="M115 172v12" stroke="#94a3b8" stroke-width="2"/><text x="115.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">−50</text><path d="M200 172v12" stroke="#94a3b8" stroke-width="2"/><text x="200.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M285 172v12" stroke="#94a3b8" stroke-width="2"/><text x="285.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><path d="M370 172v12" stroke="#94a3b8" stroke-width="2"/><text x="370.0" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text></svg>
```

There is another side. Robert Groves, bringing together studies of refusal in household surveys, notes that low response **can** produce bias and need not: there are cases in which the response rate and the bias do not go together [@groves2006]. Eight per cent does not condemn the survey. It obliges you to check. The cheapest test is to ring fifty people who did not answer and ask a single question.

Silence also comes in halves, as a skipped question. In Fábio Depiné's dissertation on how older people use mobile banking, 80 of the 201 valid participants in Brasília and 11 of the 100 in Taió, a small town in the south of Brazil, preferred not to state their income and were left out of the analysis by income [@depine2021, p. 64, 76]. The author says so. Many dashboards make the same cut without saying so.

## Memory keeps the worst moment and the end
People also predict that the rating will reflect the whole journey. Donald Redelmeier and Daniel Kahneman followed patients through two medical procedures, 154 in one and 133 in the other, recording pain in real time. The memory of total pain was tied to the worst moment and to the last three minutes. Duration weighed little [@redelmeier1996].

A card contract is not a medical examination. Carrying the idea across is this lesson's hypothesis, and a useful one: if the rating is requested on the green "Congratulations" screen, it may largely measure the relief of being done. Twelve contract screens can vanish from the rating and go on driving people away. Ask some people for the rating at two moments, right after the hard step and a week after delivery, and compare.

# rodar
## Completion is a product, and that decides where to act
Call $r_i$ the proportion who pass from step $i$ to the next. Completion is

$$ C = r_1 \times r_2 \times \dots \times r_k $$

::: teorema The same gain in points yields most at the lowest rate
If a single step gains $\Delta$ points and the others do not change, the increase in $C$ is $C\,\Delta / r_i$. So it is largest at the step with the lowest $r_i$.
:::

::: demonstracao
Replacing $r_i$ with $r_i + \Delta$ multiplies the product by $(r_i + \Delta)/r_i = 1 + \Delta/r_i$. The new value is $C + C\,\Delta/r_i$, and the increase is $C\,\Delta/r_i$. As $C$ and $\Delta$ are the same for every step, the increase is larger when $r_i$ is smaller.
:::

The assumption that "the others do not change" carries a great deal of weight. Someone persuaded past the first screen by more attractive wording tends to be less decided, and tends to leave later. The first pass already discounted part of this by assuming that the 600 people recovered would go on in the same proportion as the rest. They may go on in a smaller one.

```python rodar
steps = [20000, 17000, 14500, 11600]
names = ["document", "selfie", "acceptance"]
rates = [b / a for a, b in zip(steps, steps[1:])]
today = steps[-1] / steps[0]
print(f"today: {today:.1%}")

for i, name in enumerate(names):
    changed = list(rates)
    changed[i] = changed[i] + 0.05
    final = 1.0
    for r in changed:
        final = final * r
    more = round(steps[0] * (final - today))
    print(f"{name}: {rates[i]:.1%} plus 5 points -> {final:.1%}, {more} cards")
```

To share the total loss among the steps, use logarithms, which turn the product into a sum: $-\log C = \sum_i -\log r_i$. In this case, the first passage accounts for 30% of the loss, the second for 29% and the third for 41%. This split adds up to 100% and does not depend on the order of presentation, two things that the count in people does not guarantee.

```svg alt="Bar split in three: document 30%, selfie 29% and acceptance 41% of the loss; below, in people, 3,000, 2,500 and 2,900" legenda="The bar uses logarithms and adds up to 100%. The last step loses fewer people than the first and weighs more, because its rate is the lowest."
<svg viewBox="0 0 400 186" font-family="system-ui"><rect width="400" height="186" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">where the total loss comes from</text><rect x="20" y="48" width="105" height="58" rx="6" fill="#1b3b63" stroke="#6aaeff" stroke-width="2.5"/><text x="73.0" y="72" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">30%</text><text x="73.0" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">document</text><rect x="128" y="48" width="101" height="58" rx="6" fill="#4b2e68" stroke="#c084fc" stroke-width="2.5"/><text x="179.2" y="72" font-size="18" text-anchor="middle" fill="#c084fc" font-weight="700">29%</text><text x="179.2" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">selfie</text><rect x="232" y="48" width="145" height="58" rx="6" fill="#6b5410" stroke="#facc15" stroke-width="2.5"/><text x="305.2" y="72" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">41%</text><text x="305.2" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">acceptance</text><text x="20" y="140" font-size="15" text-anchor="start" fill="#a9b7c6">in people:</text><text x="74" y="166" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">3,000</text><text x="180" y="166" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">2,500</text><text x="306" y="166" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">2,900</text></svg>
```

## A total can fall while every group improves
The following month, Banco Alameda runs a campaign. Before, half of those who opened the offer were already customers and completed in 70% of cases; the other half came from an advertisement and completed in 46%. Total: 58%. After the campaign, customers complete in 72% of cases and people from the advertisement in 48%. Both improved. But now 14,000 of the 20,000 people come from the advertisement.

$$ \frac{6000 \times 0.72 + 14000 \times 0.48}{20000} = 55.2\% $$

The dashboard shows a fall of almost three points. The mix changed, not the journey.

You can say how much each part weighed. The improvement in the two rates is worth 2 points. The change of public took 20 points of weight from a group that completes at 71% on average and gave them to one that completes at 47% on average: $-0.20 \times 24 = -4.8$ points. The sum is $2 - 4.8 = -2.8$, exactly the fall from 58.0% to 55.2%. With that sentence, the meeting discusses the campaign, not the screen. The general lesson, known as Simpson's paradox, is in [aula:lermetrica]. For a channel, the practical rule is to show completion **by origin** before discussing the total, and to store the origin at the moment of entry, because nobody can rebuild it later.

## Those still on the way have not given up
The month's count has an edge. People who opened the offer on the 30th had one day to finish; those who opened it on the 1st had thirty. Counting both on the same 31st treats lack of time as lack of interest.

The problem is known in digital advertising. Abdollah Safari, Rachel Altman and Thomas Loughin, of Simon Fraser University, studied how long passes between the click and the purchase, which can run from moments to months. Ignoring the delay makes you **underestimate** the probability of conversion [@safari2017, p. 1-2]. The methods for correcting it come from survival analysis, created for medical studies in which many patients are still alive when the study ends.

For everyday work, a table by week of entry solves much of it. The numbers are invented.

| Week of opening | People | Within 1 day | Within 7 days | Within 14 days |
|---|---|---|---|---|
| 1 | 5,000 | 46% | 55% | 58% |
| 2 | 5,000 | 47% | 56% | 59% |
| 3 | 5,000 | 44% | 52% | not yet |
| 4 | 5,000 | 43% | not yet | not yet |

Read **down the column**, and never along the last filled cell of each row. The month's raw total, which mixes ripe weeks with green ones, always looks worse at the end. The one-day column shows week 3 falling while there is still time to act. Write on the table which window counts for the official dashboard, for example "completed within 14 days", and publish the month 14 days late.

## Finishers' time improves when the others leave
The team replaces the document screen. The median time falls from 6 to 4 minutes. Good news? The program compares the two versions, with twelve invented people in each.

```python rodar
def summary(name, done, left):
    done = sorted(done)
    total = len(done) + len(left)
    middle = done[len(done) // 2]
    print(f"{name}: median of those who finished {middle} min")
    for limit in (5, 10, 20):
        within = sum(t <= limit for t in done)
        print(f"  within {limit} min: {within / total:.0%} of all")


old_done = [3, 4, 4, 5, 6, 7, 8, 11, 14]
old_left = [5, 9, 16]
new_done = [3, 4, 4, 5, 6]
new_left = [5, 6, 7, 8, 9, 9, 12]

summary("old screen", old_done, old_left)
summary("new screen", new_done, new_left)
```

The median of those who finished improved because the slow people stopped finishing. On the old screen, 75% of everyone completed within 20 minutes. On the new one, 42%. Nobody became faster because of it: those who took long left the sum.

The way out fits in one sentence: **always divide by everyone**. "What share of the people who started finished within 10 minutes?" That measure joins completion and time, needs no assumption about those who left and does not improve when somebody is driven away. The first pass's median and 90th percentile remain useful to describe the experience of those who finish. They do not serve to compare versions that change **who** finishes.

::: limite Why not use an ordinary survival curve
The Kaplan and Meier method corrects for people still under observation, assuming that they resemble those who carry on. Someone who gave up at 9 in the morning, annoyed, does not resemble someone still trying. Treating abandonment as mere missing information would produce an optimistic curve: "the time to completion **if nobody gave up**". The cumulative proportion over everyone avoids the problem.
:::

```svg alt="Two timelines with twelve people each: on the old screen nine finish, with a median of 6 minutes; on the new one five finish, with a median of 4, and seven give up" legenda="Follow the yellow median line. It moves left because the green dots on the right turned into crosses."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="14" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">old screen: 9 finish</text><text x="386" y="30" font-size="15" text-anchor="end" fill="#facc15">median 6 min</text><circle cx="87" cy="98" r="8" fill="#34d399"/><circle cx="108" cy="98" r="8" fill="#34d399"/><circle cx="108" cy="78" r="8" fill="#34d399"/><circle cx="129" cy="98" r="8" fill="#34d399"/><path d="M123 72l12 12M135 72l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="150" cy="98" r="8" fill="#34d399"/><circle cx="171" cy="98" r="8" fill="#34d399"/><circle cx="192" cy="98" r="8" fill="#34d399"/><path d="M207 92l12 12M219 92l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="255" cy="98" r="8" fill="#34d399"/><circle cx="318" cy="98" r="8" fill="#34d399"/><path d="M354 92l12 12M366 92l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M20 112H384" stroke="#94a3b8" stroke-width="2"/><path d="M150 46V118" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="24" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="129" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="234" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="339" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="14" y="162" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">new screen: 5 finish</text><text x="386" y="162" font-size="15" text-anchor="end" fill="#facc15">median 4 min</text><circle cx="87" cy="230" r="8" fill="#34d399"/><circle cx="108" cy="230" r="8" fill="#34d399"/><circle cx="108" cy="210" r="8" fill="#34d399"/><circle cx="129" cy="230" r="8" fill="#34d399"/><path d="M123 204l12 12M135 204l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="150" cy="230" r="8" fill="#34d399"/><path d="M144 204l12 12M156 204l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M165 224l12 12M177 224l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M186 224l12 12M198 224l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M207 224l12 12M219 224l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M207 204l12 12M219 204l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M270 224l12 12M282 224l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><path d="M20 244H384" stroke="#94a3b8" stroke-width="2"/><path d="M108 178V250" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="24" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="129" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="234" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="339" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><circle cx="60" cy="286" r="8" fill="#34d399"/><text x="74" y="291" font-size="15" text-anchor="start" fill="#e6edf3">finished</text><path d="M194 280l12 12M206 280l-12 12" stroke="#fb8b8b" stroke-width="3.5"/><text x="214" y="291" font-size="15" text-anchor="start" fill="#e6edf3">gave up</text><text x="384" y="291" font-size="15" text-anchor="end" fill="#a9b7c6">minutes</text></svg>
```

## Median, geometric mean and sample size
The first pass recommended the median, because very long sessions pull the mean. With thousands of people, the advice is right. With fifteen people in a test, there is something better. Sauro and Lewis drew samples of 2 to 25 people from 61 real tasks. The median of the small sample overestimated the true median by up to 7%. The **geometric mean** had, on average, 13% less error and 23% less bias. Above 25 people, the median already served well [@saurolewis2010, p. 2349-2350].

The geometric mean is a mean taken in logarithms and brought back. For three times of 2, 4 and 32 minutes, the ordinary mean is 12.7. The geometric one is $(2 \times 4 \times 32)^{1/3} = 256^{1/3} \approx 6.3$. The very long time carries weight, without ruling alone.

Changing the formula does not solve this section's problem. Both are still built only from those who finished, and the study itself used only people who completed the task [@saurolewis2010, p. 2348]. Choose the statistic after deciding **who enters the sum**.

## How many people it takes to see two points
Completion was 58%, and the team believes the new contract takes it to 60%. To detect that difference with an 80% chance, and a 5% risk of seeing a difference that is not there, the usual formula asks for

$$ n = \frac{(1.96 + 0.84)^2\,(0.58 \times 0.42 + 0.60 \times 0.40)}{0.02^2} \approx 9{,}480 $$

people in **each** version, drawn at random. The bank receives 20 thousand a month. It fits in a month, narrowly.

Do the same sum with NPS. The margin of one measurement with a thousand answers is 4.9 points. The margin of the **difference** between two months is larger, because both of them swing: $4.9 \times \sqrt{2} = 6.9$ points. To see a fall of 2 points safely would take some 24 thousand answers a month. Hardly any bank has that in a single journey. The monthly NPS of a small product is, most of the time, noise with a decimal place.

The practical conclusion is not to abandon the rating. It is to change the rhythm: add up three or six months, show the margin on the chart and use the reading of comments, which tells you with thirty people what the number does not tell you with a thousand.

# linhas
## The record of each step needs seven fields
The four counts on the sheet come from records that the app writes. If the record is born incomplete, no later analysis repairs it. This is the minimum for redoing every sum in this lesson:

| Field | Example | What is lost without it |
|---|---|---|
| Person (code, no name) | p-48213 | One person who tries three times becomes three |
| Application | card-7781 | Two applications by the same person get mixed |
| Step and status | selfie, failed | Arriving cannot be told apart from passing |
| Moment | 2026-11-03 21:14 | No cohort, no time, no return |
| Reason for failure | dark image | "Error" becomes a single word |
| Origin | advertisement | A change of public looks like a worse journey |
| Screen version | contract-v4 | Nobody knows what the person saw |

Notice what is **not** on the list: the photo, the document number, the income. Measuring the journey does not require copying its contents into the analytics tool. Storing less reduces the harm of a leak and simplifies the conversation with whoever looks after data protection.

The sixth field settles the campaign case. The seventh settles a question that always turns up late: "in October, was it already the new screen?".

## "Error" is four things with four owners
The word covers situations that call for opposite answers.

1. **System failure.** The screen froze, the service did not respond. Owner: technology.
2. **Refusal by the rule.** Credit was declined, the age does not qualify. Owner: credit policy. The screen worked.
3. **A slip that the screen allowed.** Day and month swapped, the wrong side of the document. Owner: design.
4. **A slip that nobody saw.** The person chose the wrong due date, and the system accepted it with a green tick. Owner: nobody, until the complaint arrives.

The first three appear in the log. The fourth is the costliest and the quietest. It produced the 5,120 wrong-address complaints in "Break it on purpose". There is only one way to measure it from the system: ask later, comparing what the person **wanted** with what was recorded. A sample of a hundred calls a month, with the question "on what day do you think your bill is due?", shows more than a year of green dashboard.

There is also the order of counting. If the dashboard divides errors by sessions, a screen that forces three repeats and finally works seems to have a third of the failure rate. Count **people who had at least one error** and **people who finished in spite of it**. The second count measures patience, and patience is not infinite.

## The log counts steps, and the person pays in three currencies
The funnel measures where the person stopped. Another discipline has spent years measuring **what it cost** to get there. Public administration calls the effort that citizens spend in dealing with the State administrative burden, and separates three costs [@halling2023, p. 181]:

- **Learning**: finding out that the service exists, what it asks for and whether you are entitled to it.
- **Compliance**: filling in, photographing, gathering proof, waiting.
- **Psychological**: the discomfort, such as fear, shame or the feeling of being treated as a suspect.

Aske Halling and Martin Baekgaard reviewed 119 studies on the subject. Thirty-one deal with who carries more weight. The general finding is that people from marginalised groups or with fewer resources struggle more with the same barriers: low income, little schooling, illness, disability [@halling2023, p. 188]. Only five of the works link the experience of effort to what happened afterwards [@halling2023, p. 187]. The field is strong at describing the weight and still weak at measuring the consequence.

A bank is not the State, and nobody is obliged to apply for a card. Carrying the idea across belongs to this lesson, and it works because the three currencies appear in the same journey:

| Step | Learning | Compliance | Psychological |
|---|---|---|---|
| Offer | Understanding fee and interest | One tap | Fear that it is a scam |
| Document | Knowing which one counts | Finding, photographing, repeating | Unease at handing over data |
| Selfie | Knowing why they ask | Light, position, new attempts | Being refused by your own face |
| Contract | Finding the rate in twelve screens | Reading and scrolling | Signing without having understood |

Fábio stopped in the last cell of the last row. The log stored "left on screen 12". A team that only cuts taps treats the middle column. His problem was in the other two.

All three can be measured without a large project. Ask a sample, after the step: "what did you have to find out?", "what did you have to look for or repeat?" and "when did you think of giving up, and why?". They are three open answers. Read them before turning them into a score.

## Whom the barrier sends away
There is a common argument against removing obstacles: "those who really want it finish". By this account, difficulty selects the interested, and the loss in the funnel would be healthy. It is a hypothesis that can be tested, and the economics of social programmes has tested it.

Amy Finkelstein and Matthew Notowidigdo followed 30 thousand older people in the United States who were probably entitled to help with buying food and were not receiving it. A random draw created three groups. Within nine months, enrolment reached 6% among those who received nothing, 11% among those who received the information and 18% among those also offered help with applying [@finkelstein2019]. The obstacle was holding back many people who were probably entitled.

The second result is the one that matters here. People who came in because of the information or the help had **higher** income and were **less** ill than those who came in alone. The authors' reading is that obstacles weigh more on exactly those in greater need [@finkelstein2019]. In this lesson's reading, solving the information and the form brings in those who were close, and those who are far away may stay outside.

Manasi Deshpande and Yue Li looked at the opposite movement, when the barrier **rises**. The closing of offices that helped people apply for disability benefits cut the number of recipients in the surrounding area by 16%. Applications fell less, by 10%. The effect was larger among people with little schooling and with conditions of moderate severity [@deshpande2019]. The barrier did not pick out those in least need.

Both studies deal with public benefits, with a different motive and a different risk. Of a bank, they allow you to demand one check: **before saying that those who left did not want it, compare those who left with those who stayed.** Age, length of relationship, device, time of day and town are already on record. If the two groups are alike, lack of interest gains strength as an explanation. If those who left have an old device and live far from a branch, the screen chose for them.

## The selfie does not fail equally for everyone
The second passage of the funnel asks for a photo of the face and compares it with the one on the document. The sheet records 2,500 people lost there. Kaniz Fatima and colleagues, in a study with the General Services Administration of the United States, tested five commercial systems of this kind with 3,991 people, who went through the process on their own mobile device.

The results varied a great deal. One system wrongly rejected 10.5% of people, with balanced performance across groups. Another rejected **53.1%**. Two showed no difference between groups of age, gender, race and skin tone. In one of the others, Black people and people with darker skin were rejected more often [@fatima2024, p. 1, 5].

Three consequences for anyone who measures:

**The supplier is part of the rate.** A 14.7% loss in the passage may be lack of interest, poor lighting or a bad system. Without the reason for failure on record, all three look the same.

**Trying again helps only when failure is luck.** If each attempt failed by chance 10.5% of the time, three attempts would leave behind one person in 860. If the system always fails with the same face, three attempts leave behind the same 105 in every thousand, now humiliated three times. To tell them apart, look at the success rate of the second attempt **among those who failed the first**. If it is well below the overall rate, the failure has an address.

**The average approves what one group fails.** A team that does not record race or skin tone, for good privacy reasons, will not find this on the dashboard. The route is a separate test, with volunteers and consent, before signing with the supplier and at every version. And always a path that does not depend on the selfie.

::: limite What transfers from this study
It was done in the United States, with documents and racial categories from there, and with suppliers whom the text identifies by nickname. People who abandoned the test halfway were left out of the result [@fatima2024, p. 3], which probably **improves** the rates. In this search, we did not find an equivalent public study with Brazilian documents.
:::

## Twelve screens on a computer and twelve on a telephone are different journeys
Banco Alameda's funnel treats everyone as if they used the same device. In Brazil, that assumption has an address. The 2024 TIC Domicílios survey, the national survey of technology in households, asked internet users what they use to get online [@cetic2024].

| Internet users in Brazil | By mobile telephone only |
|---|---|
| Everyone | 60% |
| Family income of up to one minimum wage | 81% |
| Income above ten minimum wages | 15% |
| Aged 60 or over | 80% |
| Higher education | 22% |

Imagine the team that designs the contract: higher education, two screens on the desk. They review the twelve pages on a monitor, where the rate is two flicks of the finger away. For four in every five people on the lowest incomes, the only screen is the small one, and going back to page 3 to compare a number is costly. Photographing a document changes too: someone with a single device cannot read the instruction and hold the camera at the same time.

The survey does not measure banks or contracts. It measures the device people arrive with. The two consequences for the dashboard belong to this lesson. **Show completion by type of access**, separating those who have only a telephone. And **test the journey on a cheap device**, with little storage, the brightness turned up and the data allowance nearly gone. If the loss is concentrated there, the phrase "lack of interest" stops explaining it.

## The NPS sum, opened up
The first pass gave the recipe for the margin. It comes from a short idea. Give each answer the value $+1$ (a 9 or 10), $-1$ (0 to 6) or $0$ (7 and 8). NPS is the mean of those values, times a hundred.

::: teorema Variance of NPS
If $p$ is the proportion of promoters and $d$ that of detractors, the variance of one answer is $p + d - (p - d)^2$.
:::

::: demonstracao
The mean is $\mu = p \times 1 + d \times (-1) = p - d$. The square of each value is 1 for promoters and detractors and 0 for the others, so the mean of the squares is $p + d$. The variance is the mean of the squares minus the square of the mean: $p + d - (p-d)^2$.
:::

With 0.52 and 0.20, it gives 0.6176, as in the solution. The formula shows something the recipe hid. Two banks can have an NPS of 32 with different variances. One has 32% promoters, nobody dissatisfied and 68% indifferent: variance 0.22. The other has 66% promoters and 34% detractors: variance 0.90. The second has a third of its customers angry. The number is the same, and the situation is not. **Show all three parts**, not only the difference.

The score also throws information away. Rising from 0 to 6 changes nothing. Rising from 8 to 9 is worth a whole point. A team rewarded by NPS quickly learns that effort pays best with those who already gave 8, and the person who gave zero stops being of interest.

## Which question predicts who stays
Fred Reichheld proposed NPS as the single most reliable indicator of growth. Timothy Keiningham and colleagues tried to repeat the analysis with data from 21 companies and more than 15,500 interviews from the Norwegian barometer, and did not find the superiority that had been announced [@keiningham2007].

Evert de Haan, Peter Verhoef and Thorsten Wiesel compared the measures by a more direct criterion: who remains a customer. They used customers of 93 companies in 18 industries. Overall, the best was the proportion of answers in the **two highest satisfaction scores**. It was also the best among banks. The effort score, alone, predicted almost nothing, and it helped when combined with satisfaction [@dehaan2015, p. 2-3, 10-11 of the file].

Before changing your bank's question, read the limits. Staying was declared by the person, not observed in an account [@dehaan2015, p. 11 of the file]. The differences between measures were modest, and the order changed with the industry. Among banks, NPS came right behind the winner [@dehaan2015, p. 10 of the file]. The most solid finding is the authors' final advice: a dashboard with measures of different kinds predicts better than one measure alone.

One task is left for the bank. The study asked people whether they had stayed. The bank knows, without asking, who stayed, who used the service and who left. Linking today's answer to behaviour six months from now, with the purpose explained to the person, answers the question that the literature had to work around.

## Brazilian law has already written part of the indicator
Three rules speak of the journey, and each becomes a measurement question.

**CMN Resolution 4,949**, from Brazil's National Monetary Council, orders institutions to treat customers fairly, taking vulnerabilities into account, and to give clear and precise information on costs, risks and duties. It forbids unreasonable barriers to obtaining documents and to **cancelling** [@cmn4949]. The question: how many screens and minutes to sign up, and how many to leave? If leaving requires a telephone call and joining does not, you have a number to take to the board.

**CMN Resolution 4,881** requires the total effective cost of a credit operation to be disclosed **before** the contract, with a breakdown [@cmn4881]. The rate that Fábio saw only on the twelfth screen did, technically, appear before acceptance. The question: what share of people reach acceptance able to say how much they will pay? The rule asks for disclosure, and the indicator can check whether it was understood.

The **Brazilian Inclusion Law** obliges websites of companies with a head office or representation in the country to be accessible, following the best practices adopted internationally [@lbi2015]. The most used reference is WCAG, from W3C. Three of its rules fit straight into the card's journey. Conformance applies to the **complete process**: if a single page in the sequence fails, the sequence fails [@wcag22]. Authentication cannot depend only on remembering, transcribing or solving a puzzle, without offering an alternative or help [@wcag22]. Finally, when a screen has a time limit, the person must be able to turn it off, adjust it or extend it, with few exceptions [@wcag22].

The first rule is the same mathematics as the funnel. Completion is a product. For someone who uses a screen reader and meets an unlabelled button at the selfie step, one of the factors is zero. The other three perfect screens do not change the result.

::: limite A lesson's reading, not a legal opinion
The rules were consulted in the wording in force on 28 December 2026. There are specific rules for payment institutions and for other products. To decide what your bank should do, call the legal team.
:::

## Eight people find the problem and do not measure the rate
The team invites eight customers to test the new contract. All eight finish. "100% completion", says the report. The usual margin sum would give zero, because it multiplies $p(1-p) = 0$. The absurd result is well known: Lawrence Brown, Tony Cai and Anirban DasGupta showed that this textbook interval behaves badly in a persistent way, and recommended Wilson's or Jeffreys's for small samples [@brown2001].

Wilson's interval, for $x$ successes in $n$ and $z = 1.96$, is

$$ \frac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}} $$

With 8 out of 8, it runs from 68% to 100%. The honest sentence is: "all eight finished; the true rate could be anything above about 68%".

So is a test with eight useless? It serves another question. If a problem affects 30% of people, the chance of eight going through without it appearing is $0.7^8 = 6\%$. If it affects 5%, it is $0.95^8 = 66\%$. A few people find the common problems and let the rare ones through. And the eight need to be varied. Eight office colleagues, with the same telephone and the same age, are almost one person.

Jakob Nielsen and Thomas Landauer gave this sum its well-known form. In 11 studies, the number of problems found as people were added followed a Poisson model well. In their medium-sized example, the ratio of benefit to cost was highest with four evaluations, and it was still worth going up to 16 [@nielsen1993]. The phrase that circulates in companies kept the "four or five" and lost the "worth going up to 16". The model also uses an average chance of finding each problem. A barrier that exists only for people who use a screen reader has zero chance of appearing in a group where nobody uses one, with four people or with four hundred. That last observation belongs to this lesson.

## A filled-in journey dashboard
A template for Banco Alameda's card, with invented numbers. Each row carries its definition, because that is where comparisons get lost.

| Measure | Written definition | Month | Before | Reading |
|---|---|---|---|---|
| Completion | People who accepted within 14 days, per person who opened | 58.7% | 58.0% | Within the margin of one point |
| Worst passage | Selfie to acceptance | 81.5% | 80.0% | New contract for 30% of people |
| Speed for everyone | Completed within 10 min, over all who opened | 31% | 33% | Worse: look at the selfie queue |
| Error the person felt | People with at least one failure | 22% | 17% | Rose on old devices |
| Real result | Card delivered and unlocked within 30 days, per person who opened | 51.8% | 52.4% | What matters to the customer |
| Regret | Cancelled within 7 days, per acceptance | 3.1% | 2.2% | Ask why |
| Satisfaction | Scores 9 and 10; 7 and 8; 0 to 6; response rate | 50; 28; 22; 9% | 52; 28; 20; 8% | No safe change |

Completion and the real result hardly moved: with 20 thousand people a month, the difference between two months has a margin of about one point. Regret, by contrast, grew beyond chance. A dashboard with the first row alone would have offered congratulations. The **regret** row is the cheapest to add and almost never appears. Someone who cancels within seven days may have changed their mind. When there are many of them, the success screen counted as the end what was the start of a problem.

# quebre
## GOV.UK Verify: the rate measured the middle of the journey
The British government created a single service for proving identity online. A person chose a certified company, sent their details and received an account to use across public services. It is the same journey as on the sheet, at national scale: offer, document, check, access. The country's public spending watchdog, the National Audit Office, investigated the case in 2019.

The 2015 projection was a 90% success rate. In February 2019, the reported rate was **48%**, counted over a single attempt [@nao2019, p. 7]. That alone would be news. The report did something more useful and asked what the number was counting.

**It did not count those who left early.** People who dropped out before choosing the company, for example because they did not have the document to hand, were left out of the measure [@nao2019, p. 16].

**It did not count what came next.** The count stopped when the identity was confirmed. If the details did not match those held by the public service, the person was a success on the dashboard and still stood outside. At the vehicle licensing agency, 38% managed to create the account, and 8.3% of those could not use the service [@nao2019, p. 16]. Do the product: $0.38 \times 0.917 = 34.8\%$.

**It hid for whom it failed most.** In Universal Credit, the benefit for people with little or no income, only 38% managed the online check [@nao2019, p. 9]. The service worked worst for exactly those who needed it most. A likely explanation, which is this lesson's inference: people with a credit history, a passport and a fixed address are easier for a system to check.

```svg alt="Three bars for the British vehicle agency in 2018: of every 100 who tried through Verify, 38 created an account and 34.8 could use the service; those who left earlier are not counted" legenda="The official rate ended at the second bar. The third is the one that matters to the person. Data from the National Audit Office; the 34.8 is this lesson's own sum."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#e6edf3">Tried through Verify</text><rect x="16" y="34" width="310" height="26" rx="4" fill="#1b3b63" stroke="#6aaeff" stroke-width="2"/><text x="336.0" y="53" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">100</text><text x="16" y="92" font-size="15" text-anchor="start" fill="#e6edf3">Created the account</text><rect x="16" y="100" width="118" height="26" rx="4" fill="#6b5410" stroke="#facc15" stroke-width="2"/><text x="143.8" y="119" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">38</text><text x="16" y="158" font-size="15" text-anchor="start" fill="#e6edf3">Could use the service</text><rect x="16" y="166" width="108" height="26" rx="4" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="133.88" y="185" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">34.8</text><path d="M330 100H378M354 100V178" stroke="#a9b7c6" stroke-width="0"/><text x="384" y="124" font-size="15" text-anchor="end" fill="#facc15">dashboard stops here</text><path d="M222 119H176" stroke="#facc15" stroke-width="2"/><path d="M168 119l10 -6v12z" fill="#facc15"/><text x="200" y="228" font-size="15" text-anchor="middle" fill="#fb8b8b">those who left before choosing: not counted</text></svg>
```

The programme expected 25 million users by 2020 and had 3.6 million [@nao2019, p. 6]. It cost at least 154 million pounds. It was reviewed more than twenty times, from inside and out [@nao2019, p. 7-8]. In 2018, the government announced that it would stop funding it. The decision to end it is told in [aula:matar]; what matters here is the measure.

The temptation is to say that they measured badly and so it failed. The report does not claim that. The problems were known, and the reviews pointed them out. The lesson is less comfortable: a measure can be in plain sight, far below target, for years, and trigger no decision. An indicator without an agreed value that **obliges** you to stop is decoration.

::: debate The other side of Verify
The same report records that one review considered the platform a technical success, that the identity standards were useful and that there was an aim of protecting privacy, without a single government register [@nao2019, p. 6, 9]. A more permissive system would have more success and more fraud. The 48% rate does not say how many of those rejected were impostors. Whoever compares 48% with 90% is also comparing two bets on risk.
:::

## Deceiving works, and the completion rate applauds
Jamie Luguri and Lior Strahilevitz asked the question that a product team avoids. How much does completion rise when the screen manipulates? They showed 1,963 people in the United States a paid data protection service and split the group at random.

| Screen | Accepted |
|---|---|
| Neutral, with accept or decline | 11.3% |
| Mild manipulation | 25.8% |
| Aggressive manipulation | 41.9% |

The aggressive version almost quadrupled acceptance [@luguri2021, p. 21-22 of the draft]. It also caused anger. The mild one did not. That is why the authors consider it more dangerous: it pays and goes unnoticed. And it weighed more on people with less schooling. On the neutral screen, schooling made no difference [@luguri2021, p. 1, 27 of the draft].

Put the experiment beside the card's funnel. A team that swaps the neutral screen for the mild one sees the last passage soar. The dashboard celebrates. The A/B test confirms it, with a proper random draw, a huge sample and statistical significance. Everything is right with the method and everything is wrong with the question.

The sign of trouble is not in completion. It is in other lines: cancellation within seven days, a first bill disputed, the complaint "I did not ask for this", no use in the second month. **An improvement that does not survive thirty days was not an improvement.**

How do you recognise manipulation before you publish? Gustavo Machado, in a master's dissertation at the Federal University of Juiz de Fora, gathered the definitions and found four features: the design manipulates, affects the decision, can harm the person and serves to benefit the supplier [@machado2023]. The list works well for a review with the legal team. For daily use, this lesson suggests a single question: would the screen still work if the person knew exactly what you are trying to do? "We show the rate first" passes. "The decline button is light grey so that you do not see it" does not.

## Showing the price early may lower completion, and still be right
The first pass recommended putting the card's rate on the first screen and estimated 600 more cards. The estimate comes from the fictional team, and there is real evidence pulling the other way.

Tom Blake, Sarah Moshary, Kane Sweeney and Steve Tadelis analysed an experiment at StubHub, which resells tickets. Half the users saw the price with fees from the start. The other half found out about the fees only at checkout. The second group spent almost **21% more** and was 14% more likely to buy [@blake2021, p. 625]. Those who saw the full price early left before exploring; the others left at the end, when the fee appeared, and even so bought more [@blake2021, p. 620].

One detail in the same table is awkward for anyone who defends transparency, and it has to be told. Among people who bought, abandonment of the platform within 12 months was 3.3% **lower** in the group that saw the fee only at the end [@blake2021, p. 625]. The expected regret did not show up as departure. It may not have existed. People may also have had nowhere else to go, in a market with few alternatives. The second explanation belongs to this lesson. The fact corrects a hope: the long-term measure does not always expose the screen that hides.

Hiding the price gives more completion. That is why so many people hide it.

The card differs in important ways. Fábio did not find the rate expensive: he was afraid because he found it hidden. A card is a relationship of years, and a ticket is bought once. And the cost of credit has to be disclosed before the contract [@cmn4881]. Even so, Alameda's team should prepare for a possible outcome: the rate goes to the first screen, and completion **falls**. A journey in which fewer people finish, and all of them knew the price, may be better with a worse number.

Write that down **before** the test. "We accept losing up to three points of completion if regret within seven days halves." After the result, nobody can agree on that value calmly.

## Leaving is a journey too, and hardly anyone measures it
The card's dashboard follows the way in, step by step. The way out tends to be a single number, cancellations, and it is read backwards: few cancellations, satisfied customers.

Liran Einav, Ben Klopack and Neale Mahoney found a situation that separates the two. When a payment card is replaced, the subscriptions tied to it require an active renewal. In replacement months, cancellations rise sharply. People had been going on paying for services that, once called upon to decide, they did not choose to keep. With models of inertia, they estimate that these barriers to cancelling roughly **double** sellers' revenue, on average [@einav2025]. The estimate depends on the models, and the data come from a card network in the United States.

There is a detailed description of how such an exit is built. In 2023, the commission that protects consumers in the United States took Amazon to court over its Prime subscription. According to the complaint, joining took one or two clicks. Leaving online went through four pages, six clicks and fifteen options, once the path had been found. Those who had signed up on their television could not cancel through it [@ftc2023, p. 43]. This is the accuser's version, and should be read as such. Notice the method, which any team can copy to examine itself: pages, clicks, options and device, on the way in and on the way out. Someone outside the company can count these numbers too.

Low cancellation, then, has two readings: they like the service, or they cannot get out of it. The Brazilian rule forbids unreasonable barriers to cancelling [@cmn4949], and the indicator for following this is cheap. Measure the exit with the same five columns as the entrance: completion, step, error, time and satisfaction. Then put the two side by side. If signing up takes 4 minutes and cancelling takes 25, you have a description of the company that no slogan can deny.

## The fault that made the indicators rise
Microsoft's search engine, Bing, had a fault in an experiment and began to show very poor results. The company's two success measures improved. Searches per person rose by more than 10%, and revenue per person by more than 30%. With worse results, people searched again and clicked more on the advertisements [@kohavi2012, p. 2, 4].

Ron Kohavi's team drew a rule from it: choose as your main criterion something that improves when the person is well served in the long run. In their case, **how often the person comes back** [@kohavi2012, p. 4].

A bank has its equivalents. More visits to the app may mean trust or anxiety: the person opens it five times to see whether the payment has arrived. Fewer calls to the call centre may mean clarity or a hidden number. More time on a screen may be interest or confusion. None of these measures has a sign of its own. Before adding a green arrow, write a sentence for each direction: "if it rose for a bad reason, what would that be?".

## Older people appear on the dashboard as if they were slow
Luciane Mizael interviewed eleven people aged 60 to 75 for her dissertation at ESPM, a business school in São Paulo. Safety was the main barrier, and help from relatives and bank staff the greatest support [@mizael2023, p. 6]. Their words show behaviour that the app's log would misread.

- **The telephone that stays at home.** Several people kept the banking app on a second device or on a computer, for fear of robbery [@mizael2023, p. 45-46]. The dashboard sees low use and suggests a message to "engage". The person is protecting themselves.
- **Switching off halfway.** One interviewee saw the screen take a long time, suspected a scam and switched off the telephone [@mizael2023, p. 75]. The funnel counts an abandonment. It was a prudent decision, caused by the bank's slowness.
- **The son at her side.** The same person asks her son for help with a setting, and complains of his impatience [@mizael2023, p. 77-78]. The assisted completion appears as independent.

A study of cash machines in São Luís, at the Federal University of Maranhão, reached a similar finding by another path. Of 12 older people, eight pointed to the **short time** between one screen and the next as a difficulty, and half needed help to use the machine [@castro2017, p. 86, 88]. The system had a clock, and the person was treated as a delay. The study itself shows how exclusion enters unintended: people who could not read were left out of the usability test [@castro2017, p. 72]. Depiné's survey did the same with those who did not read well enough to answer the questionnaire [@depine2021, p. 64]. These are common decisions, openly declared. A bank that repeats the criterion will approve a screen without hearing those who suffer most from it.

Eleven interviews, ten of them with women, found through acquaintances, do not measure the country. They measure enough to make you doubt one reading of the dashboard. The same holds for the work of Rose Tessima, at the Catholic University of Brasília, with customers who have disabilities. One interviewee pointed out that the branch's queue display had no sound to alert blind people and that the member of staff did not say the number [@tessima2018, p. 56]. In the branch's log, someone who did not hear the call probably appears as a person who "did not respond". That last sentence is this lesson's supposition.

The rule that follows: before calling a behaviour the person's problem, **describe the situation in which it would be the most sensible thing to do**. If you can, go and ask.

## Three ways to manufacture an improvement without lying
None of them requires bad faith. A target and a loose definition are enough.

**Move the start.** "Started" becomes those who tapped "I want to apply". Completion goes from 58% to 68% while nothing changes for anyone.

**Move the difficult ones.** A screening question at the entrance diverts people without a digital document to the branch. The app's rate improves, and the branch's queue grows. The effect on another channel is the subject of [aula:bancocanais].

**Move the time.** The window goes from 14 to 30 days, and the old month is not recalculated.

The defence is cheap: a one-page document with the definition, the date of each change and the old series recalculated under the new rule. When the definition changes, the chart gains a vertical line. Why a measure bends when it becomes a target is covered in [aula:goodhart].

# agora
## Exercises with solutions
::: exercicio 1. Three rates for the same month
Of the 20,000 people who opened the offer, 800 were internal tests and 1,200 already had the card and could not even apply. None of them completed. Of the 11,600 who accepted, 900 finished with a member of staff on the telephone. Work out three defensible completion rates and say what each is for.
:::

::: solucao
**Raw:** $11600/20000 = 58.0\%$. It serves for comparison with old months calculated in the same way.

**Of those who could apply:** the denominator drops tests and those who already had the card, $11600/18000 = 64.4\%$. It serves to judge the journey.

**Without help:** $10700/18000 = 59.4\%$. It serves to judge the screen. The difference between the last two, five points, is people who wanted it and did not manage alone.

The 1,200 people do not vanish from the dashboard. They reveal another defect: the bank offers a card to those who already have one. And changing the rate in the middle of the year, without recalculating the past, would create an improvement of six points that nobody lived through.
:::

::: exercicio 2. What one more card costs
The team can buy one of these gains, with the other passages unchanged: 4 points on the first for 90 thousand reais, 3 points on the second for 60 thousand, or 5 points on the third for 150 thousand. Work out the extra cards in a month of 20,000 openings and the cost per card. Then suppose that the people recovered on the first screen go through to the end in **half** the proportion of the others. What changes?
:::

::: solucao
By the theorem, the gain is $20000 \times C\,\Delta/r_i$, with $C = 0.58$.

| Passage | Extra cards per month | Cost divided by one month's gain |
|---|---|---|
| First | $20000 \times 0.58 \times 0.04/0.85 = 546$ | R\$ 165 |
| Second | $20000 \times 0.58 \times 0.03/0.853 = 408$ | R\$ 147 |
| Third | $20000 \times 0.58 \times 0.05/0.80 = 725$ | R\$ 207 |

The second is the cheapest per card. The third brings most cards. If the gain lasts twelve months, all three pay for themselves quickly, and the question stops being cost per card and becomes **how many cards the team can bring in this quarter**.

At half the proportion, the first brings 273, at 330 reais each, and drops from second place to last. The result depends on an assumption about people we do not yet know. A small test on the first screen answers it: follow the people recovered to the end before investing the 90 thousand.
:::

::: exercicio 3. The median that improves alone
Let $n$ people start a task. Show that the median time of those who finished can fall without anyone finishing faster. Then show that the measure $F(t)$, the fraction of **everyone** who finished within $t$ minutes, does not rise under those conditions.
:::

::: solucao
**First part.** One example is enough to prove that it can. Five people finish in 2, 4, 6, 8 and 10 minutes: median 6. The new screen makes the last two give up and does not change the time of the others. Those who finish take 2, 4 and 6: median 4. It fell, and nobody became faster.

**Second part.** Call $T_i$ person $i$'s time on the old screen, with $T_i = \infty$ if they do not finish, and $T_i'$ the time on the new one. "Nobody finishes faster" means $T_i' \ge T_i$ for every $i$. If person $i$ has $T_i' \le t$, then $T_i \le T_i' \le t$. So the set of those who finish within $t$ on the new screen is contained in the set for the old one. Its size cannot be larger, and $F'(t) \le F(t)$ for every $t$.

Giving up enters as infinite time. That choice is what makes the measure honest. The median of everyone, treated in the same way, also serves, as long as more than half finish.

In a real test, the two screens are seen by different people. The proof holds for each person in both situations; with a random draw, comparing the groups estimates that difference, with a margin of error.
:::

::: exercicio 4. How much the survey says about those who kept quiet
A fraction $r$ of people answer, and the NPS among them is $N$. Find the smallest and the largest possible NPS for everyone. Show that the distance between them does not depend on the number of answers. What value of $r$ guarantees a distance of at most 10 points?
:::

::: solucao
NPS is a mean, so everyone's is $rN + (1-r)M$, where $M$ is that of the people who did not answer. As $-100 \le M \le 100$, the total lies between $rN - 100(1-r)$ and $rN + 100(1-r)$. Both ends can be reached: all detractors or all promoters.

The distance is $200(1-r)$. The number of answers does not appear. For $200(1-r) \le 10$, you need $r \ge 95\%$.

Hardly any survey gets there. The way out is to replace ignorance with a **checked** assumption: draw a sample of those who did not answer, persist with that small group and estimate $M$. With $r = 8\%$, an estimate of $M$ with a margin of 15 points already cuts the uncertainty from 184 points to about 28.
:::

## A qualifying case
::: exercicio 5. The success report
Banco Alameda, fictional, changed the selfie supplier and the contract text in August. The report says: "the new journey is a success; take it to loans". The facts, all invented:

1. Completion within 14 days went from 58.0% in July to 60.4% in September, with 20 thousand people in each month, without a random draw.
2. In July, half the people came from an advertisement. In September, 40%. In July, customers completed in 70% of cases and people from the advertisement in 46%. The report does not show September by origin.
3. The selfie passage rose from 85.3% to 88.0%. Among those who fail the first attempt, 31% pass the second.
4. The median time fell from 7 to 5 minutes. The share of everyone who finishes within 10 minutes went from 33.0% to 32.6%.
5. NPS went from 32, with a thousand answers, to 41, with 380. The question moved from an email one week later to the "Congratulations" screen.
6. Cancellations within seven days went from 2.2% to 3.9% of acceptances.
7. The usability test had eight people, all from the bank. All eight finished.
8. A blind customer complained that the selfie button has no name in the screen reader. The recorded reply was "isolated case".

Write a one-page opinion: did the journey improve? Do you take it to loans? What is missing? There is more than one defensible answer.
:::

::: solucao
**Completion shows no improvement.** With July's rates and September's mix, the expected figure would be $0.60 \times 70 + 0.40 \times 46 = 60.4\%$. It is exactly what was observed. The change of public explains the whole rise. This does not prove that the screens did not help: the quality of each origin may have changed too. It proves that this number does not serve as evidence.

**The selfie brings good news and an alarm.** The passage rose 2.7 points, more than the margin, which is about 0.7. But it too may come from the mix of publics. The alarm is the 31%: those who fail once fail again far more than average. The failures have an address. Whose it is remains to be found.

**Time fell because people left the sum.** The measure over everyone stood still: the difference of 0.4 points fits within the margin, which is about 0.9.

**The rating cannot be compared.** The moment changed, and that is already enough to discard the comparison. The question moved to the instant of relief. The margin of the difference is large as well, 8 to 9 points, almost the size of the rise.

**Regret is the firmest finding.** There were about 255 cancellations out of 11,600 acceptances against 471 out of 12,080. The difference of 1.7 points exceeds the margin, about 0.4. The new contract is a suspect, and the selfie supplier is not: it does not change the decision to stay. The mix of publics remains a rival explanation, because people from the advertisement may cancel in a different proportion.

**The test with eight and the complaint.** Colleagues know what the bank means to say. Accessibility conformance applies to the complete process, and one step with an unnamed button fails all of them [@wcag22]. "Isolated" describes how many people complained, not how many were shut out.

**Two defensible answers.** (a) *Do not take it, and unpack the bundle.* Fix the button this week, listen to twenty people who cancelled, rebuild the table by origin and return to the old contract in the meantime. (b) *Keep the new selfie and test the contract with a random draw.* Half see each text, with the criterion written beforehand: the new one stays only if cancellations within seven days do not rise by more than half a point. The second learns the cause and keeps people exposed to a suspect contract for another month; it needs a stopping limit. Taking it to loans now cannot be defended. The harm of misunderstood credit is greater than that of a card.
:::

| Marking criterion | Weight | What is expected |
|---|---|---|
| Mix | 25% | Redoes the 60.4% and separates "does not prove" from "did not help" |
| Who enters the sum | 20% | Sees the time of finishers only and the moment of the rating |
| Regret | 20% | Treats it as the strongest signal and names the rival explanation |
| People shut out | 20% | Links the second attempt, the unnamed button and the test with colleagues |
| Decision | 15% | Chooses, writes the stopping criterion and weighs the greater harm of credit |

## A research project that fits in a semester
**Question.** Does showing the cost on the first screen reduce regret, and what does that cost in completion?

**Method.** A random draw by person between the current screen and one with the cost at the start. Three measures, declared beforehand: acceptance within 14 days, cancellation within 7 days and the right answer to "how much will you pay if you are late with the first bill?", put to a sample of both groups. The third is the most important, because understanding is what the rule wants to produce.

**Size.** To detect a fall in cancellation from 2.2% to 1.5%, with 80% power and 5% error, takes about 5,800 acceptances per group. At 58% completion, that asks for some 10 thousand openings in each: one month at Banco Alameda.

**Threats.** Those who accept on the new screen are a different group from those who accept on the old one, and comparing cancellations only among acceptances mixes selection with effect. Show the number over **everyone** who opened as well: accepted and still had the card on the eighth day. The partner bank may like only the first measure. Agree in writing to publish all three.

# lembrar
## What is really under discussion
::: debate One number or a dashboard?
**For one number.** Sauro and Lewis found, in their analysis of components, a common factor behind the measures of use [@sauro2009, p. 1609]. A board remembers one number and argues over seven. And a single criterion stops anyone choosing, after the result, the measure that went up.

**For the dashboard.** Hornbæk and Law found low correlations in 73 studies [@hornbaek2007, p. 617]. De Haan and colleagues saw that combining measures predicts better who stays [@dehaan2015, p. 2-3 of the file].

**When each is right.** To decide an experiment, one main criterion, written beforehand, with two or three measures that can veto it. To understand a journey, the dashboard. A composite score, added up with weights, tends to join the worst of both: it hides the parts and does not say what to do when it falls.
:::

::: debate Is less friction always better?
**For.** Help with applying tripled enrolment in Finkelstein and Notowidigdo's experiment, from 6% to 18% [@finkelstein2019]. The closing of offices kept away people with less schooling [@deshpande2019]. Friction has victims, and they do not complain because they never came in.

**Against.** Mild manipulation removes friction too, and took acceptance from 11.3% to 25.8% [@luguri2021, p. 21-22 of the draft]. A pause before signing for credit is a friction that protects.

**What separates the two.** Ask whom the step serves. Photographing again a document that the bank already holds serves the bank's system. Reading the cost before signing serves the person. When the step exists to stop fraud, the sum changes, and it is in [aula:bancocanais].
:::

::: debate Does satisfaction deserve a place on the dashboard?
**Against.** It depends on who answers, on the moment and on the mood. It turns into a target quickly. Perception, in general, does not follow the objective measure [@hornbaek2007, p. 617].

**For.** The log does not know what the person felt. Among banks, the proportion of the two highest scores was the measure that best predicted declared retention [@dehaan2015, p. 10 of the file]. And what people write in the open field explains what no count explains.

**A possible agreement, proposed by this lesson.** Satisfaction comes in as a question, not as a prize. Show the three parts, the response rate and five comments read in full. Do not pay a bonus for it.
:::

## Open problems, and how to attack each one
::: aberto Does perceived effort change what the person does next?
Halling and Baekgaard's review asks for studies that link the experience of effort to outcomes, because it found few [@halling2023, p. 180, 187]. **Question.** Do people who felt more effort in signing up use the card less, cancel more or avoid the next application? **Method.** Ask a random sample right after the step and follow behaviour for six months. **Threat.** People with less time and less money feel more effort **and** use the bank less, for other reasons. You need to compare similar people or vary the effort at random.
:::

::: aberto Which measure predicts the retention that the bank observes?
The broadest study we read used retention declared by the person, with participants from one European country [@dehaan2015, p. 3, 11 of the file]. **Question.** Does the same order of measures appear with account records, in Brazil? **Data.** Old answers linked to twelve months of activity. **Threat.** In Brazil it is common to hold accounts at several banks. An open, empty account looks like retention. Define "stayed" by use.
:::

::: aberto Does selfie verification fail equally with Brazilian documents?
Fatima and colleagues show that systems on sale have very different errors from one another [@fatima2024, p. 5]. **Question.** What is the wrongful rejection rate with the old identity card, the new one and entry-level telephones? **Method.** Volunteers of known identity, a sample balanced by age and skin tone, several devices. **Threat.** Volunteers have more practice with technology. Recruit in branch queues and health centres as well.
:::

::: aberto How many people never start?
No measure in this lesson sees those who did not open the offer because they could not, did not trust it or did not know. Verify showed how large the blind spot may be: those who left before choosing the company were outside the count [@nao2019, p. 16]. **Method.** Start from the customer base, not from the funnel: draw a sample of those who could apply and did not, and interview them. **Threat.** People who answer the bank's call are already a different part. Record how many attempts each interview took and see whether the answers change as people become harder to reach.
:::

## What to do on Monday
1. **Write the four choices** beside your completion rate: unit, start, window and who could not finish.
2. **Replace the median time** with "share of everyone who finished within X minutes". Keep the median as a detail.
3. **Split "error" into four.** System failure, refusal by the rule, a slip the screen allowed, a slip nobody saw.
4. **Add the regret line.** Cancellations within seven days, per acceptance.
5. **Time the exit.** Sign up for and cancel your own product with a watch in your hand. Write down both times.
6. **Show the response rate next to the rating**, and the three parts of NPS.
7. **Ring five people who stopped** at the worst step. Ask what they were trying to decide.
8. **Go through the whole journey with the screen reader on.** It takes twenty minutes and tends to end the argument about priority.

**When not to use this dashboard.** In a journey with thirty applications a month, the rates swing too much: read all thirty cases. In a new journey, which still changes every week, interview before measuring. And when the decision is a legal duty, such as accessibility, the rate does not authorise postponing it.

## What would change this lesson's conclusion
The lesson holds that each measure hears one part of the journey and that combining them avoids costly mistakes. Three findings would weaken it. If studies with real people in banking channels showed high correlations **within each person**, one cheap measure would replace the others. If careful comparisons showed that teams with a single number decide as well as teams with a dashboard, the complication would not pay for itself; we did not find such a study in this search. And if those who do not answer and those who do not start proved to be the same as those who take part, the silences in the table would lose importance. The evidence we gathered points against the third, is mixed on the first and missing on the second.
