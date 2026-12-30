# ideia
## Three different things are called multitasking
The first pass showed that alternating delays those who wait, even when switching costs nothing. To go further, we have to separate what the word "multitasking" lumps together. It covers three situations, on three scales of time, and research on one does not automatically hold for the others.

::: definicao Three scales
**Doing things at once.** Two tasks share the same instant: talking on the phone and typing. The scale is fractions of a second.

**Alternating.** One task stops, another starts, and the first comes back. The scale runs from seconds to hours.

**Keeping several jobs open.** Many jobs have started and none has finished, even if in any given hour the person deals with only one. The scale is days to months.
:::

Olivia, with three reports in three-hour slices, is not doing two things at once. She alternates, and she keeps three jobs open. The two effects add up in her sum and have separate causes. Alternating charges the half-hour of picking up again. Open jobs charge the waiting. The first charge happens inside Olivia's head. The second happens in the lives of Paulo, Rita and Samir.

A good part of the poor discussion on the subject starts here. Somebody quotes an experiment with numbers flashing on a screen, which measures the first or second scale, to defend a change on the third. The argument may even be right. The evidence is evidence of something else.

## Where each tradition comes from
**Experimental psychology** studies the switch in the laboratory. In a 2003 review, Stephen Monsell sums up the central finding: right after a change of task, responses are slower and usually more prone to error. Having time to prepare reduces this cost and does not remove it [@monsell2003]. The study by Rubinstein, Meyer and Evans, cited in the first pass, belongs to this line.

**Operational research** studies the order of the work and asks nothing about the mind of the person doing it. It was born in factories and queues, and by 1968 it had already proved which order minimises waiting on a single machine [@schrage1968]. Olivia's sum comes from this tradition.

**Labour economics** asks why anyone would open too many jobs. Decio Coviello, Andrea Ichino and Nicola Persico named the excess *task juggling*: spending effort on jobs that are barely advanced while others, nearly ready, wait [@coviello2010teoria, p. 2].

**The observation of work** follows people in offices, hospitals and code repositories, with a stopwatch or with records. It supplies the numbers most often quoted and most often misquoted, such as the 23 minutes, which this lesson takes apart further on.

The four traditions hardly cite one another. That explains why some say multitasking is always bad and others show data in which a little of it helps. The two people are usually talking about different scales.

## The word came from machines, and there the rotation was a good idea
There is an irony in the history. Olivia's rotation is, almost step by step, a celebrated technique in computing.

In 1962, Fernando Corbató, Marjorie Merwin-Daggett and Robert Daley presented a system in which several people used the same computer through terminals. A supervisor program ran each user for a small slice, in turn, fast enough for each person to feel the machine was answering them [@corbato1962]. Until then, someone who got one line wrong handed in the program and waited hours to find out.

Why did the same schedule that harms Paulo help those programmers? Four conditions were different.

| Condition | In the 1962 computer | On Olivia's desk |
|---|---|---|
| Size of requests | unknown and highly variable | known and equal |
| Value of a partial answer | high: the person corrects and carries on | low: half a report is no use |
| New requests | arrive all the time | all three have already arrived |
| Cost of switching | small, if the program is already in memory | half an hour |

The same article warns what happens when the last condition fails. If there are too many users and the supervisor insists on pure rotation, service collapses abruptly, because the machine spends its time swapping programs in and out instead of running them [@corbato1962]. The authors proposed another algorithm for that case. Anyone with many jobs open knows the feeling: a whole busy day, made almost entirely of picking things up again.

The comparison serves to fix the conditions. It does not suggest that people work like processors. A computer does not get tired, does not forget why it started and does not mind being interrupted.

## Juggling harms everyone, including the person who pushed
The economic argument deserves to be told slowly, because it goes against the intuition of Rita, who kept pressing Olivia to start her report.

Imagine that Olivia has two reports open and opens a third. The effort that goes into the new one comes out of the other two. They are delayed. And does the new one gain anything? If she moves them all forward at the same pace, the third can be ready only after all the work on the three has been done. It would have been the same had it stayed shut in the drawer until its turn. The conclusion of Coviello, Ichino and Persico is strong: opening early delays the others **without bringing forward** the newly opened one [@coviello2010teoria, p. 2-3].

So why does it happen? Because the person asking does not see the whole queue. The authors build a model in which each client can press for their own job to be worked on now. For each one, pressing makes sense. When everyone presses, everyone waits longer [@coviello2010teoria, p. 17-19]. It is the logic of standing up in a stadium to see better: whoever stands gains, until everyone is on their feet.

::: debate Is juggling a fault of the person doing or a result of the people asking?
**The individual reading** says the person needs discipline: close the tabs, do one thing at a time.

**The reading of Coviello and colleagues** says the person is responding to real pressure. If three managers call, opening all three jobs buys peace with each.

**What changes in practice:** if the problem is individual, the solution is a productivity course. If it belongs to the queue, the solution is a shared place where the three people see the order and argue with one another, and not with Olivia. The second reading fits better with the scene in the first pass, where agreement came only when Paulo, Rita and Samir talked. Nothing prevents both causes from existing together.
:::

## Three ideas of a fair queue
The rotation has a defence that deserves to be taken seriously: it looks **fair**. Everyone gets a little. But "fair" has more than one meaning, and each picks a different queue.

- **Fairness of arrival:** whoever asked first receives first.
- **Fairness of the slice:** everyone advances at the same time.
- **Fairness of proportion:** whoever asked for little waits little, and whoever asked for a lot waits longer.

The third has a measure of its own, used by those who study servers: **slowdown**, the time until delivery divided by the size of the job [@bansal2001, p. 1]. A 5-hour request delivered at hour 35.5 has a slowdown of 7.1: it took seven times as long as it needed. Apply it to the challenge in the first pass.

| Report | In order of arrival | Smallest first |
|---|---|---|
| A, 30 hours | 1.0 | 1.5 |
| B, 5 hours | 7.1 | 1.0 |
| C, 10 hours | 4.6 | 1.6 |

In order of arrival, B pays seven times its size so that A pays nothing. With the smallest first, nobody goes above 1.6. Those who defend the second queue can therefore defend it in the name of fairness, and not only of efficiency. There is no technical answer to which of the three ideas is worth most. There is an obligation to say which one was used, because the person waiting notices the unfairness before noticing the average.

## Neighbours it gets confused with
| Idea | Question it answers | Where it is in the course |
|---|---|---|
| Limit on work in progress | How many items does the **team** leave open? | [aula:wip] |
| Little's law | How do queue, pace and waiting connect, on average? | [aula:littleproc] |
| Focus time | How do you protect uninterrupted hours in the diary? | [aula:tempofoco] |
| Real capacity | How much is left after support and surprises? | [aula:capreal] |
| Cost of delay | How much is it worth to deliver this before that? | [aula:atrasocusto] |

This lesson keeps to **one person** and the order of what they do. When the same sum moves to a team, dependencies and specialisms appear that the model here does not have.

# imagine
## What the workshop shows and what it hides
**Where it is right.** Half a dress clothes nobody. The value appears all at once, at the end, and so spreading the effort postpones every delivery. The change of thread and needle is real too: there is preparation between one job and another.

**Where it misleads.** The dressmaker knows all three dresses on the first day and knows how long each will take. In office work, requests arrive midway, and nobody knows the size of some of them until they start. Those two differences change the answer in certain cases, and the section on slices that help deals with them.

**What it hides.** A dress does not go cold. A line of reasoning does. When the dressmaker comes back, the seam is where she left it. When Olivia comes back to report A, the paper is the same and her head is not. Part of what she knew has to be rebuilt.

# preveja
## Feeling productive and being productive are different measures
If you bet that report A would be ready near hour 30, or 60, you did the sum that the feeling does: "I started early and I work on it every day". The progress on each report is genuine. What the feeling does not add up is the waiting.

The same mismatch appears in research on programmers. Bogdan Vasilescu and colleagues analysed 1,255 very active people on GitHub and surveyed 128 of them. In the data, working on more projects went with more output up to a point, near four a week. Those who made many switches within the same day lost the gain. People's perception of their own multitasking was divided, and did not follow closely what the records showed [@vasilescu2016, p. 1-3].

## The myth of the 23 minutes
You have probably read that "after an interruption, it takes us 23 minutes to recover our focus". The sentence is usually linked to the research of Gloria Mark. We went to the article that measures something similar, and it says something else.

Mark, Victor González and Justin Harris followed 24 people at work, for more than 700 hours. When a subject was interrupted and **resumed on the same day**, the return happened, on average, after 25 minutes and 26 seconds. In that interval the person had been through another 2.26 subjects, on average [@mark2005, p. 6].

Read slowly what was measured. It is 25 minutes **until returning**, while working on other things. It is not 25 minutes staring at the screen unable to think. The standard deviation was almost 55 minutes, a sign that there were returns in two minutes and returns after lunch. And 77.2% of interrupted work was resumed on the same day.

So the number is not a cost per interruption. Multiplying 25 minutes by ten interruptions and concluding that the day is over is a misreading. In this search we did not find a study that supports "23 minutes to recover focus" as a general rule.

## Liking to alternate is not the same as being good at it
Many people answer the interview question with "that is how I am, I work well with several things at once". Preference and performance are separate, and there are signs of it.

In the study of emergency physicians that appears further on, a stated preference for multitasking had no effect on error rates. What did have an effect was working memory capacity, measured by a test: the higher it was, the fewer the errors [@westbrook2018]. Saying they liked it protected nobody.

Differences between people exist. In Mark's experiment with emails, those more open to new experiences, and also those with a greater need for order, finished interrupted work sooner. The two traits together explained 14% of the variation [@mark2008, p. 3]. That leaves 86% for other causes.

The conclusion that serves a team is a modest one. Do not organise work on the assumption that somebody "was born for it". Noting where to resume, gathering questions together and keeping a visible queue help people who are very different from one another, and nobody has to explain why they prefer it that way.

## When interrupted, people were faster
The next result contradicts almost everyone. Mark, Daniela Gudith and Ulrich Klocke had 48 people answer emails in a laboratory, with and without interruptions. Leaving out the time of the interruption itself, those who were interrupted finished **sooner**: about 20.5 minutes, against 22.8 without interruption. The number of errors did not change significantly. The messages were slightly shorter [@mark2008, p. 3].

The price appeared elsewhere. The interrupted people reported more stress, more frustration, more time pressure and more effort, after 20 minutes [@mark2008, p. 3-4]. The authors' reading is that we compensate: we rush to recover what we know we are going to lose.

This teaches suspicion of a dashboard. A heavily interrupted team can keep up its output for weeks, at the price of exhaustion. Anyone looking only at delivery concludes that interruptions cost nothing. The bill comes later, as an error, an illness or a resignation, and nobody connects the two. That last sentence is the lesson's inference: the experiment lasted an hour and a half and not months.

::: limite What this experiment does not allow us to say
These were short emails, mostly answered by students, with interruptions every two minutes from someone playing the part of a manager. A long text or a difficult calculation may not allow the same compensation. The authors themselves say they do not know whether people would adapt or whether the strain would grow over time.
:::

# rodar
## The rotation sum, for any size
The 97.5 of the first pass came from counting. It becomes a formula.

There are $n$ jobs of the same size, each divided into $k$ slices of $q$ hours, with $s$ hours per switch, done in turn. The job in position $i$ of the round ends with its $k$-th slice. By then $(k-1)n + i$ slices have gone by, with one switch between each slice and the next:

$$ C_i = \big[(k-1)n + i\big]\,q + \big[(k-1)n + i - 1\big]\,s $$

For Olivia, $n = 3$, $k = 10$, $q = 3$, $s = 0.5$. Report A has $i = 1$: that is 28 slices and 27 switches, $84 + 13.5 = 97.5$. One at a time, job $i$ ends at $C_i = ip + (i-1)s$, with $p = kq = 30$.

Now compare the averages when switching is free and the slices are thin. In the rotation, all of them end near $np$. One at a time, the average is $p(n+1)/2$. The ratio between the two is:

$$ \frac{np}{p(n+1)/2} = \frac{2n}{n+1} $$

With 2 jobs, the average wait grows by up to 33%. With 3, by up to 50%. With 10, by up to 82%. The limit is double, and it never goes beyond that **as long as switching costs nothing**. Everything above double is the price of switching. The formula gives you a way of knowing what to attack: if your wait is four times as long, the main problem is the preparation between jobs and not their order.

## Try other slices
The program redoes both schedules and accepts unequal sizes. Change `three`, the slice or the switch.

```python rodar
def schedule(sizes, slice_, switch):
    left = dict(sizes)
    hour, last, done = 0, None, {}
    while left:
        for name in list(left):
            if last not in (None, name):
                hour += switch
            step = min(slice_, left[name])
            hour += step
            left[name] -= step
            last = name
            if left[name] == 0:
                done[name] = hour
                del left[name]
    return done


three = {"A": 30, "B": 30, "C": 30}
for slice_ in (30, 15, 5, 3, 1):
    done = schedule(three, slice_, 0.5)
    mean = sum(done.values()) / 3
    print("slice", slice_, done, "mean", round(mean, 1))
```

With a 30-hour slice, the rotation **is** "one at a time". As the slice shrinks, the first delivery runs away: 61.5, then 87.5, then 97.5, then 131.5. And look at the C column. From a 30-hour to a 15-hour slice, the last report is delayed by only an hour and a half. From 3 to 1, it is delayed by 30 hours. Large slices cost almost only waiting. Small slices cost waiting **and** preparation. If you cannot avoid alternating, enlarge the slice: half a day on one subject is far better than half an hour.

## A number for how scattered the week was
How many subjects fit in a scattered week? Counting projects misleads: someone who gives 38 hours to one and half an hour to each of four others is not divided like someone who gives eight hours to each of five. Vasilescu and colleagues use a measure borrowed from information theory, **entropy** [@vasilescu2016, p. 4]:

$$ S = -\sum_{i} p_i \log_2 p_i $$

Here $p_i$ is the fraction of the week spent on subject $i$. The result is zero when there is a single subject and grows as time spreads out evenly.

::: exemplo Two weeks in Olivia's life
In the week with one report only, $S = 0$.

In the rotation week, with a third on each, $S = \log_2 3 \approx 1.58$.

In a week with 80% on A and 10% on each of the others, $S \approx 0.92$. Three subjects in the last two, and quite different scatter. The value $2^S$ helps to read it: 3.0 "effective" subjects in one case and 1.9 in the other.
:::

The measure describes and does not judge. A week on call has high entropy by nature. Use it to compare yourself with yourself, in similar weeks, and never to compare people with different roles.

## A court tested the sum with real cases
So far, everything is on paper. There is a rare field test, because somebody persuaded professionals to change the order of their work and measured the result against a group that did not change.

Robert Bray, with Coviello, Ichino and Persico, studied the labour court of appeal in Rome. A case generally needed two or three hearings. By tradition, after each hearing the case went back to the **end** of the queue. About nine months passed between one and the next, during which the judge saw more than 500 other cases and forgot the first [@bray2016, p. 546-547].

It is Olivia's rotation, with 20-minute slices and a nine-month round.

```svg alt="Two timelines: above, three hearings nine months apart; below, three hearings close together, six weeks apart" legenda="The same hearings, with the same work. Compare the distance between the circles. The drawing is not to scale. Source: Bray and colleagues, 2016."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="16" y="34" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">before: back to the end of the queue</text><path d="M20 80H384" stroke="#475569" stroke-width="3"/><circle cx="40" cy="80" r="14" fill="#fb8b8b"/><text x="40" y="85" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><circle cx="200" cy="80" r="14" fill="#fb8b8b"/><text x="200" y="85" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><circle cx="360" cy="80" r="14" fill="#fb8b8b"/><text x="360" y="85" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">3</text><text x="16" y="126" font-size="15" text-anchor="start" fill="#e6edf3">in between: more than 500 cases</text><text x="16" y="182" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">after: booked in sequence</text><path d="M20 228H384" stroke="#475569" stroke-width="3"/><circle cx="40" cy="228" r="14" fill="#34d399"/><text x="40" y="233" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><circle cx="80" cy="228" r="14" fill="#34d399"/><text x="80" y="233" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><circle cx="120" cy="228" r="14" fill="#34d399"/><text x="120" y="233" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">3</text><text x="16" y="274" font-size="15" text-anchor="start" fill="#e6edf3">six weeks between hearings</text><text x="120" y="72" font-size="15" text-anchor="middle" fill="#a9b7c6">9 months</text><text x="280" y="72" font-size="15" text-anchor="middle" fill="#a9b7c6">9 months</text><text x="16" y="300" font-size="15" text-anchor="start" fill="#a9b7c6">The circles are hearings of the same case.</text></svg>
```

The proposal was to book at once the hearings a case would probably need, with six weeks between them. Six weeks, and not zero, because the lawyers need that time to prepare. From January 2011, six judges adopted the rule and 44 went on as before. After comparing the two groups, before and after, over eight years of data [@bray2016, p. 545-546 and 554]:

- The average length of cases fell by 111 days, or 12%, relative to the group that did not change.
- Rulings received fewer appeals to the supreme court, a fall of 3.8 percentage points in the main model.

The second result surprised the researchers themselves, who measured it only after the judges said they remembered the cases better [@bray2016, p. 554-555]. Nobody worked longer hours or hired anyone. The order changed.

::: limite Six people are few
The group that changed had six judges, all from the same panel, chosen without a draw. To test for luck, the authors reassigned the judges at random 10,000 times. In only 14 of those reassignments was the difference larger both in the chance of finishing and in time [@bray2016, p. 555-556]. With a stricter model it was 368 in 10,000, and the fall in appeals was smaller. It is good evidence, from one court, with cases that tend to end more readily at each hearing. The next part explains why that last condition is decisive.
:::

## Measure your own half-hour
The half-hour for picking up again was invented for the lesson. This script finds yours, in two weeks, without an app.

1. Choose **one** type of long work that you do regularly, such as writing reports or reviewing contracts.
2. At each return to that work, note three times: when you sat down, when you did the first **new** thing and when you stopped. Rereading and reopening files count as picking up again.
3. Note also how long you had been away: minutes, hours or days.
4. In the first week, work as usual. In the second, when you stop, write one line with the next step.
5. At the end, work out the median pick-up time for each week, separating returns on the same day from returns on another day.

Use the median, not the mean, because a single bad day distorts everything. Expect a difference between coming back the same day and coming back the following week: that is the cost of time away, which the rotation increases. If the second week improves, remember that you were also paying more attention. To separate the two, do a third week without the note and see whether it gets worse again.

With your own $s$ in hand, go back to the program and replace the 0.5. From then on, the schedule you defend in the meeting uses a number of your own.

## Do it in ten minutes, on paper
::: experimento Letters, numbers and shapes
1. Draw three columns with ten rows. The first will hold the letters A to J. The second, the numbers 1 to 10. The third, the sequence circle, square, triangle, repeated.
2. **Rotation:** fill in row by row: A, 1, circle; B, 2, square. Note the time when **each column** ends.
3. **One at a time:** on another sheet, fill in the whole column of letters, then the numbers, then the shapes. Note the three times.
4. Compare two things separately: the time when the **first** column was ready and the time when **everything** was ready.
5. Repeat with the two ways in the opposite order, because the second attempt benefits from practice.

The difference in the total is your cost of switching in this task. The difference in the first column is almost all waiting. One person alone, with a toy task, proves nothing about their work. The exercise is there for you to **feel** the two effects separately, and it is a good opening for the conversation with those who ask.
:::

# linhas
## Why the smallest in front helps the average
The challenge in the first pass showed, with three numbers, that starting with the smallest reduces the average wait. The rule holds whenever all the jobs have arrived, the sizes are known and switching costs the same in any order. The proof is one of the loveliest arguments in the field, and it fits on half a page.

::: teorema Smallest first minimises the average wait
With $n$ jobs available from the start, of sizes $p_1, \dots, p_n$, done one at a time with a constant switch $s$, the sum of the finishing times is smallest when they are done in increasing order of size.
:::

::: demonstracao
Take an order in which some larger job, of size $a$, comes **immediately before** a smaller one, of size $b < a$. Let $t$ be the time at which the first of the two starts.

In the current order, they finish at $t + a$ and $t + a + s + b$. Swapping them, they finish at $t + b$ and $t + b + s + a$. The second finishing time is the same in both orders, so nobody before or after the pair is affected. The sum falls by $a - b > 0$.

So every order with a neighbouring pair out of place can be improved. Since the number of orders is finite, a best one exists, and it cannot have any neighbouring pair out of place. A list with no neighbouring pair out of place is in increasing order.
:::

The technique is called an **exchange argument**, and it also answers the next question: what if one job matters more than another? Give each a weight $w$, the cost of each hour of waiting. Repeat the sum for the pair: putting $a$ before $b$ costs $w_b(a + s)$ to whoever is waiting for $b$; the reverse costs $w_a(b + s)$ to whoever is waiting for $a$. Without switching, the best order is highest $w/p$ first: **value per hour of work**, and not value alone. A 30-hour report worth 60 gives way to a 5-hour one worth 20, because $20/5 = 4$ and $60/30 = 2$. How to estimate the weight is the subject of [aula:atrasocusto].

## Getting the size wrong costs little when sizes are close
One objection always comes up: "nobody knows how long anything will take". The proof answers it, for free.

When two neighbours are in the wrong order, the sum of the finishing times gets worse by exactly $a - b$, the difference between the sizes. If you mixed up a 5-hour job with a 6-hour one, the loss is one hour in the **sum**, shared among everybody waiting. If you mixed up a 5 with a 50, the loss is 45.

So the rule does not ask for good estimates. It asks you to tell small from large, and almost everyone can do that. Three boxes are enough: fits in an hour, fits in a day, does not fit in a day. Inside each box, use the order of arrival, which is the most straightforward to explain to those waiting. The gain lost to this roughness is small, and what it avoids is the argument over whether something takes five hours or six.

The real danger is elsewhere: the job that **looks** small and is enormous. It jumps the queue and blocks it. The defence is an agreed limit: if the "one hour" reaches two, it stops and goes back to the right box.

## With everything in hand, slicing never wins
The previous theorem compares orders. We still have to compare them with slices. Could there be some clever slicing that improves somebody's life without making anyone else's worse? The answer is no.

::: teorema Any sliced schedule can be unsliced without delaying anybody
If all the jobs are available from the start and one person does everything, then for any sliced schedule there is an unsliced one in which **each** job finishes at the same time or earlier.
:::

::: demonstracao
Number the jobs in the order in which they **finish** in the sliced schedule: the first to finish is number 1, and so on. Build the unsliced schedule that does them whole in that same order.

Look at job $j$. In the sliced schedule, when it finishes, jobs $1, \dots, j$ are all complete. So at least $p_1 + \dots + p_j$ hours of work have gone by. There have also been at least $j - 1$ switches, because $j$ different jobs have been touched. So $j$ finishes no earlier than hour $p_1 + \dots + p_j + (j-1)s$.

That is exactly the time at which it finishes in the unsliced schedule. Since this holds for every $j$, nobody was delayed.
:::

```svg alt="Two strips of nine blocks: in slices A, B and C finish together at the end; grouped, A finishes in the first third, B in the middle and C at the end" legenda="The blocks are the same in both strips; they have only been grouped in the order in which each job finishes. The green line marks each delivery."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="28" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">in slices</text><rect x="16" y="42" width="37" height="40" rx="4" fill="#6aaeff"/><text x="34.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="56" y="42" width="37" height="40" rx="4" fill="#f472b6"/><text x="74.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><rect x="96" y="42" width="37" height="40" rx="4" fill="#facc15"/><text x="114.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">C</text><rect x="136" y="42" width="37" height="40" rx="4" fill="#6aaeff"/><text x="154.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="176" y="42" width="37" height="40" rx="4" fill="#f472b6"/><text x="194.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><rect x="216" y="42" width="37" height="40" rx="4" fill="#facc15"/><text x="234.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">C</text><rect x="256" y="42" width="37" height="40" rx="4" fill="#6aaeff"/><text x="274.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="296" y="42" width="37" height="40" rx="4" fill="#f472b6"/><text x="314.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><rect x="336" y="42" width="37" height="40" rx="4" fill="#facc15"/><text x="354.5" y="68" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">C</text><text x="292" y="102" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">A</text><text x="332" y="102" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">B</text><text x="372" y="102" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">C</text><text x="16" y="102" font-size="15" text-anchor="start" fill="#a9b7c6">when each ends:</text><path d="M293 42V88" stroke="#34d399" stroke-width="3"/><path d="M333 42V88" stroke="#34d399" stroke-width="3"/><path d="M373 42V88" stroke="#34d399" stroke-width="3"/><text x="16" y="160" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">the same hours, together</text><rect x="16" y="174" width="37" height="40" rx="4" fill="#6aaeff"/><text x="34.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="56" y="174" width="37" height="40" rx="4" fill="#6aaeff"/><text x="74.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="96" y="174" width="37" height="40" rx="4" fill="#6aaeff"/><text x="114.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="136" y="174" width="37" height="40" rx="4" fill="#f472b6"/><text x="154.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><rect x="176" y="174" width="37" height="40" rx="4" fill="#f472b6"/><text x="194.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><rect x="216" y="174" width="37" height="40" rx="4" fill="#f472b6"/><text x="234.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><rect x="256" y="174" width="37" height="40" rx="4" fill="#facc15"/><text x="274.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">C</text><rect x="296" y="174" width="37" height="40" rx="4" fill="#facc15"/><text x="314.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">C</text><rect x="336" y="174" width="37" height="40" rx="4" fill="#facc15"/><text x="354.5" y="200" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">C</text><path d="M133 174V220" stroke="#34d399" stroke-width="3"/><text x="132" y="236" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">A</text><path d="M253 174V220" stroke="#34d399" stroke-width="3"/><text x="252" y="236" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">B</text><path d="M373 174V220" stroke="#34d399" stroke-width="3"/><text x="372" y="236" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">C</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">A and B finish earlier. C, at the same hour.</text></svg>
```

The result is stronger than the one about averages. None of Olivia's three clients has any reason, looking at **their own** delivery, to prefer the rotation to the order A, B, C. What the rotation buys is something else: the feeling of having started.

Keep the three conditions hidden in the proof. Everything has arrived. One person does everything. Only the finish matters. Each section below knocks one of them down, and the answer changes.

## When the draft is worth the delay
The third hypothesis was that only the finish matters. Coviello, Ichino and Persico note that opening several jobs can be best when intermediate stages already have value [@coviello2010teoria, p. 1]. The second option in the first pass's decision, half of each, is that case. We can work out how much the draft has to be worth.

Suppose that seeing half the report solves a fraction $\alpha$ of the problem of the person waiting. The rest is solved by the finished report. In both schedules, Olivia shows the draft as soon as it exists.

| | Draft, on average | Finished, on average |
|---|---|---|
| One at a time | hour 45.5 | hour 60.5 |
| Half and half | hour 30.5 | hour 77 |

The half-and-half schedule wins when $30.5\,\alpha + 77\,(1-\alpha) < 45.5\,\alpha + 60.5\,(1-\alpha)$. Solving, $\alpha > 16.5/31.5 \approx 0.52$.

The draft has to solve **more than half** the problem to make up for the delay in the final report. It happens when the person wants to know whether the direction is right, or when their decision depends on the direction and not on the details. It does not happen when the report is going to be attached to a legal file. Ask whoever requested it: "with half of this in your hand, what can you already do?". If the answer is "nothing", finish one at a time.

## When a request arrives midway, there is a two-term sum
Olivia is on report A with $x$ hours left. A request of $y$ hours arrives. Interrupt or not?

If she does **not** interrupt, A finishes $x$ from now and the new one $x + s + y$ from now. If she **interrupts**, the new one finishes $s + y$ from now, and A, $s + y + s + x$ from now. Add up both cases and compare:

$$ \underbrace{2x + y + s}_{\text{do not interrupt}} \;>\; \underbrace{x + 2y + 3s}_{\text{interrupt}} \iff x > y + 2s $$

::: exemplo The two-switch rule
Interrupt only if what is left of the current job is larger than the new request **plus two switches**.

There are 20 hours left and the request takes 2, with a half-hour switch: $20 > 3$. Interrupt. The summed wait falls from 42.5 to 25.5 hours.

There is 1 hour left and the request takes 20 minutes: $1 > 0.33 + 1$ is false. Finish first. The person who asked waits a little longer, and the nearly finished job goes out.
:::

The rule is small and it changes conversations. "It will only take a minute" speaks of $y$ and forgets the $2s$. For someone close to finishing, almost nothing is quick enough to be worth the interruption. For someone who has only started a long job, almost everything is.

With free switching, the rule becomes "always do whatever has least work **remaining**". Linus Schrage proved in 1968 that this discipline is optimal [@schrage1968], and Nikhil Bansal and Mor Harchol-Balter note that it is nevertheless rarely used in practice, for fear that large jobs will be forgotten [@bansal2001, p. 1]. Their analysis shows that the fear is exaggerated in many cases. In the queueing model they studied, with many small jobs and a few enormous ones, at least 99% of the jobs are better off this way than with time shared equally [@bansal2001, p. 2]. Servers do not feel passed over. People do, and the part on failures deals with that.

## When nobody knows the size, the slice protects
This is the part that talks against multitasking tend to leave out. If jobs arrive over time, are served in order of arrival, and you **do not know** the size of each, sharing out the time can be better than finishing one at a time.

The reason is the monstrous job. If somebody turns up with 200 hours and you promise to finish everything in order, ten one-hour requests are stuck behind it. Slicing lets the small ones through.

Queueing theory says exactly where the border lies. Suppose random arrivals, an average size $E[S]$, a load $\rho$ (the fraction of time the person is busy) and call the variability of the sizes $C^2$: the variance divided by the square of the mean. The average time from request to delivery is:

$$ T_{\text{order}} = E[S] + \frac{\rho\,(1 + C^2)}{2(1-\rho)}\,E[S] \qquad\qquad T_{\text{slices}} = \frac{E[S]}{1 - \rho} $$

The first is the classic formula for a queue in order of arrival, used by Bansal and Harchol-Balter to compare policies [@bansal2001, p. 19]. The second holds for the thinnest slices and free switching, and has an astonishing property: **it does not depend on the variability**.

::: teorema The border is variability equal to one
With free switching, $T_{\text{slices}} < T_{\text{order}}$ if, and only if, $C^2 > 1$.
:::

::: demonstracao
Divide everything by $E[S]$ and subtract 1 from both sides. On the slices side, $\frac{1}{1-\rho} - 1 = \frac{\rho}{1-\rho}$. On the order side, $\frac{\rho(1+C^2)}{2(1-\rho)}$ is left. Dividing both by $\frac{\rho}{1-\rho}$, which is positive, the comparison becomes $1 < \frac{1 + C^2}{2}$, that is, $C^2 > 1$.
:::

With an average size of 10 hours and an 80% load, slices deliver in 50 hours, always. Order of arrival delivers in 30 hours if all requests are the same size, in 50 if $C^2 = 1$ and in 110 if $C^2 = 4$.

```svg alt="Three pairs of bars: with variability 0, order 30 and slices 50; with 1, 50 and 50; with 4, 110 and 50" legenda="C² measures how much sizes vary. The yellow bars do not change. The blue ones grow and cross over when C² passes 1. Free switches, 80% busy."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><rect x="40" y="179.0" width="38" height="51.0" rx="3" fill="#6aaeff"/><text x="59" y="171.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">30</text><rect x="84" y="145.0" width="38" height="85.0" rx="3" fill="#facc15"/><text x="103" y="137.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">50</text><text x="81" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">C² = 0</text><rect x="160" y="145.0" width="38" height="85.0" rx="3" fill="#6aaeff"/><text x="179" y="137.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">50</text><rect x="204" y="145.0" width="38" height="85.0" rx="3" fill="#facc15"/><text x="223" y="137.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">50</text><text x="201" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">C² = 1</text><rect x="280" y="43.0" width="38" height="187.0" rx="3" fill="#6aaeff"/><text x="299" y="35.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">110</text><rect x="324" y="145.0" width="38" height="85.0" rx="3" fill="#facc15"/><text x="343" y="137.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">50</text><text x="321" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">C² = 4</text><path d="M24 230H384" stroke="#94a3b8" stroke-width="2"/><rect x="24" y="276" width="16" height="16" fill="#6aaeff"/><text x="46" y="289" font-size="15" text-anchor="start" fill="#e6edf3">order of arrival</text><rect x="220" y="276" width="16" height="16" fill="#facc15"/><text x="242" y="289" font-size="15" text-anchor="start" fill="#e6edf3">thin slices</text><text x="24" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">hours until delivery, on average</text></svg>
```

Olivia's reports are equal and known: $C^2 = 0$, and finishing one at a time wins comfortably. A help desk where most questions take five minutes and one in fifty takes all day is on the other side of the border. There, common practice is a slice in disguise: the person answering tries for fifteen minutes and, if it is not solved, passes the case on to another queue.

In human work switching is not free, and that pushes the border up. The more expensive it is to pick up again, the more variable the work has to be for slicing to pay.

## The signal that matters: does persisting bring the end closer?
There is a way to join the two cases without a queueing formula. Ask: **after one more hour on this job, has the chance of it ending in the next hour gone up or down?**

If it went up, you are using up a job of limited size, and each hour brings the end closer. Carry on. If it went down, you have probably picked a hard one, and persisting is stubbornness. Pass the turn.

Bray and colleagues used this idea, which comes from the study of sequential decisions, to choose the court's rule. The chance of a case ending at a hearing was 29% at the first, 37% at the second, 45% at the third and 50% at the fourth. It was rising. And it fell when the hearing was a long way from the previous one, a sign of forgetting [@bray2016, p. 548-549]. Both conditions point the same way: finish what you started.

Compare that with hunting for a rare defect in a system. After six hours without a clue, the chance of finding it in the seventh is usually lower than it was in the first. It is the case in which a break, another task or another person makes sense. The rule "always finish before you switch" would be a bad one there. This application to defects is the lesson's reasoning and not a result of the study.

::: exemplo Persist or let go, with invented numbers
Eight in every ten defects are of the common type: for each hour of searching there is a 50% chance of finding it. Two in every ten are of the rare type: 5% an hour. You do not know which you have in your hand.

| Hour | Chance of being common, if not found yet | Chance of finding it in this hour |
|---|---|---|
| 1st | 80% | 41% |
| 2nd | 68% | 36% |
| 3rd | 53% | 29% |
| 4th | 37% | 22% |
| 5th | 24% | 16% |
| 6th | 14% | 11% |

Each hour without finding it is news: it raises the suspicion that the defect is rare. The chance halves by the fourth hour. So there is a moment when the next hour yields more on another job or in another person's hands. The exact number depends on what else is in the queue. What the table teaches is to agree the limit **beforehand**: "if I have not found it in three hours, I will call someone". After the third hour, the urge to persist tends to grow precisely as the chance shrinks.
:::

## Work that waits changes the sum of how many to open
The third hidden condition was that the person is never idle. In real work, a report waits for somebody's reply. While it waits, Olivia's time is free, and another open report makes use of it.

Suppose each job alternates 3 hours of effort with 9 hours of waiting for other people, and that switching costs half an hour. With only one open, Olivia works 3 hours in every 12. With two, 6. With three, 9. With four, effort and switches already fill her time: $4 \times 3.5 = 14$ hours a round, more than the 12 of the cycle.

```svg alt="Eight bars: with 1 to 3 jobs open a round takes 12 hours; with 4, 14; with 5, 17.5; up to 28 hours with 8" legenda="Each job alternates 3 hours of effort with 9 of waiting. Green: opening one more delays nobody. Red: each new one lengthens them all. Figures from the example."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="30" y="143.0" width="34" height="72.0" rx="3" fill="#34d399"/><text x="47" y="136" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><text x="47" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><rect x="75" y="143.0" width="34" height="72.0" rx="3" fill="#34d399"/><text x="92" y="136" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><text x="92" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><rect x="120" y="143.0" width="34" height="72.0" rx="3" fill="#34d399"/><text x="137" y="136" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><text x="137" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">3</text><rect x="165" y="131.0" width="34" height="84.0" rx="3" fill="#facc15"/><text x="182" y="124" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">14</text><text x="182" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">4</text><rect x="210" y="110.0" width="34" height="105.0" rx="3" fill="#fb8b8b"/><text x="227" y="103.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">17.5</text><text x="227" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><rect x="255" y="89.0" width="34" height="126.0" rx="3" fill="#fb8b8b"/><text x="272" y="82" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">21</text><text x="272" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><rect x="300" y="68.0" width="34" height="147.0" rx="3" fill="#fb8b8b"/><text x="317" y="61.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">24.5</text><text x="317" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">7</text><rect x="345" y="47.0" width="34" height="168.0" rx="3" fill="#fb8b8b"/><text x="362" y="40" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">28</text><text x="362" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">8</text><path d="M22 215H388" stroke="#94a3b8" stroke-width="2"/><text x="205" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">jobs open at the same time</text><text x="24" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">hours to complete one round</text><text x="24" y="286" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">up to 3: uses the waiting time</text></svg>
```

Up to three, opening one more raises output and delays nobody. From four onwards, output is stuck at one cycle every 3.5 hours, and each new job only lengthens the round for the others. The good number is near $1 + \text{waiting}/\text{effort}$, here $1 + 9/3 = 4$, and a little less because of switching.

::: definicao Open through waiting and open through worry
A job is **open through waiting** when it has started and does not move only because it depends on someone else. It is **open through worry** when it has started, could move now and does not because others have started too.
:::

The first type is good multitasking. The second is Olivia's rotation. The difference does not show on the board, where both sit in the "in progress" column. It is worth marking which is which, because the remedy differs: a job open through waiting needs someone to reply, and one open through worry needs someone to choose.

This is what the court did with the six weeks between hearings. Since the lawyers needed the time, the rule kept enough cases open to cover the waiting, and no more [@bray2016, p. 547].

## What the half-hour of picking up again is made of
The lesson invented half an hour per switch and warned that the laboratory measures fractions of a second to seconds. Where does the gap come from?

**One part is mental adjustment.** It is the part Monsell reviews: changing rules costs something, and preparing helps without taking the cost to zero [@monsell2003]. It is tenths of a second in laboratory tasks.

**Another is losing your place in the sequence.** Erik Altmann, Gregory Trafton and David Hambrick tested 300 students on a task with steps in a fixed order. Interruptions of 2.8 seconds, on average, doubled the rate of sequence errors right afterwards. Interruptions of 4.4 seconds tripled it. Other types of error did not change [@altmann2014, p. 215 and 218]. One glance at the phone is already enough to skip a step. Anyone who checks a long list knows this, and so keeps a finger on the line.

**Another is the attention left behind.** Sophie Leroy gave the name attention residue to what happens when the mind stays on the previous task. In two experiments, leaving a job **unfinished** harmed the next one. And finishing was not enough: finishing under time pressure helped people to disengage [@leroy2009]. In later research with Theresa Glomb, the residue appeared when people expected to return in a rush to what they had left. A brief plan for resuming, in which they note where they stopped and what they will do on returning, reduced the problem [@leroy2018]. It is the tested version of the habit Olivia adopts at the end of the first pass.

**And the largest part is rebuilding the context.** Reopening files, rereading what you wrote, remembering why an option was ruled out. This is the part that runs to minutes. In interviews with developers at a company in Brazil, the border that came up was three minutes: switches shorter than that did no harm, and longer ones left a feeling of having left something behind. The bigger the context, the worse the return [@kohl2020, p. 5]. These are ten people describing their own experience, and not a stopwatch.

**In hospitals, preparation has already been converted into lost capacity.** Bray and colleagues summarise two studies. In one, physicians at a Chicago hospital zigzagged between cases and paid a set-up cost at each detour; without those set-ups, the estimate is that the hospital would treat 20% more patients. In the other, going from a low to a high patient load increased delays by 26% [@bray2016, p. 547]. We read both numbers in Bray's summary and not in the original studies.

The practical consequence is that $s$ is not a constant of nature. It shrinks with a note on leaving, with a workspace that reopens where you stopped and with smaller jobs. It grows with time away: in the Rome court, each extra day between hearings lowered the chance of finishing the case.

# quebre
## A little multitasking helps, and the data show where it stops
If the lesson ended with the theorems, the conclusion would be "one at a time, always". Two field studies say otherwise.

Diwas Singh KC analysed the emergency department of a busy hospital. The time taken to discharge a set of patients traced a U according to the number of people each physician was looking after at once. First it fell, then it rose. Quality followed a similar shape: at high levels, fewer diagnoses were detected and more patients came back within 24 hours [@kc2014].

Sinan Aral, Erik Brynjolfsson and Marshall Van Alstyne studied an executive recruitment firm, with more than 1,300 projects over five years. More simultaneous projects went with more output, with a smaller and smaller gain for each extra project [@aral2012].

There is no contradiction with Olivia's sum. In the emergency department, one patient waits for a blood test while another is examined. In recruitment, a candidate takes a week to reply. These are jobs **open through waiting**. The U has two halves with different causes: on the left, opening more makes use of dead time; on the right, opening more scatters attention and effort that were already occupied.

The useful question stops being "is multitasking good or bad?" and becomes "which side of the U am I on?". The sign can be observed. Ask, of each open item, whether it is waiting for somebody. If most of them are waiting for **you**, you have gone past the bottom.

## A lottery that helps to separate cause from coincidence
There is a problem in every observational study on this subject: overloaded people open more jobs **and** take longer. The delay may come from the overload and not from the number open.

Before the Rome experiment, Coviello, Ichino and Persico found an ingenious way out in the labour court of Milan. Cases are handed out by lottery, and the rules require the first hearing within 60 days. So, by pure chance, there are periods when one judge is obliged to open more cases than the colleague next door. Comparing similar portfolios of 21 judges over six years, those pushed by chance into working on more cases at once took longer to complete them [@coviello2010juizes, p. 3-5].

The two studies complete each other. Milan has the lottery and does not show that change is possible. Rome shows that it is, with few people and no lottery. Critics within the Italian judiciary said it would be impossible to open fewer cases, and the second study was, in part, a reply to them [@bray2016, p. 546].

## The Brazilian replication confirmed one part and not the other
Karina Kohl and Rafael Prikladnicki, of PUCRS in Brazil, with Bogdan Vasilescu himself, repeated the GitHub study in a software company with two offices in the country. They used the records of 1,213 people on 282 projects and interviewed ten [@kohl2020, p. 3].

| What was tested | On GitHub | In the company |
|---|---|---|
| Concentrating the week on fewer projects | more output | more output |
| Repeating the same pattern from one day to the next | more output | more output |
| More projects on the same day | more output, up to a limit | no effect detected |

Concentration was repeated. The effect of the number of projects per day was not [@kohl2020, p. 5-6]. The authors give an honest explanation: the company had about 3,000 rows of data for the model, against 78,000 in the original study, and with fewer data a small effect is harder to detect. "We did not detect it" differs from "it does not exist".

The interviews add what the records cannot see. Everyone said that stress rises at some point. And one described a use of multitasking that no model includes: when they do not want to face a problem, they start several tasks and finish none [@kohl2020, p. 5].

::: limite What "output" means here
In both studies, output is the volume of changes to the code. A whole day spent deleting a hundred lines and avoiding a defect shows up as a weak day. Besides, these are associations. Difficult weeks may cause both the scatter and the fall, and not one the other.
:::

## Half a person on each project does not add up to one person
The rotation appears in companies under another name: allocation. "Bento is 50% on the new project and 50% on the old one." The spreadsheet adds up to 100% and looks complete. It hides two sums.

**The first is preparation.** If each return costs half an hour, what is left depends on the size of the block.

| Block on each project | Time that goes on picking up again | Useful hours in 40 |
|---|---|---|
| 1 hour | 33% | 26.7 |
| 2 hours | 20% | 32.0 |
| 4 hours | 11% | 35.6 |
| One 8-hour day | 6% | 37.6 |
| Half a week, 20 hours | 2% | 39.0 |

The fraction is $s/(q + s)$, with $s = 0.5$. The same 50% allocation costs 2% or 33%, depending on the diary. Asking "what percentage?" without asking "in blocks of how long?" leaves out the part that decides.

**The second is other people's waiting.** When Bento is on the old project, a question from the new one waits for him. With half-week blocks, the wait can be two and a half days. There is a genuine tension: large blocks protect Bento and delay those who depend on him; small blocks do the reverse.

One way out that serves both sides is to separate long-work time from reply time: one-day blocks on each project and a fixed half-hour, every day, for questions from either. It is this lesson's proposal. Who depends on whom, and how to discover it before the delay, is in [aula:dependencia].

## The 20% table has no known owner
A table does the rounds in talks, saying how much is lost per simultaneous project: 20% with two, 40% with three, until almost nothing is left with five. It is usually attributed to a 1992 book by Gerald Weinberg.

We looked for the data behind it. In the works we opened for this lesson, nobody shows a sample, a measured task or a method. Kohl and colleagues write that it is not known how far multitasking can safely go, and call the available evidence anecdotal [@kohl2020, p. 1]. In this search we did not find a measurement that confirms the numbers.

Use the table as what it appears to be, an illustration. If you need a number to persuade somebody, measure your own: two weeks of notes on switches and returns are worth more than a round percentage with no origin.

## Three famous results that lost strength
**"People who use several media at once are more distractible."** A 2009 study became a compulsory reference. Wisnu Wiradhany and Mark Nieuwenstein tried to repeat it twice, with 14 tests. Five gave a result in the expected direction, and only two survived a more conservative analysis. Pooling 39 published measures, the association was weak and stopped being significant after correction for small studies [@wiradhany2017]. The authors question whether it exists in laboratory tasks.

**"An unfinished task stays in the memory."** This is the Zeigarnik effect, repeated in productivity books for decades. The 2025 meta-analysis by Romain Ghibellini and Beat Meier found no memory advantage for unfinished tasks. It found something else, less famous: a general tendency to **resume** them [@ghibellini2025]. The difference matters. The open task will not necessarily occupy your memory, which is why the note for resuming is needed. But you will probably go back to it, including at the wrong time.

**"Women are better at multitasking."** Patricia Hirsch, Iring Koch and Julia Karbach tested 48 women and 48 men on alternating and simultaneous tasks. They measured ten performance costs. All of them existed, and none differed between the groups [@hirsch2019]. The stereotype has a practical consequence: it serves to hand the bitty tasks to one part of the team, with a compliment. If somebody on your team accumulates everyone's small requests, look at the distribution and not at the supposed talent.

The pattern repeats in all three. A surprising result, with a small sample, becomes common sense before it is tested again. The same caution applies to the Rome court, which nobody has repeated, as far as this search reached.

## In hospital, an interruption is an error and is also care
Johanna Westbrook and colleagues shadowed 36 emergency physicians for 120 hours. The result depends on which error you count, and the article's abstract does not make that clear.

| | Clinical error, such as a wrong dose | Error of form, such as a banned abbreviation |
|---|---|---|
| Interruption while prescribing | 2.82 times the rate (1.23 to 6.49) | no difference: 1.08 (0.77 to 1.51) |
| Another task at the same time | inconclusive: 1.91 (0.79 to 4.65) | 1.86 times the rate (1.35 to 2.56) |

The 95% confidence interval is in brackets [@westbrook2018]. The authors suggest that deciding on the drug takes more thought, and so suffers from interruption, while writing the right abbreviation is almost automatic. Sleeping less than average appeared with an enormous number, 16 times more clinical errors, and an extremely wide interval, from 5 to 56. The most frightening of all is the least precise. And the text itself warns that many of the errors were of minor clinical significance.

Two Brazilian studies show how frequent the problem is. Ana Carolina Paiva, in a master's dissertation at the Federal University of Minas Gerais, observed 40 nurses in a university emergency unit for 113 hours. Of 736 activities, 57.9% were interrupted, almost 12 times an hour. The most interrupted was keeping the nursing record [@paiva2019]. Renata Fonseca, in a doctoral thesis at the Federal University of São Carlos, followed a COVID-19 intensive care unit and found interruptions in 25.1% of 243 activities [@fonseca2022]. The rates cannot be compared with each other: the wards, definitions and periods differ.

Now notice the reasons Paiva recorded. The most frequent was linked to the patient: giving and receiving information about them. In the review that opens the dissertation, 11 of 14 articles also discussed **positive** effects of interruptions, such as catching an error in time [@paiva2019, p. 32]. An interruption that warns of an allergy saves somebody. Westbrook and colleagues arrive at the same point: measures to reduce all interruption tend to be ineffective and, at times, unsafe [@westbrook2018]. The right question is not how to bring interruptions to zero, but **which** activities cannot be interrupted, and which exist for that purpose.

The same distinction holds outside hospital. Writing the calculation rule for the month-end close is the prescription: a skipped step is costly. Being available for questions during a rollout is being on call: being interrupted is the work. The management error is to ask both of the same person, in the same hour.

## The interruption we inflict on ourselves
Zahra Shakeri Hossein Abad and colleagues examined 4,910 tasks recorded by 17 developers and asked the opinion of another 132 people. Most believed that being interrupted by someone else does more harm than interrupting yourself. The records pointed the other way: voluntary switching did most damage to the abandoned task [@abad2018, p. 1].

There is a plausible explanation, which the study does not prove. Someone interrupted from outside usually comes back, because the task is still theirs. Someone who drops it of their own accord often does so because they got stuck, and the difficulty will be there on their return.

This weakens a comfortable conclusion of this lesson, that the problem is always with those who ask. Part of it lies with those who do, at the moment when the work becomes difficult. The tool for it can be described in one sentence: before you leave, write in one line **why** you are leaving. "Waiting for Rita" is one answer. "I do not know the next step" is another, and it calls for help and not for a new report.

## A small intervention, and what we still do not know
Luiz Gustavo Ferreira, in a master's dissertation at the Federal University of Minas Gerais, tested changes in a development team: defined periods of work and rest, a conversation about unnecessary interruptions and a prototype that mediated requests. Reported concentration rose from 6.16 to 7.47 on a scale of 1 to 10, and improved for all seven people [@ferreira2014, p. 61-63].

It is encouraging and fragile. There are seven people, four weeks and no comparison group. The two weeks with the intervention always came after the two without. People knew what was expected of them, and the measure was their own opinion. The statistical test treated as independent 142 answers that came from the same seven people, which overstates the certainty.

None of this condemns the dissertation, which proposed a prototype and evaluated it honestly. It shows how much it costs to know whether a change of routine works. Compare it with the court: 50 judges, eight years, a group that did not change. Between the two extremes there is room for a better and inexpensive test, and the next part offers a script.

## Who loses when the queue becomes efficient
"Smallest first" minimises the average, and averages have no face. In the first pass's challenge, Paulo, with the 30-hour report, went from hour 30 to hour 46. The average fell from 37.2 to 22.2, and he paid.

**The large one may never leave.** If small requests keep arriving, ordering by size pushes the large one back for ever. The usual answer is ageing: with each week of waiting, the job moves up the queue. The more honest answer is to agree a limit with the person waiting and write down the date.

**The rule teaches people to lie.** If the smallest goes first, every request becomes "a small thing" or gets broken into five. The person who measures the size cannot be only the person who asks.

**The queue hides power.** In the silent version, whoever has access to the person goes first. A public list with a written criterion removes that privilege, and so meets a resistance nobody admits to. When somebody says the list is bureaucracy, ask whether that person usually waits.

**Status is not delivery.** A department that measures "percentage of requests started" is paying for the rotation. The measure rewards opening everything and finishing nothing. Replace it with two: how many were finished, and how long the oldest has been open.

::: exemplo The same week in two reports
**Report 1.** "We attended to 100% of requests: all three reports have been started." **Report 2.** "We delivered one report. Two have not started and have dates." The first looks better. Only the second lets Rita plan her week.
:::

## Three corridors, three "priority ones"
Zoraide is the only person who programs the cutting machine at a fictional made-to-measure furniture factory. On Monday there are three jobs on her desk: 6 hours for Fausto's shop, 10 for Wilson's repairs and 20 for Ingrid's exports.

Fausto rings: "Palmira said mine is priority one". Wilson sends a message: "I spoke to Palmira, priority one". Ingrid comes in person and says the same. All three are telling the truth. Palmira, the director, made the promise to each of them, in a different corridor, with a sincere wish to help.

Zoraide does what buys peace: she opens all three.

### What each manager sees and what nobody sees
Fausto has a customer threatening to cancel. Wilson looks after people with a broken cupboard at home. Ingrid has a container with a date. They are all right about their own customer, and none of them can see the other two. Zoraide sees all three and has no rank to choose. If she chooses, she will have disobeyed two people. If she doesn't, all three finish near hour 36.

She counts last month's requests: 14, of which 9 came with a red label. Only 3 had a date that really expired.

Why does red work so well? Meng Zhu, Yang Yang and Christopher Hsee gave people a choice between more valuable tasks and less valuable tasks that looked urgent, for instance through an illusory deadline. In five experiments, many chose the one that was worth less, even with the sensible reasons for doing so controlled [@zhu2018]. I read the abstract, and these were individual decisions, with no manager on the phone. Our reading: the red label acts on whoever does the work and also on whoever asks. Nobody has to lie for everything to turn red.

There is another side. Real urgency exists, and a rule that distrusts all of it punishes the first case that is genuine. Last month's 3 dates were real.

### Who should choose?
Zoraide takes the sheet to Palmira, with the three jobs and the hours. There are two reasonable answers.

- **Palmira chooses the order, now and out loud.** It is quick, and whoever loses knows whose decision it was. Next week they will all be back in her corridor.
- **The three choose together, with a rule.** It takes a meeting, and it teaches. Whoever speaks best may beat whoever is right.

Palmira uses both, in order. This week she decides: Fausto, Wilson, Ingrid. The jobs end at hours 6, 16 and 36, an average of 19.3. With exports first, they would end at 20, 26 and 36, an average of 27.3. The container only leaves the following Monday, and hour 36 will do. For the weeks after, she books fifteen minutes with the three of them, on Mondays. Each department has **two reds a month**, and the label needs a sentence: "what expires, on which day, and who is harmed". If the hours requested exceed the hours there are, no order will solve it, and the conversation is the one in [aula:capreal].

The criterion won't protect Zoraide if the director keeps giving way in the corridor. So the last line is hers: "if I say 'priority one' to anyone outside this meeting, it doesn't count. You may remind me".

**The price of the choice.** Ingrid spent four days explaining to the buyer that the order hadn't started, and lost the advantage of ringing first. Fausto used both his reds in nine days and saw a good customer wait. And Palmira found out that saying "yes" in the corridor was part of what people liked about her.

::: exercicio When all three are right
You serve three departments, and each manager says they come first. Write the message to the person in charge of all three, in up to six sentences, with the hours for each job and two possible orders. Write too what you answer to the fourth person who rings to say "it's urgent".
:::
::: solucao
Message: "I have 36 hours of work for three departments, and all three were told they come first. In the order 6, 10, 20, they finish at hours 6, 16 and 36. If exports go first, they finish at hours 20, 26 and 36. The difference falls on the shop and on repairs. I need the order by midday. Until then, I'll carry on with the smallest". To the fourth person: "What expires, and on which day? If it is before Thursday, I'll take it now to the person who sets the order".

**Marking, from 0 to 5.** Shows hours and order, without complaining about anyone (1). Compares two orders and says on whom the difference falls (1). Asks for the decision from someone who can take it, with a time (1). Says what happens until the answer comes (1). Asks about the consequence, without denying that the urgency may exist (1).
:::

**One step up.** A principal treats "everything is a priority" as information about whoever said it, and not as an instruction. A director counts her own promises for the week before asking for focus. The three open jobs on Zoraide's desk were three kindnesses of Palmira's. Their cost appeared under someone else's name.

# agora
## Exercises, from the schedule to the proof
::: exercicio 1. Two reports in slices
Two 12-hour reports, 4-hour slices, half an hour per switch. Work out the finishing times in the rotation and one at a time. Which part of the difference is waiting and which is preparation?
:::

::: solucao
In the rotation there are $k = 3$ slices of each. The first ends at slice $(3-1) \times 2 + 1 = 5$: $5 \times 4 + 4 \times 0.5 = 22$. The second, at the sixth: $24 + 2.5 = 26.5$. Average: 24.25.

One at a time: 12 and 24.5. Average: 18.25.

To separate the parts, redo it with a zero switch. In the rotation, 20 and 24, average 22. One at a time, 12 and 24, average 18. Waiting explains 4 hours of the average difference. The rest, 2, comes from preparation: the rotation pays 2.25 hours of switching on average, and the sequence 0.25.
:::

::: exercicio 2. The consultant's sentence
"Each interruption costs 25 minutes. Your team suffers 12 a day. So you lose 5 hours per person." Point out two problems and write the sentence the data allow.
:::

::: solucao
**The number measures something else.** The 25 minutes are the average time until the person **returns** to the subject, nearly always while working on others. It is not lost time.

**The multiplication assumes that the returns do not overlap.** Twelve interruptions of different subjects can have their 25 minutes running together. Besides, the average hides a spread of almost 55 minutes.

**What can be said:** "in a study of 24 people, 77% of interrupted work was resumed the same day, on average 25 minutes later. We do not know the cost in our team. We propose to measure it for two weeks".
:::

::: exercicio 3. To interrupt or not
You have 6 hours of work left and a switch costs 40 minutes. Three requests arrive at different moments: one of 30 minutes, one of 4 hours and one of 5 hours. By the two-switch rule, which justify stopping? What does the rule ignore?
:::

::: solucao
Two switches add up to 1 hour and 20 minutes. Compare 6 with the request plus that amount.

- 30 minutes: $6 > 1.83$. Stop.
- 4 hours: $6 > 5.33$. Stop, by a small margin. A slightly wrong estimate reverses the decision.
- 5 hours: $6 > 6.33$ is false. Finish first.

The rule ignores the weight of each request, deadlines, tiredness and the fact that other requests may arrive. It also assumes that switching costs the same at any point. Stopping at the end of a section is cheaper than stopping in the middle of a calculation.
:::

::: exercicio 4. Prove the weight rule
With $n$ jobs available, weights $w_j$, sizes $p_j$ and free switching, show that the weighted sum of the finishing times is smallest in decreasing order of $w_j/p_j$. Then say what changes in the rule when there is a switch $s > 0$.
:::

::: solucao
Consider two neighbours, $a$ before $b$, starting at time $t$. The cost of the pair is $w_a(t + p_a) + w_b(t + p_a + p_b)$. In the reverse order it is $w_b(t + p_b) + w_a(t + p_b + p_a)$. The first minus the second gives $w_b p_a - w_a p_b$. Swapping improves things when this is positive, that is, when $w_b/p_b > w_a/p_a$. The rest of the order does not change, because the pair ends at the same time. So a best order has no neighbouring pair with an increasing ratio, and is in decreasing order of $w/p$.

With switching, the sum for the pair becomes $w_b(p_a + s) - w_a(p_b + s)$: each job carries its own switch. The rule becomes $w_j/(p_j + s)$. The argument holds at any position in the queue, including the first, because the comparison uses the only switch that lies **between** the two neighbours. The practical effect is to penalise tiny jobs a little: with $s = 0.5$, a 6-minute request costs the queue as if it took 36.
:::

::: exercicio 5. Where the proof uses each hypothesis
The theorem "any sliced schedule can be unsliced" assumes that everything has arrived. Give a counterexample with a job that arrives later, and point to the exact sentence of the proof that stops being valid.
:::

::: solucao
Job A takes 10 hours and is available at hour 0. Job B takes 1 hour and arrives at hour 2. Switching is free.

In slices: A for 2 hours, B for 1, A for 8 more. B finishes at hour 3, and A at 11.

Without slices there are two options. All of A and then B: they finish at 10 and 11, and B was delayed from 3 to 11. Or wait for B to arrive, do B and then A: B at hour 3, A at hour 13, and A was delayed from 11 to 13. No unsliced schedule matches both deliveries.

The sentence that breaks is the one that builds the schedule "in that same order" of finishing. In order of finishing, B comes first, and the construction would require doing B from hour 0, when it does not yet exist.
:::

::: exercicio 6. Which side of the border
Two queues have an average size of 2 hours and a 75% load. In the contracts queue the sizes vary little, with $C^2 = 0.25$. In the incidents queue, $C^2 = 6$. Work out the average times in order of arrival and in thin slices with free switching. What would you do in each, knowing that in practice switching costs something?
:::

::: solucao
In slices, both give $2/(1-0.75) = 8$ hours.

Contracts in order: $2 + \frac{0.75 \times 1.25}{0.5} \times 2 = 2 + 3.75 = 5.75$ hours. Finishing one at a time wins, and the cost of switching only reinforces it.

Incidents in order: $2 + \frac{0.75 \times 7}{0.5} \times 2 = 2 + 21 = 23$ hours. Slices win by a wide margin, and a moderate switch does not change the decision.

In practice, thin slices are no good for people. For incidents, use a single, generous slice: try to solve it for an agreed time and, if that fails, pass it to a queue of long cases with a dedicated person. This separates the small from the monstrous, which is where the gain comes from.
:::

## A document ready to use: the queue everyone can see
At the end of the first pass, Paulo, Rita and Samir agree on an order. This is the board that saves renegotiating it every week. One page, updated on Mondays, in the place where those who ask usually look.

::: exemplo Olivia's queue, week of 4 to 8
**Now:** report A, for Paulo. Ready on Thursday.

**Waiting for someone else:** cost sheet, for Rita. Needs confirmation from purchasing, chased on Tuesday.

**Next, in this order:** report C, for Samir, starting on Friday. Report B, for Rita, starting next week.

**How the order was chosen:** external deadline first, then the smaller ones, then arrival.

**To change the order:** talk among yourselves and tell me by 10 o'clock on Monday. Genuine emergency: phone, and say what happens if it waits until tomorrow.
:::

Each block solves one of the lesson's problems. The first limits open work to one. The second separates waiting from worry. The third gives the date, which is what the phone calls wanted to know. The fourth exposes the criterion, so that nobody has to suspect favouritism. The fifth hands the dispute back to those in dispute: if Rita wants to go ahead of Samir, she talks to Samir.

The last line is the one that helps most. "What happens if it waits until tomorrow?" accuses nobody and separates urgency from anxiety. Sometimes the answer is serious, and the queue changes at once.

## A qualifying case: the public defender's desk
::: exercicio 7. Five cases and a telephone
Nádia is a public defender in a fictional town. On Monday, at 8 o'clock, her desk looks like this. The hours are working hours, counted from now, and switching cases costs half an hour. All the data are invented.

| Case | Effort | Available | Deadline | Note |
|---|---|---|---|---|
| A. Long appeal | 20 h | now | hour 60 | the client calls every day |
| B. Statement | 4 h | now | none | the family needs it to enrol their son at school |
| C. Settlement | 6 h | hour 10 | none | depends on a document that arrives at hour 10 |
| D. Defence | 12 h | now | hour 40 | technical text, hard to pick up again |
| E. Urgent petition | 3 h | hour 8 | hour 24 | risk of eviction |

Her coordinator asks Nádia to "make progress on all of them, so that nobody goes without an answer". Propose an order, work out the finishing times, reply to the coordinator and say what to do about the client in case A.
:::

::: solucao One defensible answer, with comments
**First, what is not negotiable.** Three deadlines: E by hour 24, D by 40, A by 60. Missing a procedural deadline can end a person's right. No average makes up for that. Order the work to meet all three and only then improve the waiting.

**One order.** B, E, C, D, A, without slices. B runs from 0 to 4. Nádia waits for E, which arrives at hour 8, and finishes it at 11. C is ready at 17.5, D at 30 and A at 50.5. All the deadlines are met. The average wait, counted from each arrival, is 19 hours. We tested all 120 possible unsliced orders, and this one has the lowest average of them all.

**The hole in the schedule.** Between hour 4 and hour 8, Nádia would be idle, waiting for E. The unsliced sum tells her to, and a sensible person does not obey. She can start D at hour 4.5 and stop when E arrives. By the two-switch rule, 8.5 hours of D will be left, against 3 of E plus 1 of switching: stopping pays. She can also use those hours for things that need no picking up again, such as phone calls. Since D is hard to resume, the second option is defensible.

**Why not the order of arrival.** Following the order on the desk, A, B, C, D, E, would finish D at hour 43.5 and E at 47. The two nearest deadlines would be missed. It is the order that pressure from the telephone produces, because it starts with whoever calls most.

**Reply to the coordinator.** "Making progress on all of them at once postpones all five and puts the eviction deadline at risk. I propose that nobody goes without an **answer**, and not without progress: today, by midday, all five receive the expected date for their case." The coordinator's request has a legitimate motive, which is to leave nobody in the dark. The date serves that motive without creating the rotation.

**The client in A.** Call once, with the date and the reason. Agree on the next contact. The daily call is usually the only way the person has of knowing they have not been forgotten.

**What would change the answer.** If the deadline for D were hour 20, C would have to wait. If B also had a serious consequence, such as losing the school place, it would be an unwritten deadline, and the table would be wrong. If three emergencies arrive a week, the problem is not one of order: there are too few people, or being on call needs to be separated from long work.

**Marking criteria.** More credit goes to those who treated the deadlines as a constraint and not as a weight; noticed the empty hours; gave the coordinator an alternative; and asked about B's hidden deadline. Less credit goes to those who applied "smallest first" without looking at the deadlines column. Those who chose B, D, E, C, A are also right: it meets everything, with an average of 19.2 hours, and makes better use of the morning.
:::

## Four weeks to change a team's queue
The court changed the rule on a single date, with support from the panel's president. In an ordinary team, a short transition gives time to negotiate with those who lose their preference. This script is the lesson's proposal, put together from the ideas cited.

1. **Week 1, look.** Nobody changes anything. Each person marks their open items as waiting or worry and counts how many of each they have. Bring the team total to the meeting, without names.
2. **Week 2, close.** No new job starts while anyone has more than one open through worry. Those that go back to the queue get a date, and whoever asked is told the same day.
3. **Week 3, order.** Publish the criterion and the three size boxes. Set aside part of the capacity for emergencies, with the question "what happens if it waits until tomorrow?".
4. **Week 4, check.** Compare three numbers with those of week 1: items finished, age of the oldest item and a tiredness score given in confidence. Decide with the team whether to continue.

Expect a loud complaint in the second week. It comes from someone whose job went back to the queue, and that person has a point: for them, the news is bad. Show the old date and the new one. If the new one is not better for most people, the rule is not working, and insisting on principle would be repeating the mistake under another name.

## A research project that fits in a semester
**Question.** Does a public priority list, with a limit of two jobs open through worry, reduce the time to delivery in support teams that serve several departments?

**Why it is worth doing.** The court test changed the order of a highly standardised task. We do not know whether the gain survives in varied work, where sizes are uncertain.

**Method.** Staggered entry. Eight teams start using the rule in different months, in an order drawn **at random**. All of them end up receiving the change, which makes the invitation more attractive, and each serves as a comparison while it waits its turn.

**Data.** Dates of request, start and delivery; whether the item was stopped through waiting or worry; rework within 30 days; and three fortnightly questions on stress, because haste can hide the cost.

**Threats to validity.** Teams talk to one another and may adopt the rule early. Requests may be broken into pieces to go ahead. Eight teams are few for small effects: do the statistical power calculation before you begin.

**Ethics.** No individual data goes to management. Agree in writing that the result will not be used in appraisals.

**What would change the conclusion.** If the time falls and stress rises, the rule bought speed with wear and tear. If the time falls only for small requests, the gain came from the order and not from the limit.

# lembrar
## What is in dispute today
**Whether the cost lives in the switch or in the queue.** Psychology measures the switch, and operational research the queue. This lesson's sum suggests that, with large slices, the queue weighs more. With small slices, the switch dominates. Field studies that measure both at once, in the same people, are missing. Rome came close, because it changed the two together: fewer rounds in the queue and less forgetting. For that very reason, it does not separate how much came from each.

**Whether someone supervising artificial intelligence agents is doing the good multitasking or the bad.** A person sets off three agents and circulates among them. By this lesson's definition, these are jobs open through waiting, and the theory would approve. But checking each one's output requires rebuilding the context, and the outputs arrive at times nobody controls. The right number of agents would be near one plus the ratio between waiting and the effort of checking. If checking takes 20 minutes and the agent works for 10, the sum gives fewer than two. This is the lesson's reasoning, from the model. In this search we did not find a measurement that confirms it.

**Whether the plan for resuming works outside the laboratory.** The studies by Leroy and Glomb tested the idea in controlled conditions [@leroy2018]. That it reduces the half-hour of a real report is plausible, cheap to try and not yet demonstrated, as far as this search reached.

## Three open questions and how to investigate each
::: aberto How much of the gain from finishing first comes from forgetting less?
**Why it is open:** the change in the court reduced together the number of rounds in the queue and the gap between hearings [@bray2016, p. 547].
**Method:** vary only the gap, keeping the order, in one group; and only the order, keeping the gap, in another.
**Data:** chance of finishing at each session, time spent rereading and quality of the decision.
**Threat:** those taking part know which group they are in.
**What would change the conclusion:** if only the gap matters, good notes may be worth as much as changing the order.
:::

::: aberto Where is the bottom of the U in office work?
**Why it is open:** the emergency department showed the curve [@kc2014], recruitment showed diminishing gains [@aral2012] and the replication in the company in Brazil detected no effect of the daily number [@kohl2020, p. 5-6].
**Method:** record, for each item, how much of its open time was waiting for someone else, and estimate the curve separately for teams with a lot of waiting and with little.
**Data:** items open per day, fraction waiting, delivery and rework.
**Threat:** fast people are given more work, which reverses the direction of the cause.
**What would change the conclusion:** if the bottom does not move with the fraction of waiting, this lesson's explanation of the U is wrong.
:::

::: aberto Why does voluntary switching do more harm?
**Why it is open:** Abad and colleagues measured the difference, and their design does not allow them to state the cause [@abad2018, p. 1].
**Method:** ask, at each switch, for one line giving the reason, and compare switches through being stuck, through boredom and through priority.
**Data:** reason, length of absence and time to completion.
**Threat:** asking for the reason may itself reduce switching.
**What would change the conclusion:** if switches through being stuck explain almost everything, the subject is technical help and not focus.
:::

## Take this into Monday
Open your list and do this, in 20 minutes:

1. Mark each open item **W**, if it is waiting for someone, or **O**, if it could move now and does not.
2. For each W, write down whom it depends on and when you will chase it.
3. Among the Os, choose **one**. The others go back to the queue, with a date.
4. Tell those who asked for the ones that went back. Give the date, and not "it is moving".
5. When you stop any job, leave one line: where I stopped and what the next step is.
6. When someone says "it will only take a minute", ask yourself how much is left of what you are doing. If it is less than the request plus two switches, arrange it for later.

**When not to use it.** On call, being interrupted is the job: organise the rota and not the queue. When hunting a defect with no clue, persisting can be worse than switching. When a draft of each job changes the decision of those who asked, slicing into two halves is worth the delay. And when there is a legal deadline, it comes before any rule in this lesson.
