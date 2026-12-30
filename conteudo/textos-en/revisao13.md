# ideia
## Recognising the problem is a skill of its own
In each lesson of this level, the title already said which idea to use. Whoever did the exercise on ports knew that the answer had a port. Real work takes that clue away. The first question stops being "how is it done?" and becomes "what is this about?".

::: definicao Three skills this review separates
Given a piece of code and a change somebody wants to make:
- **recognising** is saying which idea is at stake, and also when none is;
- **solving** is carrying out the technique the idea calls for;
- **justifying** is tying the two to a cost: which change becomes cheaper, and what is paid for it.
:::

The division is this lesson's own. It helps you interpret mistakes. Whoever recognises but does not solve needs to redo that lesson's exercise. Whoever solves without having recognised, because someone gave the hint, needs mixed cases. Whoever does both and does not justify will lose the argument in code review, even when right.

The calendar of reviews, that is, when to come back and at what interval, is the science of [aula:revisao14]. Here the question is another: *what* changes in the head of someone learning code design, and how to know whether it changed.

## What an experienced person knows without noticing
In 1984, Elliot Soloway and Kate Ehrlich named two things that experienced programmers have and novices do not have yet [@soloway1984, p. 595].

- **Plans.** Typical fragments with a purpose, such as adding up in a loop or searching for an item. Whoever has the plan reads six lines as one word.
- **Rules of discourse.** Conventions that nobody executes and everybody expects: a variable's name says what it holds; if there is a test, the condition can really happen; nothing is there without an effect.

The rules of discourse do the job that manners do in a conversation. A program can be correct and hard to read because it breaks one of them [@soloway1984, p. 595].

The ideas in this level are the same two kinds of knowledge, on a larger scale. "Port and adapter" is a plan: whoever knows it sees two classes with the same methods and already knows which question to ask. "A method called `all_bookings` returns domain objects" is a rule of discourse, and it is the one the building's adapter broke in this lesson.

## What people call good code
If design is judgement, it is worth knowing what the judges look at. Börstler and colleagues interviewed 34 professionals, teachers and students from Europe and the United States, and asked each to bring one example of good code and one of bad. Readability and structure were the properties mentioned most. The goal that came up most often at the end of the sentence was comprehension: code is good *because* it can be understood [@borstler2023, p. 1].

Experience changes the list. Among those with no professional experience, three categories accounted for 82% of the justifications. With some experience, 70.5%. With a lot, 57.9% [@borstler2023, p. 17]. The view widens. The most experienced group was also the one that connected readability with maintenance; in the others, that connection hardly appeared [@borstler2023, p. 17].

There are few people in each group, and the authors warn that some of the most important properties still have no clear definition [@borstler2023, p. 1]. For your review, a useful question remains. After saying "I did not like it", finish the sentence: *because it gets in the way of such and such a change*. If only words like "clean" and "beautiful" come out, the missing skill is the third.

## Knowing the theory changes little of what people value
It would be natural to expect years of study to adjust the criteria. A study with more than 300 participants from 21 institutions in four countries compared students at the start of their degree, students at the end and teachers. With education, designs became more graphical and standardised, and people began to notice ambiguity in the brief more often. The importance given to each design criterion hardly changed [@tenenberg2005, p. 143].

Teaching code quality is also a young field. Keuning, Jeuring and Heeren found 195 publications between 1976 and 2022, with interest clearly rising in the last decade [@keuning2023, p. 1 and 3]. Much of what is recommended in class, and in this lesson, still rests on small studies. The "Break it on purpose" part says where.

# imagine
The Sunday fridge gets the essential point right: no ingredient comes with the name of the recipe, and you have to recognise what each thing lets you do.

It misleads on one point. In the kitchen, the mistake shows at dinner. In code design, the bill arrives months later, for someone else, when a change is requested. Without that quick answer, experience can pile up and teach nothing. That is why the lesson asks you to write your prediction down and only then check.

And it hides who tastes the food. Two people at the table can disagree about the salt, and both have a palate. With design it is the same, and the "Watch it run" part shows how many people at the table it takes to trust the verdict.

# preveja
## The name convinces before the line does
Read it once, at your normal pace, and say what appears on the screen.

```python rodar
def cheapest(prices):
    chosen = prices[0]
    for price in prices:
        if price > chosen:
            chosen = price
    return chosen


print(cheapest([30, 90, 50]))
```

If you answered 30, you are in good company. The function's name and the shape of the loop announce a familiar plan, and the eye fills in the rest. The `>` sign is written in plain sight, and it is the very thing that slips by.

That was Soloway and Ehrlich's experiment. They made pairs of programs that differed in one convention. There were four kinds of pair. In one of them, the name matched what the loop did in one version, and in the other a `Max` held the minimum. The task was to fill in a blank line [@soloway1984, p. 598]. With the convention respected, 88% correct. With the convention broken, 31% [@soloway1984, p. 603].

```svg alt="Two bars: 88% correct when the program follows the conventions and 31% when it breaks one of them" legenda="In each pair, the programs have almost the same size and shape. One convention changes, such as the name. Data from Soloway and Ehrlich, 1984."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Correct answers when filling one line</text><rect x="70" y="66.8" width="100" height="123.2" rx="4" fill="#34d399" fill-opacity=".85"/><text x="120" y="57.8" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">88%</text><text x="120" y="212" font-size="15" fill="#e6edf3" text-anchor="middle">convention kept</text><text x="120" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">e.g. Max = maximum</text><rect x="230" y="146.6" width="100" height="43.4" rx="4" fill="#fb8b8b" fill-opacity=".85"/><text x="280" y="137.6" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">31%</text><text x="280" y="212" font-size="15" fill="#e6edf3" text-anchor="middle">convention broken</text><text x="280" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">e.g. Max = minimum</text><path d="M40 50V190H370" fill="none" stroke="#a9b7c6" stroke-width="2"/></svg>
```

The result that matters most comes next. Advanced students did better than novices on the conventional programs. On the others, the advantage vanished: there was no significant difference between the two groups [@soloway1984, p. 603]. And the mistakes were not random. Two thirds of them, 257 out of 390, were exactly the answer that would have been right if the program had followed the convention [@soloway1984, p. 603].

Experience, then, is not a lens that improves everything. It is a bet on custom. It pays well when the code follows custom and charges when it does not. It is the same trap as `BuildingDiary`: the right names made the reader check less.

One caution: the "advanced" people there were programming students with more training, and the programs fitted on one screen, in Pascal. The effect is large. Carrying it over to a system of 200 thousand lines is inference.

## Four predictions that tend to fail

| Common prediction | What the studies show |
|---|---|
| "Experienced people read from top to bottom, calmly" | in one study, novices followed the order of the text in 70% of eye movements when reading code, and professionals in 60% [@busjahn2015, p. 2] |
| "Reading order comes from the person" | in a replication with 31 participants, the arrangement of the code weighed more than experience [@peitek2020, p. 1] |
| "A good design is good for everyone" | the design with distributed responsibility helped senior consultants and hindered juniors and students [@arisholm2004] |
| "If it is readable, it was understood" | readability and comprehension do not always go together [@wyrich2023, p. 4] |

The third row deserves attention from anyone who leads. Arisholm and Sjøberg hired 99 consultants for a day and included 59 students. Everyone made the same changes in two versions of the same system. In one, a central class gave the orders. In the other, control was distributed, as the books recommend. The most skilled people spent less time on the distributed version; the less experienced had serious trouble with it and did far better on the centralised one [@arisholm2004].

The question "which design is better?" turned out to be incomplete. Better for the team that will maintain it, and with what plan for teaching that team?

# rodar
## Your notebook of mistakes already holds the diagnosis
Do the mixed review and note, for each case, which idea was at stake and which one you said. The final mark is the least interesting figure. The program shows what else the same notes can give.

```python rodar
from collections import Counter

notebook = [
    ("cohesion", "cohesion"),
    ("layers", "port"),
    ("aggregate", "aggregate"),
    ("port", "port"),
    ("layers", "port"),
    ("context", "aggregate"),
    ("cohesion", "layers"),
    ("port", "port"),
    ("layers", "layers"),
    ("context", "context"),
    ("aggregate", "aggregate"),
    ("layers", "port"),
]

hits = sum(was == said for was, said in notebook)
print(f"correct: {hits} of {len(notebook)}")
swaps = Counter((was, said) for was, said in notebook if was != said)
for (was, said), times in swaps.most_common():
    print(f"{times}x it was {was}, and you said {said}")
total = Counter(was for was, _ in notebook)
right = Counter(was for was, said in notebook if was == said)
for idea in sorted(total):
    print(f"{idea:9} {right[idea]} of {total[idea]}")
```

Seven out of twelve sounds like "I need to go over everything again". The swaps say something else. Three of the five mistakes are the same one: faced with a layer problem, the person answered port. They have not forgotten five subjects. They have one badly drawn boundary between two.

The remedy changes. Rereading the lesson on layers and then the one on ports separates again what was already separate. What attacks the swap is putting two cases side by side and looking for the difference that decides. For this pair: *is the requested change to swap the technique in one place, or to protect the rule from a technique that may be replaced entirely?* The first calls for a layer, [aula:camadas]; the second, for a port, [aula:hexagonal].

The idea of comparing cases has broad support outside programming. A synthesis of 57 experiments found an average advantage for people who learn by comparing cases, with plenty of variation between studies, and a better result when the principle is presented *after* the comparison rather than before [@alfieri2013]. So, in this review, try to name the difference before opening the lesson that explains it.

## Finding everything is not the same as telling apart
Three people reviewed the same 40 snippets, half of them with a coupling problem. Ana found 18 of the 20. Bia, 12. Who has the better eye?

Half of the information is missing: how many problem-free snippets each one accused. **Signal detection theory**, which was born to separate what a person perceives from how readily they say "yes", gives two numbers. Let $H$ be the proportion of problems found, $F$ that of false alarms and $z$ the function that turns a proportion into the corresponding position on the normal curve:

$$ d' = z(H) - z(F), \qquad c = -\tfrac{1}{2}\,\bigl(z(H) + z(F)\bigr) $$

The first measures the **separation** between the two kinds of snippet. The second, the **threshold**: negative in someone who accuses at the slightest thing, positive in someone who speaks only when certain.

```python rodar
from statistics import NormalDist

z = NormalDist().inv_cdf


def measure(found, with_problem, alarms, without_problem):
    hit = (found + 0.5) / (with_problem + 1)
    false = (alarms + 0.5) / (without_problem + 1)
    return z(hit) - z(false), -(z(hit) + z(false)) / 2


for name, count in {
    "Ana ": (18, 20, 16, 20),
    "Bia ": (12, 20, 2, 20),
    "Caio": (18, 20, 6, 20),
}.items():
    separates, threshold = measure(*count)
    print(
        f"{name} found {count[0]} of 20, false alarms {count[2]:2}"
        f" | separation {separates:.2f} | threshold {threshold:+.2f}"
    )
```

```svg alt="Chart with false alarms on the horizontal axis and problems found on the vertical one. Ana is near the diagonal, at the top right; Bia and Caio are far from the diagonal, on the left" legenda="The further from the dashed line, the better the person separates. Moving along the green curve changes only the readiness to accuse, with no better eye."
<svg viewBox="0 0 400 285" font-family="system-ui"><rect width="400" height="285" fill="#0f1419"/><path d="M70 30V220H362" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M70 220L350 40" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><path d="M70 220L76 156L81 135L87 121L92 111L98 102L104 95L109 89L115 84L120 80L126 76L132 73L137 70L143 67L148 65L154 62L160 60L165 58L171 57L176 55L182 54L188 53L193 51L199 50L204 49L210 48L216 48L221 47L227 46L232 45L238 45L244 44L249 44L255 43L260 43L266 42L272 42L277 42L283 42L288 41L294 41L300 41L305 41L311 41L316 40L322 40L328 40L333 40L339 40L344 40L350 40" fill="none" stroke="#34d399" stroke-width="2" stroke-opacity=".6"/><circle cx="294" cy="58" r="7" fill="#fb8b8b"/><text x="280" y="64" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">Ana</text><circle cx="98" cy="112" r="7" fill="#6aaeff"/><text x="110" y="118" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Bia</text><circle cx="154" cy="58" r="7" fill="#34d399"/><text x="164" y="80" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Caio</text><text x="222" y="190" font-size="15" fill="#a9b7c6" text-anchor="start">guessing lands here</text><text x="210" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">false alarms</text><text x="210" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">each dot, one person</text><text x="20" y="22" font-size="15" fill="#e6edf3" text-anchor="start">problems found</text></svg>
```

Ana finds almost everything because she accuses almost everything: her separation is the smallest of the three. Bia lets 8 through, and still tells them apart far better. Caio has both sides. The sums add half a point to each count so that 0 or 20 out of 20 does not produce infinity.

This corrects a vice in reviewing. Someone who has recently learned an idea starts to see it everywhere, and the hits rise together with the alarms. The person feels they have improved, and only the threshold moved. To measure separation, your list of cases needs snippets where the right answer is **none**. This lesson's challenge has one: there was no port to create.

## How many people before you trust a design mark
Call **reliability** $r$ the expected correlation between the marks of two people assessing the same projects. If one person alone has $r = 0.4$, the average of several is steadier. By how much?

```python rodar
import math
import random


def predicted(r, k):
    return k * r / (1 + (k - 1) * r)


def correlation(a, b):
    n, ma, mb = len(a), sum(a) / len(a), sum(b) / len(b)
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b)) / n
    return cov / math.sqrt(sum((x - ma) ** 2 for x in a) / n * sum((y - mb) ** 2 for y in b) / n)


def simulate(r, k, projects=20_000):
    rng = random.Random(13)
    noise = math.sqrt((1 - r) / r)

    def panel(truth):
        return sum(truth + rng.gauss(0, noise) for _ in range(k)) / k

    truths = [rng.gauss(0, 1) for _ in range(projects)]
    return correlation([panel(v) for v in truths], [panel(v) for v in truths])


for k in [1, 2, 4, 6, 10]:
    print(f"{k:2} people: formula {predicted(0.4, k):.2f}, simulation {simulate(0.4, k):.2f}")
```

The formula is proved in the next part, and the simulation serves as a check. With an individual reliability of 0.4, a value that is invented and plausible for "give the design a mark", it takes six people to reach 0.8. The gain from each extra person shrinks.

There is real data on the size of the problem. Seventy professionals assessed how maintainable Java files were, at least three per file. In 17% of the files, the disagreement was substantial [@borg2024, p. 3]. One person alone, however good, is a thermometer with some play in it.

## Comparing two is sturdier than marking one
Part of the disagreement is not about the project. It is about the ruler: a severe person gives 6 to what another gives 8. If each assesses only some of the projects, whoever landed on the severe one loses out.

**Comparative judgement** gets round that. Instead of giving a mark, the person sees two pieces of work and says which is better. Many comparisons, from several people, are combined by a model that estimates a position for each piece [@verhavert2017]. The program compares the two methods with the same number of decisions per person. Each person sees 6 of the 12 projects, and what varies is how much they differ in severity.

```python rodar
import random


def order_right(marks, truth):
    pairs = [(i, j) for i in range(len(truth)) for j in range(i)]
    points = sum(
        1
        if (marks[i] - marks[j]) * (truth[i] - truth[j]) > 0
        else 0.5
        if marks[i] == marks[j]
        else 0
        for i, j in pairs
    )
    return points / len(pairs)


def bradley_terry(wins, n, rounds=60):
    strength = [1.0] * n
    for _ in range(rounds):
        fresh = []
        for i in range(n):
            won = 0.5 + sum(wins[i][j] for j in range(n))
            weight = 1 / (strength[i] + 1) + sum(
                (wins[i][j] + wins[j][i]) / (strength[i] + strength[j]) for j in range(n)
            )
            fresh.append(won / weight)
        strength = fresh
    return strength


def one_round(spread, rng, n=12, judges=12, seen=6):
    truth = [rng.gauss(0, 1) for _ in range(n)]
    marks, wins = [[] for _ in range(n)], [[0] * n for _ in range(n)]
    for _ in range(judges):
        severity = rng.gauss(0, spread)
        batch = rng.sample(range(n), seen)
        for i in batch:
            marks[i].append(truth[i] - severity + rng.gauss(0, 1))
        for _ in range(seen):
            i, j = rng.sample(batch, 2)
            better = truth[i] + rng.gauss(0, 1) > truth[j] + rng.gauss(0, 1)
            wins[i if better else j][j if better else i] += 1
    means = [sum(x) / len(x) if x else 0 for x in marks]
    return order_right(means, truth), order_right(bradley_terry(wins, n), truth)


def mean(spread, times=200):
    rng = random.Random(13)
    together = [one_round(spread, rng) for _ in range(times)]
    return [sum(column) / times for column in zip(*together)]


for spread in [0, 1, 2]:
    mark, pair = mean(spread)
    print(f"severity varies {spread}: marks get {mark:.0%} of the order right, pairs {pair:.0%}")
```

```svg alt="Two lines. The one for marks falls from 86% to 78% as the difference in severity grows; the one for paired comparison stays at 83%" legenda="On the left, marks win. On the right, they lose. The line for pairs does not move because each judge's severity weighs the same on both sides of the comparison. An invented world."
<svg viewBox="0 0 400 275" font-family="system-ui"><rect width="400" height="275" fill="#0f1419"/><path d="M60 40V210H360" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M90 82L200 98L310 146" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="none"/><circle cx="90" cy="82" r="6" fill="#fb8b8b"/><circle cx="200" cy="98" r="6" fill="#fb8b8b"/><circle cx="310" cy="146" r="6" fill="#fb8b8b"/><text x="90" y="69" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">86%</text><text x="310" y="171" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">78%</text><path d="M90 106L200 106L310 106" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><circle cx="90" cy="106" r="6" fill="#34d399"/><circle cx="200" cy="106" r="6" fill="#34d399"/><circle cx="310" cy="106" r="6" fill="#34d399"/><text x="310" y="93" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">83%</text><text x="84" y="186" font-size="15" fill="#fb8b8b" text-anchor="start">mark out of 10</text><text x="84" y="164" font-size="15" fill="#34d399" text-anchor="start">which of the two is better</text><text x="90" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">none</text><text x="200" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">medium</text><text x="310" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">large</text><text x="210" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">difference in severity between judges</text><text x="20" y="24" font-size="15" fill="#e6edf3" text-anchor="start">order of the projects got right</text></svg>
```

Read all three lines, not only the last. When everyone uses the same ruler, the mark wins: it carries more information than "this one is better". When severity varies a lot, the mark gets worse and the pair stays where it was, because each judge's severity cancels out inside each comparison. The figures depend on what was invented here. The cancelling does not.

In real educational assessments, 27 sets of work judged this way had an average reliability of 0.80, with about 27 comparisons per piece [@verhavert2017]. That is the price: many small decisions. In this search we did not find a study applying the method to software design.

# linhas
## How an experienced person goes through these twenty lines
The lesson's line-by-line explanation follows the order of the file. It is a good order for explaining and a rare one for understanding.

Burkhardt, Détienne and Wiedenbeck observed 28 experts and 21 novices in object-oriented programming reading a program of realistic size [@burkhardt1998, p. 2]. Both groups opened almost the same files. It was the path that differed. Experts started from a hypothesis about what the program did and went down to confirm it, guided by several clues at once. Novices followed the execution more, step by step [@burkhardt1998, p. 1].

Applied to this lesson's code, the path of someone with experience would be close to this:
1. The last line: what the program promises to show.
2. `book`: the decision. Two questions come up: what does being "in" `all_bookings()` mean, and who guarantees the `keep`?
3. `Booking`, because of the `in`: is equality by content? The `frozen=True` answers.
4. `MemoryDiary`, only to check that it delivers what the rule assumed.

Notice that the questions come before the lines. You can practise this: cover the bodies of the functions, write down what you expect to find, and uncover them. Whatever surprises you is what your reading was filling in on its own.

In code review, the picture is similar. Ten experienced people were followed through 25 real reviews. They begin by building context, form in their heads an expected or ideal version of the solution and compare the change with it [@goncalves2025, p. 1]. One consequence follows: whoever has no alternative solution in mind can only review the surface.

## What the brain does when it reads code
There is a friendly debate about whether programming is "a language". Ivanova and colleagues measured the brain activity of people reading small programs in Python and in a graphical language for children, and compared it with problems of the same content written as sentences. The network used in logic, mathematics and demanding tasks responded strongly to code. The language network responded little or not at all [@ivanova2020].

The study had 24 and 19 participants and short snippets, with no functions or objects, and the authors warn that larger programs may recruit other areas [@ivanova2020]. It does not say how to teach. It says that reading code spends the same attention that any other difficult reasoning competes for. Conventions and good names are there to save it.

## Why the average of several people is more reliable
The formula used in "Watch it run" is known as Spearman-Brown, and it fits in a few lines.

::: teorema Reliability of the average of $k$ assessments
Suppose that person $j$'s mark for project $i$ is $x_{ij} = t_i + e_{ij}$, where $t_i$ is the quality of the project, with variance $\sigma_t^2$, and the errors $e_{ij}$ are independent of each other and of $t_i$, with mean zero and variance $\sigma_e^2$. Let $r$ be the correlation between the marks of two people. Then the correlation between the averages of two groups of $k$ people is
$$ r_k = \frac{k\,r}{1 + (k-1)\,r} $$
:::

::: demonstracao
Two people share only the term $t_i$. The covariance of their marks is $\sigma_t^2$ and the variance of each is $\sigma_t^2 + \sigma_e^2$, so $r = \sigma_t^2 / (\sigma_t^2 + \sigma_e^2)$.
The average of $k$ marks is $t_i$ plus the average of $k$ independent errors, whose variance is $\sigma_e^2 / k$. By the same argument, $r_k = \sigma_t^2 / (\sigma_t^2 + \sigma_e^2/k)$.
From the first equality, $\sigma_e^2 = \sigma_t^2 (1-r)/r$. Substituting and cancelling $\sigma_t^2$:
$$ r_k = \frac{1}{1 + \frac{1-r}{k\,r}} = \frac{k\,r}{k\,r + 1 - r} = \frac{k\,r}{1 + (k-1)\,r} $$
:::

The fragile hypothesis is that the errors are independent. If the six people on the team learned from the same book, they are wrong together, and the average repeats the error with more confidence. The formula measures agreement with itself, not truth. Six people who hate inheritance will give marks that are low, stable and perhaps unfair.

## A ruler somebody can use
Written criteria also reduce disagreement. Stegeman, Barendsen and Smetsers built a **rubric** for code quality in introductory courses: a table with criteria in the rows and levels in the columns, each level described in words. There were three rounds of testing with real work, and the corrections tell what gets in the way. Vague words such as "fuzzy" came out. What one level demanded had to appear in the following ones too [@stegeman2016, p. 3-4]. The authors themselves warn that it remains to be shown that the marks represent a programmer's skill well [@stegeman2016, p. 4].

The table below is this lesson's rubric for the five ideas in the review. It follows those two lessons and has been tested on nobody but you.

| Idea | Not yet | Recognises | Justifies |
|---|---|---|---|
| Cohesion | does not say why the lines are together | points to who would ask for each change | shows a real change and how many files it touches |
| Hidden decision | the detail shows in whoever uses it | names what is hidden | says which swap became possible without warning anyone |
| Layer | rule and technique in the same function | separates the two | says which change of technique the layer contains, and which it does not |
| Port | the rule mentions the technology | the rule speaks through domain operations | explains which pressure called for the port, or why none was created |
| Value and aggregate | compares by position or by a loose field | chooses equality by content or by identity | says which rule would break if two saves crossed |

The last column asks for a fact about changes. It is what separates someone who memorised the pattern from someone who knows when to do without it.

## Two experienced people, two verdicts, and somebody in the middle
The formula treats disagreement as an error the average wipes out. In code review there is no average: there is a person waiting to know what to do. The scene is composite and fictional, with made-up numbers.

An agricultural weather centre warns growers when frost is coming. Noel, five months into the team, writes the rule in 14 lines: fetch the temperature from the station, compare it with 3 degrees, send the message. Two comments arrive on the same afternoon.

**Sílvio:** "The rule is talking to the station. This calls for a port."

**Marta:** "Please, no port for a single station. Keep it together."

Noel creates the port. Marta rejects it. Noel puts it back together. Sílvio rejects it. In the third version he puts the port in a separate file, with half a page of text to please them both, and both of them comment on the text. Eleven days have gone by. The first cold front is forecast for 9 days from now. There are 23 comments, and in none of them have Sílvio and Marta spoken to each other.

### Each verdict has a history
On another project, Sílvio spent four months changing station suppliers with the rule scattered through the code. Marta inherited a system in which adding up rainfall meant opening eight classes. Both get the rubric's "Recognises" column right. Neither filled in the last one, which asks for **a real change and who would request it**.

Noel, for his part, believes that the two disagree because **he** has not understood yet. It is the most natural reading for somebody who arrived recently, and it is wrong. He has not asked, either, and he is right to find it hard: requesting that two senior people sort it out seems to say that one of them is in the way.

### What was seen in divided reviews
Toshiki Hirao and colleagues examined 49,694 reviews in two open source communities. Among versions that received more than one score, 15% to 37% had opposing scores. When the two were of equal strength, 71% of the changes went in eventually. In 70% of the divided cases, the negative score came **after** the positive one [@hirao2022, p. 1 and 2]. And in more than half of the changes with strong opposing scores that went in, the objection was settled without altering the code: somebody persuaded somebody, or it was enough to wait for the right date [@hirao2022, p. 8].

The article opens with the other ending. Two reviewers argued for five days about the scope of a change and reached no agreement. The person who had written it took no part in the conversation. A month later they gave up, and never sent that project anything again [@hirao2022, p. 1]. It is one case, and the study does not prove why the person left. These are open communities, where leaving costs little. In a company, those who give up tend to stay in their chair.

Together, the numbers take a weight off Noel. Diverging is common, and much of it is settled **between those who diverge**, and not with a fourth version.

### A fifteen-minute conversation, and what it takes away
On the twelfth day, Noel writes to both in the same message: "I have two opposite requests and can meet either. Which change is each of you trying to make cheaper? Could you answer me together by tomorrow?".

Sílvio and Marta talk on the phone. He says there is a second supplier on trial for August, which Marta did not know. She says the 3-degree limit has already changed three times this year, depending on the crop, which Sílvio did not know. Both changes exist. The answer comes back with one signature: a function that takes the temperature and the limit, and a single point that talks to the station. It is 17 lines. By the rubric, that is a port. By its size, it is what Marta wanted.

The team takes three agreements from it. Every comment starts with **blocker**, **suggestion** or **taste**, and only the first holds the change. A blocker brings the real change it protects. And when two blockers contradict each other, those who wrote them have a day to settle it, and whoever wrote the code waits without lifting a finger.

It costs something. Part of what people learned by reading the argument in public now happens on the phone, and so the two of them start leaving a three-line summary. Sílvio misses "winning" arguments in front of the team, and admits it with a laugh a week later. And the word "taste" will sometimes shrink an objection that was a good one.

::: exercicio You are the second to comment
A colleague has already written on Noel's change: "extract a class for the sending". You disagree: the sending is one line and has not changed in two years. Write your comment, in four sentences at most, knowing that Noel will read both.
:::
::: solucao
One version: "Noel, hold off on this for a moment. Renata, I would keep the sending in the function: it is one line, and the history shows no change in two years. Can you see a change coming that I don't know about? If so, I'll go with your proposal; let's settle it by noon tomorrow, and one of us writes the decision here."

**Marking, from 0 to 5.** Talks to the person who disagrees, and not over the head of the one waiting (1). Tells Noel what to do now (1). Brings a fact that can be checked (1). Asks about the real change and accepts losing (1). Sets a deadline and says who writes the decision (1).
:::

**One step up.** A principal counts how many changes stood still between two opposing verdicts, and treats that number as a fault of the process, and not of whoever sent them. The centre's director named Sílvio and Marta "references" on the same day, with the same word, and did not say who closes the matter when they disagree. Noel discovered that gap by himself, with a frost on the way.

## Recognising is not fixing, and feedback has to arrive in time
Keuning, Heeren and Jeuring recorded what 133 students did in a tutor that asks them to improve code that is already correct, gives layered hints and checks each step. Those who already programmed solved on average 92% of the problems present [@keuning2020, p. 1]. The difficulty was concentrated in untangling nested decisions [@keuning2020, p. 1]. And a cost appeared: even starting from code that worked, compiler errors and failing tests remained common along the way [@keuning2020, p. 9]. Recognising the problem does not protect you from breaking things as you fix it. That is why this lesson's challenge tells you to photograph the answers first.

Feedback on *shape* can also be automatic. In Caio Batista Oliveira's master's dissertation, at UFCG in Brazil, a test does not ask what the program answers, but how it was put together, for example whether it uses a forbidden function. The tool was applied to 1,714 student programs to detect sorting algorithms [@oliveira2021]. You can do the same with the ideas of this level: a test that fails if `book` mentions `sqlite3` answers in one second what a colleague would answer tomorrow. It covers the first column of the rubric. The other two call for conversation, because no test reads a justification.

# quebre
## The building's adapter as an erroneous example
The short part showed code that runs, does not complain and is wrong. Lessons like this use an **erroneous example**: the solution with a fault, for the person to find and explain. The device is popular. The evidence is less cheerful than its fame.

Start with the better studied relative, the **worked example**: reading a solution step by step instead of trying to solve from scratch. A synthesis in mathematics found a positive average effect of 0.48 standard deviations. Studies that used only correct examples had a *larger* effect than those that included wrong ones. And asking for explanations along with the example reduced the gain, contrary to what is usually recommended [@barbieri2023].

In programming, Beege and colleagues tested 128 students with examples containing errors of syntax, of meaning, both or neither. The syntax ones helped, when the person managed to correct them. The ones of meaning did not change learning: they were too difficult for a beginner to find and fix [@beege2021].

The adapter's error is one of meaning. By that study, it would be the worst choice for someone in their first month. Then why does the lesson use it? Because you have reached level 13, and because the text says there is an error, shows the output and explains it right below. This lesson's reading, which the study did not test, is that the decisive condition is being able to *find* the error. An erroneous example nobody detects teaches the error.

::: debate Does the erroneous example help or hinder?
A Brazilian review on teaching software engineering with examples, from the universities of Maringá and Pampa, reports a study in which wrong ones worked better than right ones, perhaps because they demand more processing [@bonetti2025, p. 4]. The mathematics synthesis points the other way [@barbieri2023]. Both can hold. Someone who does not yet have the correct plan spends attention trying to discover whether anything is wrong. Someone who already has it uses the error to sharpen the boundary.
The practical rule that reconciles the data: first the right one, then the wrong one **beside** the right one, and finally the wrong one alone, with no warning.
:::

The same Brazilian review lists what holds back its use in class: the effort of whoever prepares it, the lack of support material and the time needed to build faulty diagrams [@bonetti2025, p. 1]. Ghadah Almutairy's doctoral thesis, at Virginia Tech, which brings together studies on worked examples in programming, describes the recommended path between reading and doing: remove steps gradually, letting the person complete what is missing [@almutairy2022, p. 45]. The exercises in the next part follow that ladder.

## Refactoring to help reading sometimes works, and depends on the case
If good design helps comprehension, extracting a method should help whoever reads. José Aldo da Costa measured this in his doctoral thesis at UFCG in Brazil, tracking the eyes of 32 novices in Java. In two tasks, the version with the extracted method cut the time by 70% to 78.8%. In three, it improved the proportion of correct answers [@costa2022]. The abstract lists the tasks where there was a gain, which suggests that it was not all of them.

Put that together with the study of the consultants. Extracting a method with a good name creates a readable plan. Spreading the decision over eight classes creates a journey. Books call both of them "dividing". For the reader, they are opposites.

## The assistant that solves it in the learner's place
A 2026 experiment allocated 52 people who program, by lot, to learn a new library with or without an artificial intelligence assistant. Those who used the assistant scored 15.4% lower on the comprehension quiz, with no significant gain in time [@shen2026, p. 2 and 9-10]. How it was used seems to matter: those who delegated everything learned less, and those who asked questions about concepts preserved their learning [@shen2026, p. 1 and 3]. This part is weaker than the random allocation, because each person chose their own way of using it, and one of the groups had only two people [@shen2026, p. 13].

The study measures one task, one library and a quiz straight afterwards, and the authors point out those limits [@shen2026, p. 19]. For this review, the rule that comes out of it is modest: answer before asking the assistant, and ask it *why*, not *which one*.

## What is fragile in almost all of this
A review of 95 experiments on code comprehension, published between 1979 and 2019, describes the ground this lesson stands on [@wyrich2023, p. 1]. In 53.7% of them, everyone was a student. Only 9.5% used professionals alone. At conferences, the median was 26 participants [@wyrich2023, p. 17]. Each team measures "understanding" in its own way, with time, correctness, opinion or signals from the body, and the results do not add up well [@wyrich2023, p. 2].

Feitelson adds the mistakes of execution. The biggest is code that misleads by accident: the person goes wrong because of a trap that was not the subject of the study [@feitelson2021, p. 3]. And counting years of experience is a weak measure of skill; he suggests assessing proficiency directly [@feitelson2021, p. 10].

| Study cited here | Who took part | What it does not authorise |
|---|---|---|
| Broken conventions, 1984 | novice and advanced students | speaking of professionals in large systems |
| Eye movements, 2015 | 14 novices and 6 professionals | a percentage for "experts" |
| Distributed control, 2004 | 99 consultants and 59 students | saying it holds after months on the same system |
| Examples with errors, 2021 | 128 students, early in their learning | saying that wrong ones never teach |
| Assistant, 2026 | 52 people, one session | predicting the effect of a year of use |

## When the tool judges better than the person
Models trained on the assessments of those 70 professionals are right more often than the average person, and a commercial tool reached the same level [@borg2024, p. 1]. Read that sentence with the previous part in hand. The "truth" used for marking is the majority opinion of the people [@borg2024, p. 3]. Beating the average person means agreeing with the group more than a person alone agrees with it, and the Spearman-Brown formula already predicted that the group is steadier. The tool can be useful for pointing out where to look. It has not discovered a quality that people did not see. Part of the study's team works at the company that makes the tool [@borg2024, p. 1].

# agora
## Exercises, from recognition to the viva
Answer each one in writing before opening the solution. In the first two, note the pair "it was, I said" to feed your notebook of confusions.

::: exercicio 1. Eight situations with no label
Say which idea of the level is at stake in each one, or whether none is.
1. To change the amount of the fine, someone edited the screen, the report and the email.
2. The test for the discount rule only runs with the database switched on.
3. "Customer" is whoever buys, for sales, and whoever opens a ticket, for support. The `Customer` class has 60 fields.
4. Two clerks sold the last ticket in the same minute.
5. A 30-line script, run once a year, reads a file and prints a total.
6. The list inside the diary was replaced by a dictionary, and twelve files stopped working.
7. The new adapter returns `None` where the old one raised an error.
8. When the order is paid, the order code calls stock, email and loyalty points, one by one.
:::
::: solucao
1. Cohesion: the same decision is in three places, [aula:coesao]. 2. Port: the rule depends on the technique, [aula:hexagonal]. 3. Context: the same word with two meanings, [aula:contexto2]. 4. Aggregate: a transaction boundary is missing, [aula:agregado]. 5. None. Splitting it into layers would cost more than any likely change. 6. Hidden decision: whoever used it knew the detail, [aula:ocultar]. 7. The agreement between versions, [aula:substituir]. 8. Domain event, if whoever reacts changes often, [aula:eventodominio]; if it is always the same three and the order matters, the direct calls may be the best answer.
Cases 2 and 7 are often swapped. In 2, the port does not exist. In 7, it exists and does not say everything.
:::

::: exercicio 2. Complete what is missing
A partial solution to case 6 already hides the list: the `Diary` class has `_items`. Two things are missing: the name of the operation the twelve files really need and what it returns. What information do you have to look for before deciding?
:::
::: solucao
How each of the twelve uses the list. If they all look up a booking by day, the operation is `on_day(day)` and it returns a tuple of bookings. If some count and others go through them, there are two operations. The common mistake is to create `get_items()`, which returns the list itself: the name changed, and the detail is still on the outside. This exercise removes one step from a solved example, instead of asking for everything at once.
:::

::: exercicio 3. The reviewer who accuses everything
Out of 50 snippets, 10 have a layer problem. Rui flagged 9 of the 10 and another 27 of the 40 with no problem. Lina flagged 6 of the 10 and 2 of the 40. Without working out $d'$, what proportion of each one's warnings is right? Whom would you put on review, and in what situation would you choose the other?
:::
::: solucao
Rui: 9 correct warnings out of 36, 25%. Lina: 6 out of 8, 75%. For day-to-day review, Lina, because three quarters of what she says deserves action. Rui would be useful in a sweep before a dangerous change, where letting something through costs a lot and there is time to discard 27 alarms. The two can improve in different ways. Rui needs to practise with cases where the answer is "none". Lina needs to see more variations of the problem she misses.
:::

::: exercicio 4. How many people on the panel
Two people assessed the same projects, and the correlation between their marks was 0.5. How many are needed for a reliability of 0.9? Is it worth it?
:::
::: solucao
Isolate $k$ in the formula: $k = r_k(1-r) / (r(1-r_k))$. With $r = 0.5$ and $r_k = 0.9$, $k = 0.45/0.05 = 9$. Nine people per project are rarely justified. It pays more to raise $r$: agree on criteria with examples of each level, practise on three projects already discussed and replace the overall mark with smaller questions. With $r = 0.7$, four people already give $2.8/3.1 \approx 0.90$.
:::

::: exercicio 5. Build a pair that teaches
Choose the most frequent swap in your notebook. Write two snippets of up to ten lines, equal in everything except what decides between the two ideas. Ask someone to say what the difference is before you explain.
:::
::: solucao
A pair for layer and port. First snippet: a function `report(database)` builds the sentence and runs the query. Second: the function `report(sales)` only builds the sentence, and another runs the query. The difference is *where the query is*, and the subject is layers. To become a case of port, the second snippet needs a pressure: two places the sales can come from, with the rule asking for `sales.for_month()`. If the person pointed out another difference, such as a name or the length, the pair has more than one variation and teaches the wrong thing. Redo it.
:::

::: exercicio 6. A qualifying question
A fictitious paper announces: "experienced developers prefer hexagonal architecture". Thirty volunteers from a community on the subject read two programs, one hexagonal and one in layers, and gave a mark from 1 to 10. The average was 8.1 against 6.9, with $p = 0.01$. List four threats to the conclusion and redesign the study.
:::
::: solucao
**Threats.** (1) Selection: volunteers from a community about the pattern already like it. (2) Construct: a mark for preference is not ease of maintenance, and perceived readability may not follow comprehension. (3) Material: one program of each kind; the difference may come from the variable names, the size or the domain. (4) Experience treated as a label, without measuring skill or comparing with novices, although the title speaks of the experienced. Reading order also counts, if everyone read the hexagonal one first.
**New design.** Recruit from several companies and measure skill with a short, independent test. Prepare four systems, each in both versions, with the same behaviour and a blind review of the names. Each person works on two systems, one in each version, in random order, and makes a *change*, not a reading. Measure time until the tests pass and defects introduced. Register the hypothesis and the analysis beforehand, including the interaction between skill and version, which is where an earlier study found the effect [@arisholm2004]. The result holds for a first change in an unfamiliar system; the effect of months of living with it calls for another study.
:::

## A research plan that fits into a term
**Question.** In a class or team, does practising with pairs of cases side by side improve the recognition of design ideas more than practising with the same cases one at a time?

**People.** Between 40 and 60, allocated by lot to two groups, with the same study time.

**Material.** Twenty-four short snippets: six on cohesion, six on layers, six on ports and six with no problem. Two outsiders classify all of them beforehand; the snippets on which they disagree come out.

**Measure.** A test with new snippets, at the end and two weeks later. Work out the separation $d'$ for each idea, not only the number correct. Keep the table of confusions.

**Threats.** Whoever writes the pairs may teach too much in the instructions; use the same text in both groups. The test measures recognition in snippets, not design in projects. The difference between groups may be small, and 50 people may be too few to see it: publish the interval, as well as the yes or no.

# lembrar
## What is firm and what is a bet

| Claim | Status |
|---|---|
| Breaking a convention brings down even those with experience | measured, with a large effect, in short programs and with students |
| The average of several independent assessments is more reliable | proved, under the hypothesis of independent errors |
| The best design depends on who will maintain it | measured in one experiment with professionals, on one system |
| Worked examples help beginners | well measured in mathematics; few studies in software design |
| Wrong examples help more than right ones | diverging results |
| Comparing cases side by side teaches you to tell them apart | measured in several fields; for code design, it is this lesson's transfer |

## Today's debate
::: debate Is there such a thing as "the" good design?
**There are measurable properties.** Those who build tools show that an automatic index agrees with the consensus of professionals as well as the best trained models do [@borg2024, p. 1].
**It depends on the reader.** The consultants' experiment shows the same code being better for some and worse for others [@arisholm2004], and the interviews show criteria that change with experience [@borstler2023, p. 17].
**Where each is right.** For finding the worst files in a system, consensus is high and the tool works as a first sieve. For choosing between two reasonable designs, the answer depends on the team and on the changes expected, and none of the measures cited receives those two pieces of information. The reconciliation is this lesson's.
:::

Encouraging news comes from UFCG in Brazil. José Raul Andrade asked whether students can assess the quality of their peers' code. Most produced hints that were useful and similar to the teachers', though short of ideal, and the code improved after the hints [@andrade2018]. Practice in giving feedback and motivation also counted. You do not have to wait years to review other people's code. You have to review and check.

## Open problems
::: aberto Teaching design with examples, not only programming
The review from the universities of Maringá and Pampa concludes that worked examples are promising for software engineering and that studies are missing to close the gaps it found [@bonetti2025, p. 1].
**Question.** From what point in someone's training does the wrong example begin to help with design decisions?
**Method.** Measure beforehand who recognises the correct version; then allocate a right or a wrong example at random within each band of knowledge.
**Data.** Recognition and justification on new cases, weeks later.
**Threat.** Design mistakes have no single answer. Only cases where independent assessors agree go in.
:::

::: aberto Measuring comprehension in a comparable way
The 95 experiments reviewed by Wyrich and colleagues use tasks and measures so varied that results are hard to compare, and basic research on the effect of those choices is missing [@wyrich2023, p. 1]. One way forward is to repeat a single study with three different measures, time, correctness and successful change, and check whether the conclusion holds. If it does not, part of the literature disagrees because of the ruler.
:::

::: aberto Learning design when the machine writes the code
The experiment with the assistant lasted one session and measured one library [@shen2026, p. 19]. Nobody knows what happens to design judgement over years in which a person reviews more than they write. The question is urgent, because reviewing well requires an expected solution in mind [@goncalves2025, p. 1], and that may be formed by writing.
:::

## How to use this review
1. Do the cases without consulting and write the answer **and** the reason.
2. Record "it was, I said". Look at the swaps, not at the mark.
3. For the most common swap, build a pair and name the difference before rereading.
4. Always include cases where the answer is "none".
5. Review someone else's code with the rubric, ask them to review yours and discuss only the points of disagreement.
6. Set the next return. The intervals are in [aula:revisao14]; the build that uses everything together, in [aula:projeto13].

What would change this lesson: a study with professionals showing that practising recognition on short snippets does not improve decisions in projects. In that case, the review should leave the notebook and happen only inside real projects, with someone alongside.
