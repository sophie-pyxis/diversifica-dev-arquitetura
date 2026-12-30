# ideia
## A number only defends a decision when it brings along what would knock it down
Cauê left the first pass with a good sentence: 0.7 costs 225 thousand, and that changes if friction goes above 16.50. Notice what this sentence has that "the model catches 90%" does not. It states the value, the decision it supports and the condition under which the decision falls.

::: definicao A defensible number, in this lesson
A number is **defensible** when the person presenting it can say four things:

1. **Origin**: counted, measured on a sample, estimated or agreed between people.
2. **Range**: between which values it could really lie.
3. **Tipping point**: the value at which the decision changes.
4. **Pocket**: who pays that part.
:::

The four questions belong to this lesson. The third is the one that pays off most in an interview, because it compares the others. If the whole range sits on one side of the tipping point, the argument is over. If the tipping point lies inside the range, you have found what to measure. In Cauê's sums, friction was estimated at 15 and the tipping point is 16.46. The slack is 9.8%. Few people estimate friction with an error below 10%.

From here on, the lesson does three things with his sheet. It shows that almost the whole argument fits into one ratio. It looks for the missing numbers: how many people are needed, what a minute of downtime is worth, how often the same customer is stopped. And it reads each line asking where it came from.

## Three traditions choose the cut-off in three ways
People who assess fraud systems argue about "the best model" as if there were a single criterion. There are at least three, and they disagree.

**Lowest total cost.** This is the one in the first pass. In the Luxembourg group already cited in the lesson, Alejandro Bahnsen and colleagues criticised the habit of assuming that every missed fraud costs the same, for instance a hundred times a review. They proposed using the amount of the transaction itself, because losses run from a few euros to thousands [@bahnsen2013, p. 2]. Sebastiaan Höppner and colleagues reached the equivalent rule for transfers: act when the chance of fraud exceeds the cost of acting divided by the amount [@hoppner2020, p. 5].

**A ceiling on one of the errors.** Fix how many honest people you accept to stop, and catch as much fraud as possible within that. This is the Neyman and Pearson criterion, which Foster Provost and Tom Fawcett use as an example: three models, three ceilings, and a different winner under each [@provost2001, p. 3].

**Fixed capacity.** Fix how many cases the team can look at. David Hand and colleagues, studying cards, defined two measures side by side: one minimises the company's total cost; the other minimises fraud, given the maximum number of investigations it can afford [@hand2008].

| Criterion | What is fixed | What it forgets when used alone |
|---|---|---|
| Lowest cost | The price of each error | Whether there are people to carry out the plan |
| Ceiling | Honest people stopped | What the fraud that gets through costs |
| Capacity | The team's hours | Whether the team is the right size |

The three meet when the numbers match. A ceiling is equivalent to a price, and so is a capacity. The difference lies in who can answer. A board freezes at "what does stopping an honest person cost?" and answers "how many a day will you accept?" straight away. Provost and Fawcett, in the book they wrote for business readers, note that a budget limit changes the operating point **and** may change which model wins. Their footnote example is a fixed workforce of fraud analysts [@provost2013, p. 213-214].

The payment-by-payment decision rule, the analysts' queue on an ordinary day and the fraudster's response are in [aula:bancocanais]. The question here is a different one: **how to defend the numbers in front of someone who is going to push them**.

The idea of offsetting one error against the other is older than the credit card. Vickers and Elkin attribute the net benefit formula, hits minus weighted false alarms, to Charles Peirce, a nineteenth-century logician [@vickers2006]. What changed was the size: today it runs eight million times a day, and a badly chosen weight is repeated eight million times.

## The optimal amount of fraud is not zero, and saying so takes care
In 1968 the economist Gary Becker opened an article on crime and punishment with two awkward questions: how many offences should be permitted, and how many offenders should go unpunished? The reasoning, as reconstructed in a law dissertation from the Federal University of Santa Catarina, in Brazil, adds the harm of crime to the cost of preventing it. The best policy is the one that minimises the sum, and some crime is left in it, because prevention uses up resources too [@cardoso2018, p. 109, 152]. It is Cauê's stacked bar, half a century earlier.

The same dissertation shows who disagrees. The retributive tradition replies that the law should do what is right, and that cost does not decide what is fair [@cardoso2018, p. 111]. Michel Foucault read Becker from another side. For him, the question was no longer "how to punish" and became what is tolerated [@cardoso2018, p. 115]. That is a good description of what a cut-off does.

A fraud model differs from Becker's in one point that weighs against the bank. In Becker, the cost of prevention falls on society, in police and courts. In Pix, Brazil's instant payment system, a good part of it falls on **one honest person picked by the model**, who never voted for the rule. That is why this lesson treats friction as harm, and not as an expense.

In the room, "I accept 100 frauds per million" sounds bad, and rightly so, if you stop there. Finish it: "I accept that they get through, and I have a route for refunds and support for those who lost money". The acceptance is about the statistic, never about the person.

## "Total cost" adds money from different pockets
The sheet adds 90 thousand of fraud to 135 thousand of friction. The sum assumes that both parts hurt in the same place. In Europe, they do not. The European Banking Authority and the European Central Bank gathered the fraud reports for 2024: in credit transfers, the people and businesses using the service bore about 85% of the losses. In cards, 38% [@ecb2025, p. 35].

In Brazil, a University of São Paulo dissertation on card fraud records the market's own view: fraud goes in as an operating cost and is passed on to consumers and to society [@oliveira2015]. If so, the loss "the bank absorbs" also comes back, in fees and in interest.

In the United Kingdom, since October 2024, the rule has been different. The regulator reports that, over the first 21 months, 89% of the money lost to scams within scope went back to victims [@psr2026]. The two figures measure different populations and different rules, so they cannot say who is better. They are good for one thing: **the same fraud of 900 may weigh 135 or 800 on a bank's books**, depending on the country's rule. What that does to the best cut-off appears in "Break it on purpose".

## What stays with the neighbouring lessons
- The design, the state and the latency of the path are in [aula:sdantifraude].
- What to do when the score does not arrive in time, with the Pix rules, is in [aula:fraudelinha].
- Why a good alert is wrong so often when the case is rare is in [aula:taxabase].
- Multiplying ranges of error belongs to [aula:ordemgrandeza]. Opening the conversation and dividing the time belong to [aula:abrircaso] and [aula:metodosd].

# imagine
## The detector gets both errors right and hides three things
**Where it works.** The right setting depends on the house. A restaurant kitchen and a paper warehouse call for different sensitivities, with the same device.

**Where it misleads.** The people who hear the false alarm are the same family that would lose the house. They feel both errors and set the device well. In the bank, the person who chooses the cut-off is neither the one stuck at the supermarket till nor the one who loses her savings.

**What it hides.**

- **The removed battery is invisible to whoever makes the detector.** The customer who stopped using that bank's Pix does not appear in any fraud report either.
- **The detector rings by itself.** The bank's alert calls a person, and people run out. A thousand alarms a day do not ring louder: they go unanswered.
- **Smoke does not learn.** Fraudsters test the cut-off and change the amount.

# preveja
## "Catches 90%" anchors the conversation to the wrong number
Before looking at the sum, try to say how many honest people each cut-off holds **per extra fraud**. The sheet gives totals, and the eye compares totals. The decision lives in the difference between one cut-off and its neighbour.

| From one cut-off to the next | Extra frauds | Extra honest people | Honest people per fraud |
|---|---|---|---|
| none → 0.9 | 250 | 800 | 3.2 |
| 0.9 → 0.7 | 150 | 8,200 | 54.7 |
| 0.7 → 0.5 | 50 | 31,000 | 620 |

The first 250 frauds come cheap. The next 150 cost seventeen times as much, each. The last 50 cost 620 people stopped per scam avoided. The average for the 0.5 cut-off, 89 people per fraud, hides that the last slice is seven times worse than that.

```svg alt="Bars of honest people held per extra fraud: 3.2 from nothing to cut-off 0.9; 54.7 from 0.9 to 0.7; 620 from 0.7 to 0.5" legenda="Each bar is one step towards a stricter cut-off. The last slice of fraud costs almost two hundred times more than the first."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">honest people held per extra fraud</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#a9b7c6">none → 0.9</text><rect x="14" y="68" width="4" height="24" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="28" y="86" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">3.2</text><text x="14" y="122" font-size="15" text-anchor="start" fill="#a9b7c6">0.9 → 0.7</text><rect x="14" y="130" width="26" height="24" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="50.4677" y="148" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">54.7</text><text x="14" y="184" font-size="15" text-anchor="start" fill="#a9b7c6">0.7 → 0.5</text><rect x="14" y="192" width="300" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="324" y="210" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">620</text></svg>
```

Another discipline uses this table every day. Public health compares treatments by the cost of each **extra** result, and not by the average cost. Out loud, the interview version is short: "0.5 catches 50 more frauds than 0.7, and each one stops 620 honest people". Those who hear that rarely ask again about the 90%.

## The cut-off already says what you think stopping someone costs
Andrew Vickers and Elena Elkin, in medicine, turned the cost question round. Instead of asking a doctor for the price of each error, they asked at what risk she would treat. If she hesitates at 10%, she is saying that failing to treat someone who needs it is nine times worse than treating for nothing [@vickers2006]. The threshold **is** the opinion about the errors, written another way.

Do the same with the cut-offs. Whoever defends 0.5 is saying, without noticing, that stopping an honest person costs less than 1.45. Whoever defends 0.9 says it costs more than 16.46. In a divided room, this changes the tone. Instead of "you are soft on fraud", the sentence becomes: "by your cut-off, stopping someone for two hours is worth less than a coffee. Is that right?".

The law has done this sum for centuries, without a calculator. William Blackstone wrote that it is better for ten guilty people to escape than for one innocent to suffer. The legal scholar Alexander Volokh collected the versions of the saying and found all sorts: one, five, a hundred, and a thousand guilty per innocent, the last in Maimonides, for the death penalty [@volokh1997]. The article is playful and the finding is serious: careful people have never agreed on the number. A fraud cut-off picks an $n$ every day. At 0.5, the last slice accepts 620 honest people per culprit, the Blackstone ratio turned inside out. The comparison has a limit: holding a Pix for minutes is far less than imprisoning someone. It serves as a reminder that the number is a choice, and that it needs an owner.

## "Only 0.9% of honest payments" stops almost a quarter of people in a month
Nine thousand in a million is 0.9%. It looks small. Predict: how many months does a person who makes 30 Pix a month go without being stopped?

```python rodar
for held in (40_000, 9_000, 800):
    r = held / 1_000_000
    month = 1 - (1 - r) ** 30
    year = 1 - (1 - r) ** 360
    print(f"{held:>6} per million: {month:5.1%} a month, {year:5.1%} a year, {360 * r:.1f} times")
```

With the 0.7 cut-off, 23.8% of these people are stopped at least once **in the month**, and 96% in the year. The number per transaction hides the number per person. The sum assumes that each Pix is a separate draw, and there it errs in a known direction: the model does not draw lots, it looks at habits. Someone stopped once tends to be stopped again. Most people will be bothered less than the table says, and a minority far more.

Always ask for both denominators. "0.9% of payments" is true for the risk team. "One in four customers a month" is what customer service will hear.

## Predict how many people the cheap cut-off needs
A last prediction, and the most important. Banco Pitanga assesses 8 million Pix a day, as in the lesson [aula:sdantifraude]. The 0.7 cut-off holds payments for **review**. If each analyst checks 72 cases a day, how many analysts is that? Write down a guess before you go on.

# rodar
## The 225-thousand cut-off needs a thousand people
Cauê's sheet gives cost per million Pix and never says how many millions. The program multiplies. The 72 cases per person are five minutes each, over six working hours. The last column assumes a step before the analyst: the customer confirms on her own device. There, 95% of honest people release themselves, and 40% of the frauds get through as well, because the deceived victim confirms. All these numbers are made up.

```python rodar
import math

PER_DAY = 8_000_000
PER_PERSON = 72
ALERTS = {"0.5": (450, 40_000), "0.7": (400, 9_000), "0.9": (250, 800)}

print("cut    held a day  people  with confirmation")
for cut, (fraud, honest) in ALERTS.items():
    day = PER_DAY / 1_000_000
    total = day * (fraud + honest)
    # 95% of honest people confirm by themselves
    # 40% of the frauds also get through confirmation
    left = day * (0.60 * fraud + 0.05 * honest)
    print(
        f"{cut}   {total:>10,.0f}"
        f"  {math.ceil(total / PER_PERSON):>7,}"
        f"  {math.ceil(left / PER_PERSON):>7,}"
    )
```

That is 75,200 held a day and **1,045 analysts**. Almost no bank could carry out the best cut-off of the first pass. Even 0.9 asks for 117.

```svg alt="Analysts per cut-off: with everything reviewed, 4,495, 1,045 and 117; with confirmation first, 253, 77 and 22" legenda="Red: every held Pix goes to a person. Green: the customer confirms on her device first. The scale is the same."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">analysts needed a day</text><text x="14" y="74" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">0.5</text><rect x="56" y="44" width="270" height="22" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="334" y="61" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">4,495</text><rect x="56" y="72" width="15" height="22" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="79.1969" y="89" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">253</text><text x="14" y="142" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">0.7</text><rect x="56" y="112" width="63" height="22" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="126.77" y="129" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">1,045</text><rect x="56" y="140" width="5" height="22" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="68.6251" y="157" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">77</text><text x="14" y="210" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">0.9</text><rect x="56" y="180" width="7" height="22" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="71.0278" y="197" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">117</text><rect x="56" y="208" width="4" height="22" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="68" y="225" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">22</text><rect x="14" y="256" width="20" height="14" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="42" y="269" font-size="15" text-anchor="start" fill="#fb8b8b">all to review</text><rect x="200" y="256" width="20" height="14" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="228" y="269" font-size="15" text-anchor="start" fill="#34d399">with confirmation</text></svg>
```

Look at what happened to the argument. In money, it may work: 72 cases at 15 each make 1,080 per person per day, which pays a salary with room to spare. In people, it does not: nobody hires and trains a thousand people for a rule that will be reviewed next month. Cost says whether it is worth it. Capacity says whether it is possible. **Both sums need to appear on the same sheet.**

Automatic confirmation changes the order of magnitude: 77 people instead of 1,045. It has a price, and the price is not in the column. Since 40% of the frauds held also confirm themselves, 260 frauds get through, and not 100. That is 234 thousand of loss, plus 18 thousand of confirmations at 2 each, plus 7 thousand of reviews.

| Plan | Cost per million Pix | People |
|---|---|---|
| 0.7, everything reviewed | 225 thousand | 1,045 |
| 0.9, everything reviewed | 237 thousand | 117 |
| 0.7, confirmation and then review | 259 thousand | 77 |
| 0.9, confirmation and then review | 317 thousand | 22 |

Read the table from the bottom up, looking for the first row your team **cannot** carry out. With 200 people, the best possible plan is 0.9 with review. With 80, it is 0.7 with confirmation. With 40, it is the last one. The question "which cut-off is best?" has no answer without the right-hand column.

The table also says what hiring is worth. From 22 to 77 people, the bill falls by 58 thousand per million Pix, or 464 thousand a day: more than 8 thousand per person per day. From 117 to 1,045, it falls by 12 thousand per million, or 96 thousand a day: about 100 per person per day, which pays nobody's salary. The first reinforcement pays for itself many times over, and the last never does.

The effect of the team also shows outside the made-up case. A simulator of Pix built by researchers in Manaus, calibrated with the Central Bank's open data, halved the review team and left everything else alone. The alerts that expired with nobody looking went from 2% to 77%. The advantage of a fixed rule over another that watched the length of the queue disappeared [@pixsim2026, p. 14]. It is a simulation, not peer reviewed, and the review times are the authors' assumption. The direction is what matters: the best rule **depends** on the team.

## Each cut-off wins within a price band
Now for Ingrid's question, "would I trust that?". Instead of recalculating for every friction she comes up with, work out once and for all where each cut-off wins.

```python rodar
CUTS = {"0.5": (450, 40_000), "0.7": (400, 9_000), "0.9": (250, 800), "none": (0, 0)}


def cost(cut, friction, frauds=500, loss=900):
    caught, honest = CUTS[cut]
    missed = frauds * (1 - caught / 500)
    return missed * loss + honest * friction


def best(**k):
    return min(CUTS, key=lambda c: cost(c, **k))


def turning_points(limit=400, step=0.01, **k):
    before, out = None, []
    for i in range(int(limit / step) + 1):
        now = best(friction=i * step, **k)
        if now != before:
            out.append((round(i * step, 2), now))
            before = now
    return out


for price, cut in turning_points():
    print(f"from {price:>6.2f} per honest person: {cut}")
print()
for frauds in (1000, 500, 456, 455, 300, 56):
    print(frauds, "frauds per million:", best(friction=15, frauds=frauds))
```

The program moves in steps of 0.01, so it shows the first value after the tipping point. The first part is a complete map: up to 1.45, 0.5 wins; from there to 16.46, 0.7; up to 281.25, 0.9; above that, hold nobody. A defence with this map does not stall at any "what if friction is 30?".

```svg alt="Ruler of the cost per honest person held: cut-off 0.5 wins up to 1.45; 0.7 up to 16.46; 0.9 up to 281; then none. The sheet's 15 and the measured 20 sit on opposite sides of 16.46" legenda="Find your cost on the ruler and read the cut-off. The two blue triangles are close together and in different bands."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">who wins, by the cost of an honest hold</text><rect x="20" y="96" width="43" height="46" fill="#fb8b8b" stroke="#0f1419" stroke-width="3"/><text x="41.3246" y="125" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">0.5</text><rect x="63" y="96" width="97" height="46" fill="#facc15" stroke="#0f1419" stroke-width="3"/><text x="111.306" y="125" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">0.7</text><rect x="160" y="96" width="114" height="46" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="216.809" y="125" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">0.9</text><rect x="274" y="96" width="106" height="46" fill="#a9b7c6" stroke="#0f1419" stroke-width="3"/><text x="326.828" y="125" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">none</text><path d="M63 142v12" stroke="#e6edf3" stroke-width="2"/><text x="62.6491" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">1.45</text><path d="M160 142v12" stroke="#e6edf3" stroke-width="2"/><text x="159.962" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">16.46</text><path d="M274 142v12" stroke="#e6edf3" stroke-width="2"/><text x="273.656" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">281</text><path d="M156 96l-6 -14h12z" fill="#6aaeff"/><text x="152.242" y="74" font-size="15" text-anchor="end" fill="#6aaeff">sheet: 15</text><path d="M168 96l-6 -14h12z" fill="#6aaeff"/><text x="171.765" y="74" font-size="15" text-anchor="start" fill="#6aaeff">measured: 20</text><text x="200" y="200" font-size="15" text-anchor="middle" fill="#a9b7c6">cost per honest person held (multiplying scale)</text></svg>
```

The second part tends to surprise. Friction stays at 15, and the amount of fraud changes. With 456 per million, 0.7 wins. With 455, 0.9 does. **A 9% fall in fraud switches the cut-off**, although the model, the team and the friction have not changed.

The reason is that the numbers on the sheet enter the decision only through a ratio between them.

::: teorema Only one ratio decides
Let $f$ be the number of frauds per million, $L$ the loss per fraud and $c$ the cost of one honest person held. Cut-off $i$ catches a share $a_i$ of the frauds and holds $e_i$ honest people. The ranking of the cut-offs by cost depends on $c$, $L$ and $f$ only through
$$ k = \frac{c}{f L} . $$
:::

::: demonstracao
The cost of cut-off $i$ is $C_i = f(1-a_i)L + e_i c$. Since $fL > 0$, dividing all the costs by $fL$ does not change which is larger. What is left is $C_i/(fL) = (1-a_i) + e_i k$, which depends on the three numbers only through $k$.
:::

Provost and Fawcett draw the same idea as lines of equal cost, whose slope combines price and rarity [@provost2001, p. 5]. The practical consequence is good: doubling friction, halving fraud and halving the average loss are **the same question**. Today $k$ is $15/(500 \times 900)$, one honest person for every 30 thousand of fraud per million. The tipping point between 0.7 and 0.9 is at $0.30/8200$. The slack is 9.8% for friction to rise, or 8.9% for fraud or loss to fall. Anyone who knows those two numbers by heart can answer any variation in her head.

## A gap of twelve thousand fits within chance, and you still have to choose
The other half of Ingrid's question is about luck. The sheet came from **one** million Pix. Another million would bring 480 frauds, or 525. The distance between 0.7 and 0.9 comes from 150 frauds against 8,200 honest people. The program draws both quantities again, 200 times, with three ways of sharing out the losses. The average is always 900.

```python rodar
import random


def draw(s, mean):
    # a Poisson count, approximated by a normal
    return max(0, round(s.gauss(mean, mean**0.5)))


def losses(s, n, tail):
    # amounts with mean 900; larger tail, more unequal
    mu = -tail * tail / 2
    return sum(900 * s.lognormvariate(mu, tail) for _ in range(n))


def contest(tail, months, rounds=200):
    s = random.Random(11)
    wins = 0
    for _ in range(rounds):
        extra = losses(s, draw(s, 150 * months), tail)
        friction = 15 * draw(s, 8200 * months)
        wins += extra > friction
    return wins / rounds


for name, tail in (("all equal to 900", 0.0), ("unequal", 1.0), ("very unequal", 1.8)):
    parts = [f"{contest(tail, m):.0%}" for m in (1, 6)]
    print(f"{name}: 0.7 wins in {parts[0]} (1 million), {parts[1]} (6 million)")
```

With losses all equal, 0.7 wins in 86% of the months drawn. With very unequal losses, in 56%, close to a coin toss. Why? Because the average of 900 now comes from a few huge cases, and in many months none of them falls among the 150. Six times more data helps a good deal in the first scenario and less in the third.

Unequal losses are the common case. In a public e-commerce data set with 20,663 frauds, the largest 1% held 10.6% of all the money defrauded [@cuervo2026, p. 2].

What do you do with 56%? The instinctive answer is "then we cannot conclude anything". Vickers and colleagues disagree, with an argument worth remembering. Someone has to take a bus to the station. One line gets there on time on 70% of days, the other on 67%, and the difference has no statistical significance. The person should take the 70% one, because standing on the pavement is not an option. When the decision is compulsory, choose the highest expected value. Uncertainty is there to decide **whether it is worth measuring more**, and not to postpone [@vickers2023, p. 3, 6].

Cauê's sentence becomes: "I choose 0.7, because it is today's best guess. The chance that I am wrong is high, so I keep the cut-off in a setting that can change within a day, and I book the review for 30 days from now". Choosing and doubting fit into the same sentence.

## Time is also a sum about people in a queue
The peak is 741 Pix a second, and the decision path takes 75 milliseconds in [aula:sdantifraude]. How many assessments are in progress at once? Little's law answers: arrival rate times time in the system. That is $741 \times 0.075 \approx 56$.

Suppose the service accepts 200 assessments at once. It fills up when each one starts to take $200/741 = 0.27$ seconds. If a dependency chokes and answers in 2 seconds, 1,482 places would be needed. The system stops, although nothing has "gone down".

This sum justifies the time limit without any talk of haste: it exists so that a slow neighbour does not take up every place. The law and its conditions are in [aula:little]. What to decide when the limit runs out is in [aula:fraudelinha].

## The same act has two prices on the sheet, and the panel will notice
At the 0.7 cut-off, holding costs 15. In the outage exercise, holding costs 2. It is one word for two acts. Fifteen is a phone call, a wait and people who leave. Two is a request to confirm on the screen.

If the act that costs 2 exists during the outage, why not use it every day? The sum tries: at 2 per honest person, the 0.7 cut-off would cost 90 + 18 = 108 thousand, less than half of the 225. What is missing is what confirmation lets through. Call $s$ the share of the held frauds that it really stops. The loss becomes $450 - 360s$, in thousands, and the plan ties with review when

$$ 450 - 360\,s + 18 = 225 \quad\Rightarrow\quad s = \frac{243}{360} = 67.5\% . $$

**If confirmation stops more than 67.5% of what review would stop, it wins in money.** Below that, review wins, when there are people to do it. Whoever finds this number in front of Ingrid has swapped the question "which cut-off?" for the question "which action?", which tends to be more fruitful. The answer varies with the scam: against someone who broke into the account, confirming on the old device separates well; against someone who persuaded the victim, almost not at all.

# linhas
## "500 frauds" already has the old cut-off inside it
Ask the sheet: who counted those 500? The bank sees for certain only the fraud that **got through** and became a complaint. The ones held were never completed. To reach the total, someone added those that got through to those that "would have been", or divided.

The division has a trap. Suppose the cut-off in use is 0.7 and 100 frauds per million get through. If it catches 80%, the total is $100/(1-0.80) = 500$. If it catches 75%, the total is 400, and the table of tipping points has already answered: below 456, the best cut-off is 0.9. **Five points of doubt about the reach switch the decision.** And the reach is exactly the part nobody can count, because it requires knowing how many of those held really were fraud. The limits of what can be known about people who were refused are proved in [aula:fraudelinha].

There is also the question of which complaint counts. In Pix in 2025, 0.030% of transactions were disputed and 0.0056% had the dispute accepted, with an average amount of 1,975 reais in the second group [@pixsim2026, p. 6]. That is 300 or 56 frauds per million, depending on the definition. Take both into Cauê's sum, with the loss of 1,975 and friction of 15:

| Definition | Frauds per million | $fL$ relative to the sheet | Cost at 0.7 | Cost at 0.9 | Winner |
|---|---|---|---|---|---|
| Disputed | 300 | 1.32 | 253 thousand | 308 thousand | 0.7 |
| Accepted | 56 | 0.25 | 157 thousand | 67 thousand | 0.9 |

The cut-offs are still fictional, and so is the bank. What the table shows is that **the definition of fraud chooses the cut-off before the model does**. The disputed count includes regret and mistakes. The accepted count leaves out those who could not prove it and those who never complained. Neither is "the fraud rate". Say which one you used.

## The base rate changes by country, by means of payment and by month
Cauê uses 0.05%. Is that a lot? It depends on who you compare with, and the sources measure different things.

| Where | Fraud as a share of the number of transactions | Source |
|---|---|---|
| Cards issued in Europe, 2024 | 0.015% | [@ecb2025, p. 12] |
| Credit transfers in Europe, second half of 2024 | 0.003% | [@ecb2025, p. 11] |
| Pix disputed, 2025 | 0.030% | [@pixsim2026, p. 6] |
| Pix with an accepted dispute, 2025 | 0.0056% | [@pixsim2026, p. 6] |
| Banco Pitanga | 0.05% | made up |

The case exaggerates fraud, from three times relative to European cards to nine times relative to accepted Pix disputes. A good candidate says so before being asked.

The rate moves too. In European instant transfers, the number of operations grew by 98% in three years and the number of frauds by 175% [@ecb2025, p. 13]. Fraud per operation went up, even though the value defrauded grew less than the total value. Someone who follows only the rate in money would see an improvement; someone who follows the rate in number would see a decline. Both are right.

The interview lesson: when you quote a base rate, say **of what** (number or value), **over what period** and **counted by whom**. Three short facts separate those who read from those who heard about it.

## "Average loss of 900" is almost never anybody's loss
The average is for multiplying by the total. It fails when you use it to describe a case, or to predict a month. The simulation showed the second effect. The first has a consequence for the cut-off: if 1% of the frauds take 10% of the money, catching **those** is worth ten times as much as catching any others.

Milton Cuervo Ramírez and colleagues, from the University of Antioquia, in Colombia, measured how much this changes. On 84 thousand public transactions, they compared a fixed cut-off of 0.5 with the rule that looks at the amount, assuming 10 dollars per review. The fixed cut-off caught 37% of the frauds and 23% of the money. The rule by amount caught 56% of the frauds and 78% of the money, and total cost fell by half [@cuervo2026, p. 6-7]. The fixed cut-off found the frauds that looked like one another. The money was in others.

Keep the price of that win for "Break it on purpose": the rule by amount also stopped 7.9% of honest purchases.

## The 15 of friction is built out loud
"What does holding an honest person cost?" usually gets a "we do not have that figure". You can do better. Build the number in parts, with a range for each, and say which part dominates. The values below are made up.

| Part | Sum | Range |
|---|---|---|
| Handling | 5 minutes of an analyst | 3 to 6 |
| The customer's call | 1 in 4 calls, at 8 each | 1 to 3 |
| Lost payment | margin on what was not done | 0 to 1 |
| Leaving | 1 in 200 leaves, and was worth 1,500 | 2 to 20 |
| **Total** | | **6 to 30** |

The sum gives a range that contains the tipping point of 16.46. Leaving dominates: on its own it holds more uncertainty than the other three together. So the research question already has a name: **what share of those held for nothing stop using the account?**

Research knows little about this. Florian Wallny noted that studies of fraud cost did not count the wrong decline, reported that many cardholders use the card less afterwards and proposed a method to include it [@wallny2022]. We read the abstract, which does not give the size of the drop. In the searches for this lesson, we did not find a study that measures this departure by comparing similar people, held and not held. The round numbers in circulation usually come from opinion polls run by companies that sell the remedy.

When the number does not exist, there is an honest way out: **work backwards**. Mark Stewart and John Mueller did this with full-body scanners in United States airports. Nobody knows the chance of an attack. They worked out the minimum chance that would make the scanners pay: on average, more than one attack every two years, originating from airports in the country. The question then becomes "do you believe that?" [@stewart2011]. Cauê's version: "I do not know the friction. I know that, for me to be wrong, it would have to exceed 16.46. With handling and calls near 7, that needs one in every 160 people held for nothing to leave. Do you believe that?".

## To choose, the average friction is what counts, and the average lives higher up
Cauê has a range of 6 to 30 and a guess of 15. Which value does he put into the sum? The answer seems plain and has a catch.

The cost of each cut-off is a straight line in $c$. When the sum is a straight line, the expected cost depends **only on the average** of $c$, and not on the whole range. The width of the range says what measuring is worth. The average does the choosing.

The catch is that cost ranges are usually lopsided. Almost everyone costs little, and a few cost a great deal. Assume a distribution of that kind, the lognormal, with 90% of the chance between 6 and 30. The middle value is 13.4, and the average 15.1. The 0.7 cut-off wins by a little. Now change only the top end, from 30 to 40. The middle value goes to 15.5, and the average to **18.3**. The decision has flipped, and what changed was the opinion about the rare, expensive cases.

In a meeting, people discuss the typical case: "holding someone costs about 15". The decision depends on the bad case: the long-standing customer who left, the electricity bill that went overdue, the lawsuit. Ask for both. "What does it usually cost?" and "what did this month's worst one cost?". The second answer pulls the average, and it is the one nobody brings.

## "Catches 400 and holds 9 thousand" is a measurement, with measurement error
Lines 3 to 5 look like properties of the model. They are counts in a sample of the past. Minh-Triet Le and Phuong-Binh Vo examined what happens with very strict cut-offs. In a public data set, setting "at most 0.1% wrong declines" left **57** honest transactions above the cut-off. The whole cut-off depended on 57 cases. When they repeated the choice by drawing other days, the real rate could reach almost twice what was promised, with nothing strange having happened [@le2026, p. 2-3].

There is one more reason, and it is often forgotten. Scores on the same day resemble one another: a promotion, an outage, a new scam. So sixty thousand transactions from one day are not worth sixty thousand independent observations. In the study, the cut-off varied twice as much as the independence sum predicted [@le2026, p. 3].

Apply this to the sheet. The 0.9 cut-off holds 800 honest people per million. That is a very high part of the scores, where there are few people. If the real rate is double, that is 1,600, and its cost rises to 249 thousand. The 0.7 cut-off then wins comfortably. Be more suspicious of the cut-off that holds few: it is the one with the least data behind it.

## Where an improvement pays most
"Would you invest in a better model?" The sheet answers, if you work out what one unit of each thing is worth. Starting from the 0.7 cut-off, per million Pix:

| Improvement | Sum | Worth |
|---|---|---|
| 1 more point of reach | 5 frauds × 900 | 4.5 thousand |
| 10% fewer honest people held | 900 people × 15 | 13.5 thousand |
| Friction from 15 to 14 | 9,000 × 1 | 9 thousand |
| 1 more point of payments assessed | 0.8 × 5 frauds × 900, minus 90 honest people × 15 | 2.3 thousand |

Cutting needless holds by 10% is worth three points of reach. Cutting friction by one unit, with a better message on the screen, is worth two. The team that looks after the wording on the screen may bring in more than the modelling team, and is rarely in the meeting. At 8 million Pix a day, each thousand in the table is 8 thousand a day.

The sums are local: they hold for small steps, near today's point. Say so, and say that the middle column is the one that changes when the numbers of the case change.

## Seven numbers, and only three deserve your minutes
An interview leaves about five minutes for sums. Spending them on the wrong number is common, because some numbers are pleasant to calculate. Test each one: if it is 30% off on the bad side, does the choice between 0.7 and 0.9 change?

| Number on the sheet | A 30% error | Does the choice change? |
|---|---|---|
| Volume per day | 5.6 or 10.4 million | No: both cut-offs grow together |
| Peak of 741 a second | 963 | No: 72 assessments at once instead of 56 |
| Cases per analyst | 50 a day | Not the cheapest cut-off; it changes which one fits |
| Frauds per million | 350 | **Yes** |
| Average loss | 630 | **Yes** |
| Friction | 19.50 | **Yes** |
| Model time | 52 ms instead of 40 | No |

The peak, which everyone calculates with care, sizes machines and does not touch the risk decision. The three rows that change everything are the three that enter $k$. Do the peak in one sentence, "about 700 a second", and keep the time for them.

The table is a habit that works for any case: **sort the numbers by the decision they change, and not by the work they take**. Doing this out loud shows better judgement than a third decimal place.

## Decline alone, call someone or let it through
The sheet knows only two actions, hold and approve. Many systems use three: a very high score declines by itself, a high score calls a person, the rest goes through. The study by Le and Vo measured this trade. With 30 reviews a day, the automatic decline saved 54% of the reviews. In exchange, there were wrong declines that nobody checked. The arrangement was cheaper only while a wrong decline cost less than **9.3 reviews** [@le2026, p. 2].

Translate that to Pitanga. If a review costs 5, the automatic decline pays only when declining an honest person, with no appeal, costs less than about 46. Losing a customer worth 1,500 once in every 30 already costs 50. The figure of 9.3 belongs to that data set and that model. What you take away is the question: "how many reviews is a wrong decline worth?".

In Pix, the third action also faces a barrier that has nothing to do with cost. The rules separate suspicion, which gives time to review, from well-founded suspicion, which requires rejection. Whether a score alone can found a refusal is discussed in [aula:fraudelinha].

## A cut-off between two others may never win
Cauê was asked to test a 0.6. The data: it catches 410 and holds 30 thousand. It lies between 0.5 and 0.7 on both numbers, looking like a sensible middle way. Is it worth discussing the price at which it would win?

::: teorema When the middle one gets its turn
Take three cut-offs in increasing order of strictness, with reaches $a_1 < a_2 < a_3$ and honest people held $e_1 < e_2 < e_3$. The second is the best of the three for some price of friction, without a tie, if and only if
$$ \frac{a_2 - a_1}{e_2 - e_1} > \frac{a_3 - a_2}{e_3 - e_2} . $$
:::

::: demonstracao
By the previous result, the relative cost of cut-off $i$ is $(1-a_i) + e_i k$, with $k > 0$. The second beats the first when $(a_2 - a_1) > k(e_2 - e_1)$, that is, $k$ smaller than the fraction on the left. It beats the third when $k(e_3 - e_2) > (a_3 - a_2)$, that is, $k$ larger than the fraction on the right. A $k$ that meets both exists exactly when the one on the right is smaller than the one on the left. Since the one on the right is positive, that $k$ is positive.
:::

From 0.7 to 0.6 you gain 2 points of reach for 21 thousand honest people. From 0.6 to 0.5, 8 points for 10 thousand. The second step yields more than the first, so the condition fails. **No price makes 0.6 win.** On a chart, it is the point that falls below the line joining its neighbours. Provost and Fawcett call the upper line the convex hull and conclude that only what lies on it can be optimal under some condition [@provost2001, p. 5-6].

In the room, this saves ten minutes: "0.6 wins in no scenario; let us compare those that can win". One caveat: the theorem uses the measured numbers. A point slightly below the line may be there by an accident of the sample.

## The number ages, and you can tell in how many days
The cut-off was chosen with 500 frauds per million and falls if they drop below 456. How long does the bank take to notice?

With 8 million Pix a day and the 0.7 cut-off, 800 frauds a day get through. A count like that wobbles, by pure chance, by about 28 up or down. A 9% fall is 72 fewer: more than two and a half times the wobble. In **one or two days** the signal already separates from the noise.

The volume answers quickly. The calendar does not. The complaint arrives days or weeks after the scam, and today's dashboard shows yesterday's fraud still incomplete. Whoever reads the fall of the last few days without correcting for the delay will switch the cut-off every week, always by mistake. [aula:bancocanais] explains how this maturing works.

So the review clause in the decision needs to say three things: the number watched, the minimum age of the data and who switches the cut-off. "Review every month" meets only the first half. A complete version: *fraud per million, counted at 30 days of age, below 460 for two weeks running; the risk manager switches to 0.9 within a day*.

## In an outage, the rule by amount comes out of a division
The exercise hands over the rule "hold the 15% with the highest amounts". Where would that 15% come from?

Without the score, every payment looks the same except for its amount. The chance of fraud becomes the base rate.

::: teorema The amount cut-off without a score
Suppose the chance of fraud $\pi$ is the same at every amount, and that holding costs $c$ and prevents the whole loss. Holding a payment of amount $v$ pays, on average, if and only if $v > c/\pi$.
:::

::: demonstracao
Approving costs $\pi v$ on average. Holding costs $c$. Holding is better when $c < \pi v$. Since $\pi > 0$, that is equivalent to $v > c/\pi$.
:::

With $c = 2$ and $\pi = 0.0005$, the cut-off is 4,000. The outage rule now fits into one line of code and one sentence: "approve up to 4 thousand, confirm above". If an attack multiplies fraud by five, the same reasoning asks for 800. That is why the written plan holds **two** amounts, one for an ordinary day and one for a day of attack, and the signal that swaps one for the other. The assumption of an equal chance at every amount is weak: there is usually more fraud among the high ones. With data, replace $\pi$ with the rate for each band.

Google's reliability book gives advice that fits: degraded mode should be simple, should trigger rarely and should be exercised on purpose, because the path that is never used is the one that does not work [@sre2016]. One division and two numbers meet the first part.

## What an outage costs is the difference, and not the total
What is it worth to avoid twenty minutes of downtime? The exercise sheet says 347 thousand, with the rule by amount. Many people would take that number to the board. It is inflated.

```python rodar
def sums(minutes, per_second, friction, rate=0.0005, loss=900):
    n = minutes * 60 * per_second
    everything = n * rate * loss
    return {
        "approve all": everything,
        "hold all": n * friction,
        "rule by amount": 0.2 * everything + 0.15 * n * friction,
        "ordinary day": n * 0.225,
    }


for minutes in (20, 120):
    c = sums(minutes, 741, 2)
    print(minutes, "min:", {k: round(v / 1000) for k, v in c.items()})

for friction in (2, 2.67, 3, 15):
    c = sums(20, 741, friction)
    c.pop("ordinary day")
    print("friction", friction, "->", min(c, key=c.get))

pace = 8_000_000 / 86_400
for name, target in (("99.9%", 0.001), ("99.99%", 0.0001)):
    down = 30 * 24 * 60 * target
    c = sums(down, pace, 2)
    more = c["rule by amount"] - c["ordinary day"]
    print(f"{name}: {down:.1f} min a month, {more / 1000:.1f} thousand more")
```

In twenty minutes of an ordinary day, with the 0.7 cut-off working, fraud and friction would already cost 200 thousand. The outage added 147. **The cost of a failure is what it adds to a normal day.**

```svg alt="Twenty minutes at the peak: an ordinary day would already cost 200; an outage with the rule by amount, 347; an outage approving everything, 400" legenda="The blue part would exist with no outage at all. The red part is what the outage cost."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">20 minutes at the peak, in thousands</text><text x="14" y="58" font-size="15" text-anchor="start" fill="#a9b7c6">ordinary day</text><rect x="14" y="66" width="125" height="24" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="147" y="84" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">200</text><text x="14" y="120" font-size="15" text-anchor="start" fill="#a9b7c6">outage, rule by amount</text><rect x="14" y="128" width="125" height="24" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="139" y="128" width="92" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="184.938" y="146" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">+147</text><text x="238.875" y="146" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">347</text><text x="14" y="182" font-size="15" text-anchor="start" fill="#a9b7c6">outage, approve all</text><rect x="14" y="190" width="125" height="24" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="139" y="190" width="125" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="201.5" y="208" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">+200</text><text x="272" y="208" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">400</text><rect x="14" y="236" width="20" height="14" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="42" y="249" font-size="15" text-anchor="start" fill="#6aaeff">would exist anyway</text><rect x="200" y="236" width="20" height="14" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="228" y="249" font-size="15" text-anchor="start" fill="#fb8b8b">added by the outage</text></svg>
```

The other lines answer three questions from a panel:

- **"What if it lasts two hours?"** The three values grow together, and the ranking does not change. The rule is still the best. What changes with time is the queue: 133 thousand confirmations in twenty minutes fit into an automatic system. No human team could cope.
- **"What if holding costs 15, as on an ordinary day?"** Approving everything wins from 2.40 onwards. The rule only makes sense with the cheap confirmation ready **before** the outage.
- **"Is one more nine worth paying for?"** At average volume, going from 99.9% to 99.99% availability avoids about 36 thousand a month. If the second region costs 90 thousand, the fraud bill does not pay for it alone. There may be other reasons, such as regulation and trust. Say what they are, instead of inflating the number.

The last answer has a serious limit. It uses the ordinary fraud rate, and the outage may coincide with an attack. [aula:fraudelinha] shows how delay and fraud come to move together.

# quebre
## The bank that did not count how many transactions reached the monitor
In June 2016, Metro Bank, in the United Kingdom, switched on an automated system to watch for transactions suspected of money laundering. The target is different from ours, and the defect applies to any fraud system. The story is in the regulator's public decision of November 2024.

The data left an intermediate database and entered the monitor in batches. When someone opened an account and made a transaction on the same day, the account record carried a "day plus one" stamp, and the load looked for "day minus one". The record did not go. Without the record, the monitor rejected the transaction, and the following ones as well [@metro2024, p. 14-15].

The defect lasted almost three years. It affected about 166 thousand accounts. Together with other data problems, more than 60 million transactions, adding up to 51 billion pounds, went unmonitored until December 2020: around 6% of the total [@metro2024, p. 2-3]. The fine was 16.7 million.

```svg alt="From the source system, 94 in every 100 transactions reach the monitor and the dashboard, which shows all normal; 6 in every 100 go unmonitored; the daily count that would reveal them began only in December 2020" legenda="On the left, the path the dashboard could see. On the right, what was missing, and the count that would have shown it."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="20" y="14" width="150" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="95" y="45" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">source system</text><path d="M95 66V111" stroke="#a9b7c6" stroke-width="2.5"/><path d="M95 120l-7 -12h14z" fill="#a9b7c6"/><rect x="20" y="120" width="150" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="95" y="143" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">the monitor</text><text x="95" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">94 in every 100</text><path d="M170 40H290V111" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M290 120l-7 -12h14z" fill="#fb8b8b"/><rect x="210" y="120" width="170" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="295" y="143" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">not monitored</text><text x="295" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">6 in every 100</text><path d="M95 176V217" stroke="#a9b7c6" stroke-width="2.5"/><path d="M95 226l-7 -12h14z" fill="#a9b7c6"/><rect x="20" y="226" width="150" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="95" y="247" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">alerts dashboard</text><text x="95" y="267" font-size="15" text-anchor="middle" fill="#a9b7c6">all normal</text><rect x="210" y="226" width="170" height="52" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="295" y="247" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">daily count</text><text x="295" y="267" font-size="15" text-anchor="middle" fill="#a9b7c6">only in Dec 2020</text><path d="M295 176V217" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M95 66V120V176V226"/></circle></svg>
```

Three details matter to anyone who defends numbers.

**The monitor's dashboard showed nothing wrong.** It counted alerts, and alerts kept coming out. What was missing was a sum between two systems: how many left there, how many arrived here. The daily count file only began on 17 December 2020 [@metro2024, p. 4].

**The rejected ones went into a folder.** The reason for each rejection was on record. Nobody was in charge of reading it [@metro2024, p. 22].

**More junior people gave warning.** In 2017 and 2018, staff investigated and tried to take the matter upwards. In January 2018 a committee decided to review the subject, and the decision was removed from the final minutes [@metro2024, p. 5].

Now go back to the sheet. "The 0.7 cut-off catches 80% of the frauds" means 80% **of those that were assessed**. If 6% of payments never reach the model, and fraud among them is the usual rate, the real reach is $0.80 \times 0.94 = 75\%$. You have already seen what five points do. If the ones that escape are accounts opened the same day, as in the case, fraud among them tends to be **higher**. That last sentence is this lesson's inference, and the regulator's decision does not state it.

The defence fits into one line of the design: *payments authorised minus payments assessed, every hour, with an alarm and an owner*.

## The lowest cost for too many people
The University of Antioquia study won in money in all six scenarios it tested. Read the other column. At 10 dollars per review, the rule by amount produced 8,081 alerts in 84,233 transactions, against 1,428 for the fixed cut-off. It stopped 7.91% of legitimate purchases, against 0.40% [@cuervo2026, p. 6-7]. In the data used for tuning, it was 5.78%. The article itself warns that an institution with few people to review could not adopt the result without including that limit.

The defect is not in the mathematics. It is in the cost matrix, which charges 10 per alert, whether it is the first or the eight thousandth. In real life, alert number 8,081 waits behind the others, and its cost grows. A sum with a fixed price always recommends more work than the team has, as long as each unit looks cheap.

The opposite problem is published too. At Universidade Nove de Julho, in São Paulo, Roger Leonardis compared techniques on a European card data set with a cost function that counted only the value of missed frauds. Administrative costs were left out for being about a hundred times smaller [@leonardis2023, p. 31]. The champion on that cost came **twelfth** on a measure that considers both errors [@leonardis2023, p. 62-63]. A hundred times smaller per case is not a hundred times smaller in total, when the cases are a thousand times more numerous. It is the pretty metric of the first pass, in different clothes.

## "We saved half" compared with what?
The 0.7 cut-off costs 225 thousand. Approving everything would cost 450. "We cut the cost of fraud by 50%" is true. Compared with 0.9, which was already there, the saving is **5%**. That is also true.

The choice of starting point manufactures the number. Höppner's group proposes a fixed yardstick: compare with the better of the two policies that use no intelligence at all, approve everything or hold everything [@hoppner2020, p. 6-7]. It prevents the trick of picking a weak opponent. The Antioquia study shows both: the rule by amount saved 60% against approving everything and 50% against the fixed cut-off [@cuervo2026, p. 6].

For a panel, the fair opponent is usually another one: **what already exists, with a cheap improvement**. A new cut-off that beats "nothing" by 50% and the current cut-off by 5% is a 5% project. Whoever says so first earns credit for the rest of the conversation. Whoever lets the panel find out will be checked on every line.

## The test with 22 frauds
An article from December 2026, by authors in South Korea and Vietnam and not yet peer reviewed, asks what almost every model comparison leaves out: how much fraud fits into a fixed review budget. Reviewing 1% of the transactions in a public data set, one detector found 78% of the frauds, and 6% of the alerts were fraud. Reviewing 0.1%, it found 68%, and more than half of the alerts were fraud [@nguyen2026, p. 11].

It is the right table to take to a panel, because its axis is capacity. Now read the small print, which the authors publish honestly: the test period had **22 frauds** [@nguyen2026, p. 10]. Finding 16 or 18 moves the reach from 73% to 82%. At this size, the difference between two models is almost always the luck of a handful of cases.

Before comparing percentages, ask for the number underneath. That holds for an article, for a supplier and for your own slide.

## Who pays changes the cut-off, without anyone lying
Redo the sum supposing the bank carries only part of the loss. It is a simplification: a bank also loses its name, customers and lawsuits.

| Who carries the fraud | Weight on the bank's books | Best cut-off for the books | Best cut-off adding everyone |
|---|---|---|---|
| The bank refunds everything | 900 | 0.7 | 0.7 |
| The bank refunds 89% | 801 | 0.9 | 0.7 |
| The bank refunds 15% | 135 | 0.9 | 0.7 |

The tipping point is a loss of 820 per fraud. Below that, with the same friction, the bank's spreadsheet asks for less strictness than society's spreadsheet. Nobody needs to act in bad faith. Each person optimises the part that reaches their budget.

The distortion works both ways. If the whole loss weighs on the bank and friction shows up only in customers' mood, the spreadsheet asks for too much strictness, and Josué pays, at the supermarket till. A rule that forces refunds corrects one side and may worsen the other. The effects measured in the United Kingdom are in [aula:bancocanais].

In front of a panel, the sentence is: "this sum adds the bank's losses and the customers'. If I count only the bank's books, the answer changes to 0.9. I defend the first, and I want the board to sign knowing both". Whoever hides the second spreadsheet will be asked about it.

## The same price falls on different people
Fifteen is an average. For someone with another card in her pocket, being held for half an hour costs a sigh. For someone at the pharmacy with a single means of payment, it costs the medicine. The sum adds the two and divides.

The draw in the prediction showed the second problem: holds are concentrated. Three holds a year on average may be zero for many people and twenty for someone who receives from many payers, changes devices and has a new account. The lowest sum of costs accepts this gladly, because a sum cannot count people.

Two lines repair part of the problem, and both are constraints rather than prices. A **ceiling per person**: anyone released twice in a month is not held again for the same reason without somebody looking. And an **exit target**: the time until the person knows what happened and how to solve it. Both cost money, which the sheet must show. The sum by group is in [aula:fraudelinha], and its arithmetic limits are in [aula:taxabase].

## When the sum should not decide
Lowest cost is the right tool when both errors can be undone, when the prices belong to whoever decides and when nobody is entitled to a minimum treatment. In other cases, it informs and something else decides.

- **If the rules require it.** A maximum time, a duty to reject, a right to an explanation: these are limits of the design, and not terms of the sum.
- **If one side has no voice.** A loss that always falls on the same people calls for a ceiling.
- **If the tipping point is inside the range and changing is expensive.** Choose the option that is least hard to undo, even if it is not the cheapest on paper.
- **If there is no reliable number at all.** An invented value with two decimal places does more harm than "we do not know; the tipping point is this".

# agora
## Ninety seconds to defend the sum
The whole script fits into six sentences. The order matters: action, numbers, tipping point, people, pocket, outage. It is a proposal of this lesson, to adapt to your own voice.

::: exemplo Cauê, second attempt
"I assume a team of 80 people. I would hold from 0.7, with a confirmation on the device before calling anyone.

In a million Pix, this lets about 260 frauds through and bothers 9 thousand honest people, most of them only for as long as it takes to confirm. It comes to about 259 thousand in total.

There is a cheaper plan, at 225 thousand, which needs more than a thousand analysts. This one needs 77.

Against 0.9 with the same confirmation, the choice only falls if each honest person costs more than 9.90. Today I estimate 2.75. The number I know least well is another one: how many frauds get through the confirmation. That is the first I would measure.

I added the bank's loss and the customer's. If only the bank's counts, the cut-off may go up.

If the assessment goes down, we approve up to 4 thousand and confirm above that. The risk team signed that amount, beforehand."
:::

Check the new tipping point. With confirmation, 0.7 lets through 90 fewer frauds than 0.9, or 81 thousand, and stops 8,200 more honest people: $81{,}000/8{,}200 = 9.88$. Each honest person costs 2 for the confirmation, plus 15 for the 5% who go to review: 2.75. The margin, which was 10% in the plan with review, is now more than threefold. **Changing the action made the decision firmer**, and not only more feasible.

Is it worth admitting so much doubt? Anne Marthe van der Bles and colleagues tested, in five experiments with 5,780 people, what happens when a number comes with its uncertainty. Trust in the number and in whoever gave it fell a little. The drop appeared mostly when the uncertainty came in words rather than numbers [@vanderbles2020]. These were news items read by the public, and not interviews. With that distance in mind, the advice is: say "between 6 and 30", and avoid "more or less 15".

## The sheet to have ready

| Question | How to answer | In the case |
|---|---|---|
| How many a day? | volume × share held | 75,200 |
| Who looks? | held ÷ cases per person | 1,045, or 77 with confirmation |
| What does it cost? | loss that gets through + friction | 225 thousand per million |
| When does it change? | difference of one ÷ difference of the other | friction 16.46; fraud 456 |
| Where did it come from? | counted, sample, estimated, agreed | fraud counted; friction estimated |
| Who pays? | the pocket of each part | bank, victim, person held |
| How often per person? | share × payments a year | 3.2 |
| What if it goes down? | $c/\pi$ and the difference from an ordinary day | 4 thousand; 147 thousand in 20 min |

Eight rows. In a 45-minute conversation, you will say four. The others are there for when someone asks.

## Five pushes and how to answer each
- **"Your friction is wrong, it is 40."** "Then 0.9 wins, from 16.46 upwards. What have you seen that suggests 40?" Accept the number, give the consequence and ask for the origin.
- **"Fraud is a crime. You cannot put a price on it."** "The price already exists: any cut-off chooses one. I would rather have it written down. If there is a fraud you will not accept at any price, it becomes a fixed rule, outside the sum."
- **"The competitor catches 95%."** "Holding how many honest people, and 95% of what?" The two usual questions.
- **"You cannot conclude anything from this data."** "I can choose, and the doubt says how: reversible within a day and with a review booked."
- **"You have ten minutes less."** Cut origin and pocket. Keep action, tipping point and people.

## The same question at three heights
Ingrid asks: "what is your system's false positive rate?". Three correct answers:

1. "It is 0.9%." It answers what was asked.
2. "It is 0.9% of honest payments. Since fraud is rare, 96 of every hundred people held are honest." It links the rate to what the analyst sees.
3. "It is 0.9% per payment, or one in four customers a month, if they make 30 Pix. I accepted that because the looser cut-off lets 150 more frauds through per million. I would revise the trade if measured friction were higher, and I would set a ceiling per person, because the average hides who is always stopped." It states the trade, the condition and who is left out of the average.

The third takes twenty seconds longer. Its difference from the second lies less in knowing statistics and more in owning the choice: it has an "I accepted" and an "I would revise". This reading belongs to the lesson. What is known about how assessors score answers is in [aula:metodosd].

## Exercises

::: exercicio 1. The cut-off nobody asked for
The team measures a 0.8: it catches 340 frauds and holds 3 thousand honest people per million. Work out the cost with friction at 15 and at 20. In what range of friction does it win? What does that do to the argument between 0.7 and 0.9?
:::

::: solucao
160 frauds get through: 144 thousand. With friction at 15, add 45 thousand: **189 thousand**, less than 225 and 237. At 20, it is 204 thousand, less than 270 and 241.

Tipping points: against 0.7, 60 frauds for 6 thousand honest people, or $54{,}000/6{,}000 = 9$. Against 0.9, 90 frauds for 2.2 thousand honest people, or $81{,}000/2{,}200 = 36.8$. The 0.8 wins from 9 to 36.8, and the friction range ran from 6 to 30. It covers almost all of it.

The argument between 0.7 and 0.9 was hard because the two were at the ends. Before fighting over an uncertain number, ask for more points on the curve. Sometimes the doubt stops mattering.
:::

::: exercicio 2. Better than nothing
A supplier writes: "our system is 99.1% accurate". It is describing the 0.7 cut-off. Check the sum and find a system that is more "accurate" and does nothing.
:::

::: solucao
Correct decisions: 400 frauds caught and $999{,}500 - 9{,}000 = 990{,}500$ honest people released. That is 990,900 in a million, or 99.09%. It checks out.

A system that approves everything is right 999,500 times, or **99.95%**, and costs 450 thousand in fraud. Accuracy gives both errors the same weight. With one case in two thousand, it rewards whoever does nothing.
:::

::: exercicio 3. The team that exists
Pitanga has 40 analysts, with 72 cases a day each, and 8 million Pix a day. Without automatic confirmation, does any of the three cut-offs fit? With it, on the program's terms, which ones fit? What do you recommend?
:::

::: solucao
The team checks 2,880 cases a day, or 360 per million. The 0.9 already asks for 1,050 per million. **None fits.** With confirmation, 0.9 needs 22 people and 0.7 needs 77. Only 0.9 fits.

A defensible recommendation: 0.9 with confirmation now. The loss goes up, because 350 frauds get through and not 260: 90 more frauds, 81 thousand per million, 648 thousand a day. That is the case for hiring 37 people or improving the confirmation, with a number and a deadline. It is also defensible to use 0.7 only for the largest payments, if the data show that amount concentrates the loss.
:::

::: exercicio 4. Those who are caught also take work
The sheet does not charge for handling the frauds that are held. Charge the same $c$ for everyone held, honest or not. Write the new cost, show that the decision still depends only on $k = c/(fL)$ if $c/L$ is small, and find the new tipping point between 0.7 and 0.9.
:::

::: solucao
Cost: $C_i = f(1-a_i)L + (e_i + f a_i)c$. Dividing by $fL$: $(1-a_i) + e_i k + a_i\,c/L$. The last term depends on $c/L$, a second ratio. With $c/L = 15/900 = 0.017$, it changes the relative cost by less than 0.017, against differences in reach of 0.1 to 0.3. Small, and not zero.

Tipping point: $150 \times 900 = c\,(8{,}200 + 150)$, so $c = 135{,}000/8{,}350 = 16.17$. It was 16.46. The first version was simplified and good enough. It is good to know that you know this.
:::

::: exercicio 5. No score, and under attack
During the outage there are two bands of payment. Up to 1,000, the chance of fraud is 0.02%. Above, 0.3%. Confirming costs 2 and stops everything. What rule do you write? And if confirmation stops only half of the frauds?
:::

::: solucao
In the low band, the amount cut-off would be $2/0.0002 = 10{,}000$, outside the band: approve them all. In the high band, $2/0.003 = 667$, below 1,000: confirm them all. The rule is "confirm above 1,000".

If only half is stopped, the gain falls to $\pi v/2$ and the cut-off doubles: 20,000 and 1,333. Between 1,000 and 1,333, approve. The rule becomes "confirm above 1,333", which in practice gets rounded.
:::

::: exercicio 6. Qualifying: Cooperativa Três Rios
The credit union, which is fictional, processes 2 million payments a month. The **current** rule holds 6 thousand honest people. The **proposal** holds 1.5 thousand. The data team says the current one catches 60% of the frauds and the proposal 45%. In the month, 240 disputes got through, of which 96 were accepted. The average loss of the accepted ones is 1,500, and the median 300. Marketing says holding someone for nothing costs 40. Customer service says 8. There are 3 analysts, with 72 cases a day and 22 days. The director wants the answer today. Hand over a recommendation, the sum and what would make you go back on it.
:::

::: solucao A defensible answer, with comments
**The denominator first.** The 96 and the 240 are those that **got through** the current rule, that is, 40% of the total. Total frauds are $96/0.4 = 240$ on the strict criterion and $240/0.4 = 600$ on the broad one. Whoever uses 96 as the total arrives at a tipping point of 4.80 and decides with the wrong number.

**The tipping point.** The current rule catches 15 more points: 36 frauds, or 90 on the broad criterion. They are worth 54 thousand or 135 thousand. They cost 4,500 more honest people. Tipping points: **12** and **30**. Customer service, at 8, supports the current rule on both criteria. Marketing, at 40, supports the proposal on both.

**People.** Three analysts check 4,752 cases a month. The current rule produces more than 6 thousand. It **is not being carried out**: more than a fifth of those held expire without review. So the reach of 60% and the friction of 8 describe a process that does not exist as designed.

**Chance.** Thirty-six frauds with a median of 300 and an average of 1,500: one month's result depends on two or three of them.

**Two defensible ways out.** (a) Adopt the proposal today, because it is the only one the team can carry out, and measure what starts to escape. (b) Keep the current rule with automatic confirmation before review, if it can be switched on within days. **Go back** if, after 30 days with matured data, the accepted loss rises by more than 4,500 times the measured friction.

**Marking criteria.** Corrected the denominator (3 points). Showed both tipping points instead of choosing one friction (2). Noticed the team (2). Dealt with average and median (1). Gave a decision with a condition for going back (2). Anyone who got the sum right and did not decide loses the last two.
:::

## A small study that fits into a semester
**Question.** When a cut-off is chosen by cost in one month, how often is it still the best in the next?

**Method.** Use the public IEEE-CIS data set, cited in two studies in this lesson, in successive time windows. In each window, train on the past, choose the lowest-cost cut-off and record the range of $k$ in which it wins. In the next window, see whether it still wins and what it cost not to switch. Resample whole **days**, and not transactions, to measure chance.

**Measure.** Regret: the cost of the cut-off carried over, minus the cost of that window's best cut-off, divided by the second.

**Threats.** It is a single data set, from e-commerce, with no Pix. The labels arrive already matured, which the real world does not offer. Before opening the last window, put in writing the cost values you are going to test.

# lembrar
## What is firm and what is a bet
**Firm, because it is arithmetic.** The ranking of the cut-offs depends on a ratio between friction, frequency and loss. A cut-off below its neighbours' line wins at no price. The cost of an outage is what it adds. All of these hold for the numbers that went in.

**Well supported.** Using the payment amount in the decision lowers cost in the studies that tested it, on different data sets. Review capacity changes which rule wins, in simulation. Very strict cut-offs rest on few cases.

**Little known.** What holding an honest person costs. Everything else on the sheet is firmer than that number.

**From this lesson.** The four questions of a defensible number, the 90-second script and the order of the answers. They are proposed practices, with no study comparing them.

## The debates that go on
::: debate Set a price or set a ceiling?
For the price: it forces you to compare both errors, and every ceiling hides a price. For the ceiling: the price of a stopped person is made up, and a sum accepts any concentration of harm. One practical way out joins the two: lowest cost **within** ceilings per person and per day. When the ceiling binds, work out the price it reveals and take it to the board.
:::

::: debate Choose now or measure more?
Vickers and colleagues reject the significance test for deciding, because it would delay what helps [@vickers2023, p. 5-6]. Le and Vo show the other side: a very strict cut-off, resting on 57 cases, promises a rate it cannot guarantee [@le2026, p. 3]. Both are right about different things. The first is about the **choice**; the second, about the **promise**. Choose with what you have, and do not promise the customer or the regulator a rate the sample does not support.
:::

## Open problems
::: aberto Promising a wrong-decline rate when days resemble themselves
Methods that give guarantees assume independent observations. In Le and Vo's study, one of them reduced the excess and did not remove it, which is consistent with scores clustered by day [@le2026, p. 4]. **How to investigate:** simulate days with known degrees of similarity, apply the method and measure at what point the guarantee fails. Threat: the simulated similarity may not be the real one.
:::

::: aberto A rule that watches the queue, with a deadline and an action that cannot be undone
The Manaus group states that the control tools for this exist and have not been applied to payments, and left the theory for another article [@pixsim2026, p. 4]. **How to investigate:** in their open simulator, compare a rule that raises the cut-off as the queue grows with another that calls for reinforcements. Threat: the review times are assumed, and the result depends on them.
:::

## For Monday
1. Find your system's base rate and write next to it: of what, over what period, counted by whom.
2. Multiply the alerts per million by the day's volume and divide by the team. If it does not fit, you have found your next meeting.
3. Work out the tipping points between the current cut-off and its neighbours.
4. For one hour, compare the payments authorised with those assessed. The difference should be zero or have an explanation.
5. Find out who signed the outage rule. If nobody knows, start there.

## What would make this lesson change its mind
A study measuring how many customers leave after being held for nothing, with a fair comparison, may show that friction is much lower or much higher than people assume. A small effect would make strict cut-offs defensible in more places. A large one would make the wrong refusal the main subject, and fraud the second term.

It would also change if automatic confirmation stopped separating honest people from scams. The whole saving in people in this lesson rests on it.
