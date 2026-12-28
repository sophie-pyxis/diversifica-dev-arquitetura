# ideia
## A platform sells time, and the customer cannot leave
The first pass said to measure the wait, self-service and the comparison with those outside. It remains to say why these three, and not the number of features or of users.

A bakery knows it is going wrong when the queue disappears. Its customers have money in hand and another bakery on the corner. An internal platform has neither sign. Its users do not pay at the counter, and often may not choose another. In the language of economics, it is a sole supplier with captive customers. In that position, use measures obedience, and silence may be giving up.

Measurement takes the place of the missing market. It has to answer what price and exit would have answered: does this save me anything? What, how much, and for whom?

::: definicao The value of an internal platform, in this lesson
The difference between what other teams spend in time, attention and risk to deliver **with** the platform and what they would spend **without** it, less what the platform costs. The first term is observed. The second is never observed: it has to be estimated, with a comparison and with written assumptions.
:::

The definition belongs to this lesson. The "without it" is what separates measuring from proving. Someone who shows a falling chart is measuring. Someone who says the platform brought it down is making a claim about a world that did not happen.

What gives a platform's users autonomy, and how to count requests for help, is in [aula:plataformatime]. Delivery measures for a service are in [aula:dora]. Here the subject is the wait, what it is worth and what can be attributed to the platform. The formulas come with an example beside them; if you prefer, read the example first.

## Four clocks that go by the same name
"Lead time" appears on slides with at least four meanings. Swapping one for another produces an improvement with nothing having changed.

| Clock | Starts | Stops | What the platform controls |
|---|---|---|---|
| Wait for a resource | the person needs it | the person can use it | almost everything |
| First delivery | the team arrives on the platform | something of theirs is live | a lot, and also what the team already knew |
| Lead time for a change | work on the change begins | the change is live | a part: from finished code onwards |
| Idea to customer | someone asks | someone uses it | little |

The British retailer John Lewis reports having used, in the early days of its platform, three similar clocks: creating the team's space, publishing for the first time and serving the first customer. One remark in the account is worth more than the numbers. Measuring who was slow to publish gave the platform team a reason to go and talk. Often what held things up was an approval process, and not a tool [@jlp2026]. It is a text by the team itself, on the blog of the company that sells the cloud it uses.

The further a clock runs, the more people are inside it. Alameda Bank's platform can answer for the wait for an environment. For the time from idea to customer, it answers together with twenty other things.

Where the clock starts also changes whose wait it is, and what that hides is demonstrated in [aula:littleproc]. The short rule is: **measure from the side of the person in need, and keep the internal clock for finding the cause.**

## The mean is a mixture, and that tells you where to work
The lesson showed that 30.6 hours describe nobody. The number has another use. Let $p$ be the fraction who help themselves, $m_1$ their mean wait and $m_2$ the mean wait at the window. Then

$$ m = p\,m_1 + (1-p)\,m_2 $$

At Alameda, $p = 0.7$, $m_1 = 10/7 \approx 1.4$ hours and $m_2 = 296/3 \approx 98.7$ hours. The formula answers a question that Nilo's team asks every week: improve what?

- **Move more people to self-service.** Each percentage point is worth $(m_2-m_1)/100$, close to 1 hour on the mean. From 70% to 80%, the mean falls from 30.6 to 20.9.
- **Shorten the window.** Each hour less there is worth $(1-p)$, or 0.3 hours. Halving the window takes the mean to 15.8.
- **Make the button faster.** Removing the counter's wait completely takes 1 hour off the mean.

```svg alt="Four bars with the mean wait: today 30.6 hours; instant button 29.6; self-service at 80% 20.9; window at half the time 15.8" legenda="Each bar is the month's mean if only that change happened. Speeding up the button, which shows best in a demonstration, changes almost nothing."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">mean wait, in hours</text><text x="20" y="54" font-size="15" fill="#e6edf3" text-anchor="start">today</text><rect x="20" y="62" width="294" height="18" rx="4" fill="#a9b7c6"/><text x="321.76" y="77" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">30.6</text><text x="20" y="106" font-size="15" fill="#e6edf3" text-anchor="start">instant button</text><rect x="20" y="114" width="284" height="18" rx="4" fill="#6aaeff"/><text x="312.16" y="129" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">29.6</text><text x="20" y="158" font-size="15" fill="#e6edf3" text-anchor="start">self-service from 70% to 80%</text><rect x="20" y="166" width="201" height="18" rx="4" fill="#34d399"/><text x="228.64" y="181" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">20.9</text><text x="20" y="210" font-size="15" fill="#e6edf3" text-anchor="start">window at half the time</text><rect x="20" y="218" width="152" height="18" rx="4" fill="#facc15"/><text x="179.68" y="233" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">15.8</text></svg>
```

Two warnings. The sum assumes that those who move to the counter will wait like those who were already there. The three window requests may be precisely the difficult ones. And if only the straightforward ones move, $m_2$ **rises**, because the worst are left. A window that seems to have got worse after automation may be working as before, with different customers.

So the window is never measured alone. Publish $p$, $m_1$ and $m_2$ together, with the list of what each side serves.

## The British government already had four measures for the same problem
Public services share the platform's difficulty: citizens do not change governments. The United Kingdom's service manual requires four calculations, and the two least known are the most useful here.

**Completion rate** divides those who finished by those who started. Giving up halfway counts as a failure, including leaving from an error page [@gdscompl]. A platform that counts only environments created does not see who opened the screen and walked away.

**Cost per transaction** divides the total cost by the completed cases, **adding up all channels**, with support for those who cannot manage alone [@gdscost]. The rule prevents a common trick: announcing that self-service costs next to nothing and leaving Rute's hour on another department's bill.

The other two are satisfaction and the share that uses the digital channel. The last is the quickest to raise by decree, and the one that says least.

## The same number serves two conversations, and they pull in opposite directions
The end-to-end wait goes into two meetings. In the first, Nilo's team wants to know what to repair. In the second, it wants to persuade the board to keep the budget. Both use the same chart and ask opposite things of it.

| | To improve | To account for |
|---|---|---|
| Who reads | those who build | those who pay |
| What is sought | the worst case | the overall trend |
| More tolerable error | a false alarm | silence about a risk |
| What happens to a bad number | it becomes the week's work | it becomes a threat to the budget |
| Is a comparison needed? | hardly ever | always |

The table is this lesson's. The danger is in the row before last. If a bad number threatens the budget, the team learns not to produce it, and the first meeting goes blind. Two ways out help: hold the improvement conversation more often and without the board, and agree beforehand which few numbers go up, with what comment. What fear does to a number is in [aula:medonumero], and the sheet that goes up is in [aula:execpainel].

## Three questions in order, because each depends on the one before
1. **What happened?** Wait, completion, stability, with the clock written down and the cases still open included.
2. **Did the platform cause it?** A comparison, with the assumption written down and what would overturn it.
3. **Was it worth the cost?** Time given back, turned into something the organisation recognises, against the whole cost.

Many presentations answer the first and jump to the third. That jump is where the sentence "the platform saved four days" lives.

# imagine
## The kitchen shows the queue and hides who pays the rent
**Where it is right.** The kitchen's clock belongs to the cook: arrived, served. The most expensive pan in the world does not shorten that time if the person waits at the window for a knife.

**Where it misleads.** In the shared kitchen, you can see the queue at the window. On the platform, the queue is invisible. Tainá waited five days in silence, in another room, and Nilo only found out because she laughed at the right moment. What is a scene in the kitchen has to be a record in the company.

**What it hides.** Someone pays the rent, cleans the oven and refills the spices. The story does not say how much, nor whether people would cook more cheaply at home. It does not say who came first either. If the best cooks in the neighbourhood were the first to use the space, the good dishes there prove little about the oven.

# preveja
## Almost everyone thinks it got faster; half of it did
João Helis Bernardo, Daniel Alencar da Costa, Uirá Kulesza and Christoph Treude asked the two questions that rarely go together: what the record shows and what people think. The case is continuous integration, the practice of merging and testing code at every submission, with an automatic service. It is a typical piece of a platform.

They measured 162,653 code contributions in 87 open projects, before and after adopting the service. Among the 72 projects where delivery time changed detectably, only 37, or 51.3%, became **faster** [@bernardo2023, p. 12-13]. Then they asked participants in those projects. Of 441 who answered, 338, or 77%, agreed that the practice shortens delivery [@bernardo2023, p. 20].

```svg alt="Two bars: 77% of people think delivery got faster; 51.3% of projects with a detectable change got faster" legenda="The dashed line marks one half, what a coin would give. Both bars come from the same study and measure different things: participants' opinion and the projects' clock."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><text x="20" y="34" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">people who think it got faster</text><rect x="20" y="46" width="300" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="20" y="46" width="231" height="30" rx="5" fill="#c084fc"/><text x="328" y="68" font-size="17" fill="#c084fc" text-anchor="start" font-weight="700">77%</text><text x="20" y="118" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">projects that got faster</text><rect x="20" y="130" width="300" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="20" y="130" width="153.89999999999998" height="30" rx="5" fill="#34d399"/><text x="328" y="152" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">51%</text><path d="M170 42V80M170 126V164" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 4"/><text x="170" y="186" font-size="15" fill="#a9b7c6" text-anchor="middle">one half</text></svg>
```

People are not lying. After adoption, each release carried a median of 31.7 contributions, against 9.2 before [@bernardo2023, p. 14]. Much more work was coming in, and each item could wait longer. Those who take part feel the pace and the confidence. Each item's clock tells another story. **Perceiving an improvement and having become faster are two measures, and both matter.**

## Ten requests fit almost any story
Alameda's median is 2 hours. How far can it be trusted for next month? There is an interval that assumes nothing about the shape of the data. Put the ten values in order: 1, 1, 1, 1, 2, 2, 2, 80, 96, 120. If the requests are independent and come from the same process, the true median lies between the second and the ninth value with a confidence of at least 97.9%.

The second value is 1. The ninth is **96**. Ten requests cannot tell a 2-hour platform from a 4-day one. The proof is in "Line by line".

This does not make the month useless. Three people waited for days, and that is a fact. What cannot be done is to compare October's median with November's and celebrate.

## Making a request easier to place usually brings more requests
The prediction of whoever draws up the budget is that self-service swaps expensive service for cheap service, in the same quantity. A bank allows us to check.

Dennis Campbell and Frances Frei, of Harvard, followed for 30 months customers of a large bank in the United States who began to use online banking. They stopped using some of the automatic channels. They used the branch and the call centre **more**, and those are the expensive channels. The total number of transactions rose substantially, and so did the estimated average cost of serving each customer. The gain appeared elsewhere: those who used the digital channel stayed longer with the bank, even after correcting for the fact that these customers chose themselves [@campbell2010].

It is another country, another period and another kind of customer. The mechanism travels well: when asking becomes cheap, people ask for more. At Alameda, a button that creates environments in one hour may double the number of environments, and each one costs money every month until someone switches it off. That may be excellent, if teams had been skipping tests. It may be waste. Before launching, write down a forecast for both numbers: the wait and the **quantity**.

## The wait that people feel has a shape, and not only a size
People predict that dissatisfaction follows the hours. It does, along a curve. Robert Bray analysed 4.68 million deliveries in Alibaba's logistics network, where people could see each step of the parcel and gave a score. Idleness at the end annoyed more than idleness at the start. In a 100-hour delivery, having the activity concentrated nearer the end was worth, in the score, almost as much as arriving 27 hours earlier [@bray2023, p. 812].

A parcel is not a test environment, and a consumer is not a colleague. The suggestion for the window is still reasonable: show which step the request has reached, and do not leave it idle after the last approval. Tainá waited 119 hours without knowing whether anyone had seen it.

Be careful with the next step. Ryan Buell and Michael Norton showed, in five simulated experiments, that people may prefer a website that takes longer, as long as it seems to be making an effort [@buell2011]. A team can raise satisfaction merely by improving the waiting screen. Satisfaction goes up, and the change is still five days late. That is a reason never to publish the score without the hours.

# rodar
## The month closes, and the worst requests have not finished yet
Nilo's slide had a privilege: all ten requests had been resolved. Change one detail. On the last day of the month, Tainá and another person are still waiting. One has been in the queue for 120 hours; the other, for 96. The ticket system works out the time of those that closed, and these two are left out.

```python rodar
def curve(requests):
    stay, steps = 1.0, []
    for t in sorted({t for t, left in requests if left}):
        waiting = sum(h >= t for h, _ in requests)
        leaving = sum(h == t and left for h, left in requests)
        stay *= 1 - leaving / waiting
        steps.append((t, waiting, leaving, stay))
    return steps


closed = [1, 1, 1, 1, 2, 2, 2, 80]
still_open = [96, 120]
requests = [(h, True) for h in closed]
requests += [(h, False) for h in still_open]

mean = sum(closed) / len(closed)
print(f"mean of the closed ones only: {mean:.1f} hours")
for t, waiting, leaving, stay in curve(requests):
    print(f"by {t:>2} h: {leaving} of {waiting} leave,", end=" ")
    print(f"{stay:.0%} still waiting")
```

The mean of the closed ones is 11 hours. The true mean, once all have finished, will be at least 30.6. The report improves **because** two people are still stuck. The worse the window is at the end of the month, the prettier the number.

::: teorema The mean of the closed ones never tells the worse story
Let $X$ be the wait of a request and $\tau$ the time, the same for all, that it had to finish before closing day, with a positive chance of finishing. Then $E[X \mid X \le \tau] \le E[X]$, and equality holds only when every request finishes in time.
:::

::: demonstracao
Write $q = \Pr[X \le \tau]$. The total mean is $E[X] = q\,E[X \mid X \le \tau] + (1-q)\,E[X \mid X > \tau]$. The second expected value is greater than $\tau$, and the first is at most $\tau$. A weighted average between one number and a larger one lies above the smaller. If $q = 1$, the two coincide.

In real life, each request opens on its own day and has a different time. The first part still holds if that time does not depend on the wait. The chance that a request has already finished, $g(x) = \Pr[\tau \ge x]$, never grows with the wait $x$. The mean of the closed ones is $E[X\,g(X)]/E[g(X)]$, which gives less weight to long waits, and so it is never above $E[X]$.
:::

The remedy is more than sixty years old. Edward Kaplan and Paul Meier published it in 1958 for studies in which some of the people are still alive when the research ends [@kaplan1958]. The idea fits in one sentence: at each moment when someone leaves, divide those who left by those who were still waiting, **counting the open ones among those who wait**. A request open for 96 hours is proof that a wait exceeded 96.

The program's output says what the slide should say: 7 in every 10 are done within 2 hours; 2 in every 10 exceed 80 hours, and we do not yet know by how much.

```svg alt="Stepped curve: 100% waiting at the start, 30% after 2 hours, 20% after 80 hours, and two requests still open at 96 and 120 hours" legenda="Each step is someone leaving the queue. The red circles are open requests: the curve passes through them without falling. The mean of the closed ones does not see this stretch."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M52 30V188H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="46" y="193" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="46" y="118.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="46" y="43" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="52.0" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="156.0" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="260.0" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">80</text><text x="364.0" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">120</text><path d="M52.0 38H54.6V98.0H57.2V143.0H260.0V158.0H364.0" fill="none" stroke="#facc15" stroke-width="3.5"/><circle cx="301.6" cy="158.0" r="7" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><circle cx="364.0" cy="158.0" r="7" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="74" y="72" font-size="15" fill="#34d399" text-anchor="start">7 of 10 leave</text><text x="74" y="92" font-size="15" fill="#34d399" text-anchor="start">within 2 hours</text><text x="332.8" y="142.0" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">still open</text><text x="218" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">hours since the request</text><text x="14" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">who is still waiting</text></svg>
```

::: limite When the curve misleads as well
The method assumes that requests open on closing day do not differ from the others for a reason linked to how long they will still take. If the system closes unanswered tickets by itself, or if the team holds back the difficult ones, the assumption falls. And with ten requests the curve is a rough drawing. The relation between the age of open items and the time of completed ones is the subject of [aula:littleproc].
:::

There is a quieter way to make a wait disappear. Antonio Castellanos, Galit Yom-Tov and Yair Goldberg studied customer service by text message in 33 companies. Among people who abandoned the queue, 69.5% left **without saying so**, and the system treated them as served or wasted the time of whoever was going to reply [@castellanos2024, p. 1]. An internal ticket has an owner and an address, so the case is milder. The question still fits: of the tickets closed as "no response", how many people had solved it some other way?

## Two days of gain that nobody produced
The challenge in the first pass arrived at 2 days, with a warning: if the best organised teams joined first, even those 2 days may have another origin. Look at the opposite case, which is more treacherous. The teams that joined were those **in crisis**.

The simulation creates 2,000 teams. Each has its own pace, around 9 days, and a luck that changes every quarter. In the second quarter, all of them improve by 2 days, for a general reason. The platform **does nothing**. The 600 teams with the worst time in the first quarter are persuaded to join.

```python rodar
import random


def teams(how_many, seed):
    luck = random.Random(seed)
    result = []
    for _ in range(how_many):
        pace = luck.gauss(9, 1.5)
        before = pace + luck.gauss(0, 1.65)
        after = pace - 2 + luck.gauss(0, 1.65)
        result.append((before, after))
    return sorted(result, reverse=True)


def mean(group, column):
    return sum(t[column] for t in group) / len(group)


everyone = teams(2000, 1)
users, outside = everyone[:600], everyone[600:]
drops = []
for name, group in (("users", users), ("outside", outside)):
    b, a = mean(group, 0), mean(group, 1)
    drops.append(b - a)
    print(f"{name}: from {b:.1f} to {a:.1f} days")
print(f"difference: {drops[0] - drops[1]:.1f} days")
```

Users fell by more than 3 days. Those outside, by less than 1.5. The difference is 2.1 days, almost the same as in the lesson, and the platform is a button that is switched off.

What happened? Some of the chosen teams were having an unlucky quarter. The bad luck does not repeat, and they return to their own pace. Those outside had a little good luck, and return as well. Subtracting one group from the other does not remove this, because the defect lies in the **choice** of who joins.

It is regression to the mean, the same thing that makes a board think that telling people off works, in [aula:execpainel]. The guide by Baker and colleagues describes the condition in general: if the choice of who joins depends on a passing shock in the period before, the comparison holds only under stronger assumptions [@baker2025, p. 10].

Three questions catch this error before the slide:

1. **Why did these teams join now?** "Because they were behind" is the dangerous answer.
2. **How were they a year ago?** If the time was already 9 days and went to 11.6 only in the last quarter, the baseline is a peak.
3. **What happened to teams equally behind that did not join?** That is the comparison group.

## When everyone uses it, compare with the line that was already falling
The bank in the first pass made its five teams use the platform. Nobody was left outside, and subtracting groups becomes impossible. What remains is time.

The naive way compares the mean before with the mean after. Here is an invented case, with lead time in days, month by month. Compulsory use began in the seventh month.

| Six months before | Six months after |
|---|---|
| 12.0 · 11.8 · 11.3 · 11.2 · 10.7 · 10.5 | 10.1 · 9.6 · 9.2 · 8.9 · 8.6 · 8.2 |

The mean falls from 11.25 to 9.1. That is 2.15 days, and it makes a fine slide. But the time was **already falling** before, by about 0.31 days a month. Extend that line: with no platform at all, it would reach the twelfth month at 8.6. What was observed was 8.2. On average, the six months were only 0.28 days below the line. Almost all of the announced gain is the continuation of what was already happening.

The technique is called an **interrupted time series**, and public health uses it when a law applies to a whole country. The tutorial by James Lopez Bernal, Steven Cummins and Antonio Gasparrini gives the rules that prevent self-deception. The date of the change has to be clear. The expected form of the effect, a step, a new slope or a delay, is chosen **before** looking at the data. Seasons and other events of the same period have to be considered. There is no magic number of points, and short series have little power [@bernal2017].

Six months on each side is not much. The greatest enemy is whatever happened in the same month: a reorganisation, an end-of-year freeze, a new team. A second measure helps to catch it. Choose something that the platform should **not** change, such as the time to contract a supplier. If that fell too, the cause lives elsewhere.

This is a good practical reason against compulsory use on day one. Whoever obliges everyone at once loses, along with choice, the chance of knowing whether it worked.

## Joining in waves complicates the subtraction
Hardly any platform reaches everyone on the same day. One team joins in January, another in April, and some never do. It looks excellent for comparing. It also sets a trap that economics described well only a few years ago.

Look at three fictional teams, with lead time in days.

| Team | 1st quarter | 2nd quarter | 3rd quarter |
|---|---|---|---|
| Cards, joins in the 2nd | 10 | 8 | 4 |
| Insurance, joins in the 3rd | 10 | 10 | 8 |
| Branch, never joins | 10 | 10 | 10 |

The platform helped both, and Cards' gain grew with practice. Someone wants to know the effect on Insurance and uses Cards as the comparison, because "Cards was already a user and its situation did not change". Insurance fell by 2 days in the 3rd quarter. Cards fell by 4. The sum gives $-2-(-4) = +2$: the platform would have **delayed** Insurance by two days.

The error is to use as a yardstick someone who is still changing because of the same platform. With Branch as the comparison, the effect on Insurance is 2 days fewer, and on Cards, 2 and later 6.

The solution by Brantly Callaway and the Brazilian Pedro Sant'Anna is to organise the calculation by entry cohort. Each cohort is compared only with those who have not joined yet or never joined, and then the results are combined with declared weights [@callaway2021, p. 1]. The practical guide by Andrew Baker and colleagues sums up the spirit: even complicated designs are sums of comparisons between two groups at two moments, and each one has to make sense on its own [@baker2025, p. 2].

::: debate How much does this matter in practice?
The discovery caused alarm. Peter Hull redid 1,430 analyses from 116 economics papers with the old method and the new ones. The sign of the result switched in 12% to 14.9% of cases, some of it pure noise, and he concludes that the problem may be less serious in practice than in theory [@hull2026, p. 1-2]. It is a text from November 2026, not yet peer reviewed, made with the help of artificial intelligence.

The two things coexist. On average across papers, the scare was too great. In your company, with four teams and a growing effect, the trap in the table is quite likely, and avoiding it costs no more than choosing another row for the comparison.
:::

# linhas
## How much ten requests allow us to say, with the sum laid open
The fourth line sums up the ten with a median. This is the interval promised in "Predict".

::: teorema Interval for the median without assuming the shape of the data
Let $n$ waits be independent, from the same source, with median $\theta$ and a continuous distribution. In order, $X_{(1)} \le \dots \le X_{(n)}$. Then, for $k < n/2$,
$$ \Pr\left[X_{(k)} \le \theta \le X_{(n+1-k)}\right] = 1 - 2\sum_{i=0}^{k-1}\binom{n}{i}\frac{1}{2^n} $$
:::

::: demonstracao
Count how many of the $n$ waits fell below $\theta$. Each one does so with chance $1/2$, by the definition of the median, and the count $B$ is binomial. The value $X_{(k)}$ exceeds $\theta$ exactly when fewer than $k$ waits fell below, that is, $B \le k-1$. On the other side, $X_{(n+1-k)}$ falls below $\theta$ when fewer than $k$ were above, and that has the same chance, by symmetry. The two events do not occur together. Subtract both chances from 1.
:::

With $n = 10$ and $k = 2$, the sum gives $1 - 2 \times 11/1024 = 97.9$%. Rounded hours produce ties, and then the confidence is at least that. Alameda's interval runs from 1 to 96 hours.

Change only the size. With 100 requests and the same proportions, the interval stays among the low values, and "2 hours" becomes a supported statement. The lesson for the dashboard is direct: **beside every median, write how many cases it came from.** Below about thirty requests, show the points, and not the summary. The thirty is a habit of this lesson, and not a proven limit.

The tail asks for even more data. To speak of the p99, the time that only 1 in 100 exceeds, ten requests say almost nothing. That subject is in [aula:percentil].

## What subtracting groups really measures
Let $U_0, U_1$ be the mean times of users, before and after, and $F_0, F_1$ those of teams outside. Call $U_1^{*}$ the time that users **would have** had in the second period without the platform. Nobody saw $U_1^{*}$.

::: teorema The difference of differences is the effect plus an error with a name
$$ (U_1 - U_0) - (F_1 - F_0) = \underbrace{(U_1 - U_1^{*})}_{\text{effect on users}} + \underbrace{(U_1^{*} - U_0) - (F_1 - F_0)}_{\text{difference in trend}} $$
:::

::: demonstracao
Add and subtract $U_1^{*}$ in the first bracket on the left-hand side and regroup.
:::

It is only algebra, and it settles the argument. The number calculated equals the effect **if, and only if**, the second part is zero: without the platform, both groups would have changed by the same amount. The name of that assumption is **parallel trends**. It does not require the groups to be alike. It requires them to change alike [@baker2025, p. 8]. And it cannot be proved, because it involves what did not happen.

```svg alt="Users fall from 10 to 6 days; those outside, from 9 to 7; a dashed line parallel to the outside one takes users from 10 to 8" legenda="The dashed line was never observed: it is the outside one, shifted. The 2-day effect is the distance between it and the green one. If the dashed line were steeper, the effect would shrink."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M70 82L270 146" stroke="#6aaeff" stroke-width="3.5"/><path d="M70 50L270 114" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="7 5"/><path d="M70 50L270 178" stroke="#34d399" stroke-width="3.5"/><path d="M282 114V178" stroke="#facc15" stroke-width="4"/><path d="M276 114h12M276 178h12" stroke="#facc15" stroke-width="3"/><circle cx="70" cy="50" r="6" fill="#34d399"/><circle cx="70" cy="82" r="6" fill="#6aaeff"/><circle cx="270" cy="114" r="6" fill="#a9b7c6"/><circle cx="270" cy="146" r="6" fill="#6aaeff"/><circle cx="270" cy="178" r="6" fill="#34d399"/><text x="58" y="55" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">10</text><text x="58" y="87" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">9</text><text x="296" y="118" font-size="15" fill="#a9b7c6" text-anchor="start">8, assumed</text><text x="296" y="151" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2 days</text><text x="256" y="200" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">users: 6</text><text x="78" y="165" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">outside: from 9 to 7</text><text x="70" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">before</text><text x="270" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">after</text><text x="14" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">lead time, in days</text></svg>
```

The assumption weakens precisely when someone chooses who joins. If the choice depends on an especially bad quarter, it fails, as the simulation showed [@baker2025, p. 10].

**"But I looked at the past, and the lines moved together."** It helps, and proves less than it seems to. Jonathan Roth, Pedro Sant'Anna, Alyssa Bilinski and John Poe explain why. With few data, the test of the past lets important differences through. A difference in trend that the test would catch only half the time also makes you find a false effect half the time [@roth2023, p. 30]. In simulations based on published papers, deviations of that size produced errors as large as the estimated effect, or larger [@roth2023, p. 31].

What to do, then, with Alameda's 2 days? Say how much error would overturn them.

| If, without the platform, users had improved... | The effect would be |
|---|---|
| as much as the others | 2 days |
| half a day more than the others | 1.5 days |
| 1 day more | 1 day |
| 2 days more | none |

And put beside it what is known: in the previous year, by how much did users improve more than the others? If it was half a day, the honest sentence is "from 1.5 to 2 days, if the past is a guide". It is less showy and it survives a question.

### The sum is older than the spreadsheet
The guide by Baker and colleagues dates the first applications of the idea to the 1840s, with the physician Ignaz Semmelweis, and to 1855, with John Snow [@baker2025, p. 1]. These are two names from the history of public health, from a time without computers or regression. The sum fitted into four means, and it still does.

What has changed since then is the demand to say **why** the comparison group serves as a yardstick. For Alameda, that story has to answer three things: how the outside teams came to be there, whether anything else changed on one side only and whether they used the platform indirectly, by asking a colleague for a favour. A table of four numbers without that story is arithmetic.

## How many requests it takes to see half a day
In December, the board asks whether October's change worked. Before answering, work out whether there would be any way of knowing. Suppose two groups of the same size $n$, with standard deviation $\sigma$, and a true effect $\delta$. To detect $\delta$ 80% of the time, with the usual criterion of 5% false alarms, the approximate sum is

$$ n \approx \frac{2\,(1.96 + 0.84)^2\,\sigma^2}{\delta^2} \approx \frac{16\,\sigma^2}{\delta^2} $$

It comes from a modest idea. The difference between two means wobbles with a deviation of $\sigma\sqrt{2/n}$. To be seen, it has to be worth about 2.8 times that wobble. Isolating $n$ gives the formula.

Give the bank's lead time a deviation of 3 days. To see a difference of 1 day, you need about 141 pieces of work in each group. To see half a day, 565. Halving the effect **quadruples** the sample.

At the window the opposite happens. The wait fell from 4 days to 2 hours in some of the cases: the effect is enormous, and a few dozen are enough to see it. The practical rule is to state, together with the measure, the smallest effect it could have shown. "We saw no difference" and "there was no way to see a difference smaller than 2 days" are very different sentences for someone about to cut a budget.

Waits have a long tail, and the formula assumes well-behaved means. With tails like these, it is optimistic. Treat the result as a floor.

## An hour of waiting is not an hour lost
The third question asks for money. The shortcut is to multiply waiting hours by salary. It is wrong in both directions. While Tainá waited 120 hours, she did not stare at the wall: she did something else. And, at the same time, something that depended on her stopped, which may cost far more than the salary.

Separate three parts:

- **Attention**: minutes of people's time spent asking, chasing, explaining again and picking up what was left half done. Multiply by the hourly cost.
- **Delay**: what the delivery failed to earn while it waited. This is the cost of delay, from [aula:atrasocusto].
- **Work at the window**: Rute's hour, plus what she did not do.

The attention part is the hardest to see, and it holds a trap. It seems natural to suppose that a person interrupted by a stalled ticket takes longer. Gloria Mark, Daniela Gudith and Ulrich Klocke ran an experiment with office tasks and found the opposite: people who were interrupted finished **faster**, with no detectable loss of quality, and reported more stress, more frustration, more time pressure and more effort [@mark2008, p. 107]. People compensate by rushing. The stress appeared after as little as twenty minutes [@mark2008, p. 110].

It is a laboratory experiment, a short one, with tasks of answering messages. It does not measure a three-month project. What it takes off the table is the certainty that the cost of chasing a request will show up in hours worked. It may show up in the tiredness of the person chasing. So, instead of turning interruptions into money with a factor taken from a slide, count the chasers per request, "I asked four times", and ask five people how their week was. It is a smaller figure, and a true one.

Now the point at which the platform pays for itself. Let $F$ be the monthly cost of the platform team, $N$ the requests per month, $c_g$ the cost of people per request at the window and $c_s$ in self-service, $d$ the cost of a day of delay per request and $\Delta$ the days saved. It pays when

$$ N\,(c_g - c_s + d\,\Delta) \ge F $$

Put in invented figures. The platform costs 180 thousand a month. A request at the window consumes 900 in people's hours; at the counter, 40. Without counting delay, it takes $180,000/860 \approx 210$ requests a month. Alameda has **ten**.

With ten requests, the saving in work is 8.6 thousand. The other 171.4 thousand have to come from delay avoided. That is about 4 days per request, and each day would have to be worth some 4,200. It may be, if each environment unlocks a product. It may not be. What is certain is that "we save working hours" does not sustain this platform, and the finance director will do this sum in two minutes.

::: exemplo The sentence that survives the finance director
"The platform costs 180 thousand a month. The work it avoids pays for 8.6 thousand. The rest is justified if each day of waiting for an environment costs at least 4,200. For the last three requests, the product department estimates 9 thousand, 6 thousand and zero. With ten requests a month, we are at the limit. With thirty, it pays comfortably."
:::

The number of requests matters more than any other assumption. With the same costs and about 4 days saved per request, this is what a day of delay would have to be worth for the platform to break even:

| Requests per month | Work avoided | What each day has to be worth |
|---|---|---|
| 10 | 8.6 thousand | 4,230 |
| 30 | 25.8 thousand | 1,269 |
| 100 | 86 thousand | 232 |
| 300 | 258 thousand | nothing: the work already pays |

Show the table, and not the row you like best. It turns an argument about faith in platforms into a question that can be checked: how many requests do we expect next year, and why?

The whole cost includes the users: time to learn, to migrate and to maintain what the platform does not cover yet. The British manual asks for the same, adding up all channels and the support [@gdscost]. The cost per unit of what the customer receives continues in [aula:unitario] and in [aula:custotransacao].

## Opening the wait into steps shows who is not in the room
Rute worked for 1 hour and the request took 120. The share of work is below 1%. Hiring another Rute would reduce at most the part of the queue that is a shortage of people. To find out, record four times per request, and only four: asked, someone looked, ready, the person used it.

| Stretch | Question it answers | Likely repair |
|---|---|---|
| asked until someone looked | Does the request know where to go? | form, single queue, notification |
| looked until ready | Is it work or is it back and forth for information? | ask for everything at once, written rule |
| ready until used | Did the person know? Did they manage? | notification, instructions on the screen |

The third stretch is hardly ever measured. An environment ready on Friday night and discovered on Tuesday has four days of waiting that the platform swears do not exist. The full map, with work and queue at each step, is in [aula:vsm].

A Brazilian dissertation shows the effect of opening up the number. Emanuel Galhardo de Oliveira measured software delivery at a large financial institution, at the University of Brasília. Lead time averaged 9 days, and most of it was in the deployment phase, after the code was ready [@galhardo2025, p. 92]. Release processes with several manual approvals held back progress [@galhardo2025, p. 92]. A team that saw only the 9 days might have asked for faster programming.

## Promise a range, and say what happens outside it
The fifth line turned the median into a promise. An honest promise has three pieces: for whom, how long in most cases, and what to do when it goes beyond that.

| Version | What it says | What the reader understands |
|---|---|---|
| Original slide | "here, an environment takes 2 hours" | mine takes 2 hours |
| With the mean | "on average, 30.6 hours" | mine comes tomorrow |
| With the range | "common request: within 2 hours 9 times out of 10. With customer data: up to 5 days. Beyond that, call Rute, who answers the same day" | I know which queue I am in and what to do |

The third can only be written after separating the types of request, and it obliges the platform to say **beforehand** which queue each person will fall into. That settles much of Tainá's anger. She did not complain about waiting five days. She complained about reading "2 hours". When the promise becomes a target with consequences, the right vocabulary is that of [aula:slxkpi].

## The wait is divided between teams in a way the mean does not show
Add up the hours by team, and not by request. At Alameda, imagine that all three window requests came from currency. Then currency carries 97% of the bank's waiting hours. The platform has a problem with **one** team, probably because it handles data that the others do not.

If the three came from three teams, the repair would be different. The sum is the same in both cases. So, beside the time, publish the share of waiting of the team that waits most, with the question "what is different about it?".

Beware of a hurried reading. The team that waits most may be the one that asks most, the one with the most delicate work or the one with the fewest people with time to learn the button. A distant office, a different timetable or a screen with no accessible version shows up here before it shows up in a complaint. The number points to whom to talk to. It does not say whose fault it is.

## The measure's record, filled in
| Field | Alameda, October |
|---|---|
| Decision | Automate approval of common cases or reserve an hour a day of Rute's time |
| Clock | From the request to first use, in elapsed hours |
| Cases | 10 requests; none open on closing day |
| Counter | 7 of 10; from 1 to 2 hours |
| Window | 3 of 10; 80, 96 and 120 hours; stopped at approval |
| Abandoned | 1 screen started and not finished; reason unknown |
| Beside it | Failed changes: 2 of 31; satisfaction: conversations with 5 teams |
| Comparison | Teams outside the platform; those with most deadlines falling due joined first |
| What we do not say | That the platform caused the fall in lead time |
| Cost | 180 thousand a month, plus 3 hours of Rute's time |
| Review | In January, with at least 30 requests |

The row "what we do not say" is the rarest in reports and the one that buys most trust.

# quebre
## The tool that "everyone knows makes you faster" made half of them faster
The compulsory use in the first pass produces a number that could not be anything else. There is a more polite error: choosing a measure whose result you are sure of and stopping at the first favourable chart. The study of continuous integration shows what appears when someone does not stop.

Only half of the projects with a detectable change began to deliver faster. At the earlier step, accepting the contribution, it was worse: among the 63 projects with a significant difference, in 46, or 73%, acceptance was faster **before** the service [@bernardo2023, p. 13]. Releases did not come out more often. Each one became larger [@bernardo2023, p. 14].

So is the service no good? The authors do not say that. The main gain, for them, is processing more contributions in the same period and deciding better about each one [@bernardo2023, p. 1, 15]. The tool improved something valuable that was not what had been promised. **Those who measure only the promise conclude that it failed; those who do not measure the promise repeat the advertisement.**

The study has a weakness that the authors themselves point out. Projects mature, and an older project is slower with or without the service. Yunfang Guo and Philipp Leitner went to check. They redid the sums with the same data, then with a method that separates the previous trend, then with new projects and, finally, with 28 projects that never adopted the service. The main finding held: delivery time changes little with adoption. The comparison group added a piece. Only adopters came to handle more contributions per release. And an explanation stronger than the tool appeared: a contribution accepted shortly before a release goes out soon, and one that arrives shortly after waits for the next [@guo2019].

In other words, what governed the clock most was **how often releases were made**. A platform team that looked only at its own tool would optimise the wrong piece.

The work began as a master's dissertation at the Federal University of Rio Grande do Norte, in Brazil, in 2017. It also measured how many contributions already accepted missed the next release and were left for another: a median of 13.8% before, 24% after [@bernardo2017]. It is a good example of a measure a platform could copy, because it describes what people feel: "it was ready, and it did not go out".

## The sector's largest survey found gain and loss on the same page
The 2024 DORA report asked about internal platforms. People who use one reported individual productivity 8% higher, team performance 10% higher and organisational performance 6% higher. In the same analysis, throughput of changes was 8% **lower**, and stability, 14% **lower** [@dora2024, p. 49]. The report calls this surprising.

The explanations offered are hypotheses, and the text presents them as such. More systems along the way may add handoffs. The ease of putting things right may encourage riskier changes. Or the arrow points the other way: unstable organisations create platforms to cure themselves [@dora2024, p. 53-54]. The last is the trap of the teams in crisis, stated by those who did the research.

One detail speaks to the bank that obliged its five teams. Among those required to use **only** the platform for everything, throughput was 6% lower [@dora2024, p. 53].

::: limite How to read a report like this
These are answers to a questionnaire, at a single moment. Eighty-nine per cent of people said they use a platform, under a definition the report itself calls broad [@dora2024, p. 50]. The "no platform" group is small and probably different. The language of the text is that of cause; the design allows us to speak of association. Google, which publishes the report, sells cloud services. Use it to choose what to measure at home: if you follow only satisfaction and perceived productivity, the fall in stability passes underneath.
:::

## Inside Google, changing tools is tiring too
Lan Cheng and colleagues followed the same people over time, at Google, with 39 factors and a question about their own productivity. Comparing each person with themselves removes whatever does not change in them. Sixteen factors were linked to perceived productivity [@cheng2022, p. 7].

Three of them matter to a platform team. Long builds count against it. Having to learn a new platform, tool or infrastructure counts against it. And the pace of change of the tools hinders on both sides: too fast and too slow [@cheng2022, p. 8].

The second finding rarely enters the sum. Every migration promoted by the platform is a learning cost for dozens of teams, and it arrives before the gain. The largest effect in the study, incidentally, was not about tools: it was satisfaction with the quality of the code [@cheng2022, p. 8].

The limit is twofold. The measure is what people say about themselves. And the model explains about 10% of the variation [@cheng2022, p. 7]. Productivity remains, for the most part, something these 39 factors do not reach.

## The gain that vanishes in two months and the bill that stays
A recent case shows why the following month will not do as proof. Hao He and colleagues compared open projects that adopted a programming assistant based on artificial intelligence, Cursor, with similar projects that did not.

In the first month, lines added rose by 281%. In the second, by 48%. After that, the gain in speed no longer appeared. Warnings of problems in the code rose by 30%, complexity by 42%, and those increases **stayed** [@he2026, p. 8]. The authors link one thing to the other: more complex code slows down what comes next [@he2026, p. 2].

These are open projects on GitHub, with a tool that changes quickly. The groups may have used other assistants without leaving a trace, as the paper recognises [@he2026, p. 7]. The lesson in method serves any platform: **set the date of the second measurement before the first**, six months away or more, and put a measure of quality beside the one of speed.

The opposite path exists too. Erik Brynjolfsson, Daniel Rock and Chad Syverson propose that a broad technology seems to yield little at first, because the organisation is spending on learning and on processes that nobody accounts for, and seems to yield too much later, when it reaps [@brynjolfsson2021]. The drawing resembles the letter J. Their model is about a country's economy. Applied to internal platforms, the J is still a hypothesis: the review by Mateen Ali Anjum, with 88 sources, found none that measured it [@anjum2026, section 4.5.2].

This creates a problem of honesty. "It will get worse before it gets better" may be true and may be the perfect excuse. The difference lies in writing beforehand: how much worse it may get, until when, and what would make us stop.

## The before and after that nobody can pull apart
At the financial institution studied at the University of Brasília, a table compares the situation before and after adopting the DORA metrics. Lead time was "weeks to months" and became "days or a few weeks" [@galhardo2025, p. 89]. The text attributes the transformation to adopting the metrics.

Read it with this lesson's questions. Before, lead time was not measured, and the baseline is memory. There is no group that went without. The metrics arrived after years of work on DevOps, made a priority in 2018 [@galhardo2025, p. 1]. And the most valuable part of the work is the voices that contradict the table. One person in development said that there are metrics now, and that practices and culture have not changed significantly. One person in operations said that responses are still slow [@galhardo2025, p. 92-93].

The author records both things, and that is the merit. The error would belong to a reader who took only the table to the board. Anjum's review considers attribution an unsolved problem in the whole field: a new tool, a reorganised team and a revised process happen at the same time [@anjum2026, section 4.5.3].

## The government's oldest platform, measured by audit
Long before the cloud, governments tried the same idea with payroll, purchasing and accounting: bringing together in one centre what each ministry did alone. The name is a **shared service centre**. It is an internal platform with twenty years of independent audit, something software engineering does not yet have.

In the United Kingdom, five centres examined were expected to cost £0.9 billion. They cost £1.4 billion. The saving planned up to 2011 was £159 million. The two centres still tracking benefits recorded a net cost of £255 million, and only one of the five could show that it had paid for itself [@nao2012, p. 4, 6].

The reasons sound familiar. Services were tailored too much to each customer. The centres preferred attracting customers and changing software to improving things for those already there. And there were no benchmarks of cost and performance to know whether it was going well [@nao2012, p. 6-7]. The recommendation to those audited would fit on a platform team's poster: measure costs and benefits **in the centre and in the customers**, from a clear baseline [@nao2012, p. 8].

A new strategy came later. In 2016, the estimated saving was £90 million, for an investment of £94 million, and only 2 of 26 organisations had adopted the common system by April 2016, the agreed date. There were 888 requests for change outstanding across the two centres [@nao2016, p. 4]. In 2026, the programme was still going, in its third version, with £1.15 billion committed since 2021 [@nao2026, p. 4].

Brazil has its own. ColaboraGov provides administrative services to 13 federal ministries. A study published by the Ministry of Management itself, in June 2026, reports gains, such as accounting reconciliations that went from days to minutes or hours [@colaboragov2026, p. 32]. It also reports what is missing: the monitoring systems are fragmented, which makes it hard to compare indicators and measure gains in efficiency. There is no direct link between the quantity of service provided and the assessment by those who used it [@colaboragov2026, p. 34]. It is rare for a public body to write this about itself, and it is the right list to begin with.

::: debate To oblige or not to oblige?
The two largest pieces of evidence in this lesson disagree. Among the people surveyed by DORA, being obliged to use only the platform goes with less throughput [@dora2024, p. 53]. The British audit saw the opposite: because participation was voluntary, three of the five centres did not attract the customers they expected, two had close to half of their capacity idle, and the text recommends seeking the authority to make use compulsory [@nao2012, p. 7-8].

The difference seems to lie in the nature of the service, and this is the lesson's reading. Payroll has gains of scale and almost no advantage in being different. Delivering software is the reverse: variety is part of the work. Before obliging, ask whether the gain comes from **everyone doing the same**. If it does, obligation may be what is missing. If it does not, it hides the defect.
:::

## Each measure has a cheap way to improve with nothing improving
The general behaviour of people measured by a target is in [aula:goodhart]. What matters here is the specific list, because those who build the platform also control the record. Anjum's review recalls two cases: deployment frequency rises when someone splits one deployment into several, and the failure rate depends on who defines "failure" [@anjum2026, section 4.4.4]. The others are this lesson's examples.

| Measure | How it improves with no improvement | What gives it away |
|---|---|---|
| Wait of the request | closing and reopening the ticket | repeated requests from the same person within a few days |
| Self-service | taking the difficult request off the screen | a fall in the number of types offered |
| Adoption | counting anyone who logged in once | who came back the following month |
| Completion | counting the start only at the last screen | a start recorded past the middle of the path |
| Failed changes | calling it an "adjustment" | corrections published in under a day |
| Satisfaction | asking right after a success | the share who answered, and at what moment |

None of these requires bad faith. A system that closes tickets idle for three days does the first by itself, with the best of intentions. The defence is to have on the sheet, beside each number, the column on the right.

## Measuring the wait can turn into measuring the person
The times that open the wait into steps have names on them. Who looked at the request at 2 p.m., who was slow to answer, who used the environment and who did not. In a few clicks, the measure of the platform becomes Rute's timesheet.

The team at Meta that created a measure of the time spent writing each change faced this in the design. The measure serves tools and workflows, and not the assessment of people. The paper states that access and privacy restrictions prevent its use in performance reviews [@beller2026, p. 4]. That is the company's own word, and the promise that matters is the technical one: the access does not exist, instead of "we ask people not to look".

The same work shows what is gained when trust exists. To find out whether an improvement helped, the team **randomised** where to apply it. Writing time fell by 14% [@beller2026, p. 1]. With no choice of who joins, there is no trend to argue about. A platform is one of the rare places in a company where randomising is cheap: release the new feature to half of the teams this fortnight and to the other half in the next.

In Brazil, data about the work of an identifiable person are personal data. What to collect, for how long and who sees it is in [aula:dadospessoastime]. What happens to people measured by task is in [aula:prodindividual].

## When the platform does well and the bank does badly
There is also the improvement paid for at another desk. If the third option of the dilemma, releasing everything and checking on Friday, is chosen, the mean wait falls to 1.6 hours. It is the best number of the year. The risk of a week with customer data in a wrong environment appears on no row.

Every measure of speed needs a neighbour that gets worse when speed is bought with carelessness: failed changes, environments left open with no owner, pending exceptions. And every measure of the platform needs one from the side of those who answer for it. Ask Rute which number would let her sleep, and put that one on the slide as well.

# agora
## Exercises, from the month's sum to the proof
::: exercicio Which lever to pull?
A platform receives 200 requests a month. Sixty per cent help themselves and wait 3 hours on average. The rest wait 50. There is money for one of two things: taking self-service to 75% or cutting the wait at the window to 30 hours. Which lowers the mean more? What may go wrong in each sum?
:::

::: solucao
Today: $0.6 \times 3 + 0.4 \times 50 = 21.8$ hours. With 75%: $0.75 \times 3 + 0.25 \times 50 = 14.75$. With a window of 30: $1.8 + 12 = 13.8$. The second wins by a little.

The first assumes that the 30 requests that move will wait 3 hours. If they are a little more complex and take 8, the mean goes to $(120 \times 3 + 30 \times 8 + 50 \times 50)/200 = 15.5$. And the 50 that stay may be the hardest, with a wait above 50. The second assumes that the queue shortens evenly. The difference between the two is smaller than the uncertainty of the assumptions. Decide on something else: which of them still works when requests double?
:::

::: exercicio Rewrite the sentence on the slide
A slide says: "the platform serves 95% of requests in 1 day". You find out that the clock starts at approval, that cancelled requests were left out and that there are 40 requests a month. Rewrite it with what you know and list what remains to be asked.
:::

::: solucao
"Once approved, 38 of October's 40 requests were served within 1 day. We do not measure the time until approval, nor how many requests were cancelled."

Still missing: how long approval takes; how many cancelled and why; who the other 2 are and how long they waited; and whether the clock stops when it is ready or when the person uses it. The new sentence is less pretty and points to the next piece of work. If approval takes a week, the possible gain lies entirely outside the number the slide showed.
:::

::: exercicio The report that improves in the worst month
In November, 6 requests closed at 2, 2, 3, 4, 5 and 60 hours. Another 4 have been open for 70, 90, 100 and 110 hours. Work out the mean of the closed ones and the curve of who is still waiting. Write the sentence for the report.
:::

::: solucao
The mean of the closed ones is $76/6 \approx 12.7$ hours.

On the curve, 10 begin waiting. At 2 hours, 2 of 10 leave: 80% go on. At 3, 1 of 8 leaves: 70%. At 4, 1 of 7: 60%. At 5, 1 of 6: 50%. At 60, 1 of 5: 40%. After that nobody leaves, and the curve stops at 40%.

Sentence: "half of the requests are resolved within 5 hours; 4 in every 10 have passed 60 hours and are still open, the oldest for 110. The mean of the closed ones, 12.7, does not serve as a summary of this month."
:::

::: exercicio How much trend overturns the gain?
Teams on the platform went from 12 to 7 days. Those outside, from 10 to 8. In the previous year, with no platform for anyone, the former improved by 2 days and those outside by 1. Work out the simple difference, the one corrected for the past trend, and say what each assumes.
:::

::: solucao
Simple difference: $(12-7)-(10-8) = 3$ days. It assumes that both groups would change by the same amount.

In the previous year, the first group improved by 1 day more. If that continued, 1 of the 3 days would come from there, and the effect would be 2. This version assumes that the **difference in trend** repeats itself. That is also an assumption, and it may fail: perhaps the first group had already picked what was within reach, and the trend was about to end.

The defensible answer is a range, from 2 to 3 days, with both assumptions written down. Answering only "3" or only "2" hides the choice.
:::

::: exercicio Everyone uses it. Now what?
Use of the platform became compulsory in July. Lead time, in days, from January to June: 9.0 · 9.1 · 8.9 · 9.0 · 9.1 · 8.9. From July to December: 9.8 · 9.5 · 9.0 · 8.2 · 7.6 · 7.1. The manager compares the means, 9.0 and 8.5, and says "half a day of gain". What would you say?
:::

::: solucao
Before, the line is flat at 9.0. After, there are two things. A jump upwards in July, of 0.8 days, and a fall of more than half a day a month. The mean of the second half, 8.53, mixes the worsening and the improvement and describes neither.

The better sentence: "for the first two months it was up to 0.8 days worse; by December it was 1.9 days better than the level of the first half, and still falling". It is compatible with learning, and the drawing resembles the J.

It remains to rule out another cause at the same time: December usually has smaller changes or a freeze period. Compare with December of the previous year and with a measure the platform does not touch. And ask what July and August cost, because someone delivered late so that the curve could come down.
:::

::: exercicio Prove that the mixture can worsen both parts and improve the whole
Show, with the formula $m = p\,m_1 + (1-p)\,m_2$, that the overall mean can fall while the waits at the counter and at the window **rise**. Give an example with numbers and the exact condition.
:::

::: solucao
Let $p, m_1, m_2$ be before and $p', m_1', m_2'$ after, with $m_1' > m_1$ and $m_2' > m_2$. The mean falls when $p'm_1' + (1-p')m_2' < p\,m_1 + (1-p)\,m_2$. Isolating $p'$, with $m_2' > m_1'$:
$$ p' > \frac{m_2' - m}{m_2' - m_1'} $$
There is a possible $p'$, that is, one no greater than 1, whenever $m_1' < m$: the counter's new wait has to be smaller than the old mean.

Example: before, 50% at the counter with 2 hours and 50% at the window with 40, mean 21. After, 80% at the counter with 4 and 20% at the window with 50, mean 13.2. The limit is $p' > (50-21)/(50-4) = 0.63$. Each channel got worse, and the total improved by almost 8 hours.

This is Simpson's paradox, from [aula:taxabase]. Neither reading lies. To someone deciding where to invest, the total shows that moving people paid off. To someone at the window, the service got worse, and the total is no comfort.
:::

## A qualifying case: renew or close the Baobab platform
The transport company Rota Clara and all the numbers are invented. The internal platform, Baobab, is two years old. On Thursday the board decides whether to renew its budget of 300 thousand a month. Write one page.

**Facts.**
1. Lead time for the 14 teams that use it fell from 15 to 8 days in two years. For the 5 that do not, it fell from 9 to 7.
2. The 14 joined in three waves. Those in the first had the worst times in the company.
3. Since the start, the company has also changed the approval process for changes, for all teams.
4. There are 260 requests a month; 88% without help. The cost of people per request at the window is estimated at 700; at the counter, at 60.
5. Changes that cause a failure went from 6% to 11% in teams that use it. In the others, they stayed at 7%.
6. The satisfaction survey gave 4.4 out of 5, with 31 answers from 160 people.
7. Two large teams have asked to leave. The reason recorded is "lack of flexibility".
8. A supplier offers a similar service for 190 thousand a month, not counting the migration.

::: solucao A defensible answer, and where another good answer would disagree
**Recommendation.** Renew for six months, with three written conditions, and ask the supplier for a trial with one of the teams that want to leave. Do not announce that the platform cut lead time by 7 days.

**What can be said about lead time.** The simple difference is $(15-8)-(9-7) = 5$ days. Fact 2 weakens it: those who were worst had further to return to normal. Fact 3 does no harm if the new approval helped both groups equally, and it probably helped more those with more changes in the queue. The effect lies between something small and 5 days. Comparing the third wave, before it joined, with the first would help to narrow the range.

**What can be said about money.** The work avoided is $260 \times 0.88 \times 640 \approx 146$ thousand a month, if all the counter requests would exist without the platform. Some exist because asking became convenient. At least 154 thousand are missing, and they have to come from delay avoided. That is about 670 per counter request. Ask the operations department for the value of one day for five real deliveries.

**The most serious sign** is fact 5. Failures almost doubled in those who use it and stayed level in those who do not. It may be more change, more risk or weak testing. Condition number one for renewal is to explain this, with ten cases read one by one.

**What fact 6 is worth.** Thirty-one answers out of 160 say what those who answered think. The two teams in fact 7 are probably not there, and they are the conversation of the week.

**Where a good answer may disagree.** Closing is defensible: 300 against 190 thousand, failures rising, customers leaving. Whoever defends this has to count the migration of 14 teams and the learning they would lose. Renewing for two years is also defensible, with the argument that six months neither attract nor keep a good team. In that case, the answer has to say what would make it stop halfway.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Cause | "It fell by 7 days" | Arrives at 5 and has doubts | Explains what weakens the 5 and how to narrow the range |
| Money | Compares 300 and 190 | Works out the work avoided | Separates work from delay and says how much delay has to be worth |
| Risk | Does not see the failures | Mentions the failures | Makes them a condition, with a way to investigate |
| People | "High satisfaction" | Notices the 31 answers | Looks for those who did not answer and those who want to leave |
| Decision | Yes or no | With conditions | With conditions, a date and what would change its mind |

## A small piece of research you can carry out
**Question.** Does showing people which step their request has reached reduce the wait at the window, or only the irritation?

**Method.** For two fortnights, draw at random which requests display the step and which show only "in progress". Measure hours to first use, chasing messages and a score from 1 to 5. Write beforehand what counts as success in each.

**Data.** The request's four times, the channel, the type. No names of those who serve. Tell the teams that there is a test and what will be kept.

**Threats to validity.** Few requests: work out beforehand how many would be needed to see half a day of difference. Colleagues talk, and those who do not see the step ask those who do. Those who serve may give preference to the visible requests, and then the others pay the bill.

**What would change the conclusion.** If the score rises and the hours do not, the screen is a comfort and should be called one. If the hours fall only because the other requests waited longer, there was no gain.

# lembrar
## What is firm and what is still a bet
**Firm.** The result depends on where the clock starts and on including open requests. A mean of two services describes neither. Subtracting one group from the other measures the effect plus the difference in trend, and that is algebra. Choosing who joins by their worst quarter manufactures a gain. Users' impressions and the clock may disagree, as with continuous integration.

**Likely.** Long builds and tests, tools that change too quickly and the obligation to learn something new weigh on developers. The evidence comes from one very particular company, and from self-reports.

**A bet.** That an internal platform, in general, speeds up delivery. The sector's largest survey found less throughput and less stability among users. The 2026 review says that measures specific to platforms, such as the self-service rate, have not yet been validated by independent research [@anjum2026, section 4.4.3].

## Three discussions that continue
**Ask or measure?** Nicole Forsgren and colleagues argue that productivity has several dimensions and that no single measure will do [@forsgren2021]. The team at Meta shows the value of a precise stopwatch for testing a tool [@beller2026, p. 1]. The two positions fit together if each stays in its place: the stopwatch answers a narrow question, with random allocation; the conversation shows which questions to ask. The error is to use the survey score to prove hours, or the hours to prove that the work got better.

**How much method fits in a company?** A platform team is not going to publish in an economics journal. Demanding the academic standard may paralyse it, and dispensing with it allows any slide. The lesson's position: write down the assumption, look for the most similar group that did not use it and say which error would overturn the conclusion. That fits in an afternoon. When the decision is expensive or hard to undo, it is worth randomising.

**Should a platform pay for itself?** A financial reading demands it. Another says that part of it is like the electricity supply: nobody asks for the return on a socket. The second is right about what is compulsory, such as logging access. It becomes an abuse when everything starts to be called essential. Separate the two parts in the budget, and demand a return only on the second.

## What none of these measures reaches
A platform also teaches. Someone who learns to create an environment understands a little about networks, cost and security, and takes it elsewhere. It may do the opposite, and leave a generation of people who know how to press the button and do not know what lies behind it. No clock in this lesson tells the two cases apart.

It also changes relationships. Before the button, currency talked to security every week, well or badly. Afterwards, perhaps they speak only when something goes wrong. It may be a relief. It may be the loss of the only moment when someone explained why that data is sensitive.

Do not invent an index for this. Ask, twice a year, half a dozen people from different teams: what have you learned from the platform, and whom have you stopped talking to because of it? Write the answers beside the numbers, in the same size of type.

## Open questions and how to investigate each one
**Is there really a fall before the gain, and how large is it?** Anjum's review points out that nobody has measured the J in platforms and suggests following productivity throughout the roll-out [@anjum2026, section 4.5.2]. *Method:* entry cohorts on randomly drawn dates, with at least six months before and twelve after. *Data:* lead time, failures, hours of learning. *Threat:* teams talk, and those who are waiting begin to change. *Would change the conclusion:* no fall in the cohorts that joined by random draw.

**Why does stability fall among users?** The DORA report offers three hypotheses and does not choose [@dora2024, p. 54]. *Method:* read a sample of failed changes, without knowing which group they came from, and classify the cause. *Threat:* the platform records failures that nobody saw before. *Would change the conclusion:* the same number of failures, better recorded.

**Does the self-service rate predict anything that matters?** *Method:* follow thirty teams for a year and see whether one quarter's rate anticipates lead time and people staying in the next. *Threat:* good teams have both high. *Would change the conclusion:* the link vanishing when each team is compared with itself.

## A sheet for Monday
1. Write in one sentence where the clock starts and where it stops, from the side of the person in need.
2. Pull last month's requests, **with the open ones**. Draw one point per request.
3. Separate counter and window. Write $p$, the wait at each and how many cases.
4. Choose the three slowest and talk to those who waited and those who served.
5. Record four times per request, with no ranking of people.
6. Before the next feature, draw at random who gets it first.
7. Work out $N\,(c_g - c_s + d\,\Delta)$ against the cost. Say which part sustains the platform.
8. Write the row "what we do not say" and leave it on the slide.

**When not to measure like this.** With half a dozen requests a month, talking to each person teaches more than any curve. In a platform's first months, the question is whether anyone wants it, and not how many hours it saves. And when the decision has already been taken for another reason, such as a regulator's rule, the comparison serves to improve, and not to pretend that there was a choice.
