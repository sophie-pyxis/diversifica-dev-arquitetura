# ideia
## The matrix does three jobs, and only one of them well
The first pass said that the matrix is good for talking and bad for calculating. The sentence becomes more useful once you separate what the matrix tries to do at the same time.

::: definicao The impact and effort matrix, in this lesson
A drawing in which each idea receives two scores, one for how much it helps and one for how much it weighs, and in which two cutting lines divide the plane into four boxes. The boxes usually get names and an order: first whatever helps a lot and is light, last whatever helps a little and is heavy.
:::

Inside it there are three instruments.

1. **A map of opinions.** Putting the note on the wall obliges people to say what they think. This works, and this lesson shows why.
2. **A classification.** The lines turn scores into four boxes. That throws information away and creates borders that do not exist in the world.
3. **An order of execution.** The name of the box becomes an instruction: "do it now", "plan it", "avoid it". That assumes that each idea lives alone, that the scores are true and that the light one should come first.

The first job is about conversation. The second is about statistics. The third is about decisions. The museum team took down the tape and left the notes: they kept the first and let the other two go.

## Where it comes from, as far as we could see
Anyone who looks for the inventor of the impact and effort matrix finds handouts that cite handouts. In this search we did not find a publication that presents it for the first time. Its family, though, is well known.

Since the 1970s, two-axis matrices have helped companies to divide money among businesses. The most famous, from the Boston Consulting Group, crosses market growth with the company's share and gives the boxes the names of animals and stars [@armstrong1994, p. 1-2]. In software development, Joachim Karlsson and Kevin Ryan proposed in 1997 to compare requirements by relative value and cost, with a method that asks for pairwise comparisons, as the first pass mentioned. In safety, the **risk matrix** crosses likelihood and consequence, with colours.

The risk matrix is the most studied of the three, and the investment one went through the toughest experiment. That is why this lesson learns from both. The transfer to impact and effort is ours, and it holds as far as the resemblance does: two scores, two lines, four or more boxes and a recommendation in each.

There is a relative that almost everyone in technology has seen, the quadrant in which a market analysis firm positions vendors. Neil Pollock and Robin Williams, at the University of Edinburgh, studied the life of that drawing. Not even the firm could say with certainty when it was born; the oldest record it found was from 1986 [@pollock2009, p. 19]. Drawings like this spread without a birth certificate.

## What "impact" means, and what "effort" means
Before the tape, there is a problem with words. Each axis hides several measures.

| Axis | It may mean | At the museum |
|---|---|---|
| Impact | How many people feel it | Visitors a month |
| Impact | How much each one feels it | A blind person visits alone for the first time |
| Impact | Money coming in | Sales from the shop |
| Impact | What it unlocks | The archive frees the guide |
| Effort | Hours of work | Weeks of Téo's time |
| Effort | Time until it is ready | Months, counting the wait for the supplier |
| Effort | Money | Buying equipment |
| Effort | Strain | Negotiating with the council |

Nádia's 3 and Téo's 3 may be the same number and speak of different rows in this table. The reverse also happens: a 2 and a 5 may describe the same fact in two rows. On Monday, write **one** sentence beside each axis, with its unit: "effort is the number of weeks of work for whoever does it, not counting the wait". Half of the arguments are settled there.

## Five cousins that look the same on the wall
Two-by-two grids have the same face and ask different questions. Using one in place of another is a common mistake, because the drawing gives no warning.

| Matrix | Axes | Question | What tends to confuse |
|---|---|---|---|
| Impact and effort | How much it helps, how much it weighs | What is worth discussing first? | It becomes an order of execution |
| Importance and urgency | How much it matters, how soon | What must not be swallowed by the day-to-day? | Urgent looks important |
| Likelihood and consequence | Chance, damage | Which risks should be treated? | Rare and serious looks middling |
| Growth and share | Market, position in it | Where should money go among businesses? | The name of the box becomes a verdict |
| Vision and execution | Scores from an analyst | Which vendor should we consider? | Opinion with the face of a measurement |

They all have the same strength: they fit on a wall and make a group look at the same place. They all have the same weakness: the grid arrives with an order written on it, and that order was written before anyone knew your ideas.

## What belongs to another lesson
Choosing between the matrix and other methods is in [aula:metodosprio]. What sums a score from 1 to 5 can bear, in general, is in [aula:pontos]. What matters here is what happens when **two** of those scores become a drawing. The formula that divides impact by effort is the one in [aula:rice], and the one that puts a price on waiting is in [aula:wsjf]. Dependency between whole initiatives belongs to [aula:portfolio].

# imagine
## What the fridge shows and what it hides
**Where it works.** The sofa is light for one person and heavy for another. Neither is lying. The score carries the position of the person who gave it: the floor they live on, the van, the strength of their arms. Every effort axis is like that, and Téo's question, "light for whom?", fits any note.

**Where it misleads.** In a house move, the whole family carries what it decided. At work, the person who scores and the person who carries are often different. A director may write "light" on a note that another team will take up the stairs.

**What it hides.** On the fridge, things do not depend on one another. In the real move, the bed goes in only after the wardrobe has passed through the door. A drawing with two axes has no room for "before" and "after".

# preveja
## The middle score is the most common, and the one that changes sides
The first-pass question had a quiet trap in it: the two ideas that switched boxes both had a 3. That was no accident. On a scale from 1 to 5, the 3 is the only number people can give without committing themselves. It is also the number where the tape tends to go.

Marion Wiese and colleagues, at the University of Hamburg, saw this over 16 months in a technology team that began to score its technical debt, the shortcuts in code that send the bill later. People almost never marked "very low" or "very high". The team was told, promised to use the extremes more boldly, and the tendency continued until the end of the study [@wiese2025, p. 21]. It is a single team, with eight participants. The phenomenon has a name in psychology, central tendency, and Michael Krisper lists it among the design problems of risk matrices: people avoid extreme positions [@krisper2021, p. 5].

Put the two ends together. Most scores go to the middle, and the middle is where the line cuts. **The matrix is least stable exactly where it puts most ideas.**

## We predict impact badly, and with a great deal of optimism
The vertical axis asks for a prediction: how much will this idea help? It is worth knowing how people do at that kind of task.

Katherine Milkman and colleagues compared 53 programmes for getting people to the gym, all at once, with 61,293 participants. Then they asked three groups to predict the programmes' effects: 301 lay people, 156 academics in public health and 90 practitioners of behavioural science. The correlation between prediction and real effect was practically zero, $r = 0.02$. On average, the predictions were **9.1 times** too optimistic [@milkman2021]. Experience did not help: the practitioners did no better.

In software, Ron Kohavi, Thomas Crook and Roger Longbotham counted what happened at Microsoft to ideas that had already passed internal selection. When tested in an experiment, only about a third improved the measure they set out to improve [@kohavi2009, p. 5].

::: limite What these two results do not say
The gym programmes resembled one another, and telling similar things apart is harder than telling a shop from a sign. Microsoft's experience is reported by the people who were promoting the practice of experiments inside the company. Neither studied scores from 1 to 5 in a workshop. The prudent reading: treat an impact score as a guess, not a measurement, even when it comes from someone who knows the field.
:::

## People in a hurry choose the light one
The fourth prediction is about ourselves. Imagine the wall full and the team running late. Which note will go first?

Diwas KC and colleagues followed years of care in an emergency department. When the load rose, physicians more often chose the easier cases in the queue [@kc2020]. Meng Zhu and colleagues showed something close to this in five experiments: people prefer a task that **looks** urgent to another that pays more, even when the urgency is only an appearance [@zhu2018].

The matrix offers a handsome name for this inclination: "quick win". That does not make the win false. It makes the label suspect, because it approves what we already wanted to do. The part on what goes wrong tells you the price.

## The crossed-out note still carries weight
One last prediction fails on the wall itself. Somebody proposes an idea, the group discards it, and the note stays there, crossed out. It looks harmless.

Lucas Gren and Richard Berntsson Svensson ran six experiments, with 461 students and practitioners, in which people estimated the effort for a list of requirements. Some lists included items marked as obsolete, which were not to be counted. Those who saw them estimated **more** effort for the rest. The excess was around twice the proportion of obsolete items, with a wide margin of uncertainty, and it was smaller in a company than with students [@gren2021, p. 1].

The authors explain it by anchoring: a number or an item seen beforehand pulls the judgement, even when you know it does not count. For the workshop, this recommends two small gestures. Take down what is out, instead of crossing it out. And let nobody say a score aloud before all of them are written.

# rodar
## What the tape decides, stated precisely
The workshop found out in practice that three notes did not care about the tape. We can prove which ones, before any discussion.

::: teorema A note switches boxes only if it has a score between the two strips of tape
Let $a < b$ be two possible cuts, used on both axes. An idea with scores $(i, e)$ stays in the same box with both cuts if, and only if, neither $i$ nor $e$ lies in the interval $(a, b]$.
:::

::: demonstracao
With cut $c$, a score $x$ is high when $x > c$. If $x \le a$, then $x \le b$, and it is low with both cuts. If $x > b$, then $x > a$, and it is high with both. If $a < x \le b$, it is high with $a$ and low with $b$: it changes. The box is the pair (impact high or low, effort high or low). It stays the same when both parts stay the same, that is, when neither score lies in $(a, b]$.
:::

At the museum, $a = 2.5$ and $b = 3.5$. The interval contains only the 3. The guide has an effort of 3 and the shop has an impact of 3: both change, and the other three do not. The sum works as a **filter**: before the meeting, mark the notes with a score in the interval the team considers debatable. Only those need a conversation because of the line.

And if the scores are guesses that may be out by a point, up or down? The interval grows. A 4 that could be a 3 and a 2 that could be a 3 are in doubt too. At the museum, only the archive, with 5 and 5, resists on both axes. The sign resists on one. With an error of one point, four of the five notes come under discussion.

### How far to trust a box
We can put a number on that doubt. Suppose the score given is the "true" score plus a bell-shaped error, with a standard deviation of 0.8 points. The value 0.8 is an assumption of the lesson: it means that almost eight in ten scores fall less than a point away from the one the person would give after calm thought. The chance that the note is on the right side of a strip of tape at 3.5 is:

| Score on the axis | Chance of being on the right side |
|---|---|
| 5 | 97% |
| 4 | 73% |
| 3 | 73% |
| 2 | 97% |
| 1 | more than 99% |

A note has to be right on **both** axes. With scores of 4 and 3, the chance falls to $0.73 \times 0.73 \approx 0.54$. Almost half of the time, the note would be in the wrong box. The voice guide is exactly this case. With scores of 5 and 1, it is above 96%.

The sum assumes independent errors on the two axes, which is not always so: people who love an idea tend to inflate its impact **and** shrink its effort. In that case, the error always pushes the note into the same corner, the one for quick wins.

## What is left without the ruler: who dominates whom
A score from 1 to 5 gives an order. It does not say that the distance from 1 to 2 is the same as from 4 to 5. The first pass refused the sum "4 minus 3". The next question is still missing: which comparisons remain standing?

::: definicao Dominance
Idea A **dominates** idea B when it helps at least as much as B, weighs no more than B, and is strictly better on at least one of the two axes.
:::

::: teorema Only dominance survives any change of ruler
If A dominates B, then A still dominates B after any change of numbers that keeps the order of the scores on each axis. If neither dominates the other and they do not have equal scores, there are changes of numbers that keep the order and make "impact minus effort" prefer A, and others that make it prefer B.
:::

::: demonstracao
The first part follows from the definition: changes that keep the order keep "greater", "smaller" and "equal" on each axis, and dominance uses only those words.

For the second, suppose, without loss of generality, that A helps more and weighs more: $i_A > i_B$ and $e_A > e_B$. Choose new numbers in which the distance in impact between the two is 10 and the distance in effort is 1. A's "impact minus effort" exceeds B's by $10 - 1 = 9$. Now choose 1 for impact and 10 for effort: B exceeds A by 9. Both choices keep the order on each axis.
:::

The same proof holds for division, with multiplicative distances. Apply it to the museum. Queue tickets (4, 2) dominate the guide (4, 3), because they help equally and weigh less. The guide dominates the shop (3, 4). The sign and the archive dominate nobody and are not dominated. This is all that the scores prove:

$$ \text{tickets} \succ \text{guide} \succ \text{shop} \qquad \text{sign and archive: no comparison} $$

A list with five positions asserts ten comparisons between pairs. Here, three are facts about the scores, counting tickets and shop. The other seven would come from the ruler.

```svg alt="Five points on a plane of impact and effort. Arrows link tickets to guide and guide to shop. Sign and archive stand alone, each with a question mark" legenda="Each arrow leaves the note that helps more, or equally, and weighs less. They are the only comparisons the scores support. The sign and the archive neither lose nor win: choosing between them and the others is a conversation, not a sum."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><path d="M36 20V260H388" fill="none" stroke="#64748b" stroke-width="2"/><text x="212" y="284" font-size="15" text-anchor="middle" fill="#a9b7c6">effort: light on the left</text><text x="46" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">impact</text><path d="M148 92H180" stroke="#facc15" stroke-width="3"/><path d="M189 92l-12 -6v12z" fill="#facc15"/><path d="M217 101L254 125" stroke="#facc15" stroke-width="3"/><path d="M262 131l-14 -3l7 -10z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M148 92H204L262 131"/></circle><circle cx="132" cy="92" r="13" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="132" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">tickets</text><circle cx="204" cy="92" r="13" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="214" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">guide</text><circle cx="276" cy="140" r="13" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="276" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">shop</text><circle cx="60" cy="188" r="13" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><text x="66" y="222" font-size="15" text-anchor="middle" fill="#e6edf3">sign</text><text x="60" y="194" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">?</text><circle cx="348" cy="44" r="13" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><text x="342" y="78" font-size="15" text-anchor="middle" fill="#e6edf3">archive</text><text x="348" y="50" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">?</text></svg>
```

## Twenty-five places for every idea in the world
There is another limit that the wall hides: it has few places. Two scores from 1 to 5 form 25 positions. When two ideas land on the same one, the drawing says they are equal.

This happens early. If ideas were scattered at random over the 25 positions, the chance of at least one tie would be that of the birthday problem:

$$ 1 - \prod_{k=0}^{n-1}\left(1 - \frac{k}{25}\right) $$

| Ideas on the wall | A tie, using all 25 positions | A tie, using only the 9 in the middle |
|---|---|---|
| 5 | 35% | 74% |
| 8 | 71% | 99% |
| 12 | 96% | certain |

The last column is the more realistic one, because people avoid the extremes. A wall with twelve notes and scores from 2 to 4 has more notes than places. A tie is not a defect of the workshop. It is arithmetic. And a tie on the wall does not mean that the ideas are worth the same: it means that the ruler has run out.

So "the matrix put both in the same box" is never a reason to treat them alike. It is a request for another question.

## Light first, best yield or best set
The matrix's third job remains, the order of execution. "Start with the quick wins" is a rule for choosing, and rules for choosing can be tested. The program below uses a version of the museum with effort in weeks and impact in thousands of extra visits a year. The numbers are invented. There are 15 weeks, and the guide works only once the archive is ready.

```python rodar
from itertools import combinations

IDEAS = {
    "sign": (1, 2),
    "tickets": (2, 8),
    "leaflet": (1, 1),
    "benches": (3, 4),
    "guide": (4, 9),
    "archive": (9, 14),
}
NEEDS = {"guide": "archive"}
WEEKS = 15


def total(group):
    return (sum(IDEAS[i][0] for i in group), sum(IDEAS[i][1] for i in group))


def allowed(group):
    return all(NEEDS.get(i, i) in group for i in group)


def in_queue(order):
    group = []
    for i in sorted(IDEAS, key=order):
        new = [*group, i]
        if total(new)[0] <= WEEKS and allowed(new):
            group = new
    return group


def best():
    every = (g for n in range(7) for g in combinations(IDEAS, n))
    good = [g for g in every if total(g)[0] <= WEEKS and allowed(g)]
    return max(good, key=lambda g: total(g)[1])


plans = {
    "light first": in_queue(lambda i: IDEAS[i][0]),
    "by yield": in_queue(lambda i: -IDEAS[i][1] / IDEAS[i][0]),
    "as a set": best(),
}
for name, g in plans.items():
    print(f"{name}: {total(g)} {', '.join(g)}")
```

The three rules spend time differently and deliver different things.

- **Light first** does four small ideas in 7 weeks and stops, because the archive, at 9, does not fit into the 8 that are left. It delivers 15,000 visits and the feeling of having done a lot.
- **By yield** uses the 15 weeks and delivers 28,000. It never sees the guide, because the guide is blocked when its turn comes.
- **As a set** looks at the possible combinations and finds 31,000, with three ideas.

The result depends on the numbers, and other numbers would give another winner. The lesson is in the mechanism. The light ideas took up the weeks that the heavy one needed to have together. The matrix does not show that, because the size of the team appears on neither axis.

The yield rule has at least one known guarantee, born of studies on how to fill a rucksack with what is worth most. It is a classic result in optimisation. The proof fits in one paragraph.

::: teorema Yield with one precaution guarantees half of what is possible
With no dependencies, and with each idea fitting on its own into the time available, do this: take the ideas in order of yield until the first that does not fit. Compare the total obtained with the value of that first misfit, on its own. Keep the better of the two. The result is worth at least half of the best possible set.
:::

::: demonstracao
If you were allowed to do a piece of an idea, the best plan would be to follow the order of yield and fill the remaining time with a fraction of the first that did not fit. That plan is worth at most $G + v$, where $G$ is the total of those that fitted and $v$ the full value of the one that did not. Allowing pieces can only help, so the best real set is worth at most $G + v$. The larger of $G$ and $v$ is at least half of the sum $G + v$.
:::

"Light first" has no guarantee at all. A one-week idea worth 1 can take the place of a fifteen-week idea worth a thousand.

::: experimento Break the program
Change the effort of the archive from 9 to 8 weeks and run it. Then remove the guide's dependency. In each case, say beforehand which of the three rules will change its answer. The question this exercise trains is: what on this list makes sense only together?
:::

# linhas
## Five numbers that look like a ruler and are drawers
Go back to the museum's effort scores. The sign has 1 and the archive has 5. How much more does the archive weigh? The temptation is to answer five times. The answer depends on what the team put into each drawer.

| Score | If the scale grows evenly | If the scale grows by multiplication |
|---|---|---|
| 1 | up to 2 weeks | up to 1 day |
| 2 | 2 to 4 weeks | up to 1 week |
| 3 | 4 to 6 weeks | up to 1 month |
| 4 | 6 to 8 weeks | up to 1 quarter |
| 5 | more than 8 weeks | more than 1 quarter |

In the second column, an effort of 5 may be four times a 1. In the third, it may be a hundred times. Both scales use the same numbers, and the distance on the wall is the same. Anyone looking sees "a little further to the right".

Holly Sutherland and colleagues tested this detail in risk matrices, with 2,699 people in two randomised experiments. When the underlying scale grows by multiplication, writing 1, 5, 25, 125 and 625 in place of 1, 2, 3, 4 and 5 considerably improved people's ability to compare two risks. It was the largest effect in the study. Changing the shape of the cells helped little. And the matrix was not always better than a short text with the same information [@sutherland2021].

The recommendation for the wall is cheap: **write the unit on the tape**. Instead of "effort 4", "up to a quarter".

## The last drawer has no bottom
The Hamburg team used an effort scale from 1 to 5, in which 1 to 4 were days and 5 was "more than five days". For months, it worked. In the fifth cycle of the study, when they tried to do a sum with the scores, people realised that the 5 held everything from a week to a whole project. One of them said they marked 5 without knowing how long it would take. The group abandoned the drawer and began to write days [@wiese2025, p. 7, 22].

The story shows things in the right order. The coarse scale was good for starting. The defect appeared when somebody wanted to **use** the number for something beyond separating piles. It is a good test for your wall: as long as it is there for conversation, 1 to 5 is fine. On the day someone opens a spreadsheet to do sums, change the scale first.

In the risk matrix, the defect has a name, **range compression**: very different things receive the same score. Louis Anthony Cox showed that typical matrices can compare without error only a small share of randomly chosen pairs of hazards, under 10% in one of the examples, and that they can give a higher rating to what is smaller [@cox2008]. Nijs Jan Duijm, at the Technical University of Denmark, adds that, when the aim is to prioritise, ties almost always remain inside the same cell [@duijm2015, p. 2]. He does not propose throwing the matrix away. He proposes defining the categories well and, for comparing, using a chart with continuous axes.

## Cutting in two costs more than it seems
Statistics has long studied the habit of turning a measure into "high" and "low". Robert MacCallum and colleagues reviewed the practice in psychology and concluded that it is rarely justified [@maccallum2002, p. 20]. They also worked out the price. With bell-shaped data, cutting a measure right at the mean brings the share of variation it explained down to 64% of what it was. Cutting far from the mean costs even more [@maccallum2002, p. 24-25]. The matrix makes this cut twice, once on each axis. The reason fits in one sentence: two neighbours separated by the line begin to look like opposites, and two distant items on the same side begin to look the same.

::: exemplo Four notes and two injustices
Suppose the real effort, in weeks, is 3 for the guide, 5 for the shop, 6 for the interactive sign and 40 for the archive. The tape goes at 5.5. The shop, with 5, becomes "light". The interactive sign, with 6, becomes "heavy". They differ by one week and receive opposite orders. The interactive sign and the archive receive the **same** order, "plan with care", and one weighs almost seven times the other.
:::

If your team already has the number in weeks, do not turn it into high and low. Put the note at the position of its number and let the space speak.

## The workshop in 40 minutes, with the reason for each step
The order below is the lesson's own proposal. It uses the matrix for the only job in which we trust it.

1. **Write the sentence for each axis (5 min).** With a unit. "Impact is the number of visitors who get something done that they cannot get done today." If the group cannot reach a sentence, stop: you have a problem with the objective.
2. **Each person gives both scores alone, in writing (8 min).** Every idea, without talking.
3. **Show everything at the same time (2 min).** In a table, with or without names, according to how much trust there is in the group.
4. **Sort by the distance between the highest and the lowest score (3 min).** From 0 to 1, move on. From 2 upwards, talk.
5. **Talk about the divergences, and only about them (15 min).** The question is "what did you imagine?", never "why so high?".
6. **Ask what each note pulls in (4 min).** "What has to exist first? What does this free?" Draw the arrow.
7. **Write three lists (3 min):** starts now, needs a piece of information (which, from whom, by when), we will not do it (who to tell).

The tape appears in none of the steps. If the group misses it, use it at the end, as a summary for those who were not there, and with the table of scores beside it.

## Why silence comes before the conversation
Steps 2 and 3 look like a formality. They are the part with the most research behind it.

A decision group exists to bring together what each person knows. Psychology has long studied why that fails, with an arrangement called the **hidden profile**. Each participant receives a different piece of the information, and the best choice appears only when the pieces are joined. Li Lu, Connie Yuan and Poppy McLeod brought together 65 studies, with 3,189 groups. The groups mentioned what everyone already knew far more than what only one person knew, a difference of two standard deviations. And they were eight times less likely to find the solution than groups in which everyone received everything [@lu2011].

Translate this to the museum. Everyone knows that the shop "would sell things". Only Bia knows that people ask for the book. Only Téo knows about the tax. In an open conversation, the common sentence comes back three times, and the two that matter may never be said. Secret scores do not solve this on their own. They **warn** you: a 2 and a 5 on the same row are the sign that somebody is holding a piece.

The experiments use groups assembled for the study, with a right answer. In a company there is no answer key, and people sometimes keep quiet on purpose. The sign given by divergence is still valid in both cases. The remedy changes: in the second, the question has to come from someone who will not punish the answer.

```svg alt="Two stacks of blocks. On the left, three equal blocks of common information. On the right, two different blocks, each held by one person, with a dashed arrow to the table" legenda="The grey blocks are what everyone already knows: they reach the table on their own. The coloured ones are held by one person each. The distance between the scores warns that there is a coloured block off the table."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="96" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">everyone knows</text><text x="304" y="28" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">one person knows</text><rect x="22" y="44" width="148" height="32" rx="6" fill="#263342" stroke="#a9b7c6" stroke-width="2"/><text x="96" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">a shop sells</text><rect x="22" y="84" width="148" height="32" rx="6" fill="#263342" stroke="#a9b7c6" stroke-width="2"/><text x="96" y="105" font-size="15" text-anchor="middle" fill="#e6edf3">people come in</text><rect x="22" y="124" width="148" height="32" rx="6" fill="#263342" stroke="#a9b7c6" stroke-width="2"/><text x="96" y="145" font-size="15" text-anchor="middle" fill="#e6edf3">it takes work</text><rect x="222" y="44" width="166" height="46" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="305" y="63" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">Bia</text><text x="305" y="82" font-size="15" text-anchor="middle" fill="#e6edf3">they ask for the book</text><rect x="222" y="102" width="166" height="46" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="305" y="121" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Téo</text><text x="305" y="140" font-size="15" text-anchor="middle" fill="#e6edf3">tax is due</text><path d="M96 162V206" stroke="#a9b7c6" stroke-width="4"/><path d="M96 218l-8 -14h16z" fill="#a9b7c6"/><path d="M305 156V206" stroke="#facc15" stroke-width="3" stroke-dasharray="6 6"/><path d="M305 218l-8 -14h16z" fill="none" stroke="#facc15" stroke-width="2"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M96 162V210"/></circle><rect x="22" y="222" width="366" height="40" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="205" y="248" font-size="16" text-anchor="middle" fill="#e6edf3">the table where we decide</text></svg>
```

## How much divergence deserves ten minutes
The first pass used the rule "a distance of 2 or more". Where does that number come from? From the scale. In scores from 1 to 5, the greatest distance is 4, and 2 is half of it: two people on different sides of any reasonable tape. It is a convention, and its defects are worth knowing.

- **It grows with the group.** The more people score, the greater the chance that somebody stands out. With four people, a distance of 2 is a signal. With twenty, it is almost certain on every note. In a large group, look for **two blocks**, not for the distance between the extremes.
- **It does not see mistaken agreement.** Four scores of 2 for the data export may mean that nobody knows. Low agreement is an invitation; high agreement is not a certificate.
- **It does not tell disagreement from ignorance.** Ask those who do not know to write "I do not know" in place of a 3. It is the most direct way of emptying the middle of the scale.

| What the table shows | What it usually is | What to do |
|---|---|---|
| 2, 2, 2, 2 | Agreement, or shared ignorance | Ask who has done something similar |
| 3, 3, 3, 3 | Almost always "it depends" | Ask on what |
| 2, 2, 5, 5 | Two ideas with the same name | Split the note in two |
| 2, 2, 2, 5 | One person knows something | Hear the person with the 5 first |
| 1, 3, 4, 5 | The axis has more than one meaning | Go back to step 1 |

The row with a single 5 is the most valuable and the most wasted. Custom says to hear the majority. A minority of one is where the missing information tends to be.

## An impact score joins two questions
"Impact 4" may be a little help for many people or a lot of help for a few. In the drawing, both sit in the same place. In life, they are different decisions.

| Museum idea | How many people | How much changes for each | Impact score that usually comes out |
|---|---|---|---|
| Queue tickets | Everyone on Saturdays | Twenty minutes less on their feet | 4 |
| Voice guide | A few blind visitors, many curious ones | Visiting alone for the first time, or a treat | 4, for two reasons |
| New sign | Everyone | Almost nothing | 2 |
| Ramp in room three | A few | Getting in or not getting in | From 2 to 5, depending on who scores |

The last row matters most. When a small group gains a great deal, the score divides the room, and the average pulls it down. Nobody acted in bad faith: half of the group answered "how many?" and the other half answered "how much?".

The solution is to separate the two columns before scoring. Two short questions, answered in words: "who feels it?" and "what changes for that person?". When the second answer is "they become able to get in", the idea leaves the wall. It is treated as a right, not as a score, along the path in [aula:metodosprio].

## Ten minutes well spent: a script for the conversation
Step 5 of the workshop is where the matrix pays for itself. It is also where meetings come off the rails. A script for each note with a divergence:

1. **Whoever gave the different score speaks first, for a minute.** The question: "what did you imagine this is?".
2. **Someone from the other side answers the same question.** Nobody comments on anybody's score yet.
3. **The group looks for the difference.** It is nearly always one of four: scope ("I thought only of the book"), fact ("there is a tax"), unit ("I counted the wait") or person ("I thought of whoever will serve people").
4. **Decide what to do with it.** Different scope: split the note. Fact: write it down and check it. Unit: go back to the sentence for the axis. Person: call the person.
5. **A new score, in secret, for that note only.** If the distance is still large, write "we do not know" and what would settle it.

Notice what was left out: persuading. The aim is not for everyone to give the same score. A group that reaches a 3 out of tiredness has lost the information that the 2 and the 5 were carrying.

## Write down how the impact would be proved
If we predict impact badly, the score needs a companion: the sentence that would tell us, afterwards, whether we were right. Ask those who gave a 4 or a 5:

- **What changes?** "The queue moves faster" becomes "the time between arriving and getting in".
- **By how much?** "From 25 to under 15 minutes on Saturdays."
- **When will we know?** "Four Saturdays later."
- **What would make us stop?** "If in four Saturdays it has not gone below 22."

The numbers are invented. The effect of the question is often immediate: some 5s come down by themselves, because people realise they do not know what they would measure. And the wall gains a memory. Six months later, you can open the sheet and count how many 5s came true. It is the only way we know for a team to find out what its own guesses are worth. If your rate is near a third, you are in good company.

## The average hides, and so does the sum
Averaging the group's scores looks democratic. The four scores for the shop, 2, 5, 4 and 2, give 3.25: exactly the middle of the wall, the place nobody voted for. A team that sees only the average concludes that the shop is "so-so". What exists is two shops.

The same thing happens when the two scores become one. In a general hospital in Sobral, in the Brazilian state of Ceará, Sabrina Becker used a prioritisation matrix to choose which quality problem to tackle. The group had seven professionals from different fields. The process began well, with a technique in which each person generates ideas alone before speaking. Then each problem received scores of up to 5 on four questions, and the scores were added up: does it affect many people? is it serious? does it depend on internal effort? is it cheap to solve? Medication error scored 20 out of 20 and was chosen [@becker2021, p. 6, 9].

Notice what the sum allows. The first two questions are about impact; the last two are about ease. A serious and expensive problem can lose to a mild and cheap one. There was no conflict there, because the winner took the maximum on everything: it **dominated** all the others. It is the case in which the sum does no harm, and also the case in which it was not needed.

## The wall also chooses who takes part
Coloured notes on a wall look like the most open format there is. Think of who cannot reach it.

A blind person cannot read the wall, and the position of a note has no text. Anyone taking part by video sees a blur. Those who read slowly, or are learning the language, fall behind as the notes move. Those who do not feel comfortable standing up in front of their managers let others do the moving. At a wall, whoever holds the pen rules more than it seems.

The repair improves the workshop for everyone. Send the list beforehand, as text. Collect scores in an ordinary table, which screen readers can read, with one row per idea and one column for each score. Read each idea and each divergence aloud. Leave the drawing for the end, as an illustration of the table, with the scores written beside it. Nothing that research has shown to be useful, the silence, the divergence, the question, depends on the wall.

## Between the wall and the decision there is a person
The workshop ends, and somebody asks: "so, have we decided?". If nobody can answer, the wall will decide by default, and the decision will be "whatever was in the top left corner".

Say at the start which of these three contracts applies to the meeting.

1. **The group advises, and one person decides.** It is the most common. It requires that person to come back with the decision and the reason, above all when it goes against the wall.
2. **The group decides, within a limit.** "Up to three weeks of work, you settle it." It works well for the light notes.
3. **The group only gathers information.** Honest, and rarely said. It avoids the frustration of those who thought they were voting.

What spoils the next workshop is not deciding against the group. It is deciding against it in silence. The person who alone gave a 5 needs to know that they were heard, even if the answer is no. Who decides what, and how to record it, is in [aula:quemdecide].

## A sheet that leaves the workshop
The wall is taken down the same afternoon. What remains is a sheet. The case is fictional.

| Field | Filled in |
|---|---|
| Vertical axis | Impact: visitors a month who get something done that they cannot get done today |
| Horizontal axis | Effort: weeks of work for whoever does it, not counting the wait |
| Who scored | Nádia, Téo, Bia, Ivo. **Missing:** the cleaning team, who look after the queue |
| No conversation needed | Queue tickets (effort from 1 to 2): starts on Monday, with Bia |
| Discussed and split | Shop: "one book at reception" (3 weeks) and "full shop" (not now) |
| Information missing | Archive: how much material needs digitising? Ivo counts by Friday |
| Arrows | The guide waits for 200 recordings from the archive, not for the whole archive |
| We will not do | New sign. Tell whoever suggested it, with the reason |
| Who carries it | Queue tickets add 10 minutes a day to reception; Bia accepted until May |

The rows "missing" and "who carries it" do not come from the matrix. They come from Téo's question.

# quebre
## A thousand people, one matrix and the worst project
There is an experiment that everyone who uses named boxes ought to know. Scott Armstrong and Roderick Brodie ran it between 1985 and 1990, with 1,015 students and practitioners on management courses, in six countries [@armstrong1994, p. 5-6].

The task was to choose between two investments. The company's objective, said the text, was to maximise profit. One project doubled the money in ten years. The other lost half of it. The numbers were on the page. The detail: in the Boston Consulting Group matrix, the good project fell into the "dog" box, and the bad one into the "star" box.

| What the person received | Chose the project that lost money |
|---|---|
| Only the description | 44.7% |
| The description and a page on present value | 37.1% |
| The description and a page on the matrix | 63.5% |

```svg alt="Three bars: 44.7% with no help, 37.1% with the page on present value, 63.5% with the page on the matrix" legenda="Each bar shows how many people in every 100 chose the project that lost money. A longer bar is worse. The page on the matrix increased a mistake that already existed."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="16" y="32" font-size="16" text-anchor="start" fill="#e6edf3">Description only</text><rect x="16" y="40" width="223.5" height="24" rx="4" fill="#a9b7c6"/><text x="247.5" y="58" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">44.7%</text><text x="16" y="94" font-size="16" text-anchor="start" fill="#e6edf3">With present value</text><rect x="16" y="102" width="185.5" height="24" rx="4" fill="#34d399"/><text x="209.5" y="120" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">37.1%</text><text x="16" y="156" font-size="16" text-anchor="start" fill="#e6edf3">With the matrix</text><rect x="16" y="164" width="317.5" height="24" rx="4" fill="#fb8b8b"/><text x="341.5" y="182" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">63.5%</text><text x="200" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Chose the project that lost money</text></svg>
```

Among the people who **used** the matrix in their analysis, 86.8% chose the bad project. Among those who worked out the profit, 15.3% did [@armstrong1994, p. 6-7].

Why does a drawing beat a number on the same page? The authors' interpretation: the matrix lends respectability to an intuition that is already there, that of backing whoever is winning [@armstrong1994, p. 8]. And the names help. Nobody wants to work on the dog.

::: limite Read the experiment against itself
The case was built for the matrix to be wrong, and the authors say so: the design did not allow it to help. They report that they tried to create a situation in which the matrix would lead to the better decision, and that not even colleagues they challenged could do it [@armstrong1994, p. 4]. Most answers came from New Zealand and the United States, in classrooms, in under half an hour. The 44.7% in the group that received nothing show that the problem does not begin with the matrix.

The journal published a critical reply in the same issue, which we could not open, and the authors' rejoinder. The experiment proves that a matrix **can** get in the way when the numbers say something else. It does not measure how often that happens in companies.
:::

The transfer to impact and effort is ours, and the parallel is direct. "Quick win" is the star. "Thankless task" is the dog. When there is a real number beside the box, a sale, a penalty, a measured wait, read the number first and the box afterwards. If you can, give the boxes names that describe instead of praising: "light, helps a lot" in place of "quick win".

## The price of always starting with the light one
"Pick the low-hanging fruit first" is the matrix's most repeated advice. Three studies of real work call for care.

**In the emergency department.** The study by KC and colleagues used six years of data from an American hospital. With more patients waiting, the choice leaned towards the easier cases. In the short term it looked good: more discharges per shift. When the authors took complexity into account, those who did this most got through **less** work overall and learned less over time [@kc2020]. An earlier version of the paper, with two years of data, estimated the productivity difference at 5.6% [@kc2017, p. 19].

**In radiology.** Maria Ibanez and colleagues analysed 2.4 million readings. Each professional received an ordered queue and could change it. The most common changes were grouping similar scans and putting the shortest ones first. Both reduced productivity, and the second was the worse [@ibanez2018]. Choosing is also work: looking for the next light item spends the time it was meant to save.

**In code.** Among the charts on its dashboard, the Hamburg team got a matrix of effort and priority with a green area marked "low-hanging fruits". It was one of the drawings they actually used [@wiese2025, p. 15]. The study does not say whether that was good or bad for the system. It says that this is what people want to see.

::: debate Quick wins: remedy or habit?
**For.** A new team needs to show that it delivers. A small win buys trust, teaches the way to the people who use the thing and brings information early. If the ideas are independent and all of them will be done, starting with the short ones reduces the average wait: that can be proved, and [aula:wsjf] shows the sum.

**Against.** The list is never fixed. New light items arrive every week and go ahead again. The heavy one, which would solve the cause of the light ones, waits for ever. That is what this lesson's program showed with 15 weeks, and what the hospital showed with six years.

**A possible agreement.** Divide capacity before you look at the wall: one part for the light ones, another protected for one heavy item at a time. The proportion is a decision for whoever leads, and the protected part is not negotiated in the heat of the week. And count how long each heavy item has been waiting.
:::

One of the bank executives heard in a dissertation at PUC-Rio describes the pressure from the inside. Between a large project that yields results in three or four years and a smaller one that yields results soon, the choice ends up on the smaller one, because what the bank expects is a result now [@paoliello2017, p. 160]. The matrix did not create that pressure. It supplies a pretty drawing for obeying it.

## Whoever scored will not carry the note
The effort axis has an owner, and the owner is almost never fully present in the workshop. At the museum, the one who records the guide is Téo. The ones who will serve the new queue are at reception. The people who clean the hall when there are more visitors were not invited.

The mistake is not only one of calculation. When somebody's effort enters the sum through another person's score, the drawing transfers work in silence. Three common forms:

- **Effort that moves house.** "Light for technology" because registration stays manual at the front desk.
- **Effort that never ends.** The score counts the building and forgets the upkeep. A dashboard takes a week to make and an hour a week, for ever.
- **Effort nobody calls work.** Explaining, calming, correcting records, translating the error message.

The remedy fits in one column: beside the score, the name of whoever will do it and the name of whoever will maintain it. If one of them did not score, the note is not ready.

The German team shows a neighbouring kind of care. Among the charts imagined for the dashboard was one that pointed to the technical debt that only **one** person would know how to repay. It would be useful to management. It was left out, because the company's works council considers it critical to expose the performance of a single person [@wiese2025, p. 15]. A wall with names and scores is also data about people. Agree beforehand who sees it, how long it stays up and what it will not be used for.

## When the box begins to rule what it describes
Pollock and Williams followed the market analysis firm's quadrant inside those who buy and those who sell. One vendor answered a questionnaire of about 50 pages in order to be assessed [@pollock2009, p. 24]. Another, after receiving a poor position, wrote to the client that it needed to move "north" on one axis and "east" on the other [@pollock2009, p. 30]. The map stopped describing the ground. The ground began to move to fit the map.

The scale is different, and the mechanism appears in any company. If quick wins get the people, everyone learns to present quick wins. The effort shrinks in the score, not in the work. A large idea arrives sliced into three light notes, without saying that the second and the third are compulsory. This is not dishonesty: it is people responding to the rule they were given. [aula:goodhart] deals with the general case.

Two signs that the wall is ruling: effort scores fall from one workshop to the next although nothing has changed; and notes called "phase 1" appear without anyone mentioning phase 2.

## The arrow the wall does not have
The first pass showed the guide stuck, waiting for the archive. Is that rare? Pär Carlshamre and colleagues examined five sets of 20 important requirements, from five products at five companies. Only a few were independent. And the links were concentrated: about 20% of the items accounted for 75% of them [@carlshamre2001].

Even so, dependency carries little weight at the moment of choosing. In the project with 11,110 features analysed by Svensson and Torkar, it had an effect on the decision, and a small one. The authors were surprised, because the literature treats it as essential [@svensson2021, p. 15]. The arrows exist, and teams do not look at them.

The concentration is good news. You do not need to draw every arrow. Look for the few notes from which many arrows leave. Ask "what does this free?" of every note on the heavy side. A foundation often turns up there that looked expensive on its own and holds up half the wall.

Then ask whether it has to come **whole**. The voice guide does not need the online archive. It needs 200 recordings. A slice of the heavy item, done first, frees the light one and teaches you what the rest costs. It is the way out the matrix does not suggest, because there each note is a point, and a point cannot be divided.

## Slicing makes each note light and the whole heavier
Splitting a heavy note is good advice, with a price the wall does not charge. Suppose the archive takes 9 weeks whole. In three slices, it may take 4, 3 and 4: that makes 11, because each slice has a start, a release and corrections of its own. The numbers are invented.

It is worth it when the first slice delivers something to somebody, or answers a doubt that would change the rest. It is not worth it when the three are useful only together. In that case, the effort is still 11, and the wall shows three light notes.

One rule protects you: every slice goes up on the wall with two sentences. "If we stop here, what is left?" and "what is missing for the rest, and how much does it weigh?". If the answer to the first is "nothing", it is not a slice. It is an instalment.

## Two walls do not make a larger wall
The board asks for the matrices of four departments and joins everything in a single drawing. This is the step at which the tool stops being innocent.

The scores were given by comparison with the other notes on **that** wall. The events department's effort of 5 is a travelling exhibition. Technology's 5 is a system replacement. Conservation's impact of 2 stops an eighteenth-century painting from going mouldy. Each score is right at home and loses its meaning on the journey.

Worse: those who learn first that the walls will be merged adjust their scores beforehand. The department that describes everything as light and valuable gets the team. The one that describes with care waits.

If a comparison between departments is necessary, make it with what can be compared: weeks of work, people served, money, legal deadline. Or bring together one person from each department and repeat the workshop with few ideas, the top two from each, explained aloud. Each team's wall remains its own.

## Risk stays outside the drawing
Two notes in the same place can have different futures. Queue tickets, with an effort of 2, have been done at three other museums. A children's game, also with an effort of 2, has never been done by anyone there. The second may take two weeks or two months. The wall does not show it.

One repair: instead of a point, draw a **stroke** from the best to the worst estimate. The notes become lines of different lengths, and the conversation changes. A short stroke on the light side is a good start. A long stroke, anywhere, calls for a small trial before any promise. How to estimate the ends of the stroke is in [aula:faixa].

## Two Brazilian uses, and what cannot be concluded from them
Hudson Facuri used the effort and impact matrix at a telecommunications company in the Equatorial group, to reorganise the flow of information in one department. The group worked on an electronic board and filled in the matrix **twice**: first with the causes of the problem, then with the solutions [@facuri2024, p. 27]. Separating the two rounds is a good idea that can be copied at no cost. Many workshops mix cause, symptom and repair on the same wall, and the light "repair" beats the heavy "cause".

The hospital in Sobral, from the previous part, is the second use. Both works report improvement after the intervention. Neither allows you to say that the **matrix** caused it: there is no comparison group, and several other things changed at the same time. The hospital dissertation is a before-and-after study, without a control, and the pandemic arrived in the middle of it [@becker2021, p. 6].

The sentence holds for all the literature we read. In this search, we did not find a study that compared teams with and without an impact and effort matrix and measured what they delivered. The recommendation to use it for conversation rests on what is known about **groups**. The one not to use it for calculation rests on what is known about **similar matrices**. Both are inferences, with a good basis, and they deserve a direct test.

## The feeling of having helped is not proof
People leave a workshop with a full wall feeling that they have made progress. The feeling is real, and not very reliable.

Armstrong and Brodie asked 175 MBA students whether the investment matrix would lead to better decisions in certain circumstances. Two thirds said yes. Asked about the evidence, most cited the book or the person who taught the class. Nobody pointed to a study [@armstrong1994, p. 2]. Philip Thomas, Reidar Bratvold and Eric Bickel read 30 oil and gas papers that presented risk matrices as good practice. None discussed alternatives or defects. The three observe that the matrix looks intuitive, straightforward to explain and even rigorous, and that it developed far from research on decisions [@thomas2014].

That includes this lesson. The 40-minute workshop will feel productive. What would show that it was: an idea split in two, a fact nobody knew, a "we will not do this" with a reason. If the sheet leaves without any of the three, the meeting decorated a wall.

## When to leave the wall blank
- **The list has four items.** Talk.
- **There is a legal deadline or a risk to somebody.** That does not go on an axis. The order is in [aula:metodosprio].
- **All the scores will come from the same person.** They can think alone, with paper and coffee. The workshop would be theatre.
- **The decision has already been made.** Using the wall so that the group "arrives" at it spends the trust the next workshop will need.
- **There are good numbers.** With effort in weeks and impact measured, do the sum with them and put the drawers away.

# agora
## Exercises, from the tape to the proof

::: exercicio 1. Who switches boxes?
A school scored (impact, effort) six ideas: garden (3, 2), wi-fi (5, 4), mural (2, 2), open library (4, 3), newspaper (3, 3), covered court (4, 5). The possible cuts are 2.5 and 3.5. (a) Which switch boxes when the cut changes? (b) If scores may be out by a point, which stay firm? (c) What would you do with the newspaper?
:::

::: solucao
(a) Those with a 3 switch: garden, open library and newspaper. (b) A firm score is one that does not reach 3 with an error of one point: only 1 and 5. No idea has two firm scores. The wi-fi and the court are firm on one axis. (c) The newspaper has 3 and 3, the "it depends" score on both axes. Before discussing it, ask what each person imagined: printed or online, once or every week.
:::

::: exercicio 2. What the scores prove
With the same six ideas, list every dominance relation. How many of the 15 comparisons between pairs do the scores support?
:::

::: solucao
A dominates B if it helps at least equally and weighs at most equally, with one strict advantage.

- Garden (3, 2) dominates mural (2, 2) and newspaper (3, 3).
- Library (4, 3) dominates newspaper (3, 3) and court (4, 5).
- Wi-fi (5, 4) dominates court (4, 5).

That is 5 out of 15. Library against garden is a trade: it helps more and weighs more. Mural against newspaper too: it weighs less and helps less. The other ten comparisons call for a decision, and no formula applied to these scores can make it for you.
:::

::: exercicio 3. The scale fools the formula
Company X ranks by "impact minus effort". Show, with the ideas wi-fi (5, 4) and mural (2, 2), that two people with the same opinions and different rulers reach opposite orders. Do the same for "impact divided by effort".
:::

::: solucao
With 1 to 5, wi-fi scores $5 - 4 = 1$ and mural scores $2 - 2 = 0$. Wi-fi wins. Replace only the effort numbers, keeping the order, with 1, 2, 4, 8 and 16: an effort of 4 becomes 8 and the 2 stays 2. Now wi-fi scores $5 - 8 = -3$ and mural 0. The mural wins.

In the division, with 1 to 5, wi-fi scores $5/4 = 1.25$ and mural 1. With the new effort, wi-fi scores $5/8 = 0.625$ and mural stays at 1. The order flips again. No opinion changed. If somebody measures the effort in weeks, the sum begins to make sense, and the discussion moves to the quality of the measurement.
:::

::: exercicio 4. Read the table of scores
Five people scored the effort of replacing the ticketing system: 2, 2, 5, 2, "I do not know". The person with the 5 is new to the team. The manager proposes using the average, 2.75, and moving on. Write what you would say, in three sentences.
:::

::: solucao
"The average joins four scores that tell different stories, and there is also an 'I do not know'. I would like to hear the person with the 5 for a minute: what did you imagine is included? Then I would ask those who gave a 2 to answer the same question."

The new person may have come from a place that made this change. If the question is "why so high?", they will lower the score and keep the story. The "I do not know" deserves thanks spoken aloud, so that it appears again.
:::

::: exercicio 5. A proof
Prove that the rule "do the lightest first until time runs out" can deliver as small a fraction as you like of the best possible result, even without dependencies.
:::

::: solucao
Take $T$ weeks of available time, with $T \ge 2$, and two ideas. The first takes 1 week and is worth 1. The second takes $T$ weeks and is worth $K$. The rule does the first, and $T - 1$ weeks are left, into which the second does not fit. Total: 1. The best is to do only the second: $K$. The fraction is $1/K$. Since $K$ is free, the fraction falls below any positive number you choose.

Compare it with the yield rule with a precaution, from the earlier part, which never falls below half. Both are quick to apply. The difference is that one looks at what the idea is worth, and the other only at how much it weighs.
:::

## A qualifying case: the health department's wall
::: exercicio 6. Six notes, five people, an order already published
The health department of Blue Valley, which is fictional, held a workshop. Five people gave scores from 1 to 5. The team has 12 weeks. The "weeks" column was filled in afterwards, by technology. The numbers are invented.

| Idea | Impact (five scores) | Effort (five scores) | Weeks |
|---|---|---|---|
| A. Message reminding people of their appointment | 4, 4, 5, 4, 4 | 2, 1, 2, 2, 2 | 2 |
| B. Single patient register | 2, 5, 3, 5, 2 | 5, 4, 5, 5, 5 | 9 |
| C. Dashboard for the head of department | 5, 3, 2, 2, 2 | 2, 2, 2, 2, 4 | 2, plus 2 hours a week |
| D. Booking by mobile phone | 5, 4, 5, 2, 4 | 3, 3, 4, 3, 5 | 6, and it needs B |
| E. Replace the poster at reception | 1, 2, 1, 2, 1 | 1, 1, 1, 1, 1 | 0.5 |
| F. Sign language interpreter by video | 2, 5, 2, 2, 2 | 2, 3, 2, 2, 2 | 2 |

The people, in the order of the scores: head of department, manager of a health centre, communications, community health worker, technology. The consultants calculated "average impact minus average effort" and published: A, D, F, C, E, B. The head of department announced that A, D and C start on Monday.

Write the recommendation in up to two pages. Cover these points: (1) what is wrong with the published order; (2) which divergences deserve a conversation, with which question; (3) what to do with the 12 weeks; (4) how to say this to the head of department.
:::

::: solucao A defensible answer, with comments
**(1) The published order.** The averages: A has 4.2 minus 1.8, which is 2.4. D, 4.0 minus 3.6, is 0.4. F, 2.6 minus 2.2, is 0.4. C, 2.8 minus 2.4, is 0.4. E, 1.4 minus 1.0, is 0.4. B, 3.4 minus 4.8, is -1.4. Four ideas **tie** at 0.4, and the published list invented an order among them. Besides, D depends on B. Whoever starts D on Monday stops in the first week. And "impact minus effort" changes with the ruler, as already proved.

**(2) The conversations.** *B, impact 2, 5, 3, 5, 2:* those who work directly with patients gave a 5. The question for the manager and the health worker: "what happens today, on an ordinary day, for lack of this?". *D, impact 2 from the health worker:* "who in your area could not book by mobile phone?". *C, impact 5 from the head and 2 from almost everyone:* "what decision would you take with the dashboard?". *C, effort 4 from technology:* the upkeep, 2 hours a week, which the others did not count. *F, impact 5 from the manager:* she serves deaf patients; the others may never have seen it. Accessible care may be a legal duty; that is a question for the legal team, not a score.

**(3) The 12 weeks.** There is more than one honest plan. *Plan 1:* A (2 weeks) and B (9): 11, with 1 of slack. It prepares D for the next cycle. *Plan 2:* A (2), F (2), E (0.5) and a slice of B, for example only the two largest centres, with 5 weeks estimated by those who will do it: 9.5, with 2.5 of slack. Plan 2 delivers something to people who were outside the sum and tests the most uncertain part. We would choose it, if the slice makes sense to technology. The price: D waits longer.

**(4) The conversation with the head of department.** In private, and before any public correction. "The reminder message can start on Monday, as you announced. Booking by phone needs the register, and starting with it would bring a delay that would show in April. I propose announcing the register as the first stage of booking. On the dashboard, I would like to understand which decision it would support, because a fortnightly spreadsheet might do." The wording preserves what was right in the announcement and exchanges the rest for a reason.

**Another answer also stands up:** keeping the dashboard, if the head of department shows a monthly decision that is made in the dark today. The person who gives the highest score may also be the one who knows.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Sum | Accepts the order | Finds the dependency | Finds the tie, the dependency and the problem with the ruler |
| Divergence | "There is no consensus" | Points to B, C and D | Says who knows what and which question to ask |
| People | Do not appear | Mentions those who are served | Sees F as a possible duty, and the upkeep of C as somebody's work |
| Plan | A list | Fits in 12 weeks | Has a slice, slack, a price and an alternative |
| Conversation | Corrects in public | Explains the mistake | Protects the relationship and changes the decision |

## A research project that fits in a semester
**Question.** Do the matrix's strips of tape, added to the scores, change a group's decisions, compared with the same scores in a table?

**Method.** An experiment with 30 groups of four people, assigned at random to three arms: only the table of scores; the wall without tape; the wall with tape and named boxes. All receive the same case, with eight ideas. Each participant receives a piece of information that the others do not have, as in the hidden profile studies. One of the ideas has a number that contradicts the box it falls into.

**Data.** The ideas chosen; how many of the four exclusive pieces of information were spoken, counted from a recording by two people who do not know the hypothesis; whether the contradictory number was mentioned; the time taken.

**Analysis.** Compare the arms on the count of information and on the choice, with a confidence interval. Register the analysis before data collection.

**Threats to validity.** The case has a known answer, and life does not. Students do not carry the effort they estimate. With ten groups per arm, only a large difference shows: treat it as a pilot. The facilitator needs a fixed script, so as not to help one arm without meaning to.

**Ethics.** Consent to record, deletion of the audio after the count and results returned to the groups.

# lembrar
## What is in dispute today
**Repair the matrix or abandon it.** In risk research, the conversation has two clear sides. Krisper lists 24 problems and concludes that it is better to replace matrices with quantitative methods [@krisper2021, p. 1]. Duijm recognises the defects and proposes using them with well-defined categories and continuous axes [@duijm2015]. Sutherland and colleagues show that a detail of labelling already changes what people understand [@sutherland2021]. The difference between them lies less in the facts than in the audience. A safety engineer can calculate. A workshop with reception and the curators may not be able to. This lesson takes a third way out, which is to use the drawing without the classification.

**The machine that gives the score.** Tools already fill in impact and effort from the description of an idea. A score produced this way has one honest use: to serve as an extra vote, revealed together with the others, to provoke the question "why does it disagree with us?". Used before people's scores, it becomes an anchor, and the study on obsolete requirements suggests that knowing a number does not count does not stop it from pulling [@gren2021, p. 1]. That link is our inference. We did not find the experiment done with machine scores in a workshop.

**Predict or test.** If predictions of impact are so far out, some argue for giving up scores and testing everything. Milkman and colleagues use the error of the predictions as an argument for trying many ideas at once [@milkman2021]. It works when testing is cheap and many people are using the thing. A museum with 200 visitors a day can test a poster. An online archive, no. The question that remains is an old one: what is cheap enough to test, and what has to be decided in the dark?

## Three open questions and how to investigate each
::: aberto Does the matrix help the group to say what each person knows?
**Why it is open:** the meta-analysis shows that groups leave out what only one person knows [@lu2011]. We did not find anyone who tested the matrix as a remedy.
**Method:** the experiment from the previous part, with more groups.
**Data:** the fraction of exclusive information that reached the table.
**Threat:** the silence before the conversation may be the cause of the effect, and not the drawing; hence the arm with only a table.
**What would change the conclusion:** if the table ties with the wall, the wall is a matter of taste, and taste counts too, but not as method.
:::

::: aberto Do a team's scores improve when it checks the old ones?
**Why it is open:** the Hamburg team was told about its tendency towards the middle and stayed there [@wiese2025, p. 21].
**Method:** follow teams for a year, half of them receiving a comparison of score and result every quarter.
**Data:** scores, actual effort in days and a measure of impact agreed beforehand.
**Threat:** ideas that score badly are not done, and their result will never be known; you learn only from those chosen.
**What would change the conclusion:** if checking improves nothing, the score is useful only for the conversation, and can be thrown away at the end of the day.
:::

::: aberto What does preferring the light one cost, in years?
**Why it is open:** the best data we read comes from a hospital, with tasks lasting hours [@kc2020]. Projects last months.
**Method:** reconstruct from work records the order in which items came in and went out, and simulate other orders.
**Data:** arrival, start and finish dates, size and dependencies of each item, for three years or more.
**Threat:** the size recorded after delivery is not what the team imagined before.
**What would change the conclusion:** if teams that protect time for heavy items do not deliver more over three years, this lesson's advice loses force.
:::

## What would make this lesson change its mind
An experiment in which groups with tape and names chose better than groups with the same table of scores. A study in which "start with the light ones" won in the long run, with a list that keeps renewing itself. Or the discovery that people, without the drawing, do not even begin to talk: then the matrix's defect would be the price of a meeting that, without it, would not happen.

## Take this into Monday
Five questions for the next wall:

1. What is written beside each axis, and in what unit?
2. Which note changes place if the tape moves a hand's width?
3. Where did two people give distant scores, and what does one of them know?
4. Did whoever will do it and whoever will maintain it give a score?
5. What does this heavy note free, and which slice of it already does the job?

**If there is room for only one sentence:** use the wall to find the missing conversation, take down the tape before you decide and write down who carries each note.
