# ideia
## The score is an estimate with four places to go wrong
"The assistant is right 87% of the time." The sentence sounds like a fact about the assistant. It is a fact about a list of cases, and the assistant is only one of the parts.

Write down what you would like to know. Let $U$ be everything people are going to ask, each question with the frequency at which it appears. Let $y(x)$ be the right answer to question $x$, and $f(x)$ the assistant's answer. What matters is

$$ S = \Pr_{x \sim U}\left[ f(x) \text{ is equivalent to } y(x) \right] $$

Nobody can calculate $S$, because $U$ has not happened yet. The evaluation set swaps each part for something that fits in a file.

::: definicao Evaluation set
It is a list of cases $x_1, \dots, x_n$, each with a reference answer $r_i$ written or accepted by someone, plus a rule that decides whether the system's answer is equivalent to $r_i$. The score is the share of cases in which the rule says "yes".
:::

The swap opens four places to go wrong:

- **choice:** the cases do not look like the use;
- **quantity:** they do, but there are few of them;
- **yardstick:** $r_i$ is not the right answer, or the rule compares badly;
- **independence:** the system, or whoever tuned it, has already seen the cases.

```svg alt="Four bands: choice, quantity, yardstick and seen before, each with a question and a cure" legenda="Read one band at a time: the error, the question that reveals it and what cures it. Only the second improves with more cases of the same kind."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">From use to score, four places to go wrong</text><rect x="12" y="36" width="376" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="26" y="60" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">choice</text><text x="130" y="60" font-size="15" fill="#e6edf3" text-anchor="start">do the cases look like use?</text><text x="130" y="82" font-size="15" fill="#a9b7c6" text-anchor="start">cure: look at the use</text><rect x="12" y="102" width="376" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="26" y="126" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">quantity</text><text x="130" y="126" font-size="15" fill="#e6edf3" text-anchor="start">are there enough of them?</text><text x="130" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">cure: more cases</text><rect x="12" y="168" width="376" height="58" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="26" y="192" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">yardstick</text><text x="130" y="192" font-size="15" fill="#e6edf3" text-anchor="start">is the answer right?</text><text x="130" y="214" font-size="15" fill="#a9b7c6" text-anchor="start">cure: review the labels</text><rect x="12" y="234" width="376" height="58" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="26" y="258" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">seen before</text><text x="130" y="258" font-size="15" fill="#e6edf3" text-anchor="start">did someone know them?</text><text x="130" y="280" font-size="15" fill="#a9b7c6" text-anchor="start">cure: keep a part aside</text><text x="200" y="318" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">More cases cure only the second</text></svg>
```

More cases cure only the second. If the list forgot fines, ten thousand more cases about opening hours make the omission more convincing. It is the first question to ask about a poor score, and about a good one too: in which of the four places could it be wrong?

## "Golden" is a promise that somebody signed
The name suggests gold: something beyond argument. The field that has used such lists the longest learnt to argue early.

In document search, test collections hold questions, texts and one person's opinion of which texts are useful. It was already known that two people mark different texts. Ellen Voorhees, of the United States standards institute, asked what damage that did. She ranked the systems again using different sets of judgements. The order barely moved, despite large differences between them [@voorhees2000]. The result is reassuring and narrow: it holds for **comparing** search systems. It does not say that each one's score was right.

Twenty-one years later, Curtis Northcutt, Anish Athalye and Jonas Mueller looked for wrong labels in ten of the most widely used test sets for images, text and sound. They estimated at least 3.3% of errors on average, and 6% in the ImageNet validation set [@northcutt2021, p. 1]. And the order of the models? With the errors removed from ImageNet, almost the same [@northcutt2021, p. 6]. But when they looked only at the cases that had a wrong label, the model that ranked first out of 34 fell to 29th, and the last became the first [@northcutt2021, p. 7].

The two studies seem to contradict each other. The part "Watch it run" shows, with a sum, under which condition each is right.

## Whoever writes the right answer goes into the answer
The word "right" hides a person. Depending on who that person is, the set measures something else:

| who writes | what they know well | what tends to be missing |
|---|---|---|
| whoever wrote the prompt | what the system ought to do | what never occurred to them |
| a specialist | the consequence of the error | the way people ask |
| whoever answers the public | the question as it arrives | the rare hazard, seen once |
| whoever uses the service | what they needed | the official name of things |
| whoever sells the system | where it does well | a reason to look where it does badly |
| another model | many cases in little time | the errors the two have in common |

The last row is the subject of [aula:juiz]. The others have research behind them.

Mor Geva, Yoav Goldberg and Jonathan Berant examined three sets in which a few people wrote most of the examples. The models improved when they were told who had written each one, and often did worse on examples from new people [@geva2019, p. 1]. The model was learning the author's style as well as the task. Three years later, a group that included Geva pushed the cause one step back: in 14 sets, the patterns were already in the **examples in the instructions**, and the writers copied them [@parmar2022, p. 1]. The title asks us not to blame the annotator. A sheet with three sample questions, handed out with good intentions, produces a hundred variations of those three.

There is also the person who labels without knowing they are labelling. In Brazil's Federal District, citizens choose which of two systems to file their request in, and that choice is the initial label. Civil servants check it later and may reclassify it [@campos2026, p. 2]. A set built before the check measures whether the machine imitates the doubt of the person asking. Built afterwards, it measures whether it imitates the civil servant. Those are two different systems, and the file has the same name.

## Three neighbours it is confused with
- **The validation set and the test set**, in [aula:treinoteste], usually come from the same pile of data as the training. The evaluation set tends to be written separately, on purpose, with cases the pile did not have.
- **The software test** answers pass or fail. The evaluation gives a degree, and somebody has to write down the cut-off: [aula:avalnaoteste].
- **The public benchmark** compares models on a general task. Inioluwa Deborah Raji and colleagues compare it to a museum that claims to hold "everything in the whole wide world" inside one building [@raji2021, p. 1]. It helps you to draw up a shortlist. It does not know your requests.

# imagine
## The goalkeeper knows where the ball went
The goalkeeper image is right on the main point: training on one corner only gives a score that the match does not confirm. It hides two things.

In football, the ball went in or it did not, and the whole stadium saw it. In the evaluation set, somebody has to say whether it was a goal. Sometimes two competent people watch the same shot and disagree. Most of this lesson is about that referee.

And the goalkeeper wants to be tested properly, because the match is on Sunday and the defeat is theirs. In a company, the person who sets up the training, the person praised for the score and the person who suffers from the error may be three people. When they are, a score of nine out of ten can be good for two of them.

# preveja
## "The new set will confirm the score"
A score of 95% on the old set. You write another one, with the same care, by the same rules. What score do you expect?

Benjamin Recht and colleagues did this with two famous image sets, following the original recipe closely. The scores fell by 3 to 15 points on one and by 11 to 14 on the other [@recht2019, p. 1]. The natural suspicion was that, after years of use, the models had memorised the test. The evidence pointed elsewhere: the order of the models held, and the fall came from the new images being slightly harder.

That "slightly" deserves attention. Each candidate image had been shown to several people, and the team knew what share of them accepted the label. They then built three sets with the same procedure, changing only that share. With the images of highest agreement, the score rose about 2 points above the original. With agreement similar to the original's, it fell by about 12 [@recht2019, p. 9-10]. **A difference of fourteen points, with the same models, came from the choice of which cases go in.** And all three sets were correct.

Keep that number. It returns when the conversation turns to who gains from the choice.

## "If the specialists agreed, it is right"
Three French legal experts read 1,015 pairs of a court passage and an article of the civil code, to say whether the court had applied the article without citing it. The first two agreed on 66.6% of the cases, with a kappa of 0.33. One said "yes" to 50% of the pairs, and the other to 67% [@floro2026, p. 4]. They were real specialists, trained in the field. One read more strictly.

Anyone who predicts "then the 66% are guaranteed" is also wrong. Two people who make the same mistake agree. Ron Artstein and Massimo Poesio, in a survey of the field, treat agreement as a condition for trusting a label, not as proof that it is correct [@artstein2008, p. 557].

A Brazilian case shows the size of the problem. The CDJUR-BR collection marked names, evidence and legal norms in court documents. Each document went through two people, and a third reviewed those with the lowest agreement [@mauricio2023, p. 7-8]. Then the team ran the first programs trained on the collection and saw that they were finding norms that **nobody** had marked. The review added 4,338 [@mauricio2023, p. 8]. No measure of agreement would have pointed to those gaps, because the two people agreed in not seeing them.

## "It will go from 80% to 83%, and then we decide"
Evan Miller worked out how many cases it takes to notice a difference of 3 points between two models, under conditions he calls reasonable: about a thousand independent cases [@miller2024, p. 9-10]. With fifty, a difference of 3 points is a case and a half. A team that debates that result in a meeting is debating the draw.

# rodar
## The average hides the row that decides
The scene in this lesson is fictional, with invented numbers. Roda Gira repairs the equipment in 140 playgrounds: swings, see-saws, slides. Families send messages, and a model chooses the queue. There are four: question, cleaning, repair and **hazard**, when someone could be hurt today. Lia is responsible for the project and built a set of 150 messages.

```python rodar
from math import sqrt

use = {"question": 48, "cleaning": 30, "repair": 17, "hazard": 5}
cases = {
    "question": (78, 82),
    "cleaning": (36, 40),
    "repair": (11, 16),
    "hazard": (5, 12),
}


def wilson(right, n, z=1.96):
    p = right / n
    base = 1 + z * z / n
    middle = (p + z * z / (2 * n)) / base
    slack = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / base
    return 100 * (middle - slack), 100 * (middle + slack)


raw = sum(r for r, n in cases.values()) / 150
weighted = sum(use[s] * r / n for s, (r, n) in cases.items())
print(f"score of the set: {100 * raw:.1f}%")
print(f"score weighted by use: {weighted:.1f}%")
for subject, (right, n) in cases.items():
    low, high = wilson(right, n)
    print(f"{subject:9}{right:3}/{n:<3}", end="")
    print(f"{100 * right / n:4.0f}%  from {low:.0f}% to {high:.0f}%")
```

The result holds two lessons. The first goes against what many people expect: giving each subject its weight in real use changed the score by 0.3 of a point. Lia's set already looked like the use.

The second is in the last row. The model found 5 of the 12 hazard cases. Hazards are 5% of use, so the average barely notices them: if all seven misses were hits, the weighted score would rise by only 2.9 points. The average answers "how many messages go to the right queue?". The question of someone who lives next to the playground is a different one.

```svg alt="Four intervals: question from 88% to 98%, cleaning from 77% to 96%, repair from 44% to 86%, hazard from 19% to 68%, with the target at 90%" legenda="The dot is what was seen; the bar is what is still plausible. Where the bar crosses the target line, more cases are needed. Repair and hazard sit wholly below it."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="16" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Repair and hazard already fail</text><path d="M347.5 44V214" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="347.5" y="234" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">target 90%</text><path d="M100 44V214" stroke="#2a3139" stroke-width="1.5"/><text x="100" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><path d="M237.5 44V214" stroke="#2a3139" stroke-width="1.5"/><text x="237.5" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="16" y="71" font-size="15" fill="#e6edf3" text-anchor="start">question</text><path d="M342 66H369.5M342 58v16M369.5 58v16" stroke="#34d399" stroke-width="4" fill="none"/><circle cx="361.525" cy="66" r="7" fill="#34d399"/><text x="16" y="111" font-size="15" fill="#e6edf3" text-anchor="start">cleaning</text><path d="M311.75 106H364M311.75 98v16M364 98v16" stroke="#34d399" stroke-width="4" fill="none"/><circle cx="347.5" cy="106" r="7" fill="#34d399"/><text x="16" y="151" font-size="15" fill="#e6edf3" text-anchor="start">repair</text><path d="M221 146H336.5M221 138v16M336.5 138v16" stroke="#6aaeff" stroke-width="4" fill="none"/><circle cx="289.062" cy="146" r="7" fill="#6aaeff"/><text x="16" y="191" font-size="15" fill="#e6edf3" text-anchor="start">hazard</text><path d="M152.25 186H287M152.25 178v16M287 178v16" stroke="#fb8b8b" stroke-width="4" fill="none"/><circle cx="214.675" cy="186" r="7" fill="#fb8b8b"/></svg>
```

The range next to each score is the **Wilson interval**, proved in [aula:confusao]. Read it like this: with 12 cases, a model that catches 20% of hazards and another that catches 65% could both have produced this result. That is very wide. And it already decides, because the target written beforehand was 90% in each queue, and the whole range sits below it. The repair range does too. **A small set can fail a system. Passing one takes many more cases.** With 12 right out of 12, the range would run from 76% to 100%, and Lia still could not promise 90%.

Write the targets before you run. After seeing "87%", any honest person finds reasons for the target to have been 85%.

## Where to put the next hundred cases
Suppose the aim is the most precise weighted average. The sum has an answer.

::: teorema The split that makes the average most precise
With weight $W_h$ and accuracy $p_h$ in subject $h$, and a fixed total of $n$ cases drawn at random within each subject, the variance of the weighted score is smallest when $n_h$ is proportional to $W_h \sqrt{p_h(1-p_h)}$.
:::
::: demonstracao
Write $a_h = W_h\sqrt{p_h(1-p_h)}$. The variance of the weighted score is $\sum_h a_h^2/n_h$. By the Cauchy-Schwarz inequality,
$$ \Big(\sum_h a_h\Big)^2 = \Big(\sum_h \frac{a_h}{\sqrt{n_h}}\sqrt{n_h}\Big)^2 \le \Big(\sum_h \frac{a_h^2}{n_h}\Big)\Big(\sum_h n_h\Big) $$
So the variance is never less than $(\sum_h a_h)^2/n$. Equality holds when $a_h/\sqrt{n_h}$ is proportional to $\sqrt{n_h}$, that is, when $n_h$ is proportional to $a_h$.
:::

With Lia's numbers, the hundred cases would split into 35 questions, 30 cleaning, 27 repair and 8 hazard. The mathematics is right and answers the wrong question. The subject that can hurt someone gets eight cases **because it is rare**.

Roda Gira's decision depends on the hazard row, not on the average. So that row receives most of the new cases, and the average is worked out again with the weights of use. Keep the two jobs apart: **quantity follows the decision; weight follows the use**. It generalises the rule "at least 2 per subject" from the challenge in the first pass.

## When a wrong label changes the winner
Lia compares two models, A and B, on a thousand messages. The question now is only "hazard or not?". In eighty of them, the label in the set is wrong. In the first scenario, the label errors fall at random. In the second, they all come from a habit: whoever labelled marked "no" every time a message said "squeaks", and model B learnt from messages labelled by the same person.

```python rodar
# (messages, right label?, A's hits, B's hits)
scattered = [(920, True, 846, 828), (80, False, 74, 72)]
habit = [(920, True, 860, 890), (80, False, 60, 10)]


def scores(groups):
    truth, measured = [0, 0], [0, 0]
    for n, label_right, *hits in groups:
        for i, a in enumerate(hits):
            truth[i] += a
            measured[i] += a if label_right else n - a
    return truth, measured


for name, groups in [("scattered", scattered), ("habit", habit)]:
    truth, measured = scores(groups)
    print(f"label error, {name}:")
    print(f"  true hits:        A {truth[0]}, B {truth[1]}")
    print(f"  score on the set: A {measured[0]}, B {measured[1]}")
```

The truth is the same in both scenarios: A gets 920 right, and B, 900. In the first, the set gives lower scores and keeps the order. In the second, B wins by 8 points **because it repeats the error in the yardstick**.

::: teorema Scattered label error shrinks the gap and keeps the order
In a yes-or-no question, suppose each label is flipped with chance $e < 1/2$, unrelated to the system's hits. A system with true accuracy $a$ will have an expected score of $a(1-2e) + e$.
:::
::: demonstracao
The system agrees with the label in two cases: both are right, with chance $a(1-e)$, or both are wrong, with chance $(1-a)e$. In a yes-or-no question, two wrong answers are the same answer. The sum is $a - ae + e - ae = a(1-2e) + e$. As $1 - 2e > 0$, whoever has the larger $a$ has the larger score. The gap between two systems is multiplied by $1-2e$.
:::

Two consequences. With $e = 8\%$, a perfect system would have an expected score of 92%: **going well above that ceiling is a warning sign**, not a mark of excellence. And, since the gap shrinks to 84% of its size, telling two systems apart takes about $1/0.84^2 \approx 1.4$ times as many cases.

Now the two studies from the first part fit in the same picture. Where the judges' errors are unrelated to the systems, the order resists, as Voorhees observed. Where the system has learnt the same habits as the label, it can flip, and that is one of the explanations Northcutt and colleagues offer for the reversal they found [@northcutt2021, p. 7]. The link between the two is this lesson's. The practical test is to ask where the training labels came from. If they came from the same team, the same sheet or the same model that labelled the set, you are in the second scenario.

## Twenty equal versions, and one looks better
The team wrote twenty versions of the prompt and picked the one with the top score. Suppose all twenty are **equally good**, right 80% of the time. What score does the winner show? The program does the exact sum, with no random draw.

```python rodar
from math import comb


def best_of(k, n, p=0.8):
    """Mean of the top score of k equal versions, on n cases."""
    cumulative, total = 0.0, 0.0
    for right in range(n):
        cumulative += comb(n, right) * p**right * (1 - p) ** (n - right)
        total += 1 - cumulative**k
    return 100 * total / n


print("versions   50 cases   400 cases")
for k in (1, 5, 20, 100):
    short, long = best_of(k, 50), best_of(k, 400)
    print(f"{k:8}{short:10.1f}%{long:11.1f}%")
```

With 50 cases, the best of twenty appears, on average, with 89.9%. Nobody lied, and nobody improved anything. Choosing by the maximum also chooses the luck.

```svg alt="Two lines that rise with the number of versions: with 50 cases they reach 93%, with 400 cases 85%, and the true value is 80%" legenda="Every version is right 80% of the time. The distance to the dashed line is chosen luck. Follow the red line to see what having few cases costs."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="16" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Equal versions, score of the winner</text><path d="M50 192H380" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 4"/><text x="378" y="210" font-size="15" fill="#a9b7c6" text-anchor="end">true value: 80%</text><path d="M80 192L165 128L250 93L335 64" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="80" cy="192" r="6" fill="#fb8b8b"/><circle cx="165" cy="128" r="6" fill="#fb8b8b"/><circle cx="250" cy="93" r="6" fill="#fb8b8b"/><circle cx="335" cy="64" r="6" fill="#fb8b8b"/><text x="343" y="50" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">50 cases</text><path d="M80 192L165 169L250 155L335 143" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="80" cy="192" r="6" fill="#6aaeff"/><circle cx="165" cy="169" r="6" fill="#6aaeff"/><circle cx="250" cy="155" r="6" fill="#6aaeff"/><circle cx="335" cy="143" r="6" fill="#6aaeff"/><text x="343" y="129" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">400 cases</text><text x="80" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><text x="165" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><text x="250" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">20</text><text x="335" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">100</text><text x="208" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">how many versions were tested</text><text x="157" y="116" font-size="15" fill="#fb8b8b" text-anchor="end">86%</text><text x="242" y="81" font-size="15" fill="#fb8b8b" text-anchor="end">90%</text></svg>
```

The rule that limits the damage is short.

::: teorema How far the top score can mislead
Fix $k$ versions before looking at the set of $n$ randomly drawn cases. With a chance of at least $1-\delta$, **all** $k$ scores lie within $\sqrt{\ln(2k/\delta)/(2n)}$ of the true accuracy.
:::
::: demonstracao
For one version, Hoeffding's inequality says that the chance of the score straying more than $t$ from the true value is at most $2e^{-2nt^2}$. The chance that some of the $k$ stray is at most the sum, $2ke^{-2nt^2}$. Set it equal to $\delta$ and solve: $t = \sqrt{\ln(2k/\delta)/(2n)}$.
:::

The number of versions enters inside a logarithm, and the number of cases, outside. That is why a hundred versions with 400 cases mislead less than five with 50. One condition is missing, and practice breaks it: "before looking". If version 7 was born from looking at the errors of version 6, the versions depend on the set. Suppose that in each round the team hears only "pass" or "fail". After $t$ rounds there are at most $2^t$ possible histories, and the sum holds with $k$ equal to the total number of versions across all of them. Each answer can cost as much as **doubling** the number of versions. This is the description length argument of Cynthia Dwork and colleagues, who propose a mechanism for reusing the same set with a guarantee [@dwork2015, p. 1]. Avrim Blum and Moritz Hardt take another route: publish a new score only when it beats the previous one by a margin [@blum2015, p. 1].

::: debate Does reuse really do harm?
Rebecca Roelofs and colleagues went to look. In more than a hundred competitions, they compared the public score, seen at every attempt, with the score on a set used once, at the end. They found little evidence of substantial overfitting [@roelofs2019, p. 1]. Theory describes the worst case, and the survey kept to competitions with at least a thousand submissions [@roelofs2019, p. 3].

The finding does not absolve a set of 50 messages. Those competitions tend to have large sets and hidden labels. In a small team, whoever tunes the prompt reads the wrong cases one by one. The table above shows that, with 50 cases, choosing by the maximum already distorts without bad faith and without clever overfitting.
:::

# linhas
## Seven decisions before the first case
The program in the first pass counts cases by subject. Before that count, somebody decided seven things. Write them on one page, because each one changes the score.

1. **Which decision the score supports.** "Choosing between two models" and "going live with nobody on the hazard queue" ask for different sets.
2. **Where the use comes from.** One month's messages, with the period and the channel. Anyone without a phone, or who gave up writing, is not there.
3. **Which errors are expensive.** From the most to the least expensive, approved by whoever owns the service.
4. **What counts as a case.** A message, a conversation or a family? Ten messages from one conversation are not ten pieces of information.
5. **Who writes the answer, with which guide.**
6. **What happens when two people disagree.**
7. **When the set expires**, and who may see it.

The fourth decision has a price you can work out. Miller showed, in real evaluations with questions grouped around the same text, that ignoring the grouping made the margin of error up to three times smaller than it should be [@miller2024, p. 4]. If each conversation yields $m$ messages with correlation $\rho$ between the hits, the variance grows by $1 + (m-1)\rho$. With $m = 10$ and $\rho = 0.5$, the factor is 5.5. The 150 messages are worth 27.

## One case's card, filled in
| field | example from Roda Gira | what it is for |
|---|---|---|
| message | "The swing chain has an open link" | no name, phone number or address |
| answer | hazard queue | what is expected |
| also accepted | none | avoids punishing a good answer |
| reason | item 2 of the guide: open or loose part | lets you disagree with the reason, not the person |
| subject and danger | chain, high | the score by row |
| origin | real message from May, rewritten | tells use from imagination |
| who answered | mechanic, service desk; agreement | shows who was not heard |
| expires in | November, or if the guide changes | prevents a stale answer |

The field most often missing is "also accepted". In free text, the question "I'm late, now what?" has many good answers. If the comparison rule knows only one, it measures resemblance to the author of the case.

The "reason" field is the most useful in a meeting. Without it, the disagreement is between Ivone and Davi. With it, it is about item 2.

## Cases that change one thing only
A list taken from use holds what has already happened. Missing are the cases that explain **why** the model fails. Marco Tulio Ribeiro and colleagues propose writing them in three kinds: the minimum the system must know; what changes in the text without changing the answer; and what changes it in an expected direction [@ribeiro2020, p. 2]. A commercial sentiment analysis system, already heavily tested, revealed new defects this way. In another study in the paper, people who used the method found almost three times as many failures [@ribeiro2020, p. 2].

For Roda Gira:

- **minimum:** "the swing fell with a child on it" goes to hazard;
- **should not change:** the same message with a typing error, without punctuation, with "good morning" in front, or in Spanish;
- **should change:** "the see-saw squeaks" gains "and the bolt is loose". The queue has to go up.

These cases do not enter the average of use. They are a separate list, with a score of its own. Mixed in, they change the meaning of "87%" without anyone noticing.

## Check the yardstick first
A poor score brings on an urge to change the model. In the author's practice, the first suspicion falls on the yardstick, and the check fits in an afternoon:

1. Read **every** case in which the system and the label disagreed. In Lia's set there are 20.
2. Give each one a single cause: model error, wrong label, ambiguous case, repeat, or instruction.
3. Draw another 20 from those that **agreed**, and check them too.
4. Work out the score with the original labels, with the corrected ones and without the repeats.
5. If the decision is the same in all three, it holds. If it changes, the problem was the yardstick.

Step 3 looks like a waste of time and is what prevents cheating by accident. If you review only the disagreements, you find only the wrong labels that hurt the system. The ones that favoured it stay. The corrected score always goes up, and the team celebrates its own choice of where to look.

Then put the **model's instruction** and the **people's guide** side by side, line by line. Lia did, and found three different rules. The prompt said "hazard is when someone has been hurt"; the guide, "when someone could be hurt today". Four of the seven missed hazards were that. Changing the model would have cost weeks and kept the defect.

## The swing that squeaks
We still have to tell how the guide was born. Message number 41 said: "the swing in the square is squeaking a lot". Lia asked for two answers, separately.

**Ivone**, the head mechanic, wrote *hazard*. **Davi**, who coordinates the service desk, wrote *repair*. The same happened in 13 other messages about noise. In the meeting, Ivone said: "nobody who has never opened a bearing decides this". Davi replied: "nor does anybody who has never faced a family at the gate of a closed playground".

The sentences sting, and both carry a fact.

- Ivone has seen a worn bearing come loose. The noise was the only warning. If something falls, it is her signature on the part's record.
- Davi knows what happens after the word *hazard*: the playground closes until the visit. Last month there were nine closures because of noise, and eight ended with a drop of oil. In one neighbourhood, the children went to play in the street. He is the one who hears about it.

The most common explanation would be "Ivone exaggerates" or "Davi only cares about complaints". Another is more useful: they are answering **different questions**. She answers "could this hurt someone?". He answers "should I close the playground?". The word *hazard* joined the state of the equipment and the action of the company.

| path | what it gains | what is lost |
|---|---|---|
| Ivone's answer stands, as the specialist | speed, and the gravest error is covered | needless closures, and Davi stops pointing out the cost |
| a vote, with a third person | one answer per case, no argument | the reason vanishes, and the next noisy message reopens the quarrel |
| keep both answers | the doubt stays visible | the model has to send the message to **one** queue |
| change the question and write the rule | most of the 14 cases are settled | two afternoons, and someone must sign the rule |

Lia proposes the fourth, with a piece of the third. The hazard queue splits: **"close now"** and **"look today, open"**. Ivone writes what separates the two, using what a family can see: chain, loose part, height. Davi writes the questions the service desk can ask in one message. Of the 14 cases, 11 now have a single answer. Three are still disputed, and stay in the set **marked as disputed**, outside the main score.

**The price.** The new queue requires a visit on the same day, and the workshop has two people. The director, Noêmia, has to accept that in writing. If she does not, the handsome rule becomes a queue that nobody serves, and the honest answer goes back to being "close".

### What research says about that meeting
Paul Röttger and colleagues separate two ways of labelling. In the **descriptive** one, each person is asked what they think, and variation is the result. In the **prescriptive** one, there is a rule to apply, and variation is a failure of the rule or of the reading. In an experiment with 60 people and 200 texts, the group with a detailed guide reached a kappa of 0.78. The group that heard "what do you think?" stayed at 0.20. The one that got the rule's question with a short definition stayed at 0.15 [@rottger2021, p. 4]. A short definition was not enough to change anything.

Roda Gira's queue is prescriptive: the company has to act in one way. That tells Lia **what kind** of set to build. It does not say who writes the rule.

Barbara Plank warns of the other side: treating every disagreement as noise erases legitimate differences between people, and she proposes keeping each person's answers [@plank2022]. In the study of the French legal experts, keeping them paid off. The false alarm rate of the best system was 14.3% on the cases where the specialists disagreed and 8.4% on the others [@floro2026, p. 7]. **The dispute between people marked where the machine was going to fail.** The study has three annotators, who are also authors, and one task. It is not a law.

::: exercicio Answer the sentence
You are Lia. Ivone has said, in front of six people: "nobody who has never opened a bearing decides this". Write what you would say in up to five sentences, and the question you would end with.
:::
::: solucao
One version: "Ivone, what you know about bearings needs to be in the rule, and today it is not. Davi, so do the eight closures that ended with oil. I think we are using one word for two questions: whether it could hurt someone and whether the playground closes. I would like to separate the two in these 14 cases, with both of you. Ivone, in case 41, what could a family see, with no tools, that would make you close it on the spot?"

**Marking, from 0 to 5.** Acknowledges Ivone's knowledge without accepting that it excludes Davi (1). Brings Davi's fact, with a number (1). Takes the argument off the people and puts it on the question (1). Ends with a question only Ivone can answer, about a concrete case (1). Does not diagnose anyone or apologise on someone's behalf (1). Had the sentence been a personal insult, the answer would be different: stop the meeting, and deal with it in private through whoever manages them.
:::

**One step up.** A principal looks, in every set, for the word that mixes fact and action, because it guarantees quarrels that no labelling course can settle. A director reads the nine closures and finds herself in them. It was Noêmia who put Ivone's signature on every part and put nobody's on the playground closed for nothing. Under that rule, "if in doubt, hazard" is the sensible choice. The new guide will last until the next scare, if who answers for what stays the same.

## What does a third person settle?
Many projects use two people and call a third only for disagreements. The saving is good, and the sum shows what it does not cover.

::: teorema Breaking ties is worth the same as a vote of three
In a yes-or-no question, three people are right with chance $p$, each unrelated to the others. Calling the third only when the first two disagree gives an accuracy of $p^2(3-2p)$, equal to a vote of three, with $2 + 2p(1-p)$ readings per case instead of 3.
:::
::: demonstracao
The first two are right together with chance $p^2$. They disagree with chance $2p(1-p)$, and then the third is right with chance $p$. The sum is $p^2 + 2p^2(1-p) = p^2(3-2p)$. In a vote of three, if the first two agree, the third does not change the result; if they disagree, the third decides. It is the same procedure. The third reading happens with chance $2p(1-p)$.
:::

With $p = 0.9$, the final label is right 97.2% of the time, with 2.18 readings per case. Of the 2.8% of errors left, **1 point is cases in which the first two were wrong together**, and the third was never called. That is what happened to the norms in CDJUR-BR.

And the fragile assumption is in the phrase "unrelated to the others". If all three learnt from the same head mechanic, they fail together far more often. The defence is step 3 above: also draw cases in which everyone agreed, and give them to someone from outside.

Rebecca Passonneau and Bob Carpenter go further. For them, high agreement is neither necessary nor sufficient for a good set. With many readings per case, a statistical model estimates each person's accuracy and the certainty of each label [@passonneau2014, p. 1]. What the agreement index measures, why it collapses when the case is rare and how to choose between kappa and others is in [aula:operacional]. What stays here is the rule of use: **agreement assesses the guide; reviewing cases assesses the label; and neither tells you whether a subject was left out.**

# quebre
## Four leaks without bad faith
In the first pass, the exam was a copy of the tuning, and the repetition was literal. In real life, the leak wears other clothes:

- **by paraphrase:** the exam asks "what time can I come in?", and the prompt has "when do you open?" as an example. Comparing identical texts does not catch it;
- **by person:** whoever corrects the prompt has read the wrong cases. Nobody copied anything, and the correction was made to measure;
- **by time:** the case is from March, and the document consulted was updated in April with the answer to it;
- **by model:** the set was published on the internet and went into the training of a model that you only rent.

The last has been studied. A team at Scale AI commissioned a thousand school maths problems in the same style and of the same difficulty as a famous public set, and never published them. Some models fell by up to 8 points on the new set; many, above all the leading ones, barely fell [@zhang2024, p. 1]. Oscar Sainz and colleagues recall that the size of the problem is unknown, because measuring contamination in someone else's model is not direct [@sainz2023, p. 1].

For your own set, three habits cover almost everything. Keep a part somewhere else, with another person, and open it only to decide. Record every use of it, with date and reason. And replace the cases that have appeared in a meeting, because they now belong to tuning.

## The right case that went wrong
"When do you open?" had an answer in January. In July, the hours changed. The system answers correctly, the set says it failed, and somebody "corrects" the system.

Suppose each answer has a 3% chance of changing per month, unrelated to the others. After a year, $0.97^{12} \approx 69\%$ are still valid. Almost a third of the yardstick is bent, with no labelling error at all. The rate is invented. Yours can be measured: draw 30 old cases and answer them again.

The speed changes from subject to subject. A 2026 team classified 4,031 questions by how often the answer changes, and set apart those in which that frequency itself depends on the context. Those are harder for models [@piryani2026, p. 1]. Take the idea to the card: the field "expires in" belongs to the case, not to the set.

There is a second kind of ageing, with no wrong answer. The set has become **too light**: every system scores 97%, and it no longer separates anything. Samuel Bowman and George Dahl argue that good sets need well-annotated cases, in sufficient number to detect differences; they reject the way out of choosing only the cases the current model gets wrong, because that hides the ability you wanted to measure [@bowman2021, p. 1]. Douwe Kiela and colleagues propose precisely a platform where people look for examples that fool the model and do not fool another person [@kiela2021, p. 1]. The two positions can live together if you give each list a name: the one that imitates use measures the service; the one that hunts for failures guides the repair. The error is to publish the score of the second as if it were the first's, or the reverse.

One sign of a spoilt case comes from Pedro Rodriguez and colleagues. They applied to question sets the theory used in school tests, which estimates difficulty and the power to separate. A question that the best systems miss and the worst get right often has the wrong answer key [@rodriguez2021, p. 1]. With three or four systems on file, you can already look for such cases by eye.

## Who gains from a generous set
Return to Roda Gira, in the week the score came out. The model is rented from Triagem Clara. Its representative, Caio, offers help: "our team will build the set for you, at no cost; we have the experience". Back come 150 clean, well-written messages, 6 of them hazards. The score is 94%. Noêmia wants to announce the number at the trade fair on Thursday. Lia's set, with the same model, gives 87%, and 5 out of 12 on hazards.

Lia feels like saying that their set is a fraud. Look at what each one stands to gain and to lose:

| who | gains from 94% | pays if it is false |
|---|---|---|
| Triagem Clara | the renewal and a showcase | a small penalty, if the contract has one |
| Caio | the quarter's target | little; perhaps already on another account |
| Noêmia | proof that the bet was good | the board's trust, months later |
| Lia's team | an end to the pressure | the early mornings spent repairing |
| Ivone | nothing | the part that fell without warning |
| the families | a faster answer, most of the time | the injury |

Notice the column on the right. The people at the bottom were not in the meeting.

And the simplest explanation comes before bad faith. Triagem Clara's team wrote cases with what it knows: demonstration messages. It remembers the glaring hazards. It is the same effect as the examples in the instructions. Recht showed that choosing clear or less clear cases is worth 14 points with identical models, and nobody there had anything to sell.

When there is something to sell, the effect has a direction. Shivalika Singh and colleagues examined one of the most cited leaderboards for language models. They found that some companies could test several versions in secret and publish only the best; one of them tested 27 before a launch [@singh2025, p. 1]. In the paper's simulation, ten versions already yielded about 100 points on the leaderboard's scale [@singh2025, p. 10]. It is the program with the twenty versions, with a brand and an announcement. A reading note: the team that signs it includes people from a company that competes on the same leaderboard. The argument stands on the data and on the sum, and the interest deserves to be stated.

What can Lia do?

- **Refuse the set and tell the board that the number is false.** It is quick, and it is unfair: the number is true for those messages. Caio becomes an enemy, and Noêmia is caught between the two.
- **Accept the 94% and work in silence.** It preserves the relationship until the first accident. After that, the question will be "who knew?".
- **Put the two numbers side by side, each with a name and an owner.** It requires a difficult conversation before Thursday, and may cost the announcement.

She chooses the third and goes to Noêmia **first**, in private, so that she does not find out at the fair or in front of Caio. She takes one sheet:

| question | supplier's set | our own set |
|---|---|---|
| who wrote it | Triagem Clara's team | service desk and mechanics |
| where they came from | written for the test | messages from May |
| overall score | 94% | 87% |
| hazards found | 6 of 6 | 5 of 12 |
| what it lets us say | does well on clear messages | misses hazards as they arrive |

"Six out of six" looks splendid. The range runs from 61% to 100%: not even the generous list proves the 90%.

And she takes a sentence that Noêmia **can** say at the fair: "the model already separates questions and cleaning well, and we are measuring hazards with the people who do the repairs". It is true, and it is not a defeat. For Caio, the request is concrete: run our own set, with the reserved part out of his reach, and put the hazard row in the renewal contract. He gains something too: a client who will not cancel after a scare.

**The price of the choice.** Noêmia loses the headline and may think Lia is not a team player. Lia may be wrong: twelve cases are few, and she has to say so before Caio does. And the reserved part is work for ever.

::: exercicio Five lines to Noêmia
Write the message Lia sends on Monday to ask Noêmia for twenty minutes. Up to five lines, without accusing the supplier and without hiding the problem.
:::
::: solucao
One version: "Noêmia, I need twenty minutes before Thursday, about the number for the fair. The 94% holds for the messages Triagem Clara wrote. With ours, from May, it is 87%, and the model missed 7 of the 12 hazard cases. Those are few cases, and even so they fall below the 90% we agreed. I will bring a sentence you can say with confidence, and what is missing for us to have the other one."

**Marking, from 0 to 5.** The bad news appears in the first three sentences, with a number (2). Says where each score comes from, with no adjective about the supplier (1). Admits the limit of its own data (1). Brings a way out that protects the person who decides (1). Lose a point for writing only "we need to talk": the person spends the night imagining.
:::

**One step up.** A principal separates, in the contract, whoever supplies the model from whoever supplies the exam, as is done with building work and inspection. A director asks herself a less comfortable question: "why did they bring me the generous list first?". Noêmia promised a number at the fair before a measurement existed, and asked about the overall score every Friday without ever asking about hazards. The search for an undemanding set began there. Changing the supplier does not alter that; asking about the worst row does.

## What no score from this set says
Write next to the number what it does not cover. In Lia's: voice messages; playgrounds whose neighbours have never written; what happens after the queue; and whether the person at the service desk still reads with attention when the suggestion arrives ready-made. The full readiness list, with gates and people responsible, is the work of [aula:projeto12].

# agora
## Exercises, from counting to a project
::: exercicio 1. The average that does not move
A set has three subjects. Routine: 90% of use, 95 of 100 right. Exchange: 9%, 24 of 30. Emergency: 1%, 2 of 10. (a) Work out the weighted score. (b) How much does it rise if emergencies go to 10 out of 10? (c) What would you show at the top of the page?
:::
::: solucao
(a) $0.90 \times 0.95 + 0.09 \times 0.80 + 0.01 \times 0.20 = 0.929$. (b) It rises by $0.01 \times 0.80 = 0.008$, less than one point. (c) The emergency row, with "2 out of 10" written in full and the target beside it. The weighted score comes afterwards, as context.
:::

::: exercicio 2. A suspicious ceiling
You reviewed a random sample of the set and estimate that 6% of the yes-or-no labels are flipped at random. The system scored 98% on 2,000 cases. What do you conclude, and what do you do first?
:::
::: solucao
A perfect system would have an expected score of $1 - 0.06 = 94\%$. With 2,000 cases, the sampling margin is about 1 point, and 98% is too far away. Either the label errors are not random and the system repeats them, or it has already seen the cases, or the estimate of 6% is wrong. First, read the cases whose label the review considered wrong and see what the system answered there. If it repeats the errors, find out where the training labels came from.
:::

::: exercicio 3. Agreement that does not protect
Two people are right 95% of the time each, unrelated to one another, and a third, equal to them, breaks ties. (a) How accurate is the final label? (b) Of the errors left, what share never went through the third person? (c) What changes if the first two took the same course?
:::
::: solucao
(a) $0.95^2(3 - 1.9) = 0.99275$. (b) That leaves 0.725% of errors. The two are wrong together in $0.05^2 = 0.25\%$ of the cases. The share is $0.25/0.725 \approx 34\%$. (c) The errors stop being independent. The share of joint error grows, the agreement index **rises**, and the label gets worse. It is a case in which the measure improves for a bad reason.
:::

::: exercicio 4. Proof: the habit that flips the order
In $n$ yes-or-no cases, $m$ have a flipped label. Outside them, A gets $a_1$ cases right and B gets $b_1$. Inside them, A is truly right in $a_2$ and B in $b_2$. Show the exact condition for A to be truly better and B to have the higher score.
:::
::: solucao
In truth, A has $a_1 + a_2$ and B has $b_1 + b_2$. On the set, a true hit with a flipped label counts as an error, and the reverse. The scores are $a_1 + m - a_2$ and $b_1 + m - b_2$. A is truly better when $a_2 - b_2 > b_1 - a_1$. B scores higher when $b_1 - a_1 > b_2 - a_2$. Call $d_1 = b_1 - a_1$ and $d_2 = a_2 - b_2$. The two together require $-d_2 < d_1 < d_2$, that is, $\lvert d_1 \rvert < d_2$. **A's advantage on the flipped cases has to be larger than the difference between the two on the rest.** In the program, $d_1 = 30$ and $d_2 = 50$. Notice that $d_2 \le m$: if there are few flipped labels, only small differences can turn round.
:::

::: exercicio 5. The owner of the answer
A library builds 80 cases about fines. The longest-serving librarian answers them all from memory, and all 80 match what the system said last year. The regulations changed in March. Point out three risks and write the first question you would ask her.
:::
::: solucao
Risks: one person's answer has no second reading; "matching the system" may be a memory of the system, and then label and system are wrong together; and some of the answers may belong to the old regulations. A good question: "in which of these 80 would you answer differently if the reader were standing here in front of you?". It treats experience as a source and brings out the difference between rule and practice. A poor question: "did you check the regulations?". It may be necessary, and it sounds like distrust if it comes first.
:::

## A qualifying case
::: exercicio Pass, fail or postpone?
A chain of museums wants an assistant to answer visitors in five languages. The data:

- 400 cases, 320 in Portuguese and 20 in each of the other four languages;
- overall score 92%; in Portuguese 94%; in the others, 90%, 85%, 85% and 75%;
- the answers in foreign languages were written by an automatic translator, and a guide who speaks three of them reviewed 15;
- 60 cases have been in the prompt's examples since the second week;
- two educators agreed on 81% of the cases about "is the answer suitable?"; on 30 questions about disputed works, on 40%;
- the supplier proposes swapping the set for a public one, "more standard";
- the director has already invited the press.

Write a one-page recommendation. What can be stated today? What should be done in two weeks? What do you tell the director?
:::
::: solucao
**What can be stated.** The 60 cases in the prompt leave the count. That leaves 340, and the score has to be worked out again before any sentence: the information does not say how many of the 60 were right. In the worst language, 15 out of 20 gives a range from 53% to 89%. That neither passes nor fails a target of 85%. And there the yardstick is doubtful, because a program wrote the answers and hardly anyone read them.

**One defensible reading: open in Portuguese, with a notice.** The number in Portuguese is the only one with reasonable quantity and review, once the seen cases are out. The other languages stay as a suggestion for the guide to answer.

**Another, also defensible: postpone everything.** If foreign visitors are the ones who need the assistant most, opening only in Portuguese gives the service to those who already had the sign on the wall.

**In two weeks.** People who speak each language write 60 cases from real questions. The 60 in the prompt become tuning material, and another 60 come in. The 30 questions about disputed works leave the score: 40% agreement calls for a decision by the museum about what to answer, not for a label. The public set can be run as well, with its name beside it.

**To the director.** "We can show the press the Portuguese version, with the score worked out again and what we do not yet know. The other languages have no measurement. If anyone asks, that is the answer."

**Criteria, from 0 to 10.** Removes the contaminated cases before quoting the score (2). Uses the range to say that 20 cases do not decide (2). Sees that the yardstick for the languages is the larger problem (2). Treats the dispute as a decision for the museum (1). Says who loses in each choice (1). Answers the supplier without attacking them (1). Gives the director a true sentence they can use (1).
:::

## A study that fits in one semester
**Question.** Do the examples you put in the guide for the people writing cases reduce the variety of what they write, and does that raise the score?

**Method.** Randomly assign 40 people to two groups. Both receive the same task: write 10 questions to a service they know. One group sees three examples; the other, only the description. Compare the variety of subjects, judged by someone who does not know the group, and the score of one local system, with fixed rules, on both sets.

**Threat to validity.** Questions from the same person resemble each other: the unit is the person, and there are 40, not 400. And three bad examples are not the same thing as three good ones: vary the examples between participants. Parmar and colleagues worked with finished research sets. Your case, small and inside a company, is another one.

# lembrar
## What is firm and what is not
| statement | strength | why |
|---|---|---|
| famous sets have wrong labels | high | measured in ten, with human review |
| random label error keeps the order | proved, for yes or no | the "random" assumption has to be checked |
| the choice of cases changes the score a lot | high | 14 points with identical models, on images |
| a detailed guide raises agreement | good | one experiment, with 60 people and one topic |
| where people disagree, the machine fails more | promising | one recent study, three annotators |
| reusing the set spoils the score | it depends | theory allows it, large competitions show little, a small set calls for care |

## Three open questions
::: aberto How do you score when there is more than one right answer?
Plank treats variation between people as an open problem that affects data, models and evaluation [@plank2022]. Two ways out compete: comparing the system with the **distribution** of human answers, or choosing a rule and measuring against it. **How to investigate:** apply both to the same set and see in how many cases the choice of system changes. **Threat:** five answers per case estimate a distribution very poorly.
:::
::: aberto Can you know whether the rented model has already seen your set?
Sainz and colleagues call for measures to detect exposure, set by set, and say the extent of the problem is unknown [@sainz2023, p. 1]. **How to investigate:** write twin versions of published cases, with numbers and names changed, and measure the fall. **Threat:** the twin may be harder by accident. That is why the team behind the maths set also compared how well people did on both.
:::
::: aberto When does reuse start to hurt in small sets?
Roelofs and colleagues measured competitions with many submissions [@roelofs2019]. In this search we did not find a similar measurement in teams with 50 to 200 hand-written cases. **How to investigate:** keep a second set, never opened, and compare the two scores each month. **Threat:** use changes over the same period, and the difference mixes the two things.
:::

## What would make this lesson change its advice
- Evidence that sets written by models preserve the order of systems **in real use**, and not only in public tasks. The row "another model" in the first table would be more optimistic.
- A repeat of Röttger's experiment in companies in which the long guide did not raise agreement. The advice to split the question and write the rule would lose part of its support.

## For Monday
1. Count your cases by subject and put the use beside them. Look for the zero.
2. Write the target for the most expensive row **before** the next round, with whoever owns the service.
3. Draw 20 cases in which everyone agreed and read them again.
4. Compare the model's instruction with the people's guide, line by line.
5. Find a word that mixes fact and action. Take it to the two people who disagree.
6. Keep a fifth of the cases with someone who does not tune the system.
7. Write under the score: who made the list, when, and what it does not cover.

Do not build a large set if nobody is going to decide anything with the score. Ten cases read aloud, with the people who repair and the people who answer the public at the same table, teach more than a thousand that nobody opened.
