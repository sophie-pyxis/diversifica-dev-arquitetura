# ideia
## A mixed review does three things at once
This lesson has three ingredients, and they tend to be sold as one. Separating them lets you know which one is working for you.

::: definicao Retrieve, space, interleave
- **Retrieval practice**: answering from memory, instead of rereading. What changes is *what you do*.
- **Spacing**: leaving time between two encounters with the same subject. What changes is *when*.
- **Interleaving**: alternating between different subjects, instead of exhausting one before the next. What changes is *next to what*.
:::

You can have one without the others. Rereading a chapter a week later is spaced and retrieves nothing. Doing twenty exercises in a row on outbox, from memory, retrieves without interleaving. And interleaving almost always brings spacing along for free, because other exercises pass between two on quorum. That mixture is a problem for research. Yan and colleagues argue that the two mechanisms, attention to differences and time between examples, act together, and note that experiments tend to vary both at once [@yan2020, p. 9].

The effects were also found along different paths. The one for spacing goes back to Ebbinghaus, at the end of the nineteenth century [@ramgopal2026, p. 1]. The one for retrieval has studies since 1909 [@pan2018, p. 4]. Interleaving with school content gained strength much later.

## Why remembering changes memory
A test looks like a thermometer: it measures and does not alter. Research says that it alters. Karpicke and Roediger taught 40 pairs of words in Swahili and English and, after the first correct answer, varied what each person went on doing with that pair. A week later, those who had gone on testing themselves remembered about 80%. Those who had stopped testing themselves remembered 36% or 33%, whether or not they had gone on studying [@karpicke2008, p. 967]. Some 80 extra study presentations changed almost nothing.

The reason is still under discussion. Yang and colleagues, with 222 classroom studies, find support for three explanations that may act together: the test is one more contact with the content; it trains the same operation that the exam will ask for; and those who know they will be tested study better [@yang2021]. Each one gives different advice. If the second holds, practise in the *format* in which you will need to use it. Someone who has to explain a timeout in a meeting should explain it out loud, and not tick options.

Interleaving has another leading explanation, **contrast**. Seeing two similar cases side by side draws attention to what separates them. In a block, attention goes to what the block's examples have in common [@yan2020, p. 5]. Both are useful, at different moments, and this lesson is at the second moment.

## Why this level in particular
Distributed systems have a vocabulary full of neighbours: number and version, refusal and silence, quorum and consensus, retrying and compensating. Each was learned in its own lesson, with the title in sight. In an incident, the title does not come. Whoever treats a silence as a refusal pays twice, and knew how to define both words. The sister lesson [aula:revisao13] looks after what it means to recognise a design problem. Here the subject is the calendar and the mixture: when to come back, what to put next to what and how much to expect from it.

# imagine
The goalkeeper's practice gets the main point right: with ten shots to the same corner, reading the shot stops being trained, and nobody notices, because the saves look beautiful.

The comparison also carries a warning that was not planned. Dutra tested, in his thesis at the Federal University of Minas Gerais, in Brazil, the overhand volleyball serve, a complex sporting skill. In the first experiment, the combination that led to the best learning was *constant practice in blocks*, with a short interval between attempts [@dutra2022, p. 7]. Mixing is not a law of training. For a movement that is still being put together, repeating may serve better.

What decides is the question the situation asks. If the difficulty lies in *executing*, the block helps. If it lies in *choosing*, only the mixture trains it. That is why this lesson comes at the end of the level, and not at the beginning.

# preveja
## The feeling of learning points the wrong way
You have finished rereading a lesson and everything seems clear. What is the chance of explaining the same content a week from now? The prediction people make is poor in a consistent way.

- In Karpicke and Roediger's study, all four groups predicted the same, close to half of the words. Two remembered 80%, and two, a third [@karpicke2008, p. 967].
- In an experiment with texts, one group read the passage about 14 times, and another read it three and a half times and tested itself three times. Five minutes later, those who reread did better, and were *more confident*. A week later, it was 40% against 61% [@roediger2006, p. 252-253].
- Kornell and Bjork taught the style of painters with pictures in blocks or mixed. The mixture worked better. Even after seeing their own result, participants rated the block as more effective [@kornell2008].
- In a physics course, students got more right after the interleaved homework and thought they had learned less from it [@samani2021, p. 2].

The pattern has a logic. The ease of the moment is a signal you feel there and then. Future memory is not felt. Whoever uses the first signal to predict the second chooses, in good faith, the training that helps least. Hartwig, Rohrer and Dedrick asked undergraduates to build study calendars for mathematics, and most judged best the ones with little spacing and little mixing [@hartwig2022].

## Getting them all right misleads too
You answered the four questions at the end of the lesson and got all four right. Are you ready? The program works out, before any other information, the chance that your *real* score is above 80%.

```python rodar
def chance_of_knowing(correct, total, limit=0.8, steps=20_000):
    weight = above = 0.0
    for i in range(steps):
        p = (i + 0.5) / steps
        v = p**correct * (1 - p) ** (total - correct)
        weight += v
        above += v if p > limit else 0
    return above / weight


for correct, total in [
    (1, 1),
    (4, 4),
    (7, 8),
    (12, 12),
    (14, 16),
]:
    print(
        f"{correct:2} of {total:2}: chance of getting over 80% "
        "of the next ones right = "
        f"{chance_of_knowing(correct, total):.0%}"
    )
```

Four right out of four leave a one in three chance that you are not at the level you imagine. A single question says almost nothing. The calculation assumes questions of similar difficulty and independent, and starts from the idea that any level was equally likely. Change those assumptions and the number changes. The direction stays: a few questions answered well give much confidence and little information. It is the same reasoning that [aula:projeto14] applies to software tests.

# rodar
## Blocked practice measures half of the skill
Solving a problem with no title takes two steps: choosing the tool and executing it. The program creates three people with different abilities in those steps and compares the score in blocked practice, where the title has already chosen, with the score in a mixed test.

```python rodar
import random


def sitting(chooses, executes, mixed, dice, questions=2_000):
    correct = 0
    for _ in range(questions):
        knows_which = not mixed or dice.random() < chooses
        correct += knows_which and dice.random() < executes
    return correct / questions


def compare():
    dice = random.Random(14)
    print(f"{'person':8}{'chooses':>9}{'executes':>9}{'blocked practice':>18}{'mixed test':>12}")
    for name, chooses, executes in [
        ("Bia", 0.95, 0.80),
        ("Caio", 0.45, 0.95),
        ("Dora", 0.70, 0.85),
    ]:
        block = sitting(chooses, executes, False, dice)
        exam = sitting(chooses, executes, True, dice)
        print(f"{name:8}{chooses:9.0%}{executes:9.0%}{block:18.0%}{exam:12.0%}")


compare()
```

Caio has the best score in practice and the worst in the test. He has not forgotten anything. Practice never asked what he did not know. Bia looked like the weakest and is the one who does best.

::: teorema The block gives no information about choosing
Suppose each person chooses the right tool with probability $c$ and executes it with probability $e$, independently. In practice with the title in sight, the chance of a correct answer is $e$. Then no number of blocked exercises, however large, allows you to estimate $c$.
:::
::: demonstracao
The probability of observing $k$ correct answers in $n$ blocked exercises is $\binom{n}{k} e^k (1-e)^{n-k}$. It does not contain $c$. Two people with the same $e$ and different values of $c$ generate exactly the same distribution of results, and no calculation on those results can separate them. In the mixed test, the chance is $c\,e$, which depends on both.
:::

The proof is short, and the consequence is large: *a good score in the block is not weak evidence that you know how to choose; it is no evidence at all*. The model is too plain in one respect. In real life, choosing badly sometimes still leads to an acceptable answer, and executing trains the choice a little. The direction, however, fits the largest classroom test we found: 54 mathematics classes were assigned at random to blocked or interleaved homework for four months. A month later, in a test without warning, it was 61% against 38% [@rohrer2020, p. 2].

```svg alt="Two rows of eight exercises. In the top one, blocked, there are four on quorum and four on outbox, and only the first of each group requires choosing. In the bottom one, interleaved, all of them require choosing" legenda="Yellow outline: there the person had to decide what the subject was. In a block, that happens at the turn. In the mixture, it always happens."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="16" y="32" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">blocked</text><rect x="16" y="44" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="36" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="63" y="44" width="40" height="40" rx="6" fill="#6aaeff" stroke="none" stroke-width="5"/><text x="83" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="110" y="44" width="40" height="40" rx="6" fill="#6aaeff" stroke="none" stroke-width="5"/><text x="130" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="157" y="44" width="40" height="40" rx="6" fill="#6aaeff" stroke="none" stroke-width="5"/><text x="177" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="204" y="44" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="224" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="251" y="44" width="40" height="40" rx="6" fill="#34d399" stroke="none" stroke-width="5"/><text x="271" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="298" y="44" width="40" height="40" rx="6" fill="#34d399" stroke="none" stroke-width="5"/><text x="318" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="345" y="44" width="40" height="40" rx="6" fill="#34d399" stroke="none" stroke-width="5"/><text x="365" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><text x="384" y="32" font-size="15" fill="#facc15" text-anchor="end">choices: 2</text><text x="16" y="140" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">mixed</text><rect x="16" y="152" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="36" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="63" y="152" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="83" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="110" y="152" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="130" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="157" y="152" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="177" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="204" y="152" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="224" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="251" y="152" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="271" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="298" y="152" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="318" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="345" y="152" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="365" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><text x="384" y="140" font-size="15" fill="#facc15" text-anchor="end">choices: 8</text><rect x="16" y="226" width="18" height="14" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="42" y="238" font-size="15" fill="#a9b7c6" text-anchor="start">Q: quorum</text><rect x="216" y="226" width="18" height="14" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="242" y="238" font-size="15" fill="#a9b7c6" text-anchor="start">O: outbox</text></svg>
```

## When to come back: a toy model and a real study
Coming back soon is useless, because nothing has been forgotten and the effort is small. Coming back too late is as well, because there is nothing left to strengthen. The program puts the two forces in a single sum. Recall falls with time; a retrieval that succeeds leaves the memory firmer, and all the more so the greater the forgetting it overcame. The numbers are invented.

```python rodar
def left(days, firmness):
    return 1 / (1 + days / firmness)


def recall(gap, exam, firmness=4):
    before = left(gap, firmness)
    gained = firmness * (1 + 12 * (1 - before))
    return before * left(exam, gained) + (1 - before) * left(exam, firmness)


print("test in    best gap  fraction   no gap    best  4x longer")
for exam in [7, 30, 120]:
    best = max(range(exam + 1), key=lambda d: recall(d, exam))
    a, b, c = [recall(d, exam) for d in (0, best, 4 * best)]
    print(f"{exam:3} days {best:5} days {best / exam:9.0%} {a:8.0%} {b:7.0%} {c:10.0%}")
```

Three things are worth reading. The best gap is not zero. Erring on the long side costs less than not waiting at all: four times the ideal gap still wins comfortably over a single session. And the best gap grows with the time until the test, but as a *fraction* of that time it shrinks.

```svg alt="Curve of recall in a test 30 days later, by the gap between study and review. It starts at 12% with no gap, rises fast to 31% near 3 days and falls slowly to about 17% at 30 days" legenda="The rise is fast, and the fall is slow. When in doubt between coming back early and coming back late, wait a little longer. Curve from the toy model."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 30V210H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 162H384" stroke="#334155" stroke-width="1"/><text x="44" y="167.0" font-size="15" fill="#a9b7c6" text-anchor="end">10%</text><path d="M50 114H384" stroke="#334155" stroke-width="1"/><text x="44" y="119.0" font-size="15" fill="#a9b7c6" text-anchor="end">20%</text><path d="M50 66H384" stroke="#334155" stroke-width="1"/><text x="44" y="71.0" font-size="15" fill="#a9b7c6" text-anchor="end">30%</text><path d="M50.0 153.5L55.5 102.5L61.0 78.9L66.5 67.9L72.0 63.2L77.5 61.8L83.0 62.3L88.5 63.8L94.0 65.9L99.5 68.3L105.0 70.8L110.5 73.3L116.0 75.8L121.5 78.3L127.0 80.6L132.5 82.9L138.0 85.1L143.5 87.1L149.0 89.1L154.5 91.0L160.0 92.8L165.5 94.5L171.0 96.1L176.5 97.6L182.0 99.1L187.5 100.5L193.0 101.8L198.5 103.1L204.0 104.3L209.5 105.4L215.0 106.5L220.5 107.6L226.0 108.6L231.5 109.6L237.0 110.5L242.5 111.4L248.0 112.3L253.5 113.1L259.0 113.9L264.5 114.6L270.0 115.4L275.5 116.1L281.0 116.8L286.5 117.4L292.0 118.1L297.5 118.7L303.0 119.3L308.5 119.8L314.0 120.4L319.5 120.9L325.0 121.5L330.5 122.0L336.0 122.5L341.5 122.9L347.0 123.4L352.5 123.8L358.0 124.3L363.5 124.7L369.0 125.1L374.5 125.5L380.0 125.9" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="50" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="83" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="182" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="380" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><text x="215" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">days between study and review</text><circle cx="83" cy="62" r="7" fill="#34d399"/><text x="95" y="52.29794535615295" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">3 days: 31%</text><circle cx="50" cy="154" r="7" fill="#fb8b8b"/><text x="64" y="167.52941176470588" font-size="15" fill="#fb8b8b" text-anchor="start">no gap: 12%</text><text x="270" y="139.37360890302068" font-size="15" fill="#e6edf3" text-anchor="middle">falls slowly</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50.0 153.5L55.5 102.5L61.0 78.9L66.5 67.9L72.0 63.2L77.5 61.8L83.0 62.3L88.5 63.8L94.0 65.9L99.5 68.3L105.0 70.8L110.5 73.3L116.0 75.8L121.5 78.3L127.0 80.6L132.5 82.9L138.0 85.1L143.5 87.1L149.0 89.1L154.5 91.0L160.0 92.8L165.5 94.5L171.0 96.1L176.5 97.6L182.0 99.1L187.5 100.5L193.0 101.8L198.5 103.1L204.0 104.3L209.5 105.4L215.0 106.5L220.5 107.6L226.0 108.6L231.5 109.6L237.0 110.5L242.5 111.4L248.0 112.3L253.5 113.1L259.0 113.9L264.5 114.6L270.0 115.4L275.5 116.1L281.0 116.8L286.5 117.4L292.0 118.1L297.5 118.7L303.0 119.3L308.5 119.8L314.0 120.4L319.5 120.9L325.0 121.5L330.5 122.0L336.0 122.5L341.5 122.9L347.0 123.4L352.5 123.8L358.0 124.3L363.5 124.7L369.0 125.1L374.5 125.5L380.0 125.9"/></circle></svg>
```

The real study has the same shape, with numbers of its own. Cepeda and colleagues taught facts to more than 1,350 people, and varied the date of the review up to three and a half months and that of the test up to a year. The best gap was around 20% to 40% of the delay when the test came in a week, and 5% to 10% when it came in a year [@cepeda2008]. The model gets the shape right and the values wrong for long delays, which is one more reason to trust the data, and not the model.

Apply it to the lesson's advice, "redo those lessons in two days". If you want to remember next week, two days is 29% of the delay, inside the range. To remember a year from now, the same range points to a review between 18 and 37 days later. Both pieces of advice are right, for different aims. What the lesson leaves out is: *for when?*

# linhas
## Number and version are not two protections that always add up
The summary of this lesson says "id against repeats, version against disorder". In the lesson's program, the two live well together. It is worth asking why, because the answer is an excellent case of contrast. The program below generates every order of arrival for three messages with one repeated, and tests four combinations of protection on two kinds of message. In the first, each message carries the *total* of free seats, as in the lesson. In the second, it carries the *change*: minus 10, minus 10, minus 20.

```python rodar
from itertools import permutations

TOTALS = [("m1", 1, 90), ("m2", 2, 80), ("m3", 3, 60)]
CHANGES = [("m1", 1, -10), ("m2", 2, -10), ("m3", 3, -20)]


def consume(arrivals, adds, by_id, by_version):
    seats, version, seen = 100, 0, set()
    for id, v, value in arrivals:
        if by_id and id in seen or by_version and v <= version:
            continue
        seen.add(id)
        version = max(version, v)
        seats = seats + value if adds else value
    return seats


def errors(messages, adds, **rules):
    orders = {o for repeated in messages for o in permutations([*messages, repeated])}
    return sum(consume(o, adds, **rules) != 60 for o in orders), len(orders)


print(f"{'protection':16}{'carries the total':>18}{'carries the change':>20}")
for name, i, v in [
    ("none", False, False),
    ("number", True, False),
    ("version", False, True),
    ("both", True, True),
]:
    cells = [errors(m, s, by_id=i, by_version=v) for m, s in [(TOTALS, False), (CHANGES, True)]]
    print(
        f"{name:16}" + "".join(f"{f'{e} of {t} wrong':>{w}}" for (e, t), w in zip(cells, [18, 20]))
    )
```

When the message carries the total, the version alone solves everything, repeats included, and the number alone fails in two thirds of the orders. When it carries the change, it is the other way round: the number solves everything. Adding the version **does damage**. A change that arrives late still has to be added, and the version rule throws it away.

The question that separates the two cases is not in the name of the protection. It is in the content: *does this message replace what I know or add to it?* A consumer that adds cannot discard what arrived late. If it needs the order, it keeps what came early and waits for what is missing. The subject goes on in [aula:mensagens] and in [aula:leituramodelo].

## The pairs this level mixes up
The table is the contrast material for the review. Cover the middle column and try to say the difference in one sentence. If the sentence comes out with the same verb for both, the pair is still mixed up.

| Pair | The question that separates | Where to redo it |
|---|---|---|
| silence and refusal | did somebody *decide* something? | [aula:falhaparcial] |
| idempotency key and fencing token | do I want to repeat with no effect, or to bar whoever lost their turn? | [aula:lockdist] |
| quorum and consensus | is it enough for the groups to meet, or must a single value be chosen? | [aula:quorum] |
| late replica and wrong replica | did the value ever exist? | [aula:replica] |
| later time and later fact | are the two clocks the same one? | [aula:relogio] |
| retrying and compensating | am I past the point of no return? | [aula:saga] |
| shedding and holding back | can whoever is waiting wait longer? | [aula:descarte] and [aula:pressao] |
| dead-letter queue and waiting queue | does somebody need to *look* at this? | [aula:dlq] |
| splitting and replicating | is the shortage in writing or in reading? | [aula:shard] |
| converging and being right | do all the equal copies break some rule? | [aula:crdt] |

Read the last row slowly. Two sales replicas at the Aurora Theatre may converge to the same total, with no message lost, and have sold the same seat twice. Convergence is a promise about the copies, and not about the theatre.

## What the studies measure, on a single scale
Effect sizes appear as `g` or `d`: the difference between the groups' averages, divided by the variation between people. The number is abstract. The program translates it in two ways, assuming bell-shaped scores: at which position in the comparison group the middle person of the other group would stand, and how often someone drawn from one beats someone drawn from the other.

```python rodar
from statistics import NormalDist

studies = [
    ("recalling, classroom", 0.499),
    ("transferring to another question", 0.40),
    ("interleaving, overall", 0.42),
    ("interleaving, randomised classes", 0.83),
    ("recalling, mathematics", 0.18),
    ("interleaving word lists", -0.39),
]
normal = NormalDist()
print(f"{'study':33}{'effect':>7}{'position':>9}{'random pair':>14}")
for name, d in studies:
    print(f"{name:33}{d:7.2f}{normal.cdf(d):9.0%}{normal.cdf(d / 2**0.5):14.0%}")
```

An effect of 0.50 takes the person in the middle of the class to position 69 in 100. That is a lot for a change that costs no money. But, on comparing two people at random, the one who used the technique loses more than a third of the time. **A good average effect lives alongside many people for whom it did not work**, and your individual experience neither refutes nor confirms the study.

```svg alt="Six effects on a ruler from minus 0.5 to 1. Recalling in class 0.50; transferring 0.40; interleaving overall 0.42; interleaving in 54 classes 0.83; recalling in mathematics 0.18, marked as uncertain; interleaving word lists minus 0.39" legenda="Right of zero: the technique helped. The hollow point has a confidence interval that includes zero. The point on the left is a case where the block was better."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M150 16V232" stroke="#334155" stroke-width="1"/><text x="150.0" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">-0.5</text><path d="M228 16V232" stroke="#e6edf3" stroke-width="2"/><text x="227.5" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M305 16V232" stroke="#334155" stroke-width="1"/><text x="305.0" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">0.5</text><path d="M382 16V232" stroke="#334155" stroke-width="1"/><text x="382.5" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="8" y="39" font-size="15" fill="#e6edf3" text-anchor="start">recall, class</text><path d="M228 34H305" stroke="#6aaeff" stroke-width="4"/><circle cx="305" cy="34" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="3"/><text x="8" y="75" font-size="15" fill="#e6edf3" text-anchor="start">transfer</text><path d="M228 70H290" stroke="#6aaeff" stroke-width="4"/><circle cx="290" cy="70" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="3"/><text x="8" y="111" font-size="15" fill="#e6edf3" text-anchor="start">mixing, overall</text><path d="M228 106H293" stroke="#facc15" stroke-width="4"/><circle cx="293" cy="106" r="8" fill="#facc15" stroke="#facc15" stroke-width="3"/><text x="8" y="147" font-size="15" fill="#e6edf3" text-anchor="start">mixing, 54 classes</text><path d="M228 142H356" stroke="#facc15" stroke-width="4"/><circle cx="356" cy="142" r="8" fill="#facc15" stroke="#facc15" stroke-width="3"/><text x="8" y="183" font-size="15" fill="#e6edf3" text-anchor="start">recall, maths</text><path d="M228 178H255" stroke="#6aaeff" stroke-width="4"/><circle cx="255" cy="178" r="8" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="8" y="219" font-size="15" fill="#e6edf3" text-anchor="start">mixing words</text><path d="M167 214H228" stroke="#fb8b8b" stroke-width="4"/><circle cx="167" cy="214" r="8" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="3"/></svg>
```

The numbers come from Yang and colleagues for retrieval in class [@yang2021]; from Pan and Rickard for transfer, with a confidence interval from 0.31 to 0.50 [@pan2018, p. 2]; from Brunmair and Richter for interleaving overall and for word lists [@brunmair2019]; from the trial by Rohrer and colleagues [@rohrer2020, p. 2]; and from Murray, Horner and Göbel for retrieval in mathematics [@murray2025]. Do not compare rows as though it were a league table. Each one used its own comparison group, delay and kind of test.

# quebre
## When the technique did not work
Retrieval practice is one of the most often repeated results in the psychology of learning. For that very reason, it pays to know where it failed.

**Online, with paid volunteers.** In 2026, Sigayret and colleagues published two experiments on a participant platform. They used materials already tested, correction of the answers and a later test. They found no difference between self-testing and rereading, in either one. The most informative figure lies along the way: of the 426 recruited for the second experiment, 129 reached the end, and more than half did not follow the instruction to write for three minutes [@sigayret2026, p. 5-6]. The authors attribute the result to low engagement and warn that the loss of participants reduced the power of the study. It is a plausible explanation, given after the fact, and therefore one to be tested.

**In mathematics.** The review by Murray and colleagues found only seven studies that compared self-testing and rereading in mathematics. The average effect was 0.18, with an interval that includes zero. For spacing the result was firm and smaller than in other areas: 0.28 [@murray2025]. The authors recall a difficulty that applies to anyone studying programming: in many studies it is not known whether the person solved it from memory or with the example open beside them.

**Without correction.** Silva compared copying and writing from memory with fifth-year children at a state school in Brazil. Without showing the right word after the attempt, it was a tie: 5.0 against 4.7 words out of 15, four days later [@silva2022, p. 22]. With the correction, remembering won [@silva2022, p. 30]. For this review, the rule is direct: answering on paper and *not checking* is doing half of the exercise.

**With full attention and loose words.** Cruz worked with 40 undergraduates in her dissertation at the Federal University of Minas Gerais. When they were doing another task at the same time, recalling was better than rereading. With focused attention, there was no difference in free recall, and in the recognition test rereading was better [@cruz2018, p. 5].

What do the cases have in common? In none of them did memory work backwards. What changed was the real effort, the correction, the kind of test and the delay. Those are the conditions of use of the technique, and they seldom appear in the sentence "test yourself instead of rereading".

## Remembering the answer is not knowing how to use it
Here is the limit that matters most to anyone studying architecture. Ramgopal and colleagues followed 230 students for a semester, with three spaced sessions a week and a test three weeks after the last one. The plan was registered beforehand. On the repeated questions, those who had tested themselves did better. On the *related* questions, with a different answer, there was no overall gain. Exploratory analyses pointed to positive transfer in some cases and *negative* in others: the memorised answer got in the way [@ramgopal2026, p. 1 and 15].

Pan and Rickard, with 122 experiments, find an average transfer of 0.40. It is greater for application questions and almost vanishes for content that was not practised and for problems with a worked example. On correcting for publication bias, the prediction falls a good deal, and often no transfer is left when the favourable conditions are missing: an elaborated answer, good performance in practice, and similarity between what was practised and what is asked [@pan2018, p. 2].

The consequence is practical. Memorising "the outbox promises at least once" helps to answer that question. To recognise the outbox in a ticket written by someone on the support desk, you need to practise with tickets. That is why the exercises below hardly ever mention the name of the lesson.

::: debate Does it work with complex material?
**Van Gog and Sweller** gathered studies in which the effect shrinks or disappears as the number of elements that must be thought about together grows, and recalled that this had already been noted a century earlier [@vangog2015].

**Karpicke and Aue** replied in the same year. For them, complexity was not defined in a measurable way; none of the experiments with worked examples manipulated it; and the review left out studies with complex material and a positive effect. In their opponents' own data, a reanalysis favours a small positive effect over no effect at all, at a ratio of about 4 to 1 [@karpicke2015, p. 324]. For them, what failed was the *way* of retrieving: filling gaps in loose sentences demands less than rebuilding the whole idea [@karpicke2015, p. 323].

**In which condition each side helps you.** If you cannot yet follow a saga with the text open, testing yourself on it yields little: study a worked case first. If you can follow with the text open and get stuck without it, the time has come to retrieve, and with a blank sheet, not with gaps. That division is a reading by the lesson, compatible with both articles and tested by neither.
:::

## The price the graph does not show
The trial with 54 classes is the strongest in favour of mixing, and its authors list what it does not settle. Interleaved homework probably takes longer, and the time was not measured. If it was longer, the gain *per hour* is smaller than it looks. The effect may also be smaller in earlier tests. And two ingredients may be necessary: a little blocked practice at first contact and correction of the answers, both present in the study [@rohrer2020, p. 21-22].

Add to that the origin of the data. In the review by Agarwal and colleagues of experiments in schools, only 6% came from outside Western, rich and industrialised countries [@agarwal2021, p. 2]. The Brazilian dissertations and thesis cited here are small, and are valuable for that too: they show conditions that the larger literature hardly covers.

And in programming? What we found is encouraging and weak as evidence. Smith and colleagues compared two semesters of a Python course, one with eight assessments and the other with two. With more assessments, performance in writing code was 9.1 to 13.5 percentage points higher. They were different classes, with no random assignment, as the authors stress [@smith2023, p. 1 and 6]. Moraes and colleagues saw better marks among 18 students who spaced and mixed quizzes than among 29 who did not [@moraes2023, p. 412]. Whoever spaces on their own initiative is already different from whoever does not. We did not find in this search a randomised experiment on interleaving with software professionals.

# agora
## Twelve cases without a label
They are all from the Aurora Theatre, which is fictional, with invented numbers. Answer on paper, **with one sentence of justification**, before opening the solution. Put a dot next to the ones you got right with doubt: they go back in the queue along with the misses. The order is mixed on purpose. Do four at a time, on different days.

::: exercicio The queue nobody asked for
There are 50 requests a second coming in. Each used to take 0.4 seconds. The payment partner has become slow, and now each takes 2 seconds. The server accepts 60 requests at a time. What happens, and what do you do first?
:::
::: solucao
Before, there were $50 \times 0.4 = 20$ in progress. Now it would be $50 \times 2 = 100$, and only 60 fit. The server handles at most $60 / 2 = 30$ a second, and 20 a second are left over, in a growing queue. First, limit how many requests may be tied up at the partner, with a short deadline, so that the rest of the site goes on. Raising the 60 only takes the problem to the partner. **Mixed up with:** a shortage of machines. Redo [aula:little] and [aula:breaker].
:::

::: exercicio Yesterday's e-mail
At 9 o'clock someone received an e-mail saying "80 seats left". The site had been showing 60 since the night before. No message was lost. What was missing?
:::
::: solucao
An older message arrived late, and the consumer applied the last one *to arrive*, and not the newest. Since it carries the total, comparing the version solves it. If it carried "20 sold", discarding it would be the mistake. **Mixed up with:** a repeat, which a record of numbers already seen would handle and which would not help here. Redo [aula:mensagens].
:::

::: exercicio Two sellers and one seat
One machine took the lock on seat A1 for 10 seconds and was paused for 14. Another took the lock, sold and left. The first came back and wrote. Did the lock work as promised? Which check was missing, and where?
:::
::: solucao
It worked: it promised to expire. What was missing was for the *destination* to refuse whoever had lost their turn, by comparing the number that goes with each grant of the lock. A longer deadline reduces the frequency and does not remove the case. At the theatre, a uniqueness constraint per seat and session would do the job with no lock at all. **Mixed up with:** an idempotency key, which would serve if it were the *same* purchase repeated. Redo [aula:lockdist].
:::

::: exercicio The page that gets worse as it grows
The home page calls 5 services in parallel. Each takes more than 1 second 1% of the time. The team wants to reach 20 services. What fraction of visits will take more than 1 second, if the delays are independent?
:::
::: solucao
With 5, $1 - 0.99^5 \approx 4.9\%$. With 20, $1 - 0.99^{20} \approx 18.2\%$. No service got worse. The page waits for the slowest one, and each service's dashboard will stay green. **Mixed up with:** the average, which does not change. Redo [aula:cauda].
:::

::: exercicio The partner's silence
The hotel booking in the opening-night package did not answer within 30 seconds. The payment and the ticket have already gone through. Should the program cancel both?
:::
::: solucao
Not yet. The hotel did not refuse; nobody knows what happened. Look it up by the booking's key, or repeat with the same key, until there is an answer. With a clear refusal, compensate in the planned order. If the person's deadline runs out first, that is a business decision, taken with the status `unknown` stored, and somebody has to go after the booking that may exist. **Mixed up with:** refusal. Redo [aula:falhaparcial] and [aula:saga].
:::

::: exercicio Five copies
The customer record has 5 replicas. A write waits for 3 and a read asks 2. The team says that "a majority on writes guarantees a fresh read". Are they right? What are the two ways out, and what does each cost?
:::
::: solucao
No: $3 + 2 = 5$, which is not more than 5. The two consulted may be the ones that did not receive it. Reading from 3 solves it and makes reads slower. Writing to 4 does too, and writes stop when two replicas go down. And, even with the groups meeting, a write *in progress* may still appear and disappear between two reads. **Mixed up with:** consensus. Redo [aula:quorum].
:::

::: exercicio Twenty-seven
The partner went down for a minute. Its log shows 27 times the normal traffic. The app, the server and the network library try three times each. What do you change, and in which layer?
:::
::: solucao
$3 \times 3 \times 3 = 27$. Choose one layer to retry, usually the one that knows the key and the person's deadline, and switch off the others. Spread the waits and limit retries to a share of the traffic. **Mixed up with:** the partner's lack of capacity. Redo [aula:cascata].
:::

::: exercicio The purchase that vanished
Ana bought a ticket, went to "my tickets" and saw nothing. She refreshed, and it appeared. Reads come from a replica up to 3 seconds behind. Give two solutions that do not force everyone to read from the leader.
:::
::: solucao
Send only that person to the leader, for a few seconds after the purchase. Or return, with the purchase, the position written, and ask the replica to wait until it reaches it. The first depends on the delay staying within the limit; the second follows the real delay. **Mixed up with:** data loss. Redo [aula:lerescrita].
:::

::: exercicio Who came first
Two requests for the last seat were recorded by different machines: 20:00:00.120 and 20:00:00.180. Their clocks may differ by up to 100 milliseconds. Who was first?
:::
::: solucao
From the timestamps, you cannot tell: 60 milliseconds fit inside the difference. The way out is another question: *who decides?* A single place, the database that holds the uniqueness constraint, puts the two in line, and its order becomes the order. Say so in the terms of sale. **Mixed up with:** precision, as if more decimal places would help. Redo [aula:relogio].
:::

::: exercicio The opening night that brings down one machine
Sales were split by show across 8 machines. On opening night, one is at 100% and seven at 5%. Does doubling to 16 machines help?
:::
::: solucao
No: the opening show remains whole on one of them. The splitting key concentrates the load. Splitting that show by section of the house spreads the sales and complicates the question "how many seats are left?", which now has to add up parts. Before that, a queue at the entrance may cost less. **Mixed up with:** a shortage of machines. Redo [aula:shard].
:::

::: exercicio Counting without agreeing
Two box offices work with no network between them and join their counters later. The total sold comes out right in any order of joining. The manager asks whether it can stay that way on the day of a full house. What do you answer?
:::
::: solucao
The total will be right, and the house may have sold beyond its capacity. The join guarantees that the copies become equal. "Never go past 400" requires agreeing beforehand: for example, giving each box office a quota and exchanging quotas when there is a network. The price is one box office selling out while the other still has seats. **Mixed up with:** convergence and correctness. Redo [aula:crdt] and [aula:cap].
:::

::: exercicio The message that came back on Monday (qualifying-exam level)
The credits consumer keeps the keys it has seen for 24 hours. A message failed on Friday at 18:00 and went to the dead-letter queue *after* the credit had been written, because the confirmation was lost. On Monday at 09:00, someone reprocesses the whole queue. (a) What happens? (b) Which general condition avoids the problem? (c) Does keeping keys for 7 days solve it? (d) Propose a design that does not depend on a deadline.
:::
::: solucao
(a) 63 hours went by, and the key was deleted. The message looks new, and the credit happens twice.

(b) Let $G$ be the retention time and $R$ the longest possible interval between the first application and the last delivery of the same message, including automatic retries, the dead-letter queue and a person's action. You need $G > R$. The condition is necessary and sufficient if the key is written in the same transaction as the credit: with $G > R$, every repeated delivery finds the key; with $G < R$, there is a delivery after the clean-up.

(c) Only if $R$ is less than 7 days *by construction*. A dead-letter queue with no deadline has an unlimited $R$. Make the queue expire in 5 days, or make the reprocessing consult the destination for messages older than $G$.

(d) Make the key permanent where the fact is permanent: a uniqueness constraint in the credits table itself. The cost is an index that grows with the credits, which would be kept anyway. Another way out is for the message to carry the total with a version, and for the consumer to keep one number per account. **Mixed up with:** a defect in the dead-letter queue, which did what it promised. Redo [aula:dlq], [aula:outbox] and [aula:projeto14].
:::

## The twelve cases in a group, and a manager asking for the scores
Done alone, this review exposes you only to yourself. In a group, it gains an audience, and sometimes it gains a spreadsheet. The container terminal, the people and the numbers in this scene are fictional.

A port terminal runs a system that talks to ships, customs and hauliers. Juçara brings six people together and gives them the twelve cases above. On the case of the partner's silence, Glória, 22 years at the terminal, answers before anyone else: "no reply in 30 seconds, cancel it and ask again". She did not say "I think". Two colleagues who had written "query by the key" rub out their answer.

Juçara saw them both do it. She could have corrected Glória there and then. She preferred another order: "before the solution, everyone reads aloud what they had written **first**, including anything crossed out". The two of them read. Glória listened, thought about it and said: "they are right. It is what I have done on the phone for twenty years: I ring and ask whether it arrived. I don't know why I answered something else here".

### Being wrong and certain is not the worst mistake
Janet Metcalfe and Bridgid Finn studied errors made with great confidence. After correction, they were **easier** to put right than errors made with doubt. And when people said "I knew it all along", there tended to be truth in it: given a second chance, they reached the right answer more often [@metcalfe2011]. These were university students with general knowledge questions, and no manager nearby. The study helps to read Glória's sentence with generosity. It does not say what happens when the error is public and a reputation is at stake.

Two mistakes were made at that table, and only one was hers. The other belonged to those who knew and rubbed it out. If nobody had asked for the crossed-out answers, the group would have left believing that they had all been wrong together.

### Haroldo's request
On Friday, Haroldo, who manages the on-call rota, writes: "could you send me the scores? I have to choose who covers nights alone from May". The request looks intrusive, and there is a serious reason behind it. If he chooses badly, a ship stands idle, and a person is left alone with a problem they do not know how to handle.

Juçara had said that the review was for learning. Before speaking of what was agreed, she does a sum: what do twelve cases say about two people, one who is truly right 80% of the time and one who is right 70%?

```python rodar
from math import comb


def chances(n, p):
    return [comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)]


def ties_or_beats(n, strong, weak):
    a, b = chances(n, strong), chances(n, weak)
    return sum(a[i] * b[j] for i in range(n + 1) for j in range(i, n + 1))


for n in [12, 48, 200]:
    print(f"{n:>3} cases: {ties_or_beats(n, 0.80, 0.70):.0%}")
```

With twelve cases, the person who knows less ties or comes out ahead more than a third of the time. The ranking Haroldo would ask for does not even serve what he wants. It is the same lesson as the four questions in the "Predict" part, now with somebody's job inside it.

### Three possible answers
**Send the scores.** He decides today. At the next review, six people will study so as not to stand out, and crossed-out answers will no longer be read aloud.

**Refuse and stop there.** The agreement stands. Haroldo chooses all the same, by impression, and whoever speaks with most certainty has the advantage. That week, it would have been Glória on her worst day.

**Separate the two things.** Today he receives the **pairs** the group confused, without names: four out of six took silence for refusal. For the night rota, there will be another activity, announced beforehand: each person runs two simulated incidents, with the list of what is expected in their hand and Haroldo in the room. Anyone who does not pass repeats it, with support.

Juçara proposes the third. The price is clear. It takes three weeks, and until then nights are still covered in pairs, with six extra nights to pay for. Haroldo accepts, with a fair question: "and if you find out that somebody is a risk?". She replies that she will tell that person, and him, on the same day, without waiting for any activity. The confidentiality of a study group does not cover danger.

A meta-analysis of 24 studies, almost all in classrooms, gives this separation partial support. Practice tests before the exam **reduced** anxiety about it, with an average effect of 0.52. When people had to remember with no options to tick, as here, the result was smaller and uncertain. The authors recommend that such tests carry no marks [@yang2023, p. 15, 19, 20 and 28 of the manuscript]. These are students, and their exam does not decide who gets to sleep.

::: exercicio Answer whoever asked for the scores
You promised a group that the review was for learning. Management asks for the results person by person. Write the reply in up to six sentences.
:::
::: solucao
One version: "Haroldo, I told the group this was for learning, and I want to keep to that. The scores would also mislead you: with twelve cases, the person who knows less ties or comes out ahead a third of the time. What I can give you now is what the group confuses: four out of six treat silence as refusal. For nights, I propose two simulated incidents per person, announced, with you in the room, by the 24th. Until then, the pairs continue. If I see a risk before that, I will speak to the person and to you on the same day."

**Marking, from 0 to 5.** Keeps to the agreement and says what it was (1). Recognises the need of the person asking (1). Gives a reason beyond the promise, one that serves him too (1). Offers another path, with a date and a cost (1). Says in which case confidentiality does not hold (1).
:::

**One step up.** Before any review or simulation, a principal decides what the results are for, who sees them and what will never be done with them. She writes it in the invitation. A director asks why Haroldo had to request the scores of a study group. For years the terminal put people on nights alone, without agreeing what being ready means. A criterion was missing, and its absence pushed a careful manager towards the first number that turned up.

## Build your own review queue
The program takes the history of answers for each question and says when to come back. Each correct answer in a row lengthens the gap; a miss goes back to the beginning.

```python rodar
answers = {
    "a timeout is not a refusal": [True, True, True],
    "reads and writes overlap": [True, False],
    "token against an expired lock": [False],
    "version or message number": [False, True],
}
GAPS = [2, 7, 21, 60]


def next_gap(history):
    streak = 0
    for right in history:
        streak = streak + 1 if right else 0
    return GAPS[min(streak, len(GAPS) - 1)]


queue = sorted(answers, key=lambda q: (next_gap(answers[q]), q))
for question in queue:
    print(f"in {next_gap(answers[question]):2} days: {question}")
```

Swap the questions for your own. The gaps of 2, 7, 21 and 60 days are a choice by the lesson, close to the ranges from Cepeda and colleagues, and not a proven optimum. A correct answer with doubt counts as a miss.

## A research plan for one term
**Question.** Do mixed cases help professionals to recognise *new* distributed-systems problems, compared with the same cases in blocks?

**Design.** 60 people who have completed this level, assigned at random to two groups. Both solve the same 24 cases in four weeks, with correction. Only the order changes. Six weeks later, with no warning about the content, everyone receives 12 unseen tickets.

**Measure.** First, whether the person named the right problem; then, whether the proposed action serves. Two people mark without knowing the group. Record the *time* spent on each case, which is the gap pointed out by Rohrer and colleagues [@rohrer2020, p. 22].

**Threats.** With 30 per group, only a large effect, close to 0.7, has a good chance of showing; announce that beforehand. Those who drop out do not drop out at random. Professionals talk to one another.

**What would change the conclusion.** If the mixture wins per case and ties per hour, the lesson's advice comes to depend on how much time you have.

# lembrar
## The calendar the evidence supports
| When | What to do | What it rests on |
|---|---|---|
| today | four cases, on paper, with correction | retrieving with feedback |
| in 2 days | those you missed or got right with doubt, mixed with four others | range of 20% to 40% for one week |
| in 1 month | the mixed-up pairs, with *new* cases | range of 5% to 10% for one year, and limited transfer |
| at the next real incident | write down which pair was at stake before reading the conclusion | inference by this lesson |

If you can keep only one row, keep the third. Meeting the *same* question again trains the answer. Meeting another one, with the same pair behind it, trains recognition.

## What is firm and what is not
It is firm that answering from memory, with correction, tends to beat rereading in tests that come days or weeks later; and that spacing beats cramming. It is well supported, with varying effects, that mixing helps when the subjects resemble one another and the difficulty lies in choosing. It is disputed how much of this reaches complex, unseen problems. And the case that matters most here has hardly been tested: professionals, at work, with systems.

::: aberto Does mixing pay per hour?
No previous study of interleaved mathematics had measured the time spent, according to Rohrer and colleagues [@rohrer2020, p. 22]. **How to investigate:** record time per exercise on a platform and compare groups with the same *time*, instead of the same number of exercises. **Threat:** fixing the time also changes how many exercises each person does. **What would change the conclusion:** a tie per hour would make mixing a matter of preference outside exam weeks.
:::

::: aberto When the memorised answer gets in the way
Ramgopal and colleagues saw signs of negative transfer in exploratory analyses [@ramgopal2026, p. 1]. It remains to be confirmed with a hypothesis declared in advance. **How to investigate:** train half of the people with one version of each case and half with two versions that have opposite answers, and test with a third. **Why it matters:** whoever learned "timeout, therefore retry" also needs the case in which retrying is the mistake.
:::

::: aberto Does the effect reach people already at work?
The large reviews deal with students. There is a Brazilian thesis on the practice in company training, defended at PUCRS in 2019, whose text is closed; for that reason we do not use it as evidence. **How to investigate:** take advantage of compulsory training, which already has a date and an audience, and assign the format of the review at random. **Threat:** in those courses many people want only to finish, the same condition in which Sigayret and colleagues found no effect [@sigayret2026, p. 6].
:::

## How to close the level
Choose the three pairs on which you hesitated most. For each, write a short ticket, in the voice of someone who uses the system, with no technical word in it. Swap with a colleague, or keep it for next month. Creating the case forces you to know what separates the two sides, and whoever receives it trains what no summary trains.
