# ideia
## The 1984 article split a question that had looked like one
Before Noriaki Kano, almost all quality research used a ruler with two ends: satisfaction at one, dissatisfaction at the other. Improving an item moved a person from one end to the other, always at the same pace. The article Kano published with Nobuhiko Seraku, Fumio Takahashi and Shinichi Tsuji proposed separating what the item **is** from what a person **feels** about it, and tested the separation with television sets and table clocks [@kano1984].

The inspiration came from a long way outside engineering. Frederick Herzberg had said, about work, that what satisfies people and what bothers them are different factors. Chris Chapman and Mario Callegaro, survey researchers at Google, read the 1984 article as a transfer of that idea to products, and regard the two dimensions as the contribution that still stands [@chapman2022, p. 25]. The same authors point out a detail that almost every guide leaves out: the original text discusses two examples and does not claim that the questions or the table are correct in general [@chapman2022, p. 28].

Keep that difference in size in mind. An idea about feelings, with two examples, became over four decades a procedure with a name, a table, coefficients and a spreadsheet template. The review by Lars Witell, Martin Löfgren and Jens Dahlgaard counted 147 articles between 1984 and 2012 and divided the history into three phases: emergence, exploration and explosion. The phase the authors asked for next is called explanation [@witell2013].

## Four things share the same name
When somebody says "we ran a Kano", they may be talking about any of four objects. The objects have different qualities, and a criticism of one does not reach the others.

1. The **theory**: satisfaction responds to delivery in different ways depending on the item. This is the picture with the curves.
2. The **questionnaire**: two questions per item, with five closed answers to each.
3. The **table**: the rule that turns a pair of answers into a class.
4. The **sums**: what is done with many classes, from the most common class to the gain and loss coefficients.

The theory may be right and the questionnaire may measure badly. The questionnaire may measure well and the sums may throw away what it found. Most of the technical discussion in this lesson comes down to finding out which of the four pieces failed.

::: definicao The two signals in an answer
For one person and one item, call **liking** the signal that is 1 when they answer "like" to the question with the item, and 0 otherwise. Call **missing** the signal that is 1 when they answer "dislike" to the question without the item, and 0 otherwise. Once contradictory answers and those of people who would rather not have the item are removed, the class is: delights if (1, 0), proportional if (1, 1), must-be if (0, 1) and indifferent if (0, 0).
:::

The definition rewrites the full table, which the section on the inner workings checks cell by cell. It brings a surprise: "must-be" does **not** mean that the person answered "it must be so". Somebody who said "neutral" to having it and "dislike" to lacking it also lands in must-be. The table treats "must be so", "neutral" and "can live with it" as the same answer.

## Five sets of authors, five Kanos
Books tend to present the method as a single thing. The articles disagree on points that change the decision.

| Who | What they mean by classifying | What changes for you |
|---|---|---|
| Kano and colleagues, 1984 | Separating must-be, one-dimensional and attractive quality by reaction [@kano1984] | One class per item comes out |
| Sauerwein and colleagues, 1996 | Counting answers, splitting audiences and breaking ties in the order must-be, proportional, delights, indifferent [@sauerwein1996, p. 9] | What bothers people comes first |
| Tontini and Sant'Ana, 2008 | Measuring the distance between today's satisfaction and the satisfaction imagined with and without the item [@tontini2008, p. 116-117] | Current performance enters, which the table ignores |
| Mikulić and Prebežac, 2011 | Distinguishing the class of an item before it exists from its effect once it is built [@mikulic2011] | An attractive item may end up causing dissatisfaction |
| Nayebi and Ruhe, 2019 | Giving each class a degree and optimising satisfaction and dissatisfaction as two goals [@nayebi2019, p. 1] | The single class disappears; a trade-off remains |

The fourth row needs care. Josip Mikulić and Darko Prebežac assessed five techniques and concluded that only two work at the design stage, when the item does not exist yet: the Kano questionnaire and direct classification, in which you explain the classes and the person chooses one. The techniques that calculate the effect of an attribute on overall satisfaction answer another question, because they need somebody to have used the service already [@mikulic2011]. Comparing the two results and being puzzled by the difference is comparing an expectation with an experience.

## Neighbours that get mistaken for the class
**Importance** is how much weight a person says something carries. **Class** is the shape of the reaction. An emergency exit is extremely important and nobody praises it. Emmanuel Mkpojiogu and Nor Laily Hashim compared the two measures with 50 people at a university in Malaysia who assessed an Ebola information system. Stated importance moved together with the satisfaction index ($r = 0.91$), and its relation with the dissatisfaction index did not reach significance in the two-tailed test [@mkpojiogu2016]. The sample is small, but the signal matters: people who ask "is it important?" tend to hear about what pleases.

**Legal obligation** comes from outside the survey. A health regulation applies even if no person interviewed misses it. Further on there is a Brazilian case in which that difference vanishes from the spreadsheet.

**Priority** is a decision with cost, deadline and risk. The class has none of the three. Choosing the method by the question is the subject of [aula:metodosprio], the comparison between yield and work is in [aula:rice], and the price of waiting is in [aula:atrasocusto].

**Quality that a person cannot see** is the most treacherous neighbour. You can only miss what you perceive. Hot water disappears, and the body tells you. A backup that has not run for six months tells nobody. The Kano questionnaire measures reactions to **perceived** absences, and is silent about the rest.

Economics has a name for this. **Credence goods** are those whose quality the buyer cannot judge even after use, such as a car repair, a medical appointment or computer work. Loukas Balafoutas and Rudolf Kerschbamer, at the University of Innsbruck, reviewed fifteen years of that literature. Two mechanisms keep reappearing as protection for people who cannot check: **liability**, when the law prevents the seller from delivering less than is needed, and **verifiability**, when it is possible to prove what was done [@balafoutas2020, p. 2-3].

The parallel with this lesson is ours, and it is direct. For a credence good, a satisfaction survey does not discover the must-be, because the person does not perceive its absence. What discovers it is the regulation, the record and the audit. When you hear "nobody has complained about that", ask whether anybody would have been able to complain.

# imagine
## What the guest house shows and what it hides
The analogy is right about the essentials. Hot water and the note are items of different natures, and no increase in the number of notes makes up for a freezing shower. It is right about silence as well: the praise that does not arrive is information.

It misleads in three ways. **The shower is visible.** Its failure shows up in seconds, to any guest. Much of what holds a service together fails silently, and people find out later, or never. **The shower is the same for everyone.** A handrail, a caption or a ramp is indispensable to some people and invisible to the others. **The note is free.** In real life, what delights competes for the same weeks as the boiler service.

The analogy also hides the people who are not in the guest house. Those who gave up on booking because there was no ramp did not answer the survey. Every Kano classification describes **the people who reached the form**.

# preveja
## Makers tend to overrate how much they will please
A microwave oven manufacturer lent new models to 30 customers for a week and asked for ideas. It received 108. The company picked 21, and 87 people answered the Kano questionnaire about them. The result: 8 delighted, 2 were proportional, 5 indifferent and 6 had no clear class [@witell2008, p. 574-576]. The factory team also scored the value to customers, and in general it **believed in the ideas more than the customers did** [@witell2008, p. 578].

Look at the funnel. The 21 ideas were already the best in the eyes of specialists, and more than half did not clearly delight anybody. If your team predicts that a list of ten items has eight that delight, doubt the prediction before you doubt the questionnaire.

## Researchers get their own hypotheses wrong too
Chapman and Callegaro chose three phone features to test the method, each as a textbook example: a touch screen, must-be; charging without a cable from ambient light, attractive; a better camera, proportional. The first two worked. The camera did not. Its most common class was "delights", with 30.5% of the answers, and only 22.7% saw it as proportional [@chapman2022, p. 35]. Two survey specialists, with an item that looked self-evident, got the class wrong.

The lesson is not that intuition is useless. It is that intuition has to be **written down first**. Without a recorded guess, the result always looks natural: "of course, cameras delight". The same sentence would have been said about any other class.

## Three hasty readings of the result
**"Delights" means "do it first".** The class says how people react, not how much it is worth, how much it costs or what breaks without it.

**"Must-be" means "keep improving it".** The theory says the opposite: above an adequate level, the return in satisfaction is small. The confusion comes from the word, which sounds urgent.

**"Indifferent" means "cut it".** An indifferent class may mean that nobody minds, that nobody understood, that the description was poor or that two strong opinions cancelled each other out in the total. The fourth possibility is the cot in the guest house, and the other three are investigated by talking to people.

::: exemplo The guess that fits on a card
Before opening the answers, each person on the team writes, for every item: the expected class, the percentage it will get and **what would change their mind**. At Tide House, Beto would have written "water: must-be, 9 out of 10". Rosana, "water: indifferent, 7 out of 10". The value of the card appears in the conversation between the two, and that conversation happens even if the survey never does.
:::

# rodar
## The guest house sheet, read again with doubt
Eight out of ten guests put hot water in must-be, and two in proportional. It looks like a comfortable win. Ask the suspicious question: if the two classes were tied among all guests, how often would ten people give 8 to 2, or more, to either side?

$$ \Pr = 2 \cdot \frac{\binom{10}{8} + \binom{10}{9} + \binom{10}{10}}{2^{10}} = 2 \cdot \frac{45 + 10 + 1}{1024} \approx 0.109 $$

Once in every nine times. Ten people make a good conversation and weak evidence. The guest house decision is still sound, for another reason: **must-be and proportional agree about the absence**. All ten dislike being without water, and that signal does not depend on separating the two classes. When the doubt lies between two classes that call for the same action, it can stay unanswered.

## The coefficients count two signals, one at a time
When answers are spread out, the most common class throws nearly everything away. The classic way out is a pair of coefficients. With $A$ for delights, $O$ for proportional, $M$ for must-be and $I$ for indifferent [@sauerwein1996, p. 10]:

$$ \text{gain} = \frac{A + O}{A + O + M + I} \qquad \text{loss} = \frac{O + M}{A + O + M + I} $$

The ski study, with more than 1,500 interviews, shows how they are used. Edge grip on hard snow had 49.3% of "must-be" answers [@sauerwein1996, p. 9], with a gain of 0.40 and a loss of 0.83. The free maintenance service had a gain of 0.89 and a loss of 0.25 [@sauerwein1996, p. 11]. The first prevents harm, and the second creates joy. In the source, loss carries a minus sign; here it is positive, so that sizes can be compared.

::: teorema Gain and loss are the frequencies of the two signals
Among valid answers, gain is the proportion of people whose **liking** signal is 1, and loss is the proportion whose **missing** signal is 1.
:::

::: demonstracao
By the definition of the signals, $A$ counts the pairs (1, 0) and $O$ counts the pairs (1, 1). Together they are all the people with liking equal to 1, and the denominator counts all valid answers. The first part is proved. $O$ counts (1, 1) and $M$ counts (0, 1). Together they are all the people with missing equal to 1. ∎
:::

The proof is short, and the consequence is large. The coefficients say how many people like the item and how many miss it, and they **do not say whether they are the same people**.

::: teorema The same point on the chart fits opposite audiences
With gain $g$ and loss $p$ fixed, the proportion $o$ of proportional answers can be any value between $\max(0,\ g + p - 1)$ and $\min(g,\ p)$. The most common class can change within that interval.
:::

::: demonstracao
With $g$ and $p$ fixed, the other proportions are determined: $a = g - o$, $m = p - o$ and $i = 1 - g - p + o$. None can be negative. From $a \ge 0$ and $m \ge 0$ comes $o \le \min(g, p)$. From $i \ge 0$ and $o \ge 0$ comes $o \ge \max(0, g + p - 1)$. Every value between the two limits works. To see the class change, take $g = p = 0.5$. With $o = 0$, half the audience is delighted and the other half finds it a must-be. With $o = 0.5$, half finds it proportional and the other half does not mind. ∎
:::

```svg alt="Three bars. The first is half delights and half must-be; the second has a quarter of each class; the third is half proportional and half indifferent" legenda="Three very different audiences land on the same point of the gain and loss chart. The two coefficients do not say who is who."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="34" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Audience 1</text><rect x="20" y="42" width="176.0" height="30" rx="5" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="108.0" y="63" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">delights</text><rect x="200.0" y="42" width="176.0" height="30" rx="5" fill="#fb8b8b" stroke="none" stroke-width="2" opacity="1"/><text x="288.0" y="63" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">must-be</text><text x="20" y="102" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Audience 2</text><rect x="20" y="110" width="86.0" height="30" rx="5" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="63.0" y="131" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">D</text><rect x="110.0" y="110" width="86.0" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="153.0" y="131" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">P</text><rect x="200.0" y="110" width="86.0" height="30" rx="5" fill="#fb8b8b" stroke="none" stroke-width="2" opacity="1"/><text x="243.0" y="131" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">M</text><rect x="290.0" y="110" width="86.0" height="30" rx="5" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="333.0" y="131" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">I</text><text x="20" y="170" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Audience 3</text><rect x="20" y="178" width="176.0" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="108.0" y="199" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">proportional</text><rect x="200.0" y="178" width="176.0" height="30" rx="5" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="288.0" y="199" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">indifferent</text><text x="200" y="232" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">in all three: gain 0.50 and loss 0.50</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">audience 2: a quarter in each class</text></svg>
```

There is one case in which the chart alone reveals the class: when liking and missing are independent, so that knowing one tells you nothing about the other. Then $o = gp$, and the most common class is that of the quadrant, with the lines at 0.5. Check one comparison: proportional beats delights if $gp > g(1-p)$, that is, if $p > 0.5$. The others follow in the same way. Without independence, the quadrant is a guess. That is why you should publish the **four counts** next to the point.

## The same 22 forms gave two classifications
The theorem has a Brazilian example. In a dissertation at the Federal University of São Carlos, Thiago Karaski studied packaging for a car maker's spare parts, with 22 dealership representatives. He classified ten attributes in two ways: by the most common class and by position on the gain and loss chart. **Four changed class and two changed in part** [@karaski2024, p. 100-103].

Take "fits in storage spaces". There were 10 proportional answers, 7 must-be, 5 indifferent and none that delighted. By counting, it is proportional. By the chart, with a gain of 0.45 and a loss of 0.77, it falls in the must-be quadrant. Both calculations are correct. The quadrant assumes that liking and missing are independent, and here they are not: **all** ten people who like it also miss it. If they were independent, we would expect eight proportional answers, and must-be would win.

Notice who answered as well. The researcher had no direct access to the dealerships, and representatives spoke for them [@karaski2024, p. 111]. It is the most common situation in companies: the sales team answers for the customer. The result then measures **what the go-between thinks the customer feels**. It is worth having as a hypothesis, and the study sheet needs to say so on its first line. This dissertation did.

Finally, "protection and preservation" received 11 votes for must-be and 11 for proportional. An exact tie between two classes that agree about the absence: all 22 mind if the part arrives damaged. The decision is made, and the class can stay tied.

## A public service with 648 responses and hardly any winners
Yang Zhu and colleagues studied 29 demands of Beijing's public services app, with 648 valid questionnaires. Many companies would envy that sample. The program redoes the sums for four demands from the published counts [@zhu2025]. The last column divides the distance between the winning class and the runner-up by the sampling error of that distance; near zero, the win is noise.

```python rodar
from math import sqrt

# delights, proportional, must-be, indifferent,
# reverse, questionable
BEIJING = {
    "intelligent navigation": (145, 158, 147, 149, 24, 25),
    "human support": (140, 129, 154, 160, 38, 27),
    "privacy": (159, 253, 97, 73, 36, 30),
    "data security": (62, 87, 253, 174, 41, 31),
}


def summary(counts):
    a, o, m, i, r, q = counts
    base, everyone = a + o + m + i, sum(counts)
    top, second = sorted(counts, reverse=True)[:2]
    p1, p2 = top / everyone, second / everyone
    error = sqrt((p1 + p2 - (p1 - p2) ** 2) / everyone)
    return (a + o) / base, (o + m) / base, p1, (p1 - p2) / error


print(f"{'':<23} gain  loss  top signal/noise")
for name, counts in BEIJING.items():
    g, p, top, z = summary(counts)
    print(f"{name:<23}{g:.2f}  {p:.2f}  {top:>4.0%}  {z:>6.1f}")
```

**Intelligent navigation** received 145 "delights" answers, 158 "proportional", 147 "must-be" and 149 "indifferent". The study records it as proportional. It is the exact centre of the chart, with the four classes almost equal: three in every four people gave another answer. The usual test of equality among the four counts gives $\chi^2 = 0.66$ with 3 degrees of freedom, and a difference of that size or larger would appear by chance almost nine times in ten.

**Human support** is more serious. It came out "indifferent" by 160 to 154 over "must-be". Six people in 648 separate "nobody minds" from "it cannot be missing". The authors noticed the problem, applied two other calculations and warn that human support may matter to groups such as older people [@zhu2025]. Anybody who received only the column with the winning class could close the counter.

**Privacy** and **data security** do have a winner: the distance is more than three times the error. Even so, the winning class holds 39% of the people.

## How many people you need depends on the distance, not on custom
The number of answers required can be calculated. If the two most common classes have proportions $p_1 > p_2$ in the audience, the observed difference has a standard error of $\sqrt{(p_1 + p_2 - (p_1 - p_2)^2)/n}$. To get the order of the two right with a 95% chance:

$$ n \approx 1.645^2 \cdot \frac{p_1 + p_2 - (p_1 - p_2)^2}{(p_1 - p_2)^2} $$

| First and second class | People needed |
|---|---|
| 50% and 20% | about 20 |
| 45% and 25% | about 45 |
| 40% and 30% | about 190 |
| 35% and 30% | about 700 |

The calculation is the lesson's own, compares two classes at a time and assumes answers from a random sample. The right number of people **does not exist before the result**: a clear item settles with twenty, and a divided item does not settle with two hundred.

Chapman and Callegaro reached this by experience. From 7,624 answers, they drew a thousand samples of each size and saw how many repeated the class of the full set. The touch screen was right 94% of the time with ten people. The camera was right half the time with ten, 65% with fifty and 85% with two hundred [@chapman2022, p. 38]. The authors recommend two hundred people as a floor, and warn that the floor rises with more items or less clear ones [@chapman2022, p. 39]. The public handbook of GitLab, a software company, suggests 50 to 80 [@gitlab2026]. The recommendation works for the touch screen and fails with the camera.

The program repeats the draw using only the published proportions, without the original data. The pattern reappears.

```python rodar
import random
from collections import Counter

CLASSES = ["delights", "indifferent", "must-be", "proportional", "questionable", "reverse"]
CAMERA = [0.305, 0.244, 0.159, 0.227, 0.057, 0.008]
TOUCH = [0.054, 0.111, 0.599, 0.194, 0.036, 0.006]


def hits(weights, people, rounds=400):
    right = CLASSES[weights.index(max(weights))]
    total = 0
    for _ in range(rounds):
        picks = random.choices(CLASSES, weights, k=people)
        votes = Counter(picks)
        top = max(votes.values())
        tied = [c for c in votes if votes[c] == top]
        total += (right in tied) / len(tied)
    return total / rounds


random.seed(18)
print(" people    touch screen   better camera")
for n in (10, 50, 200, 500):
    tch, cam = hits(TOUCH, n), hits(CAMERA, n)
    print(f"{n:>7}{tch:>14.0%}{cam:>16.0%}")
```

```svg alt="Line chart. The touch screen repeats its class in 94% of samples of ten people and reaches 100%; the camera starts at 50% and only passes 80% with 200 people" legenda="Height is the chance that a sample repeats the class of the full set. Data from Chapman and Callegaro. The clear item settles with ten people; the divided one needs two hundred to cross the 80% line."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 200H384" stroke="#334155" stroke-width="1.5"/><text x="44" y="205.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><path d="M50 147H384" stroke="#334155" stroke-width="1.5"/><text x="44" y="151.66666666666669" font-size="15" text-anchor="end" fill="#a9b7c6">60%</text><path d="M50 93H384" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="44" y="98.33333333333331" font-size="15" text-anchor="end" fill="#facc15">80%</text><path d="M50 40H384" stroke="#334155" stroke-width="1.5"/><text x="44" y="45.0" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><path d="M58 55.2L120 43.5L182 40.0L244 40.0L306 40.0L368 40.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="58" cy="55.2" r="5" fill="#fb8b8b"/><circle cx="120" cy="43.5" r="5" fill="#fb8b8b"/><circle cx="182" cy="40.0" r="5" fill="#fb8b8b"/><circle cx="244" cy="40.0" r="5" fill="#fb8b8b"/><circle cx="306" cy="40.0" r="5" fill="#fb8b8b"/><circle cx="368" cy="40.0" r="5" fill="#fb8b8b"/><path d="M58 173.1L120 161.1L182 132.5L244 102.1L306 78.9L368 49.1" fill="none" stroke="#34d399" stroke-width="3.5"/><circle cx="58" cy="173.1" r="5" fill="#34d399"/><circle cx="120" cy="161.1" r="5" fill="#34d399"/><circle cx="182" cy="132.5" r="5" fill="#34d399"/><circle cx="244" cy="102.1" r="5" fill="#34d399"/><circle cx="306" cy="78.9" r="5" fill="#34d399"/><circle cx="368" cy="49.1" r="5" fill="#34d399"/><text x="58" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="120" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="182" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><text x="244" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="306" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">200</text><text x="368" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">500</text><text x="216" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">people in the sample</text><text x="160" y="30" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">touch screen</text><text x="226" y="178" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">better camera</text></svg>
```

::: experimento Measure how firm your own survey is
Put the counts of one of your items in place of `CAMERA`, with the proportions adding up to 1. Run it with the number of people you interviewed. If the hit rate falls below 80%, do not publish a class: publish the distribution. The program assumes that the observed proportions are the true ones, which is optimistic, because they carry error too.
:::

## Fieldwork in seven moves
A small, honest survey fits into two weeks. The sequence below brings together what the studies in this lesson teach.

1. **Set aside what is not up for a vote.** List law, safety, accessibility and silent failure. Those items leave the questionnaire.
2. **Choose five to eight items.** Each item costs two questions, and tiredness grows with the list. Describe the benefit, not the technology.
3. **Talk to five people** thinking aloud. The target is the wording: what did they take "it must be so" to mean?
4. **Define the audiences before collecting.** Choose the split by need, with a written reason. Splitting after seeing the numbers always finds some group that differs, by chance.
5. **Collect in random order**, with the two questions for each item together and an open question at the end: "what did we forget to ask?".
6. **Repeat two items** with some of the people, at the end of the interview. This measures how much your own audience wavers.
7. **Publish the sheet**, with counts, who was left out and the ordering rule.

Move 6 is the one hardly anybody makes and the one that most changes your confidence in the result. It costs a minute per person.

# linhas
## The whole table, cell by cell
The short lesson showed a reduced version. The full one crosses five answers to the question with the item and five to the question without it, as Sauerwein and colleagues reproduce it [@sauerwein1996, p. 6]. The twenty-five cells become six classes: the four already seen, plus **reverse**, for people who would rather the item did not exist, and **questionable**, for people who gave two answers that do not go together.

```svg alt="Five by five table. The first row has questionable, three delights and one proportional; the three middle rows have reverse, three indifferent and one must-be; the last has four reverse and one questionable" legenda="Rows are the answer with the item, and columns, without it. Look at the three middle rows: they are identical. Only the first row and the last column matter."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="240" y="22" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">without the item</text><text x="144" y="48" font-size="15" text-anchor="middle" fill="#a9b7c6">like</text><text x="198" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">must be so</text><text x="252" y="48" font-size="15" text-anchor="middle" fill="#a9b7c6">neutral</text><text x="306" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">live with</text><text x="360" y="48" font-size="15" text-anchor="middle" fill="#a9b7c6">dislike</text><text x="108" y="98" font-size="15" text-anchor="end" fill="#a9b7c6">like</text><rect x="118" y="76" width="50" height="32" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" opacity="1"/><text x="143" y="98" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">?</text><rect x="172" y="76" width="50" height="32" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2" opacity="1"/><text x="197" y="98" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">D</text><rect x="226" y="76" width="50" height="32" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2" opacity="1"/><text x="251" y="98" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">D</text><rect x="280" y="76" width="50" height="32" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2" opacity="1"/><text x="305" y="98" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">D</text><rect x="334" y="76" width="50" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2" opacity="1"/><text x="359" y="98" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">P</text><text x="108" y="134" font-size="15" text-anchor="end" fill="#a9b7c6">must be so</text><rect x="118" y="112" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="143" y="134" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="172" y="112" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="197" y="134" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="226" y="112" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="251" y="134" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="280" y="112" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="305" y="134" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="334" y="112" width="50" height="32" rx="4" fill="#3b2020" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="359" y="134" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">M</text><text x="108" y="170" font-size="15" text-anchor="end" fill="#a9b7c6">neutral</text><rect x="118" y="148" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="143" y="170" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="172" y="148" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="197" y="170" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="226" y="148" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="251" y="170" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="280" y="148" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="305" y="170" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="334" y="148" width="50" height="32" rx="4" fill="#3b2020" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="359" y="170" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">M</text><text x="108" y="206" font-size="15" text-anchor="end" fill="#a9b7c6">live with</text><rect x="118" y="184" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="143" y="206" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="172" y="184" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="197" y="206" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="226" y="184" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="251" y="206" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="280" y="184" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="305" y="206" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="334" y="184" width="50" height="32" rx="4" fill="#3b2020" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="359" y="206" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">M</text><text x="108" y="242" font-size="15" text-anchor="end" fill="#a9b7c6">dislike</text><rect x="118" y="220" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="143" y="242" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="172" y="220" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="197" y="242" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="226" y="220" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="251" y="242" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="280" y="220" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="305" y="242" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="334" y="220" width="50" height="32" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" opacity="1"/><text x="359" y="242" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">?</text><text x="16" y="66" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">with the item</text><text x="20" y="282" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">D</text><text x="38" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">delights</text><text x="114" y="282" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">P</text><text x="132" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">proportional</text><text x="236" y="282" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">M</text><text x="254" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">must-be</text><text x="20" y="306" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">I</text><text x="38" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">indifferent</text><text x="140" y="306" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">r</text><text x="158" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">reverse</text><text x="236" y="306" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">?</text><text x="254" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">questionable</text></svg>
```

The program writes the rule with the two signals and counts the cells.

```python rodar
from collections import Counter

NOTES = ["like", "must be so", "neutral", "live with", "dislike"]


def label(have, lack):
    if have == lack and have in ("like", "dislike"):
        return "questionable"
    if have == "dislike" or lack == "like":
        return "reverse"
    likes = have == "like"
    minds = lack == "dislike"
    return {
        (True, False): "delights",
        (True, True): "proportional",
        (False, True): "must-be",
        (False, False): "indifferent",
    }[likes, minds]


pairs = Counter(label(h, k) for h in NOTES for k in NOTES)
print("Pairs of the table in each class:")
for name, n in pairs.most_common():
    print(f"  {name:<13}{n:>2} of 25 = {n / 25:.0%}")
```

Three facts follow, and none of them usually appears in the guides.

**The middle is a single block.** The answers "must be so", "neutral" and "live with" sit in different places on the sheet and receive the same treatment. Somebody who writes "it must be so, not having it is outrageous" and somebody who writes "whatever" share the same row of the table. Only the second answer separates them.

**The classes have different sizes.** A person ticking at random lands in indifferent 36% of the time, in reverse 28% and in proportional 4%. A survey full of distracted answers gains indifferents and reverses. If those two classes grow together towards the end of the form, the likely cause is tiredness, not opinion. The inference is the lesson's; the remedy is to randomise the order of the items and compare the start with the end.

**The border is thin.** If a person swaps "must be so" for "like" on the first question, their answer moves from must-be to proportional. The feeling may be the same: I like it and I count on it. The section on failures shows how often that swap happens.

## The two questions, written for a person and not for a manual
The Innsbruck article offers advice that has aged well: describe the **problem solved**, not the technical solution. People have no opinion about a trapezoidal ski edge; they know what it is to slide on ice [@sauerwein1996, p. 5-6]. The same group prefers the standardised spoken interview, because the format is odd and usually needs explaining [@sauerwein1996, p. 8].

The second question is the harder one. Imagining the absence of something you have never had is an exercise in fiction, and negatively worded questions tend to be less reliable [@chapman2022, p. 27]. One way out is to describe the scene, without a "not":

| Item | Manual wording | Scene wording |
|---|---|---|
| Hot water | How do you feel if the guest house does **not** have hot water? | You turn on the shower at night and the water stays cold. How do you feel? |
| Delay alert | How do you feel if the app does **not** warn you about a delay? | The bus is twenty minutes late and you find out at the stop. How do you feel? |
| Data export | How do you feel if there is **no** export? | You are changing systems and have to copy everything by hand. How do you feel? |

That way out has a cost, and there is Brazilian evidence against it. According to Andrine Felipe's account, Tontini and Theiss tested the wording of the negative question and the order of the two questions in 2005. With the word "not", there were fewer problems of interpretation, because a description of absence without it is open to different readings; and the two questions in sequence were better understood than shuffled ones [@felipe2024, p. 61]. The scene is also **stronger**: it carries the emotion of the absence, and an item described with more drama than its neighbour earns a class that belongs to the wording.

What should you do with the disagreement? Keep the two questions for each item together. Test both wordings with five people thinking aloud. Use the same degree of drama for every item. And keep the wording with the result, because without it nobody can repeat the survey.

## The names of the answers matter more than the layout of the scale
"It must be that way" has no single translation, and even in English it pulls in two directions. "It must be so", "I expect it", "it is the least they can do" and "I count on it" ask different things of the reader. The option also mixes an expectation about the world with a judgement about what is owed. Chapman and Callegaro show that somebody can, quite reasonably, tick all five answers for the same item: like it because it is fast, expect it because the brand always does this, neutral because there are pros and cons, tolerate it because I can buy another cable, and dislike it because I would rather not change [@chapman2022, p. 27].

Their alternative is to separate the dimensions. Ask how much the benefit appeals to the person and, on another scale, how much the problem worries them. The chart still has two axes, and each axis measures one thing [@chapman2022, p. 40]. You lose the names of the classes. You gain knowledge of what was asked.

## Five instruments, five questions
The questionnaire is one of several ways of finding out what weighs on people. The table brings together the comparison by Mikulić and Prebežac [@mikulic2011], Esperidião's experience with statistical techniques [@esperidiao2025, p. 93-96] and the proposal by Chapman and Callegaro [@chapman2022, p. 40-42]. The last column is the lesson's judgement.

| Instrument | Answers | Requires | Fails when |
|---|---|---|---|
| Interview about memorable episodes | What has already delighted or infuriated you? | Memory of real use | The basic has always worked and nobody remembers it |
| Kano questionnaire | How would you react with and without this? | Imagining the absence | The item is too new or invisible |
| Direct classification | Which of these classes would you put this in? | Explaining the classes to each person | The explanation pulls the answer |
| Best and worst choice | What weighs more than what? | Several rounds of choice | You want the shape of the reaction, not the weight |
| Penalty and reward regression | How much does the overall score fall or rise with each item? | Many people who already use it | The sample is small for so many items |

No row does everything. The first is the cheapest and the most forgotten: asking somebody to describe the last time they were furious reveals basics that no list foresaw. The last looks at what people have lived through, and so it is no use for what does not exist yet. That was where a sample of 283 people proved short for 50 variables.

The combination that suits most teams has two steps. Interview to **discover items**, with questions about episodes. Then use the two Kano questions to **measure reactions** to a short list. Taking only the second step measures with care a list that may be incomplete.

## What to do with the classified list: two rules that contradict each other
Classifying does not put things in order. Even so, people who publish a Kano usually end up with a queue, and there lies a disagreement that is almost never declared.

Sauerwein and colleagues put first what causes dissatisfaction: must-be, proportional, delights, indifferent [@sauerwein1996, p. 9]. Zhu and colleagues, with the same method and the same table, use proportional, delights, must-be, indifferent. The effect is visible. In the final queue of the 29 demands on Beijing's government, network security came 21st and data security 24th, behind eleven items that delight, such as the robot assistant and the rating system at the counter [@zhu2025].

Neither order came from the data. Each is a **value judgement applied after** the survey. The first assumes that preventing harm comes before creating joy. The second assumes that the basics are already secured and that what is missing is growth. Both can be reasonable, in different situations. The mistake is to hand over the queue without saying which assumption produced it.

::: exemplo The line missing from the slide
"We ordered by loss, because two boiler failures cost us guests this year. If the basics had been firm for a year, we would order by gain." The reader knows what was measured, what was chosen and what would change the order.
:::

## "Must-be first" is a rule as well, and it fails too
It would be convenient to end with a fixed order. The Brazilian study in the next section stands in the way. It published the equation that links four items of a video rental shop to satisfaction, on a scale from −5 to 5, with two must-be items (courtesy and variety) and two that delight (a loyalty scheme and a returns box) [@tontini2008, p. 120]. The program uses that equation, adds an **invented cost** in weeks and looks for the best plan for each deadline.

```python rodar
from itertools import product

WEEKS = {"variety": 5, "courtesy": 4, "loyalty": 2, "box": 2}


def satisfaction(v, c, f, k):
    total = -3.733 + 1.974 * v + 2.649 * c
    total += 0.775 * f + 0.922 * k
    return total + c * v * (0.836 * f + 0.444 * k)


def best(limit):
    plans = []
    for choice in product((0, 1), repeat=4):
        costs = WEEKS.values()
        spent = sum(e * w for e, w in zip(choice, costs))
        if spent <= limit:
            plans.append((satisfaction(*choice), choice))
    score, choice = max(plans)
    return score, [n for n, e in zip(WEEKS, choice) if e]


for limit in (4, 6, 8, 9, 11, 13):
    score, items = best(limit)
    names = " + ".join(items)
    print(f"{limit:>2} weeks {score:>6.2f}  {names}")
```

Read the 8-week deadline. The best plan takes courtesy and **both items that delight**, and leaves variety out. The rule "all the must-be items first" would spend 4 weeks on courtesy and then stop, because variety costs 5 and only 4 are left. With 9 weeks the order flips: the two must-be items together move ahead. With 11, the loyalty scheme comes in.

The sums teach three things. The best plan **changes composition** when the deadline changes, so cutting a queue in the middle does not give the best smaller plan. One of the must-be items never leaves, the one with the greatest weight. And the surprise is worth more once both basics are standing, because of the term that multiplies.

The exercise has serious limits. The coefficients come from 152 students who assessed imagined combinations, the costs are ours, and average satisfaction does not say who was left out. It serves to test a rule, not to plan a shop. When deliveries compete for the same capacity, adding up the whole set is the subject of [aula:portfolio].

## A sheet that defends itself
A Kano result leaves the room without the person who would explain it. The sheet below takes the explanation along. The data are invented.

| Field | Fast internet, Tide House |
|---|---|
| Audience and recruitment | 60 guests in April, invited at breakfast |
| Who was left out | Those who left before 7 am, those who do not read English, those who gave up on booking |
| Wording used | "You try a video call at night and it freezes. How do you feel?" |
| Counts | Delights 9, proportional 27, must-be 19, indifferent 5 |
| Gain and loss | 0.60 and 0.77 |
| Firmness | Proportional against must-be: a distance of 13 points, 1.2 times the error; both call for a repair |
| By audience | People who work at night: must-be for 14 of 20 |
| Ordering rule | Loss first, by the owner's decision |
| External obligation | None found for this item |
| Date and validity | April; repeat before next season |

The rows that change most decisions are the two that hardly anybody fills in: who was left out and the external obligation.

# quebre
## The same person changes their answer within seconds
Chapman and Callegaro did what hardly anybody does with a Kano questionnaire: they repeated the question. Within a single survey, with 1,501 people in that version, one item appeared twice, seconds apart. Those who had answered "like" repeated it in 91% of cases. Those who had answered "expect" repeated it in **39%**, and 41% switched to "like" [@chapman2022, p. 29-30].

Read that switch with the table in hand. If the second answer is "dislike", "expect" leads to must-be and "like" leads to proportional. The border the method values most runs through the point where people waver most. The correlation between the two passes was 0.735, in the lower part of what the authors call marginal reliability [@chapman2022, p. 31].

::: limite What that study does not prove
These are three features of a single product, the phone, and the repetition was done with **one** of them, which does not exist yet. The wavering may be smaller with hot water than with a cable-free charger. The authors worked at Google and argue for a set of alternative techniques. The result asks you to measure the wavering in your own case, and does not license the claim that every Kano is wrong to that extent.
:::

There is another side. The Innsbruck work with skis reports that no item exceeded 2% of questionable answers [@sauerwein1996, p. 7]. Mikulić and Prebežac, after comparing five techniques, kept the questionnaire as one of the two acceptable for the design stage [@mikulic2011]. This lesson's reading: people answer coherently **within** one pass, and the next pass may bring another coherent answer. Coherence and stability are separate qualities.

## An answering error that runs one way changes the winner
If people swapped answers in every direction, the errors would partly cancel out. The repetition showed something else: from "expect" to "like" the passage was 41%, and from "like" to "expect", 2% [@chapman2022, p. 30]. The error has a direction, and what it does can be calculated.

Suppose an audience in which the true proportion of must-be is $M$ and that of proportional is $O$. A fraction $e$ of those in must-be answer "like" by mistake and show up as proportional. A fraction $d$ of those in proportional go the other way. The sheet shows:

$$ M' = (1 - e)\,M + d\,O \qquad O' = (1 - d)\,O + e\,M $$

Take $M = 0.60$ and $O = 0.20$: three must-be for each proportional. With $e = 0.40$ and $d = 0.02$, the sheet shows $M' = 0.364$ and $O' = 0.436$. **Proportional wins**, and no number of extra people repairs that, because the error does not come from sampling. With $e = 0.15$ and $d = 0.05$, the right order survives, at 0.52 against 0.28.

The winner flips when $M(1 - 2e) < O(1 - 2d)$, which comes from subtracting the two equations. If you know $e$ and $d$, you can go back from the sheet to the audience, with $T = M' + O'$:

$$ M = \frac{M' - d\,T}{1 - e - d} $$

The rates come from repeating the item with twenty or thirty people from your audience. The calculation treats the second answer as the true one, which is optimistic, because that one wavers too. Even so, the exercise separates two problems that are often confused: **more people** reduce sampling error, and only **better questions** reduce answering error.

## Changing the scale made the must-be vanish
This is the Brazilian case promised earlier. A dissertation at the Federal University of Ceará assessed the sterilisation centre of the Dentistry course in Sobral. That is where instruments used on patients are received, cleaned and sterilised. Ninety-nine students classified 29 attributes [@felipe2024, p. 70-71].

The result: 22 attributes delight, 7 are proportional and **none is a must-be**. "Performing the service correctly the first time" was the champion among those that delight, with 70.7%. "Keeping error-free records" also delights. The reading recorded in the work is that the absence of such an attribute causes no dissatisfaction and offers a safety margin [@felipe2024, p. 71-72].

Stop and think about what is being said: in a service that sterilises surgical instruments, getting it right the first time would be a pleasant surprise. Nobody believes that. The author herself devotes pages to the risk of infection and, when explaining the method, uses the **cleanliness of a room** as an example of a must-be attribute [@felipe2024, p. 40]. In the results, the cleanliness and tidiness of the rooms came out as an attribute that delights. So what happened?

The clue is in the questionnaire. The five classic answers were replaced by a satisfaction scale: very satisfied, satisfied, neither satisfied nor dissatisfied, dissatisfied, very dissatisfied [@felipe2024, p. 58, 61]. The table stayed the same [@felipe2024, p. 59]. With that change, "very satisfied" took the place of "like", and **the option "it must be so" disappeared**. For an attribute to be a must-be, a person has to say that they would be less than very satisfied with correct service and very dissatisfied with incorrect service. Hardly anybody answers like that, because it is both polite and true to say that a job well done leaves you very satisfied.

The interpretation is this lesson's, not the dissertation's. There is a loose end: the consent form of the same study describes five other options, among them "I want it to be so" [@felipe2024, p. 133]. We took as applied the scale in the sample question and in the data collection section. The explanation has a test: give the two scales to two randomly drawn halves of the same class and compare the results. If the explanation is right, the must-be reappears in the half that reads the original scale.

The work also offers the antidote. The open questions brought out what the classification did not show, such as the request for more staff [@felipe2024, p. 97]. In the table, the number of staff had come out as an attribute that delights.

## The law does not ask whether the absence bothers anyone
The Brazilian health regulation for these centres requires a system that records the cleaning and sterilisation stages, with files that allow each stage to be traced for at least five years when no specific period applies [@rdc15, art. 26]. Error-free records, which delighted the students, are an **obligation**. No opinion survey changes that.

This can be generalised. There are three sources of "must-be", and the questionnaire reaches only the first:

- **Feeling.** The person perceives the absence and minds. This is what Kano measures.
- **Law.** A statute or a contract requires it, even if nobody notices. In Brazilian public services, the law guarantees users accessibility, equal treatment, deadlines that are met and protection of personal information [@lei13460, art. 5 and 6]. For websites of companies with a head office or representation in the country, accessibility is compulsory [@lbi2015, art. 63].
- **Invisible harm.** The absence hurts without warning. A backup, access control, the right dose, brakes.

Draw up the list for the last two **before** the survey, with people who know about law, safety and operations. Those items do not go into the questionnaire to be classified. If they go in at all, it is to find out whether people know they exist.

The same law on public service users requires satisfaction to be assessed at least once a year, or by another means that guarantees statistical significance, and the result to be published [@lei13460, art. 23]. A town hall that runs a Kano with twenty people in the queue meets little of that requirement.

## A sample that satisfies the law can still hide a group
Go back to the requirement of statistical significance in the yearly assessment of public services. A common reading is to interview close to 385 people, a number that gives a margin of five points for a proportion, with 95% confidence, in a random sample:

$$ n = \frac{1.96^2 \cdot 0.5 \cdot 0.5}{0.05^2} \approx 385 $$

The calculation holds for the population as a whole. If 4% of people have a physical disability, as in the Beijing sample, where they were 26 of 648 [@zhu2025], the 385 interviews bring in about fifteen of them. With fifteen people, the margin exceeds twenty-five points. The report is significant for the town and **silent about those who depend on the service most**.

The way out has a name in statistics: a stratified sample with a boost. Interview more people from the small group than its proportion would call for, publish its result separately and weight only when you add everything up. What the law asks for as assessment and what fairness asks for as attention are different sample sizes. How the requirement applies to a particular public body is a question for its legal department.

## Medicine has already argued about whether satisfaction sees quality
Hospitals ask patients whether they liked the care, and the question "does that measure quality?" has been tested. The result is an instructive disagreement.

**It does not see the technical part.** John Chang and colleagues compared the overall rating given by 236 vulnerable older people with 207 technical indicators of the care they received. Good communication moved together with the rating. Technical quality did not [@chang2006].

**It may even point the wrong way.** Joshua Fenton and colleagues followed 51,946 adults in the United States. The most satisfied quarter had more hospital admissions, spent 8.8% more and had **higher** mortality than the least satisfied quarter, with an adjusted hazard ratio of 1.26 and an interval from 1.05 to 1.53 [@fenton2012]. It is an observed association: it does not prove that satisfaction caused harm.

**It does see, in most studies.** Cathal Doyle, Laura Lennox and Derek Bell gathered 55 studies on patient experience, safety and effectiveness. Positive associations outnumbered absent ones by 429 to 127, and negative ones were rare. For technical quality in particular, the authors themselves call the evidence mixed [@doyle2013].

The three fit together if you separate what each person is able to observe. Being listened to, understanding the treatment and knowing whom to turn to are things patients see, and they help the care. The right dose and the sterile instrument are out of their sight. The rating measures the first group well and barely touches the second. A Kano for an app has the same blind spot: people assess the screen, not what happens to the data after the button.

## Delighting on top of a broken basic yields half as much
Gérson Tontini and André Sant'Ana, of the Regional University of Blumenau, tested the most repeated sentence in the field. They used video rental shops, with two items that delight, a box for returning films out of hours and a loyalty scheme, and two must-be items, courteous service and variety. They built all 16 combinations, and 152 students gave each one a satisfaction score [@tontini2008, p. 115].

With the must-be items missing, the returns box added 0.59 points. With them present, it added 1.38. The loyalty scheme went from 0.85 to 1.47 [@tontini2008, p. 118]. In the fitted equation, variety, loyalty and box together, **without courtesy**, left satisfaction at −0.06, on a scale from −5 to 5. With only the two must-be items, it was 0.89 [@tontini2008, p. 121-122].

```svg alt="Bars in pairs. The returns box adds 0.59 without the basics and 1.38 with them; the loyalty scheme, 0.85 and 1.47" legenda="How much each delighting item adds to satisfaction, on a scale from −5 to 5. The lower bar of each pair is the same item once courteous service and variety are in place. Data from Tontini and Sant’Ana."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="20" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">returns box</text><rect x="150" y="42" width="76.7" height="24" rx="4" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="234.7" y="60" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">+0.59</text><text x="142" y="60" font-size="15" text-anchor="end" fill="#a9b7c6">basics missing</text><rect x="150" y="74" width="179.39999999999998" height="24" rx="4" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="337.4" y="92" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">+1.38</text><text x="142" y="92" font-size="15" text-anchor="end" fill="#a9b7c6">basics firm</text><text x="20" y="134" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">loyalty scheme</text><rect x="150" y="146" width="110.5" height="24" rx="4" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="268.5" y="164" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">+0.85</text><text x="142" y="164" font-size="15" text-anchor="end" fill="#a9b7c6">basics missing</text><rect x="150" y="178" width="191.1" height="24" rx="4" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="349.1" y="196" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">+1.47</text><text x="142" y="196" font-size="15" text-anchor="end" fill="#a9b7c6">basics firm</text><text x="200" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">satisfaction points added</text></svg>
```

The finding corrects the additive reading, in which each item contributes its points and order does not matter. The must-be works like a door: closed, it reduces the value of everything behind it. This is the quantitative case for servicing the boiler before writing notes.

The limits are declared. The sample is of evening students from a single course, present on the day. The answers are about imagined situations. The authors say the result does not generalise to other attributes or to other services [@tontini2008, p. 115, 123]. There is an internal divergence as well: in the direct calculation, the interaction between the two must-be items appeared; in the regression, it vanished [@tontini2008, p. 119-120].

## Time moves the classes, and not in a straight line
The story everybody tells is that of the remote control. Kano surveys in 1983, 1989 and 1998 are said to have shown the same item moving from attractive to one-dimensional and on to must-be, according to the account that Thiago Karaski's dissertation retrieves [@karaski2024]. It is one case, and a case chosen because it works.

What is there beyond it?

**In favour.** Lars Nilsson-Witell and Anders Fundin studied an electronic service that was born indifferent. At the time of the survey, the market saw it as attractive, while early adopters already treated it as proportional or must-be [@nilssonwitell2005]. The classes lived side by side **in the same month**, in people with different lengths of use. The clock that matters may be that of experience, not that of the calendar.

**With reservations.** Martin Löfgren and colleagues asked about 24 packaging attributes, with 708 people in 2003 and another 748 in 2009. They found three paths: that of the successful attribute, that of the passing fashion and that of the attribute that does not move. They also found **backward steps**, in which an attribute takes a step back after a change of design, for example [@lofgren2011].

**With little force.** Yuri Borgianni brought together 176 pairs of published results about the same item on different dates, four years apart on average. The predicted path was confirmed in part. Time and the initial class, together, explain close to 10% of what is observed, by a pseudo-$R^2$ of 0.099 [@borgianni2018, p. 574-579]. The pairs come from different countries and audiences, and the author records that he found no study that had gone back to the **same people**.

The rule "every delight becomes an obligation" is therefore a weak tendency with documented exceptions. For the guest house, this changes the timetable: repeat the survey when something changes, such as a new competitor, a refurbishment or a new audience, instead of trusting a fixed period.

## Delighting has a price that arrives later
If today's surprise is tomorrow's expectation, is it worth surprising people? The argument against delight is well known: people who were delighted come back expecting more, and are harder to satisfy. It is a reasonable hypothesis, and the case of the electronic service, which early users already treated as an obligation, fits it.

A recent meta-analysis moves one piece of that reasoning. With 150 records and 58,597 people, it found a **positive** association between expectations and satisfaction ($r = 0.29$, interval from 0.24 to 0.34) and no sign of a contrast effect, in which high expectations would spoil the experience. The association was weaker in longitudinal and experimental studies than in single-moment ones [@schiebler2025]. The meta-analysis gathers studies on expectations in general, not on people who return to a company that surprised them. The hypothesis and the data are compatible if an expectation helps people enjoy today's visit and, at the same time, raises the floor for the next one.

What has firmer support is the **asymmetry**. Vikas Mittal, William Ross and Patrick Baldasare analysed a health care service, with 4,517 responses, and cars, with 9,359 and 13,759. Poor performance on an attribute weighed more on overall satisfaction and on the intention to buy again than good performance on the same attribute, and satisfaction showed diminishing sensitivity [@mittal1998]. Losing hurts more than gaining pleases, and that favours looking after absences first, with no table needed.

## Three explanations for the same curve
Why does the absence of a basic bother people so much while its presence pleases them so little? There are at least three answers, and they predict different things.

**Two factors.** Satisfaction and dissatisfaction would be separate scales, moved by items of distinct types. This is the reading inherited from Herzberg. It predicts that an item **has** a type, stable among similar people.

**Expectation.** The reaction would depend on the distance between what was expected and what was received. The same item would be basic where everyone offers it and delightful where it is rare. It predicts that the class changes when the **surroundings** change, even if the item stays the same.

**Loss against gain.** The same attribute would weigh more when it goes badly than when it goes well. It predicts asymmetry in **all** items, including those that delight, and has no need of types.

The data in this lesson do not choose a winner. The asymmetry appears in large samples [@mittal1998], which favours the third. People with more experience of use classify the same service differently [@nilssonwitell2005], which favours the second. The first explains hot water and the note well, and explains the phone camera badly, since it was spread over four classes [@chapman2022, p. 35].

The choice has a practical consequence. Those who believe in types classify once and file it away. Those who believe in expectations watch the competition. Those who believe in losses repair what is going badly, whatever its class. If your team does not know which of the three it believes, the third is the bet with the least regret, because it rests on fewer assumptions. That judgement is the lesson's.

## The machine that reads reviews inherits people's doubts
Interviewing is expensive, and app stores hold millions of comments. Michelle Binder and colleagues trained classifiers to find Kano classes in reviews. Within the same data set, the best one was right 92.8% of the time. On reviews from another period and other apps, the best was right **72.5%** of the time [@binder2023, p. 1, 10]. The errors gathered where the people who labelled the reviews had themselves disagreed: 77.5% right on reviews with agreement and 43.7% on those without [@binder2023, p. 12].

There is a problem that comes before accuracy. A review is written by somebody delighted or furious. A must-be that works generates no comment, and a person who never managed to use the app does not write one. Reading reviews is excellent for finding **what to ask**, and poor for counting how many people think that way.

The next temptation is to ask a language model how people would answer. James Bisbee and colleagues did that with political opinion: the averages came out close to those of a national survey in the United States, but with **less variation** than the real one, with relations between variables that were often different and with results that changed with the wording and over three months [@bisbee2024, p. 401]. The study did not test Kano. The threat carries over for a reason that takes one line to state: the method lives on disagreement between people, and disagreement is what goes missing.

::: debate Is the Kano questionnaire still worth using?
**No, say Chapman and Callegaro.** The questions are hypothetical, the answers mix dimensions, and the result tells a convincing story that nobody can check. Prefer separate scales or a task of choosing the best and the worst [@chapman2022, p. 25, 40-42].

**Yes, on Mikulić and Prebežac's conditions.** For something that does not exist yet, only the questionnaire and direct classification can classify. The statistical alternatives need experience of use [@mikulic2011].

**Yes, as the start of a conversation, say the people who manage.** In the study by Nayebi and Ruhe, the company's six managers gave the method's usefulness 4 or 5 out of 5 [@nayebi2019, p. 13]. That is the opinion of six people about a project they took part in.

This lesson's position: the **second question** is worth a great deal by itself. The single class is worth little. Use the first, publish the distribution and do not buy the whole table because of the name.
:::

## The optimum that confirms itself
The study by Nayebi and Ruhe deserves a close reading for another reason. Their program built release plans for 36 features of a video service and beat the plans made by hand by six managers: on average, 59.2% better on satisfaction and 83.4% on dissatisfaction avoided [@nayebi2019, p. 12].

It is impressive until you ask **who did the measuring**. Satisfaction on both sides was calculated with the same Kano scores the program was given to optimise. A method that maximises a score beats, on that score, people who used other criteria. The scores came from 24 postgraduate students. The result proves that the optimisation works, not that the audience would be more satisfied. Keep the question for any prioritisation tool: **is the measure of success independent of the measure it optimised?**

## Who disappears when the majority votes
The most common class is an election, and minorities lose elections. A screen reading feature is indispensable to a small share of people and indifferent to the rest. In an ordinary sample it comes out indifferent **every time**, at any size. Enlarging the sample only makes the injustice more precise.

Aline Esperidião, in a civil engineering thesis at the Federal University of Technology – Paraná, shows the same effect with income. Among 283 residents of towns in Paraná, what counts as basic in a neighbourhood changed with the group: for people on low incomes, shops, supermarkets and schools; for those on high incomes, the absence of crime and vandalism. Shops and supermarkets, basic for the first group, were **attractive** for the second [@esperidiao2025, p. 2]. The same corner shop sustains one life and adorns another. The thesis also shows the price of digging deeper: one of the techniques tested gave a result without statistical confidence, which the author puts down to a small sample for 50 variables [@esperidiao2025, p. 94-95].

Three protections fit into any survey. **Split audiences by need**, and not only by age or income. **Give serious absence a veto**: if somebody is prevented from using the service, the item leaves the vote and joins the list of obligations. **Go after those who did not answer**, because absence from the form may be the defect itself.

There is also use in bad faith. Anybody who knows the shape of the reaction can use it against people: delighting them on arrival so that they do not notice the clause, or degrading a basic until the paid version feels like a pleasant surprise. The method does not tell delight from bait. That distinction belongs to whoever decides, and one question helps: **would the person still be delighted if they knew why we did this?**

# agora
## Exercises, from recognition to decision
::: exercicio 1. Six people and one class
Six people assess the item "automatic attendance register" in a school. The pairs (with the item, without the item) are: (like, neutral), (neutral, dislike), (must be so, dislike), (like, dislike), (live with, live with), (like, like). Classify each person and calculate gain and loss.
:::

::: solucao
Delights, must-be, must-be, proportional, indifferent, questionable. The last one leaves the calculation. Five valid answers remain: $A = 1$, $O = 1$, $M = 2$, $I = 1$.

Gain: $(1 + 1)/5 = 0.40$. Loss: $(1 + 2)/5 = 0.60$. Look at the second person: they said "neutral" to having it and landed in must-be. The class came from the answer about the absence.
:::

::: exercicio 2. Two identical charts
Two features have a gain of 0.60 and a loss of 0.60. In feature X, the proportion of "proportional" answers is 0.60. In feature Y, it is 0.20. Calculate the four proportions for each. What would you do differently?
:::

::: solucao
Feature X: $a = 0$, $o = 0.60$, $m = 0$, $i = 0.40$. Feature Y: $a = 0.40$, $o = 0.20$, $m = 0.40$, $i = 0$. Both respect the permitted interval, from 0.20 to 0.60.

In X there is a group for whom the feature matters in both directions and another that does not mind. Find out who the 60% are. In Y everybody reacts, half in one way and half in another: there are two audiences with opposite expectations. In Y, cutting the feature hurts 60%, and announcing the feature pleases 60%, but they are largely **different people**. The gain and loss chart shows a single point for both cases.
:::

::: exercicio 3. The survey that does not decide
Of 90 valid answers about a feature, 34 were "delights" and 28 "must-be". The team wants to announce that it delights. Calculate the distance between the two classes, the standard error and how many people would be needed to get the order right with a 95% chance, if those were the proportions.
:::

::: solucao
The proportions are $p_1 = 0.378$ and $p_2 = 0.311$, with a distance of 0.067. The standard error is $\sqrt{(0.689 - 0.0044)/90} \approx 0.087$. The distance is smaller than one standard error: the order is not established.

For 95%: $n \approx 2.706 \times 0.684/0.00444 \approx 417$ people. Before you quadruple the survey, ask whether the doubt matters. If it is "delights", it can wait. If it is "must-be", 28 people are left in the lurch. The two answers call for different actions, and the cheapest one is usually to split the audiences and talk to five people on each side.
:::

::: exercicio 4. The neighbour's scale
A clinic uses the scale "very satisfied, satisfied, neutral, dissatisfied, very dissatisfied" with the original table and concludes that "correct medical records" delight. Explain in terms of the two signals why the must-be became almost impossible, and propose a repair that makes use of the data already collected.
:::

::: solucao
The **liking** signal becomes 1 for anybody who ticks "very satisfied" with correct records, and nearly everybody does, out of politeness and truth. With that signal at 1, only two classes remain: delights and proportional. The must-be requires the signal to be 0.

The partial repair is to abandon the class and publish the second signal: how many people would be very dissatisfied with wrong records. That count still makes sense, because the question about the absence lost nothing in the change. The full repair is to repeat with the original scale for a random part of the audience. And there is a third step, which does not depend on any survey: checking which regulation makes correct records compulsory.
:::

::: exercicio 5. The average of two groups
In a library network, 15% of people read with a screen magnifier. For them, "text that adjusts to its size" is a must-be in 80% of cases and indifferent in 20%. For the rest, it is indifferent in 75%, delights in 20% and is a must-be in 5%. Which class wins across the network? From what share of the first group would must-be win?
:::

::: solucao
Across the network: must-be $= 0.15 \times 0.80 + 0.85 \times 0.05 = 0.1625$. Indifferent $= 0.15 \times 0.20 + 0.85 \times 0.75 = 0.6675$. Indifferent wins comfortably.

With a share $s$, must-be wins when $0.80s + 0.05(1 - s) > 0.20s + 0.75(1 - s)$. That gives $0.75s + 0.05 > 0.75 - 0.55s$, or $1.30s > 0.70$, and $s > 0.538$. More than half the audience would have to use a magnifier for the method, read by majority, to see the need. This demonstrates that the item has to leave the vote, not that the sample is too small.
:::

## A qualifying case: the health centre app
::: exercicio 6. Four pieces of information that do not fit together
The case is fictional, with invented numbers. The town of Lagoa Clara has an app for booking appointments and the budget for **two** deliveries this half-year. The candidates:

- **Reminder** of the appointment by text message.
- **Live queue**, showing how many people are ahead.
- **Telephone booking**, with a person answering.
- **Access log**, which keeps a record of who opened each medical file.

Four pieces of information reach your desk.

1. A Kano survey done **inside the app**, with 212 valid answers. Reminder: delights 60, proportional 74, must-be 41, indifferent 37. Live queue: delights 118, proportional 30, must-be 12, indifferent 52. Telephone: delights 22, proportional 18, must-be 47, indifferent 125. Access log: delights 15, proportional 20, must-be 33, indifferent 144.
2. The community health workers say that about a third of the families they visit do not use the app, and that the people who miss most appointments are in that group.
3. The legal department states that access control for medical files is a legal requirement, and that today it is done on paper, with failures.
4. The health secretary wants the live queue, because "it delighted people most".

Recommend two deliveries in one page at most. Say what each piece of information supports, what it does not support and what would change your recommendation.
:::

::: solucao A defensible answer, with comments
**Recommendation: the access log and telephone booking, with the reminder as the next one.**

**What the survey supports.** Among people who already use the app, the live queue clearly delights: 118 against 52 for the second class. The reminder has no firm class: proportional 74 against delights 60, a distance of 6.6 points for an error of 5.4. Gain and loss help more. The reminder has a gain of 0.63 and a loss of 0.54; the live queue, a gain of 0.70 and a loss of 0.20. The reminder is useful in both directions, and the queue only pleases.

**What the survey does not support.** It says nothing about people who do not use the app, because they could not have answered. The "indifferent" for the telephone, with 125 of 212, is the answer of people who already manage on their phones. Using that number against the telephone is asking the guests whether the door should be wider.

**The access log leaves the vote.** The obligation does not depend on people feeling the absence. Only a quarter noticed that it exists, which is information for communication, not for priority. Before spending the budget, ask the legal department for the regulation and the deadline in writing: if a repair to the paper process will do for six months, the second place opens up.

**Another defensible answer** is the access log and the reminder. It rests on missed appointments, which the reminder may reduce. It becomes stronger if there is evidence that people who use the app miss appointments too, and if the message can go to those who have not installed it. **A weak answer** is the live queue because it got most votes, or any pair that does not mention who was left out.

**What would change the recommendation.** A count showing that the current telephone line already serves people well; a telephone cost that uses up the whole budget; a short survey of visited families in which the telephone also comes out indifferent.
:::

| Marking criterion | Weight |
|---|---|
| Notices that the sample excludes precisely the telephone's audience | 30% |
| Takes the legal obligation out of the vote and asks for the regulation | 20% |
| Reads distribution and error, and not only the winning class | 20% |
| Declares the ordering rule used and why | 15% |
| Says what would change the recommendation | 15% |

## A research project that fits into one semester
**Question.** Does replacing "it must be so" with a satisfaction scale reduce the proportion of must-be answers?

**Why it matters.** The replacement is common in applied work, and the case of the sterilisation centre suggests a large effect. In this search we did not find an experiment in Portuguese on the subject.

**Method.** A randomised experiment. Eight items from a service the participants use every week, four of them clearly expected to be must-be. Half receive the original scale, translated and tested; half, the satisfaction scale. The table is the same. The analysis plan is registered beforehand: the main measure is the difference in the proportion of must-be answers for the four basic items.

**Size.** To tell 30% from 10% with an 80% chance of detecting it and 5% of false alarms, about 60 people per group are needed, for one item. Since each person answers several, use a model that recognises repeated answers.

**Threats to validity.** The translation may explain the effect, so two translations would be better than one. The chosen items may be too basic. Students from a single course are not the audience of a service.

**What each result would mean.** If the difference is large, published results that used the satisfaction scale need to be read again through the second signal. If it is small, the explanation this lesson gave for the Ceará case is wrong, and the cause has to be sought in the service or in the audience.

# lembrar
## What is in dispute today
**Does the class exist in the person or on the sheet?** Some works treat must-be and delightful as properties of the item, waiting to be discovered. Others see them as an effect of the question. People who have reviewed the field complain of the same gap. Witell and colleagues ask for a phase of explanation [@witell2013]. Chapman and Callegaro, rereading four reviews, find disagreement about the theory, the questions, the scale and the sums, and suggest treating "Kano" as a family of practices, not as a method [@chapman2022, p. 28-29].

**What should be done with the indifferent?** The Beijing study treats it as a weakness to be turned into delight [@zhu2025]. The most common reading in teams is to cut. Both skip a step, which is finding out **why** it came out indifferent: lack of interest, confusing wording, an invisible item or two audiences that cancel each other out. Each cause calls for a different action, and the table gives them all the same name.

**Is it worth giving the classes numbers?** The coefficients help with the sums and hide the mix. The proof in this lesson shows that two opposite audiences fit on the same point. The useful debate is about what to publish next to the point.

## Three open questions and how to investigate each one
::: aberto Do the same people change class as they use something for longer?
What exists compares different groups on different dates. Borgianni states that he found no study with repeated measures on the same people [@borgianni2018, p. 573].

**Method.** A panel: the same 150 people answer in the first week of use, at three months and at twelve. Compare with a group that answers only once, to separate habit from tiredness with the questionnaire. **Data.** Class, length and actual frequency of use. **Threat.** People who abandon the service leave the panel, and their departure may be caused by a missing basic. Record the reason for each departure.
:::

::: aberto Does the class predict what people do?
Almost everything read for this lesson stops at stated satisfaction. The link from class to behaviour is missing: staying, returning, complaining, recommending.

**Method.** Classify ten items before changing the service. Then remove or improve some of them at random, in different branches, and measure complaints and returns. **A prediction that can fail.** Removing a must-be increases complaints more than removing something that delights, for the same stated gain. **Ethical limit.** Never remove an item that concerns safety or accessibility or that the law requires. Prefer testing the **improvement** to the removal.
:::

::: aberto How many must-be items does nobody perceive?
The questionnaire does not reach silent failure. How much of what sustains a service lies in that zone?

**Method.** In one service, list the serious incidents of the last two years and the item whose absence caused each one. Then ask users and the operations team to classify those items. **Measure.** The proportion of incidents caused by items that users call indifferent. **Threat.** A recorded incident is one that somebody noticed, so the count underestimates the problem.
:::

## What would make this lesson change its mind
Three results would change what was said here. A repetition test with familiar items, in several products, with agreement above 90% on all five answers, would rehabilitate the individual class. A panel with the same people showing the passage from delight to obligation for most items would make the rule about time reliable. And an experiment in which ordering by gain beat ordering by loss on returns and complaints, with unstable basics, would overturn this lesson's preference for looking after absences first.

## How to defend an investment that nobody will praise
The owner of the guest house spent three weeks on the boiler, and the season went by without a comment. At the next meeting, somebody asks what it achieved. People who look after must-be items live through that scene, and the worst moment to explain is afterwards.

Agree three sentences **beforehand**, in writing, with whoever decides. The first says what will be protected: "no guest goes without hot water during the season". The second says which signal to watch, and it measures failure, not praise: "how many nights the boiler stopped, and how long it took to come back". The third says what the absence of news means: "if nobody mentions the water, it worked".

With that, silence becomes a result. In digital services, the signal of failure usually has a target and an owner, the subject of [aula:slxkpi]. The care lies in choosing what to watch: watch the must-be by its **failures**, the proportional by its **level** and what delights by people's **spontaneous recall**. A dashboard with one measure for all three repeats, somewhere else, the survey with a single question.

There is a known side effect in teams. People who maintain what does not show receive less credit than people who launch something new. If appraisals use only customers' praise, they punish precisely those who hold the house up. The remedy is managerial and cheap: put the well-kept must-be on the list of the quarter's results, with the name of whoever kept it.

## Take this into Monday
1. **Add the second question** to a survey that already exists. "And if this were not here, how would you feel?" fits into any conversation and requires no method at all.
2. **Write the list of what is not up for a vote**: law, safety, accessibility and whatever fails silently. Do it before the survey, with people who know each subject.
3. **Write down the guess** of each person on the team before opening the results.
4. **Publish the four counts**, the audience and who was left out. The winning class comes afterwards, if the distance is more than twice the error.
5. **Declare the ordering rule** in one sentence, with what would make you change it.

## When not to use it
Do not use it to decide on safety, rights or health. Do not use it with fewer than twenty people to announce classes; with that number, talk to them. Do not use it for items that nobody in the audience can imagine: show a prototype first. And do not use it to end a discussion. The best result this lesson saw the method produce was a guest house owner who stopped asking only what people like.
