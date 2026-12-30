# ideia
## A decision against the clock has one more answer: "did not know in time"
On paper, a fraud classifier takes a payment and returns a number. Inside the authorisation, it may return something else: nothing. The network stuttered, the database was slow, the machine restarted. The payment does not wait for that explanation. Someone or something will decide at that moment, with whatever is on the table.

::: definicao Decision with a deadline, in this lesson
A decision with a deadline is a set of four choices, made **before** the first payment:

1. **Deadline** $D$: the moment the decision goes out, with or without the score.
2. **Actions**: what can be done. Here they are approving, asking for confirmation, holding for review and rejecting.
3. **Rule with a score**: the action for each score that arrived by $D$.
4. **Late-score plan**: the action when the score did not arrive, with a ceiling on losses and the name of whoever approved it.
:::

Most teams write the third with care and discover the fourth during an outage. The program in the prediction already has all four. This long part deals with what it left implicit: where the deadline comes from, how much the plan costs, what can be said about those who were refused, and what the law and the rules require of each action.

## There is not one clock: there are at least six
Banco Alameda's 200 milliseconds are the bank's own choice. Around them are clocks the bank did not choose. I read the ones for Pix, Brazil's instant payment system, on 29 December 2026, in the documents of the Banco Central do Brasil, the country's central bank.

| Clock | Length | Where it comes from |
|---|---|---|
| Score step | 200 ms | Banco Alameda's choice, invented |
| Sending by the payer's bank | 0.9 s in half of cases; 1.5 s in 95% | Indicator in the Pix timing manual [@bcbtempos, p. 10] |
| The payer's wait, from tap to notice | 6 s in half; 10 s in 99% | The same manual [@bcbtempos, p. 11] |
| Authorising with no suspicion of fraud | 34 s | Instrução Normativa 243, a Central Bank rule [@in243, art. 18] |
| Authorising with suspicion of fraud | 30 min from 8 a.m. to 8 p.m. on working days; 60 min otherwise | [@bcbtempos, p. 5] |
| Hold on the receiver's account | up to 72 h | The Pix rulebook [@pixreg, art. 39-B] |

The slowest clock is missing, and it is in no rule: the time until someone finds out that a payment was fraud. It is measured in weeks and months, and a later section belongs to it.

```svg alt="Vertical line with six clocks: 200 milliseconds for the score, 1.5 seconds for 95% of sends, a 34-second ceiling without suspicion, 30 minutes of suspicion review in the daytime, a 72-hour hold on the receiver's account and months until the label matures" legenda="From top to bottom, each clock is longer than the one before. On the right, how many times longer. The first is the bank's own choice; the next four come from Central Bank rules."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><path d="M44 26V356" stroke="#94a3b8" stroke-width="3"/><circle cx="44" cy="40" r="10" fill="#34d399"/><text x="66" y="38" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">200 ms</text><text x="66" y="58" font-size="15" text-anchor="start" fill="#e6edf3">score step</text><text x="388" y="74" font-size="15" text-anchor="end" fill="#a9b7c6">× 7.5</text><circle cx="44" cy="100" r="10" fill="#6aaeff"/><text x="66" y="98" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">1.5 s</text><text x="66" y="118" font-size="15" text-anchor="start" fill="#e6edf3">95% of sends</text><text x="388" y="134" font-size="15" text-anchor="end" fill="#a9b7c6">× 23</text><circle cx="44" cy="160" r="10" fill="#facc15"/><text x="66" y="158" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">34 s</text><text x="66" y="178" font-size="15" text-anchor="start" fill="#e6edf3">ceiling, no suspicion</text><text x="388" y="194" font-size="15" text-anchor="end" fill="#a9b7c6">× 53</text><circle cx="44" cy="220" r="10" fill="#c084fc"/><text x="66" y="218" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">30 min</text><text x="66" y="238" font-size="15" text-anchor="start" fill="#e6edf3">suspicion review, day</text><text x="388" y="254" font-size="15" text-anchor="end" fill="#a9b7c6">× 144</text><circle cx="44" cy="280" r="10" fill="#fb8b8b"/><text x="66" y="278" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">72 h</text><text x="66" y="298" font-size="15" text-anchor="start" fill="#e6edf3">hold at the receiver</text><text x="388" y="314" font-size="15" text-anchor="end" fill="#a9b7c6">× 30</text><circle cx="44" cy="340" r="10" fill="#a9b7c6"/><text x="66" y="338" font-size="17" text-anchor="start" fill="#a9b7c6" font-weight="700">months</text><text x="66" y="358" font-size="15" text-anchor="start" fill="#e6edf3">the label matures</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M44 40V340"/></circle></svg>
```

The table explains the 200 milliseconds. In half of cases, the payer's bank has 0.9 seconds to do **everything**: check the password, check the balance, set the money aside, assess fraud, build and sign the message. For individuals, the manual starts the clock before any security check [@bcbtempos, p. 9]. The fraud score competes with the rest for that time. Giving it 200 milliseconds means giving it a little over a fifth of the median budget.

The order of magnitude matches what is seen outside Pix. A team of engineers at Feedzai, a fraud detection company, describes its clients' requirement as under 250 milliseconds for 99.9% of payments [@railgun2020, p. 1]. It is a supplier's account of its own customers, and not a measurement of the industry.

## Going over 200 ms does not permit a 30-minute hold
There is a subtlety here that the first pass did not show. The long deadline exists for one case: a transaction **suspected of fraud** [@bcbtempos, p. 5]. A model that was slow is not a suspicion. It is the bank's problem.

So what can the bank do between 200 milliseconds and 34 seconds? A great deal. It can try again, use a lighter model, ask a second source, request a confirmation. The 200 ms are the point at which the journey stops counting on the first answer. The 34 seconds are the point at which the rule stops counting on the bank.

Holding a payment for a person, for minutes, needs a reason beyond the delay. In the program, the reason is the amount. A high amount that is unusual **for that account**, going to a destination never seen before, may support a suspicion. A high amount alone, in the account of someone who does this every week, supports it poorly. This reading of the rule belongs to the lesson. Take it to the legal team before writing the plan, and record the reason for each hold.

Two exceptions narrow the plan further. The long deadline does not apply to cash withdrawal and change, nor to Open Finance's smart transfers [@bcbtempos, p. 5]. In those cases, 34 seconds is all there is.

## Holding, rejecting and blocking are three different acts
In the corridor, everything becomes "the system stopped it". In the rules, they are three acts, with their own authors, reasons and deadlines.

| Act | Who does it | When | What the person is entitled to know |
|---|---|---|---|
| **Holding** for review | Payer's bank | Suspicion of fraud | That there is a review, how long it needs and that they can cancel [@requisitosux, p. 7] |
| **Rejecting** | Payer's bank | Founded suspicion, or authorisation deadline passed [@pixreg, art. 38] | That the payment was not made, and why |
| **Blocking** as a precaution | **Receiver's** bank | Suspicion, after the money is credited | Reason, amount, who paid and the 72-hour maximum [@requisitosux, p. 44] |

Look at the second row. The word "founded" changes the degree. With suspicion, the bank gains time. With founded suspicion, it **must** reject. The first pass said "never refuse outright because of a score". The sentence still stands, and now it can be completed: the score raises the suspicion, and something else gives it a foundation. A phone call in which the customer says "that was not me" does. A report from another institution, once checked, does. A number between 0 and 1, with nothing else, calls for a review.

Look at the "or" as well. If the review goes past the deadline, the rulebook says to **reject** [@pixreg, art. 38, I]. There is no option of leaving the person waiting until Monday, nor of letting the payment go because nobody looked. The review queue has a written end, and the end is a "no". Keep this in mind: whoever sizes the team on duty decides, without noticing, how many honest people will be rejected for lack of staff.

## The design with floors was invented several times
The idea of deciding fast at the front and calmly at the back appears in places that do not read one another.

**In cards.** Andrea Dal Pozzolo and colleagues, with a Belgian payments company, described five layers. The terminal checks the PIN, balance and limit in a few milliseconds. Hand-written blocking rules look only at what came with the request, with no history. Scoring rules, the model and, at the end, the investigators come in only after authorisation [@dalpozzolo2018, p. 2]. Two things stand out. The rules at the front must be fast **and very precise**, because their mistake is a refusal. And the model, in that design, runs **after** authorisation, in near real time [@dalpozzolo2018, p. 3].

That works for cards, where a payment can be cancelled and disputed later. In an instant payment the money arrives in seconds, and the model had to move to the front floor. That move created the problem in this lesson.

**In computer vision.** In 2001, Paul Viola and Michael Jones built a face detector from classifiers in sequence, each more expensive than the one before. The first ones quickly discard the background of the image, and the heavy computation goes to the promising regions [@violajones2001]. The analogy with payments belongs to this lesson, and it has a price that I prove further on: what the first floor let through, the second never sees.

**In model servers.** Clipper, a system from the University of California, Berkeley, combines the answers of several models. Its authors chose a design principle: a late prediction is worse than an inaccurate one. At the deadline, the system answers with the models that arrived and reports that confidence has dropped [@clipper2017, p. 10]. It is the late-score plan under another name.

## What stays with the neighbouring lessons
Precision, recall and the cost of each mistake are in [aula:confusao] and [aula:limiar]. Calibration is in [aula:calibra]. Where to set the limit, the queue of analysts on an ordinary day and the game against those who commit fraud are in [aula:bancocanais]. The theorem that rules out three ideas of fairness at once is in [aula:riscoia]. The tail of response times is in [aula:cauda], and waiting for an optional part is in [aula:comporapi]. Designing a whole anti-fraud architecture, in an interview, is the subject of [aula:sdantifraude].

What stays here is how these pieces meet in the middle of a payment, while the clock is running.

# imagine
## What the desk beside the door teaches, and what it hides
**Where it is right.** The door and the desk have different amounts of time, and so they ask different questions. The door asks "is something odd?". The desk asks "what happened?". Swapping the roles breaks both: a door that listens to stories stops the queue, and a desk that decides in three seconds becomes another door.

**Where it misleads.** At the door, a person who is stopped is still there. You can look at their face, apologise and let them through. In a payment, the person being held is at the chemist's, with the medicine on the counter, or on the roadside, with the tow truck waiting. The wait has a cost that the door does not see, and nobody tells the system.

**What it hides.** Four things:

- **The desk has room for few people.** If the reader freezes on a busy night, sending everyone to the desk creates a second queue, worse than the first.
- **The desk's mistakes show; the door's do not always.** Someone who came in with a fake ticket may be noticed months later, when the accounts are closed. Someone sent away with a real ticket disappears, and nobody learns that it was real.
- **The reader does not freeze at random.** It freezes when too many people arrive at once, and that may be the very moment chosen by those who want to get in without a ticket.
- **The person at the door learns from those they stopped.** If they always stop the same kind of people, they will always find trouble in the same kind of people.

All four return in the next parts, with numbers.

# preveja
## "99.9% right" can hold twelve honest people for each fraud
Make your prediction before the sum. One transaction in 10,000 is fraud. The model catches 80% of frauds and is mistaken about 0.1% of honest payments. Out of every hundred payments it flags, how many are fraud?

If you said "about 80" or "about 99", you are in good company. The answer is **7**.

```python rodar
def batch(rate, recall, mistake, n=10_000_000):
    frauds = n * rate
    caught = frauds * recall
    honest = (n - frauds) * mistake
    return caught, honest, caught / (caught + honest)


rate = 0.0001
for mistake in (0.01, 0.001, 0.0001, 0.00001):
    c, h, precision = batch(rate, 0.80, mistake)
    print(f"mistakes {mistake:.3%}: {c:.0f} frauds, {h:.0f} honest, precision {precision:.1%}")

print()
odds = rate / (1 - rate)
for name, strength in (("high score", 200), ("confirms", 0.1), ("analyst", 30)):
    odds *= strength
    p = odds / (1 + odds)
    print(f"after '{name}': {p:.2%}")
```

Read the second line. In ten million payments there are a thousand frauds, and the model catches 800. Honest payments number almost ten million, and 0.1% of them is 9,999 people. The 800 frauds reach the desk mixed with more than twelve honest people each.

```svg alt="Three pairs of bars with 800 frauds caught: with a 0.1% mistake rate, 9,999 honest people come too; with 0.01%, 1,000; with 0.001%, 100" legenda="The red bar never changes. Only the blue one shrinks, and it depends on the mistake rate."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">800 frauds caught, and the honest held too</text><text x="14" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">mistake rate 0.1%</text><rect x="14" y="72" width="20" height="16" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><rect x="14" y="92" width="250" height="16" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="42.002" y="85" font-size="15" text-anchor="start" fill="#fb8b8b">800</text><text x="272" y="105" font-size="15" text-anchor="start" fill="#6aaeff">9,999</text><text x="14" y="138" font-size="15" text-anchor="start" fill="#a9b7c6">mistake rate 0.01%</text><rect x="14" y="148" width="20" height="16" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><rect x="14" y="168" width="25" height="16" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="42.002" y="161" font-size="15" text-anchor="start" fill="#fb8b8b">800</text><text x="47.0025" y="181" font-size="15" text-anchor="start" fill="#6aaeff">1,000</text><text x="14" y="214" font-size="15" text-anchor="start" fill="#a9b7c6">mistake rate 0.001%</text><rect x="14" y="224" width="20" height="16" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><rect x="14" y="244" width="3" height="16" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="42.002" y="237" font-size="15" text-anchor="start" fill="#fb8b8b">800</text><text x="25" y="257" font-size="15" text-anchor="start" fill="#6aaeff">100</text><rect x="14" y="278" width="20" height="14" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="42" y="291" font-size="15" text-anchor="start" fill="#fb8b8b">frauds</text><rect x="150" y="278" width="20" height="14" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="178" y="291" font-size="15" text-anchor="start" fill="#6aaeff">honest people</text></svg>
```

Bayes' rule says why. Let $\pi$ be the base rate, $a$ the recall and $e$ the mistake rate. The chance of fraud, given that a payment was flagged, is

$$ \Pr[F \mid \text{flagged}] = \frac{\pi a}{\pi a + (1-\pi)e} . $$

When $\pi$ is very small, that fraction is almost $\pi a / (\pi a + e)$. For half the flags to be right, $e$ has to fall to $\pi a$. With the numbers above, to 0.008%: less than one mistake for every 12,000 honest payments. Raising recall from 80% to 100% helps little. Cutting mistakes helps a great deal.

The rate of one in 10,000 is invented, and reality may be rarer. Bashir Zeimarani and colleagues, from institutions in Manaus, read the Central Bank's open data: in 2025, 0.030% of Pix transactions were disputed, and 0.0056% had the dispute accepted [@pixsim2026, p. 6]. The number leaves out what nobody reported. Even so, it shows the scale: five or six recognised frauds in every 100,000 transactions.

The full history of this mistake, with doctors, judges and those who disagree about the explanation, is in [aula:taxabase]. What matters here is the consequence for design: **with fraud this rare, the score alone almost never gives a refusal a foundation**. It is not a defect to fix in the next version of the model. It is arithmetic.

## A hospital did the same sum with people on trolleys
Rarity is not only a bank's problem. Hundreds of hospitals in the United States used a program that recalculated, every 15 minutes, each inpatient's risk of sepsis, a severe reaction to infection. Andrew Wong and colleagues tested it from the outside, on 38,455 stays at a university hospital. Sepsis appeared in 7% of them. The program fired in 6,971 stays and failed to flag 1,709 of the 2,552 cases [@wong2021].

Do the division that is missing: of the 2,552 cases, 843 had an alert. That is 843 out of 6,971, or a precision of **12%**. Sepsis there was seven hundred times more common than fraud in our example, and even so seven out of eight alerts were not sepsis.

The parallel serves three purposes. It shows that the performance a manufacturer announces does not replace measuring at your own site: the article found a much worse result than the one published. It shows that an alert errs on both sides at once. And it shows a limit of the comparison: in the hospital, the alert calls someone to look, and nobody loses access to their own money in the meantime.

## Signals multiply, as long as each one brings fresh news
The second half of the output tells a story in three steps. It uses Bayes' rule in another form, one that fits in a conversation: **odds after = odds before × strength of the signal**. The strength is how many times more common the signal is among frauds than among honest payments.

1. It starts at one in 10,000. A high score is 200 times more common in frauds. The chance rises to 2%.
2. The bank asks for confirmation on the usual device, and the customer confirms. In this invented sum, that is ten times more common among honest people. The chance falls to 0.2%.
3. An analyst sees something the model did not, with a strength of 30. The chance rises to almost 6%.

Three lessons live there. The first: confirmation **releases** people, and it is cheap. That is why the program's middle band asks for confirmation instead of holding.

The second: the strength of a confirmation depends on the kind of fraud. If someone took over the account and is on another device, confirmation separates well. If the victim was persuaded by a lie, she confirms, and the strength stays near 1. The same button protects against one scam and says nothing about the other. A bank that does not separate the two will overestimate the button. The difference between authorised and unauthorised fraud is in [aula:bancocanais].

The third is a trap. Multiplying assumes that each signal brings **new** information, given what was already known. If the analyst only repeats what the score already used, her true strength is 1, and counting 30 means counting the same signal twice. That is why the desk must see things the model did not: calling the customer is worth more than rereading the screen.

## "The service fails at random" is the most expensive guess
Ask a team to choose the late-score plan, and the conversation tends to assume that late payments are an ordinary sample. If they were, their fraud rate would be the usual one, and the plan could be generous.

But the service does not fail at random. It fails under load. And load rises on payday, on Friday night, during a promotion and **during an attack**. An attack sends many payments at once, and they delay their own scores. Lateness and fraud start to travel together. In the "Line by line" section, that suspicion becomes a sum.

## "The score came in low, so the delay did no harm"
The case in the prediction hides a banana skin. The score of the R\$5,000 payment was 0.10, which is low. Whoever reads the log the next day says: "we held it for nothing, the score was good". That judgement uses information nobody had at 200 milliseconds. A decision is judged by what was known at the time, and the late-score plan can only be judged by the **whole set** of payments that fell into it, never by one.

The opposite mistake happens too. If the late score had been 0.97 and the payment had been approved, someone would ask to "wait a little longer, only in those cases". The system does not know which cases those are before the score arrives.

# rodar
## Two hundred milliseconds do not divide by four
The drawing in this part splits the 200 ms into rules, data, model and slack. Where do the slices come from? The temptation is to measure the p99 of each step, add them up and see whether they fit. The program does that with randomly drawn times. The data step reads three sources at once and waits for the slowest.

```python rodar
import random


def quantile(xs, q):
    return sorted(xs)[int(q * len(xs))]


def simulate(read_limit=None, n=20000):
    r = random.Random(7)
    slow = r.lognormvariate
    steps, totals, missing = [[], [], []], [], 0
    for _ in range(n):
        rules = slow(3.0, 0.3)
        reads = [slow(3.2, 0.6) for _ in range(3)]
        data = max(reads)
        if read_limit and data > read_limit:
            data, missing = read_limit, missing + 1
        model = slow(3.6, 0.35)
        for step, x in zip(steps, (rules, data, model)):
            step.append(x)
        totals.append(rules + data + model)
    return steps, totals, missing / n


for limit in (None, 80):
    steps, totals, missing = simulate(limit)
    p99 = [quantile(s, 0.99) for s in steps]
    late = sum(t > 200 for t in totals) / len(totals)
    print("read limit:", limit or "none")
    print("  p99 of each step:", [round(p) for p in p99])
    print(
        "  sum of the p99s:", round(sum(p99)), " p99 of the total:", round(quantile(totals, 0.99))
    )
    print(f"  over 200 ms: {late:.1%}", f" score with data missing: {missing:.1%}")
```

Adding the p99s gave 248 ms, and the design would be turned down. The p99 of the whole is 193, and it fits. The two numbers disagree because the three steps rarely have their worst day **on the same payment**. The full explanation is in [aula:cauda]; here is the working rule: add up to get a rough ceiling, and measure the total to decide.

```svg alt="Three bars against the 200 ms limit: the steps' p99s add up to 248 and overshoot; the measured p99 of the total is 193; with the data read cut at 80 ms, it is 164" legenda="The first bar fails a design that fits. The third shows the slack bought by cutting the read."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">adding up each step's p99</text><rect x="20" y="38" width="47" height="30" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="43.6538" y="59" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">41</text><rect x="67" y="38" width="144" height="30" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="139.423" y="59" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">125</text><rect x="212" y="38" width="95" height="30" rx="4" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><text x="227.538" y="59" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">82</text><text x="314.154" y="59" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">248</text><text x="20" y="106" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">p99 of the total, measured</text><rect x="20" y="118" width="223" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="131.346" y="139" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">193</text><text x="20" y="186" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">read cut at 80 ms</text><rect x="20" y="198" width="189" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="114.615" y="219" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">164</text><path d="M251 32V240" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="250.769" y="258" font-size="15" text-anchor="middle" fill="#fb8b8b">200 ms</text><text x="20" y="284" font-size="15" text-anchor="start" fill="#34d399">green: rules</text><text x="150" y="284" font-size="15" text-anchor="start" fill="#6aaeff">blue: data</text><text x="265" y="284" font-size="15" text-anchor="start" fill="#c084fc">purple: model</text></svg>
```

The second run shows the decision that matters. When the data read is cut at 80 ms, almost no payment goes over 200. In exchange, 7.4% of scores are computed **without one of the sources**. The delay did not vanish. It changed shape: instead of a few payments with no score, many with a poorer one.

Which is better? It depends on two things you can measure: how much worse the score gets without that source, and how much the late-score plan costs. The third option, leaving everything as it is and hoping, also has a price: 0.7% of payments in the plan. At 100,000 payments an hour, that is 700.

::: limite What the simulation assumes
The three steps are drawn independently. In production they share machine, network and database, and the worst days coincide more often. The real p99 of the whole lies between the simulated value and, in the worst case, somewhere near the sum. That is why a production measurement is worth more than any sum on this page.
:::

## Half a score in time is usually worth more than a whole score late
When a source is missing, there are three ways out: fill the gap with a typical value, use a model trained **without** that source, or give up on the score.

Maytal Saar-Tsechansky and Foster Provost compared the first two in 2007, with classification trees on 15 data sets. Their name for the model trained without the source is a reduced model. It beat filling in with a predicted value on 14 of the 15 sets, and the filling used by a classic algorithm on 13. On average, it lost 3.76% of accuracy compared with having everything, against 8.73% and 12.98% for the other two [@saar2007, p. 7]. The data is not about fraud, and the measure is plain accuracy, which says little when fraud is rare. The direction is useful, though: a model that **knows** it lacks the information errs less than one that pretends to have it.

In practice, train two versions. A full one, for the ordinary day. And a reduced one that uses only what is in the service's own memory: the request, the device, a summary of the account refreshed every hour. Both start together. At the deadline, the better one that arrived counts.

Clipper measures the same effect in another field. With larger and larger sets of models, waiting for the slowest broke the 20 ms target. Answering on time with those that arrived kept the delay bounded, and accuracy fell little [@clipper2017, p. 10-11]. The tests are on images and speech. Whether the drop is small with your fraud, only your experiment will tell.

Three precautions keep this honest:

- **The reduced score has its own limits.** The full model's 0.9 does not mean the same thing in the reduced one. Each is calibrated separately.
- **The log says which model decided.** Without that, the dashboard mixes two behaviours and nobody understands the bad week.
- **The reduced version always runs**, in the shadow, even when the full one answers. A plan that works only during an outage is a plan nobody tested. The technique is in [aula:sombra].

## The late-score plan has a price, and it can set the limit
With no score at all, what remains is what the request says. The program uses the amount and cuts at R\$300. Where did that number come from? This calculation builds a whole hour with no score, with 100,000 payments in five bands of amount. The fraud rate of each band is invented and rises with the amount. Holding an honest person costs R\$15, also invented.

```python rodar
def plan(bands, cost, limit):
    """bands: (amount, how many, share of fraud)"""
    loss = trouble = held = 0
    for amount, how_many, rate in bands:
        if amount > limit:
            held += how_many
            trouble += how_many * (1 - rate) * cost
        else:
            loss += how_many * rate * amount
    return loss, trouble, held


hour = [
    (50, 60000, 0.00002),
    (200, 25000, 0.00008),
    (600, 9000, 0.0003),
    (2000, 4500, 0.0012),
    (8000, 1500, 0.0040),
]
print(" limit   loss   trouble     held  total")
for limit in (0, 50, 200, 600, 2000, 8000):
    p, i, r = plan(hour, 15, limit)
    print(f"{limit:>6} {p:>6.0f} {i:>9.0f} {r:>8} {p + i:>6.0f}")
```

The extremes are bad, as expected. Holding everything troubles almost 100,000 people to avoid R\$61,000 of losses. Approving everything loses the R\$61,000. The best limit in this sum is R\$2,000: a loss of 12,880, trouble worth 22,410 and **1,500 people** at the desk in an hour.

The first pass's R\$300 cut falls between the rows for 200 and 600. In this sum it would hold 15,000 people an hour. It is too cautious for a general outage, and may be reasonable for an isolated delay. **The same plan does not suit both cases**, and hardly anyone writes that in the document.

## Where the fifteen reais for an honest person come from
The number that decided the limit was invented. At your bank, someone invented it too, and may not have mentioned it. It is worth opening up the sum, because its parts are of different kinds:

- **What the bank spends:** minutes of review, a call, a complaint to the ombudsman.
- **What the bank loses:** the payment that did not happen, and the customer who starts using another account.
- **What the person loses:** time, embarrassment at the till, a late fee, the medicine left on the counter.

The first two come from the bank's systems. The third is in none of them, and the temptation is to write zero. I looked for an independent measure of how much an unfair refusal drives customers away and, in that search, found only surveys by companies that sell anti-fraud tools, with no method described. I do not use them here.

You can measure it at home without harming anyone. The 0.9 cut-off creates a natural experiment. Someone who scored 0.89 and someone who scored 0.91 are almost alike, and only the second was held. Compare the two groups, **with confirmed frauds already removed**, ninety days later: how many still use the account, how many complained, how many made the same payment another way. The difference, close to the cut-off, is the effect of holding. The technical name is regression discontinuity. It assumes that nobody can choose which side of the cut-off they fall on, and it holds only for scores near it.

An average of R\$15 still hides the shape. For ninety-nine people, the wait costs a sigh. For the hundredth, it costs the tow truck on the road at night. A "this is urgent" button, answered in five minutes, looks after the hundredth without changing anyone's limit.

## A plan that is cheap on paper may not fit the people on duty
Fifteen hundred people an hour is 25 a minute. Each review takes 8 minutes. By the sum in the challenge, that would be 200 analysts busy without a pause. Banco Alameda has 40 that night, and they finish 5 cases a minute.

The queue grows by 20 a minute. How long before someone goes past the regulated deadline?

```python rodar
def first_to_expire(arrive, serve, deadline, review):
    """all per minute; minute when the first loser arrives"""
    if arrive <= serve:
        return None
    longest_wait = deadline - review
    return longest_wait * serve / (arrive - serve)


serve = 40 / 8
for arrive in (4, 6, 10, 25, 100):
    for deadline in (30, 60):
        t = first_to_expire(arrive, serve, deadline, 8)
        says = "none expire" if t is None else f"{t:.0f} min"
        print(f"{arrive:>3} a minute, deadline {deadline}: {says}")
```

With 25 arrivals a minute and a deadline of 30, the first person who will miss the deadline arrives **six minutes** after the outage begins. From then on, almost everyone who joins the queue misses it. And, under the rulebook, missing it means being rejected.

The sum is one line. Whoever arrives at minute $t$ finds $(\lambda - \mu)t$ people ahead and waits $(\lambda-\mu)t/\mu$. If the deadline is $D$ and the review takes $s$, the wait has to stay below $D - s$. So

$$ t^* = \frac{(D - s)\,\mu}{\lambda - \mu} . $$

Look at the first line of the output and the last. With 4 arrivals a minute, nothing ever expires. With 100 and a deadline of 30, everything expires from the first minute on. There is no gentle middle ground between them. The model assumes a constant pace, and the random queue of an ordinary day gets worse a little sooner, as [aula:bancocanais] shows.

The simulator by Zeimarani and colleagues gives a similar measure, in a make-believe Pix fitted to the Central Bank's statistics. With half the team, a fixed score limit let **77%** of alerts expire without review. A rule that tightens the limit as the queue grows let 12% expire [@pixsim2026, p. 14-15]. And one gain cost not a single extra hour of work: spreading the same people according to the timing of payments cut expired alerts from 52% to 2% [@pixsim2026, p. 14]. It is a simulation, by one group, not yet peer reviewed. The mechanism is the same as in the formula above.

## The second chance lives between 200 ms and 34 seconds
If holding 1,500 people an hour does not fit, and approving everything is expensive, a third idea is needed. It was in the table of clocks. Between the bank's own deadline and the rule's ceiling there are more than thirty empty seconds.

Banco Alameda's revised plan uses that space in steps:

1. **Up to 200 ms:** full score. The path of almost everyone.
2. **From 200 ms to 1 s:** the reduced score counts, since it is already there. If it is low and so is the amount, approve.
3. **From 1 to 10 s:** the screen says "checking" and the system tries the full score once more, on another machine. The person waiting knows why.
4. **From 10 to 30 s:** ask the customer to confirm, with the destination's details in view. She can give up.
5. **Before 34 s:** decide. Approve, or hold **if there is a recorded suspicion**, or reject with a message about the failure and an invitation to try again.

The ten-second step is not decoration. The Central Bank expects 99% of people to see the result within 10 seconds [@bcbtempos, p. 11]. Every payment that goes down to step 4 weighs on that indicator, and transactions held on suspicion are left out of it. Someone may want to "fix" the indicator by marking lateness as suspicion. It would be false, and the person would pay with half an hour of waiting. What a target does to those it measures is in [aula:metricapix].

The attempt in step 3 helps only if the fault is in one machine. If the whole service is overloaded, trying again adds fuel. That is why the step has a circuit breaker in front of it, as in [aula:breaker].

# linhas
## The deadline line: why use the score when it arrives in time
The function starts by asking about time, and only then about the score. That the score helps seems plain. It is worth proving, because the proof shows the condition.

::: teorema A calibrated score never makes the decision worse, on average
Let $I$ be what is known about the request without the score, and $S$ the score. Let $C(d)$ be the cost of action $d$, uncertain because it depends on whether there is fraud. If the bank always chooses the action with the lowest expected cost, then knowing $S$ gives an average cost lower than or equal to not knowing it.
:::

::: demonstracao
Without the score, the bank chooses the action $d_0$ that minimises $\mathbb{E}[C(d) \mid I]$. With the score, it chooses the one that minimises $\mathbb{E}[C(d) \mid I, S]$. For each value of $S$,
$$ \min_d \mathbb{E}[C(d) \mid I, S] \le \mathbb{E}[C(d_0) \mid I, S], $$
because $d_0$ is one of the available actions. Take the average over $S$, given $I$. The right side becomes $\mathbb{E}[C(d_0) \mid I]$, which is the cost without the score. The left side is the cost with it.
:::

The difference between the two sides is the **value of the score**, and it is zero when the score changes no action. A cheap test follows: in which bands of amount does the score change the decision? For a payment of R\$12, perhaps in none. In those bands, do not wait for the score. Approve at step 1 and spend the resources where they decide something.

The condition is hidden in "expected cost": the bank needs the score to mean a probability. A badly calibrated score can make the decision worse, and the proof no longer holds.

## The plan line: lateness is a signal too
`if time > DEADLINE` splits payments into two groups. The late-score plan needs the fraud rate of the **second** group, and almost always receives the rate of the first.

::: teorema The odds of fraud among late scores
Let $\pi$ be the base rate. If the score is late with probability $q_F$ for frauds and $q_H$ for honest payments, then the odds of fraud among the late ones are the usual odds multiplied by $q_F/q_H$:
$$ \frac{\Pr[F \mid \text{late}]}{\Pr[H \mid \text{late}]} = \frac{\pi}{1-\pi} \cdot \frac{q_F}{q_H} . $$
:::

::: demonstracao
By the definition of conditional probability, the numerator is $\pi q_F / \Pr[\text{late}]$ and the denominator is $(1-\pi)q_H / \Pr[\text{late}]$. The common term cancels.
:::

On a calm day, $q_F = q_H$ and lateness says nothing. During an attack, frauds arrive together and are late together. If 5% of them are late against 1% of honest payments, the odds are multiplied by five. The R\$2,000 limit worked out earlier becomes too loose exactly when it is used most.

The consequence is a design rule. The late-score plan needs a **ceiling that does not depend on the estimated rate**. One ceiling per payment, one per account adding up everything approved without a score, and one for the whole bank per hour. When the third is reached, the plan changes phase: less approval, more confirmation, people called in. The sum per account matters because a ceiling per payment alone limits nothing: twenty small payments get through where one large one would not.

## The return line: a score that arrives later does not rewrite the decision
At 450 ms, 0.97 arrives. The payment was already approved at 200. What do you do with it?

```python rodar
class Payment:
    def __init__(self):
        self.state, self.log = "open", []

    def decide(self, result, source):
        if self.state != "open":
            self.log.append(f"late: {source} -> {result}")
            return False
        self.state = result
        self.log.append(f"counted: {source} -> {result}")
        return True


p = Payment()
p.decide("approved", "late-score plan")
if not p.decide("held", "score 0.97 at 450 ms"):
    p.log.append("opened a check after sending")
print(p.state)
print("\n".join(p.log))
```

The first decision counts, and the second becomes a new fact. The program records both and opens a check. If the money has not left yet, it can still be held. If it has, the bank tells the customer and, if there are signs of a scam, starts a dispute. What must not happen is the state changing underneath, because the screen has already said "sent".

Why so much ceremony? Because two concurrent answers compete for the same payment, and their order varies. One place decides, once, and whoever arrives later is told "already done". The proof and the traps are in [aula:falhaparcial].

The late score has a second life as well: it measures the plan. Collect all the scores that arrived afterwards and ask what the plan would have done with them in hand. The answer says whether the limit is good, without waiting months for a report.

## The floors line: the first floor decides what the second can see
With two floors in sequence, the second looks only at what the first held. The recall of the pair cannot exceed the recall of the first.

::: teorema The first floor's ceiling
If $A_1$ is the event "the first floor holds" and $A_2$ is "the second confirms", the final recall is $\Pr[A_1 \cap A_2 \mid F] \le \Pr[A_1 \mid F]$. The final mistake rate is $\Pr[A_1 \cap A_2 \mid H] \le \Pr[A_1 \mid H]$.
:::

The proof is that an intersection is never larger than one of its parts. What it teaches is worth more than its size suggests. The second floor **repairs only one kind of mistake**: it returns honest people to normal life. A fraud the first floor approved does not come back. That is why the first floor's cut-off should be loose for holding and the second's strict for rejecting. And that is why the second floor has to be quick: while it thinks, honest people wait.

For the second floor to reach what got through, it needs another way in: a sample of approved payments. The problems of drawing one with fraud this rare are in [aula:bancocanais].

## The missing line: the label matures slowly
The program has no line for afterwards. That is where the question "are the limits any good?" lives. Answering it means knowing what was fraud, and that news arrives bit by bit.

In the system Dal Pozzolo describes, there are two sources. The investigators' feedback comes fast and covers only what was flagged. Customers' disputes come later, at widely varying times. After a certain number of days without a complaint, everything left is treated as honest, for lack of news [@dalpozzolo2018, p. 4].

Now look at Banco Alameda's dashboard on 30 June. The share of reports arriving in each month of waiting was measured in earlier years: 35% in the same month, another 20% in the next, and so on. The numbers are invented.

```python rodar
arrives = [0.35, 0.20, 0.12, 0.08, 0.05, 0.20]
by = [round(sum(arrives[: i + 1]), 2) for i in range(6)]

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
counted = [100, 82, 78, 74, 57, 36]
print("month  seen  maturity  estimate")
for i, (month, seen) in enumerate(zip(months, counted)):
    m = by[5 - i]
    print(f"{month} {seen:>7} {m:>9.0%} {seen / m:>9.0f}")
```

The dashboard shows 100, 82, 78, 74, 57 and 36. Any board would celebrate. The last column tells another story: June should end at 103, the same as January. **Nothing fell.** What was missing was time.

```svg alt="Columns from January to June: frauds already reported fall from 100 to 36, while the final estimate for each month stays between 100 and 110" legenda="The yellow columns look like a fall. The dashed outline shows that what is missing is time, not fraud."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">each month's frauds, as seen on 30 June</text><rect x="24" y="67" width="44" height="145" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="24" y="67" width="44" height="145" rx="4" fill="#facc15"/><text x="46" y="87" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">100</text><text x="46" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="46" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Jan</text><rect x="86" y="63" width="44" height="149" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="86" y="93" width="44" height="119" rx="4" fill="#facc15"/><text x="108" y="113.1" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">82</text><text x="108" y="57.375" font-size="15" text-anchor="middle" fill="#a9b7c6">102</text><text x="108" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Feb</text><rect x="148" y="61" width="44" height="151" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="148" y="99" width="44" height="113" rx="4" fill="#facc15"/><text x="170" y="118.9" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">78</text><text x="170" y="55.2" font-size="15" text-anchor="middle" fill="#a9b7c6">104</text><text x="170" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Mar</text><rect x="210" y="52" width="44" height="160" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="210" y="105" width="44" height="107" rx="4" fill="#facc15"/><text x="232" y="124.7" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">74</text><text x="232" y="45.8507" font-size="15" text-anchor="middle" fill="#a9b7c6">110</text><text x="232" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Apr</text><rect x="272" y="62" width="44" height="150" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="272" y="129" width="44" height="83" rx="4" fill="#facc15"/><text x="294" y="149.35" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">57</text><text x="294" y="55.7273" font-size="15" text-anchor="middle" fill="#a9b7c6">104</text><text x="294" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">May</text><rect x="334" y="63" width="44" height="149" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><rect x="334" y="160" width="44" height="52" rx="4" fill="#facc15"/><text x="356" y="179.8" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">36</text><text x="356" y="56.8571" font-size="15" text-anchor="middle" fill="#a9b7c6">103</text><text x="356" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Jun</text><rect x="14" y="248" width="20" height="14" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="42" y="261" font-size="15" text-anchor="start" fill="#facc15">already reported</text><rect x="180" y="248" width="20" height="14" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 4"/><text x="208" y="261" font-size="15" text-anchor="start" fill="#a9b7c6">final estimate</text></svg>
```

Actuaries have long used this correction for claims that have happened and not yet been reported. It has a weak point: it assumes that people report today at yesterday's pace. A dispute button in the app speeds up reports, and the estimate starts to overshoot. Brazil went through this in October 2025, when self-service disputes went live [@relatoriopix, p. 10]. Series that cross that date need two curves.

The model suffers from the same illness. Trained on 30 June, it learns that 45% of May's frauds were honest payments. Dal Pozzolo and colleagues propose training two models, one on the investigators' recent feedback alone and another on mature labels alone, and combining the scores [@dalpozzolo2018, p. 7]. Balaji Kothandaraman, in a 2026 study with synthetic data, brings a result that cools the enthusiasm: when the model can be updated only once, following a fixed calendar was often as good as waiting for a performance alarm [@kothandaraman2026, p. 1]. In Fidel Beraldi's master's dissertation at the University of São Paulo, with data from a Brazilian electronic payments company, continuous updating clearly beat a fixed model: an F-measure of 58% against 29% [@beraldi2014].

The three together say: update, with mature labels, at an agreed pace, and be wary of the alarm that promises to know the right moment.

## The label that never came because someone was ashamed
Part of the delay is not slowness. It is silence, and it has a shape the dashboard does not show. The scene is composite and fictional, with invented numbers.

Romilda has kept a garage's accounts for twenty years. One Thursday, persuaded by a false call, she sends R\$4,300 to someone she should not have. The app asked whether it was really her. It was. She realises it was a scam that same night, and goes **19 days** without telling anyone. When she finally rings Banco Alameda, the conversation is this:

- "Do you acknowledge that you confirmed the transaction?"
- "I did confirm it, but..."
- "And why did you confirm it?"
- "Never mind. Thank you."

Lisandra, who took the call, followed the form. Those two questions were its first two compulsory fields. The case closes as "ended by the customer", and the payment enters the training data with the label **honest**.

**A month later, in another room.** Macário, who looks after the models, shows the sums for the question "was it you?". Of a thousand payments confirmed in the month, 14 became reports. Aristides, from product, concludes: "we bothered 986 people to find 14. Let's take out the question and the option to ask for help". The sum is correct. But 14 is not the number of scams. It is the number of people who endured the form to the end.

Aristides is defending people in a hurry who did nothing wrong, and those people exist. Macário is defending the data, and cannot see what never arrived. Lisandra has suspected all this for months. Nobody asked her, because a closed case does not call a meeting.

### Twenty hours to learn the size of the silence
Lisandra proposes ringing 200 of the thousand who confirmed, drawn at random, and asking a different question. At 6 minutes each, that is 20 hours of people taken out of the analysis queue. If the true proportion were 1.4%, she would find about 3 cases. If it were 4%, about 8.

The team debates the price, which is high on both sides. Nearly two hundred honest people will get a call from the bank about a payment, and that is how many scams begin. So the call asks for no data at all, and invites the person to hang up and ring the number on their card. The alternative is to decide about the question with a number everyone knows to be low.

They find **8**. Projected onto the thousand, that would be 40, with a wide margin: a sample of that size would bring 3 to 14 cases 97% of the time. It is enough not to remove the question. It is not enough to say that the question works. On the contrary: if there are 40, confirmation let every one of them through.

### How much does shame explain?
Cassandra Cross, Kelly Richards and Russell Smith interviewed 80 people in Australia who had lost ten thousand Australian dollars or more to online fraud. Shame or embarrassment was among the most common reactions [@cross2016, p. 4]. Some were told, by those who should have helped, that they had given the money away of their own free will [@cross2016, p. 10]. And these are the ones who **reported**. The authors warn that they may not represent the others [@cross2016, p. 8].

Steven Kemp analysed two editions of a representative survey in Catalonia and arrived somewhere else. The most common reasons for not reporting were the cost of doing so, in time and effort, and expected usefulness weighed more than socio-demographic factors. Online fraud was even reported **more** often than the offline kind [@kemp2020]. We read the abstract.

The two fit together, and they change the repair. If it were shame alone, changing the tone would do. If it were cost alone, shortening the form would do. Without knowing the proportion, Alameda does both: three fields in place of eleven, and a new label, "authorised under deception", which forces nobody to choose between "it was me" and "it wasn't me".

::: exercicio Change the first question
Rewrite the start of the conversation with Romilda: Lisandra's first three lines. The bank still needs to know whether she made the payment herself.
:::
::: solucao
One version: "I'm glad you rang. This happens to a great many people, and the one in the wrong is whoever deceived you." Then: "I'm opening the dispute now, while we talk. Did you send it yourself, believing someone, or did another person use your account? Both can be disputed." And: "This is your reference number. I can't guarantee the money will come back, and you will get the answer in writing."

**Marking, from 0 to 5.** It starts acting before it investigates (1). It asks who sent the money, with two dignified ways to answer (2). It does not promise a refund (1). It asks for no password or code, and does not ask "why?" (1). Lose a mark for comforting so much that the reference number is forgotten.
:::

**One step up.** A principal writes, beside each fraud metric, who it depends on in order to exist: this one depends on someone ashamed getting past eleven fields. A director remembers what she celebrated. In the previous quarter, she praised the fall in reports and asked for call times to fall as well. The two numbers fell together, and **the second produced part of the first**. If you are in Romilda's place now, the steps and the official channels in Brazil are in [aula:pixreal]. Telling the bank early is what helps most.

## How much can be known about those who were refused
The dashboard also shows "precision of refusals". That number has a hole in the middle. About a refused person, you know only what someone investigated or what they came to tell you.

::: teorema Limits of what is known
Of $B$ refused payments, $k$ were confirmed as fraud, $h$ were confirmed as honest and $u = B - k - h$ had no answer. With no further assumption, the share of honest people among the refused lies between $h/B$ and $(h+u)/B$, and no smaller interval is guaranteed.
:::

::: demonstracao
The $h$ are honest, so the share is at least $h/B$. The $k$ are not, so it is at most $(B-k)/B = (h+u)/B$. To see that it cannot be tightened, imagine two worlds: in one, all the $u$ are frauds; in the other, all are honest. Both produce exactly the same records. No calculation on the records tells one from the other.
:::

With 400 refusals, 90 confirmed frauds, 130 people who proved to be honest and 180 silences, the share refused by mistake is between 32.5% and 77.5%. A report that writes "precision of 90 out of 220, or 41%" chose to ignore the silences, and assumed that they are like the others. They are not. A person who stays silent may be a fraudster who vanished or someone who gave up calling.

The phenomenon has a name, **selective labels**, and it appears in the public data set on account-opening fraud itself: the authors warn that the true label exists only for those who were accepted [@jesus2022, p. 2-3]. Maria De-Arteaga and colleagues show why the usual corrections fail there. They require every kind of person to have some chance of being accepted. If a group is **always** refused, nothing is learned about it, and the model extrapolates [@dearteaga2018, p. 1-2].

Gaurav Dhama took the idea to its extreme in 2026, in a theoretical paper on cards. He combines four losses of information: a label that is late, a fraud nobody reports, a false complaint and a refusal that erases the outcome. By his calculation they multiply, and improving the quality of reports may yield more than a more complex model [@dhama2026, p. 1, 8, 11]. It is a single-author text, from a payments company, without peer review, and the result is a lower bound, not a forecast. The order of priority it suggests, however, can be tested at home: add up the refusals with no answer and see whether you can call some of them.

Reducing $u$ is the only way out that depends on no assumption. A "this payment was mine" button, inside the refusal message itself, is worth more than a week of tuning the model.

## The line nobody writes: the record of each decision
Without a record, none of the sums in this part can be done again. The minimum fits in nine fields, saved **at the moment of the decision** and never rebuilt afterwards.

| Field | What it is for |
|---|---|
| Which rule decided: full, reduced or plan | Separates the behaviours on the dashboard |
| Version of the model and of the rule | Allows the decision to be repeated a year later |
| Score and limit used | Measures the distance from the cut-off |
| Missing sources, by name | Finds the hidden zero |
| Time of each step | Rebuilds the budget |
| Signs that came from outside | Allows correction when one of them falls |
| Kind of reason given to the person | Checks that the message told the truth |
| Who reviewed, how long it took and what changed | Tells a review from a rubber stamp |
| Outcome and the **date** it became known | Computes maturity |

The last field is the most forgotten. Whoever saves only "fraud: yes" loses the date of discovery, and with it the maturity curve. The record holds personal data and sensitive decisions: it has a retention period, restricted access and an owner, as in [aula:lgpdregistro].

## Hearing before or hearing after: the law has already done this sum
The second floor raises a question that courts know well. When is it acceptable to act first and listen later?

In 1976, the Supreme Court of the United States judged the case of a man who lost his disability benefit without a prior hearing. The court said the answer depends on three factors: the interest of the person affected; the **risk of error** in the procedure used, with the probable value of one more safeguard; and the government's interest, including the cost of that safeguard [@mathews1976, p. 332-335]. There, it considered it enough to hear the person afterwards.

Read it again with this lesson's eyes. Interest times risk of error, against the cost of reducing the error: it is expected cost, written by judges. And the court compared that case with another, from 1970, on assistance to poor families. There it had required a hearing **beforehand**, because the person depended on the money to live, while the disability benefit was not tied to poverty [@mathews1976, p. 339-343].

The rule applies to governments, in that country, and does not bind a Brazilian bank. As a design tool, it brings what the limit formula lacked: the same mistake weighs more on someone with no other account. Three questions follow from it, and their answers change the plan. Does the person being held have another way to pay today? Can the mistake be repaired later, or has the damage already happened? What would one more safeguard cost, such as a phone call within five minutes?

The case told in "Break it on purpose" is that of someone who got all three wrong at once.

## Line by line, now in article 20
The program decides about a person using her data. Brazil's data protection law, the LGPD, has an article for this, and it deserves to be read as calmly as code [@lgpd, art. 20].

| What is written | What it means for the design |
|---|---|
| The person may request a **review** | It is a right she sets in motion. There must be a path, and she must know about it. |
| of decisions taken **solely** on the basis of automated processing | If someone really decides, the article does not apply in the same way. If someone only clicks "confirm", the question is open. |
| that affect **her interests** | A refused payment does. The order of an internal queue hardly does. |
| The controller provides **clear information** on criteria and procedures, respecting trade and industrial secrets (§ 1) | Telling her the kind of reason fits. Handing over the exact limit is not what is asked. |
| If it claims secrecy, the authority may **audit** for discrimination (§ 2) | Measurement by group must exist before the question is asked. |

And a text that is **not** there: § 3, which would have required review by a natural person, was vetoed. The law guarantees the review and does not say who reviews.

Brazilian legal scholars disagree about what to do with that silence. Maria Regina Korkmaz devoted her doctoral thesis at the State University of Rio de Janeiro, in 2022, to whether the review, as it stands in the law, really protects people. She discusses what makes a decision fully automated and ties the matter to its collective side: the harm reaches groups, and not only those who complain [@korkmaz2022]. Nazareno Reis, at IDP, listed the rights the law already gives to a person subject to the decision [@reis2021]. Maria Eugênia Lacerda, at the University of São Paulo, looked at the audit in § 2 and concluded that it should be carried out by people supervising systems, in three parts: governance, model and application [@lacerda2023].

The data protection authority has not closed the question yet. In the tracking table updated on 28 December 2026, article 20 appears in two projects of the 2025-2026 agenda, the one on data subjects' rights and the one on artificial intelligence, both under way [@anpd2026]. The 2027-2028 agenda, approved on 21 December, keeps the review of automated decisions among its subjects [@anpd2027]. In this reading, I found no published regulation on the matter.

The courts have already begun. In June 2024, Brazil's Superior Court of Justice judged the case of a driver removed by a ride-hailing app. It held that the data leading to the removal is personal, and that he can demand a review of the automated decisions that define his profile. It also held that, in serious cases, the platform may suspend him **at once**, as long as it guarantees a defence afterwards. In that particular case, the driver lost: the panel found that he had been told the reasons and had been able to defend himself [@velloso2025, p. 208-209]. The shape of the reasoning is that of the second floor: act fast, listen next, correct. It is a case about a transport app, and applying it to banks is this lesson's inference.

In Europe, the Court of Justice of the European Union dealt with a neighbouring question in 2023: is someone who only **computes** the score deciding? For the credit score, it said yes, when its clients, such as banks, give it a determining role [@schufa2023, p. 1]. If the bank buys the fraud score from a supplier and always follows it, saying "the bank decides" convinces few.

# quebre
## A filter decided on its own for eight months
In 2020, with unemployment soaring, a large bank in the United States was distributing unemployment benefits for 12 states on prepaid cards. Complaints about unrecognised withdrawals shot up. Until then, each complaint was investigated: comparing the place of the withdrawal with the person's home, looking at the cash machine's camera, making a call.

On 28 September, the bank replaced the investigation with an automatic filter. A complaint that lit up one of **three indicators** led the system to conclude that there had been no error and to freeze the account. What follows are findings of the consumer financial protection agency, in the order that closed the case [@cfpb2022, p. 7-17]:

- An internal presentation from the same month said that telling fraud from error would require looking at accounts one by one, and that the volume made this unmanageable.
- The bank knew, or should have known, that not every account flagged by the filter was fraudulent.
- More than 100,000 people had their complaint denied by the filter alone.
- Some went weeks or months without the benefit. Late fees followed, unpaid phone and utility bills, and also eviction and repossessed cars.
- In California, the denial letters did not say that the account was frozen.
- There, to reopen the account, the bank generally sent people to confirm their identity with the state benefits agency. In August, that agency was resolving 1% of the calls it received.

Deciding by the filter alone ended in June 2021. That agency's fine was 100 million dollars [@cfpb2022, p. 34].

Read the case with this lesson's tools. **There was no second floor**: the fast decision was also the final one. **There was no clock**: nobody set how soon a frozen account would be reviewed. **The way out was make-believe**: there was a path for complaints, and it led to a closed door. And **the trouble was on no dashboard**. From the filter's point of view, everything was working.

One detail is more troubling. The filter was born of real pressure, with real fraud and an overwhelmed team. Reasonable people, short of time, did what their system allowed. The late-score plan exists so that this decision is made beforehand, calmly, by whoever answers for it.

What is not known: the order gives the agency's account, and it does not contain the filter's rate of correct decisions.

## An `or 0` turns "I do not know" into "it is clean"
The most common defect in production fits in four characters. A query counts how many alerts exist about the payment's destination. The score is invented and simple on purpose.

```python rodar
def score(alerts):
    return min(1, 0.2 * alerts)


def decide(alerts):
    s = score(alerts or 0)
    return "approve" if s < 0.6 else "hold"


print("the query answered:", decide(4))
print("the query failed:  ", decide(None))


def decide_properly(alerts, amount):
    if alerts is None:
        return "late-score plan: " + ("second attempt" if amount > 300 else "approve and check")
    return decide(alerts)


print("absence declared:  ", decide_properly(None, 900))
```

When the query answers "four alerts", the program holds. When it **fails**, `None or 0` becomes zero alerts, and the same payment is approved. No error appears in the log. The score was computed, arrived in time, and is wrong.

Notice the danger in the design: the fault appears only when the source fails, and when it fails the system becomes **more permissive without saying so**. The late-score plan existed and was never called, because from the program's point of view nothing was late.

The repair has two parts. The absence travels with its name all the way to the decision, as in [aula:comporapi]. And the dashboard shows, minute by minute, how many scores were computed with each source missing. A simple test catches the defect: switch off one source at a time, in the test environment, and check whether **any** decision moves to the late-score plan. If nothing changes, there is a hidden zero.

The reverse exists too. Whoever fills the gap with a high value, "to be safe", holds everyone when the source fails. Both choices are late-score plans. The difference is that nobody approved them.

## The same cut-off weighs almost eight times more on newcomers
The first pass showed the neighbourhood as a variable, and took it out. Removing the column solves that case. The next program shows a case in which **no** column speaks of the group, the fraud rate is the same in both, and the unfairness appears all the same.

The score measures distance from what is usual for the account. Old accounts have a long history, and what is usual for them is well known. New accounts have little, and everything in them looks a bit odd. The score comes out more spread.

```python rodar
from math import ceil
from statistics import NormalDist


def errors(cut, honest, fraud):
    mistake = 1 - NormalDist(*honest).cdf(cut)
    recall = 1 - NormalDist(*fraud).cdf(cut)
    return mistake, recall


old = ((0, 1.0), (3, 1.0))
new = ((0, 1.3), (3, 1.3))
for name, cut in (("old account", 3.0), ("new account", 3.0), ("new account", 3.9)):
    g = old if name == "old account" else new
    m, r = errors(cut, *g)
    print(f"{name}, cut-off {cut}: mistakes {m * 10000:.1f} in 10,000, recall {r:.0%}")


def people(rate, ratio, z=1.96 + 0.84):
    other = rate * ratio
    return ceil(z**2 * (rate + other) / (other - rate) ** 2)


print()
for ratio in (1.25, 1.5, 2, 4):
    n = people(0.001, ratio)
    print(f"to see a ratio of {ratio}: {n:,} honest per group")
```

With the same cut-off, new accounts have 105 unfair holds in every 10,000, against 13.5 for old ones: almost eight times as many. Recall is the same, 50%. Who are the new accounts? People who opened their first account recently, young people, migrants, people who received their first benefit through the app. The model does not know that. The effect does.

```svg alt="Two pairs of curves with the same cut-off. For old accounts the curves are narrow and 13.5 honest ones in 10,000 pass the cut-off; for new accounts they are wide and 105.1 pass" legenda="The yellow line is in the same place in both. The lower blue curve is wider, so more honest people land on the wrong side."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><text x="20" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">old account</text><path d="M20 130H380" stroke="#a9b7c6" stroke-width="2"/><path d="M20 130L27 130L33 130L40 130L46 129L53 129L59 128L66 127L72 125L79 122L85 117L92 111L99 104L105 94L112 84L118 72L125 61L131 51L138 42L144 37L151 35L157 37L164 42L171 51L177 61L184 72L190 84L197 94L203 104L210 111L216 117L223 122L229 125L236 127L243 128L249 129L256 129L262 130L269 130L275 130L282 130L288 130L295 130L301 130L308 130L315 130L321 130L328 130L334 130L341 130L347 130L354 130L360 130L367 130L373 130L380 130" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M20 130L27 130L33 130L40 130L46 130L53 130L59 130L66 130L72 130L79 130L85 130L92 130L99 130L105 130L112 130L118 130L125 130L131 130L138 130L144 129L151 129L157 128L164 127L171 125L177 122L184 117L190 111L197 104L203 94L210 84L216 72L223 61L229 51L236 42L243 37L249 35L256 37L262 42L269 51L275 61L282 72L288 84L295 94L301 104L308 111L315 117L321 122L328 125L334 127L341 128L347 129L354 129L360 130L367 130L373 130L380 130" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="392" y="52" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">13.5</text><text x="392" y="70" font-size="15" text-anchor="end" fill="#facc15">in 10,000</text><text x="20" y="180" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">new account</text><path d="M20 280H380" stroke="#a9b7c6" stroke-width="2"/><path d="M20 279L27 279L33 278L40 278L46 276L53 275L59 273L66 270L72 267L79 263L85 258L92 252L99 246L105 239L112 232L118 226L125 220L131 214L138 210L144 208L151 207L157 208L164 210L171 214L177 220L184 226L190 232L197 239L203 246L210 252L216 258L223 263L229 267L236 270L243 273L249 275L256 276L262 278L269 278L275 279L282 279L288 280L295 280L301 280L308 280L315 280L321 280L328 280L334 280L341 280L347 280L354 280L360 280L367 280L373 280L380 280" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M20 280L27 280L33 280L40 280L46 280L53 280L59 280L66 280L72 280L79 280L85 280L92 280L99 280L105 280L112 280L118 279L125 279L131 278L138 278L144 276L151 275L157 273L164 270L171 267L177 263L184 258L190 252L197 246L203 239L210 232L216 226L223 220L229 214L236 210L243 208L249 207L256 208L262 210L269 214L275 220L282 226L288 232L295 239L301 246L308 252L315 258L321 263L328 267L334 270L341 273L347 275L354 276L360 278L367 278L373 279L380 279" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="392" y="202" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">105.1</text><text x="392" y="220" font-size="15" text-anchor="end" fill="#facc15">in 10,000</text><path d="M249 40V284" stroke="#facc15" stroke-width="3"/><text x="249.091" y="304" font-size="15" text-anchor="middle" fill="#facc15">same cut-off</text><rect x="20" y="318" width="20" height="12" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="48" y="329" font-size="15" text-anchor="start" fill="#6aaeff">honest</text><rect x="150" y="318" width="20" height="12" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="178" y="329" font-size="15" text-anchor="start" fill="#fb8b8b">frauds</text></svg>
```

The last line of the first part shows the price of the repair. To equalise mistakes, the cut-off for new accounts rises from 3.0 to 3.9, and recall there falls from 50% to 24%. Fewer honest people stopped, and more victims without protection **in the same group**.

::: teorema Equalising mistakes moves the error elsewhere
Suppose that, in a group, the score of honest payments is normal with mean 0 and deviation $\sigma$, and that of frauds is normal with mean $\delta > 0$ and the same deviation. If the cut-off is chosen to give a mistake rate $\alpha$, recall is $\Phi(\delta/\sigma - z_\alpha)$, with $z_\alpha = \Phi^{-1}(1-\alpha)$. It decreases as $\sigma$ increases.
:::

::: demonstracao
The mistake rate is $1 - \Phi(t/\sigma) = \alpha$, so $t = \sigma z_\alpha$. Recall is $1 - \Phi((t-\delta)/\sigma) = 1 - \Phi(z_\alpha - \delta/\sigma) = \Phi(\delta/\sigma - z_\alpha)$. Since $\Phi$ is increasing and $\delta/\sigma$ falls as $\sigma$ rises, recall falls.
:::

The theorem says where the good way out is. Moving the cut-off trades one harm for another. **Reducing $\sigma$** improves both: more information about new accounts, a confirmation that works for them, a faster review for that group. The expensive way out is the one that solves it.

This is not only theory. José Pombal and colleagues used real account-opening data from a large European bank, with more than 500,000 applications and about 1% of fraud, and injected artificial columns to create each kind of bias [@pombal2022, p. 4]. They found two patterns that serve as a map:

- When a group has **more fraud**, its honest members are stopped more. Hiding the group from the model, in that case, helped to balance the errors [@pombal2022, p. 6].
- When a group's fraud is **harder to tell apart**, at the same rate, its honest members are stopped more and its fraudsters escape more. There, hiding the group made the difference in mistakes **worse** [@pombal2022, p. 6].

The recipe "remove the sensitive column" works in one case and fails in the other. Without measuring by group, you cannot tell which of the two you are in. They also note that, with a small group, the same process comes out sometimes fair and sometimes unfair, by the luck of the draw [@pombal2022, p. 6-7].

The second part of the output shows the size of that luck. With a mistake rate of 1 in 1,000, it takes 23,520 honest people **per group** to see a twofold difference, with an 80% chance of noticing it. To see a 25% difference, more than 280,000. A monthly dashboard that says "no significant difference" for a group of 5,000 people is saying that it cannot see.

## Today's refusal becomes the reason for tomorrow's
A fraud marking travels. In Pix, a marking of founded suspicion stays attached to the person's or company's tax number for **five years**, and other institutions read it [@pixreg, art. 78-HD]. Whoever created it must reject **every** Pix involving that person, as payer or receiver, except returns [@pixreg, art. 89, § 2]. In parallel, banks are obliged to share signs of fraud with one another [@resconj6, art. 2]. The intention is good: someone who deceives one bank should not start afresh next door. The side effect is that a mistake no longer belongs to one bank.

The rules' answer improved in 2026. Resolução BCB 587, from September, made explicit that whoever makes the marking answers for it, must offer a way to contest it, decides within **seven days** and keeps the grounds for the decision. From 1 February 2027, it will also have to **tell** the person about the marking and the channel for requesting a review [@res587, art. 2 and 5]. Until then, someone may be marked without knowing. The resolution on sharing also lets people see what is held about them and correct what is wrong [@resconj6, art. 4].

One question is left for the design, which the rules do not fully answer: when a marking is cancelled, **who redoes the decisions made with it?** Yesterday's score used the wrong sign. So did the model trained last month. Keep, next to each decision, which outside signs carried weight. Without that, the correction reaches the register and never reaches the person.

A similar precaution applies at home. If "has been held before" goes in as a signal, the first unfair hold raises the chance of the second. The signal measures the bank's distrust, and not the customer's behaviour. Use "held and **confirmed** as fraud", or leave it out.

## Putting a person at the end does not repair things by itself
The second floor is this lesson's central promise, and research asks for caution about it. Ben Green gathered the studies on people who oversee algorithms in governments. They tend to disagree at the wrong times, explanations do not improve the correction, and those who are told to consider everything still give more weight to what the machine highlighted [@green2022, p. 8]. Worse: the person's presence gives a sense of safety that permits the use of a bad system, and pushes the blame onto whoever is at the front line [@green2022, p. 9].

An experiment closer to our subject brings a better number. Kasun Amarasinghe and colleagues put three professional fraud analysts in front of real transactions. With the model's score on screen, average time fell from 79 to 51 seconds, and the share of honest payments declined, from 18.7% to 12% [@amarasinghe2022, p. 9]. The explanations added afterwards brought no gain in the main measure. That is three people, and one online shop.

Putting the two together, what separates a real second floor from a rubber stamp can be checked:

1. **The person sees something the model did not.** The phone call, the written history, the customer's answer.
2. **She can say no, and it does not count against her.** A target of cases per hour is a threat in disguise.
3. **She has time.** A median of four seconds per case is a rubber stamp with a chair.
4. **Reversals are counted.** Zero reversals in a month does not prove that the model is right. It proves that nobody is reviewing.

## The simulation and the rule disagree about the end of the deadline
A note of care in reading, about a work this lesson uses. In the simulator by Zeimarani and colleagues, an alert that expires without review is **released** [@pixsim2026, p. 2-3]. The Pix rulebook says that a transaction whose authorisation time went over the maximum **must be rejected** [@pixreg, art. 38, I]. The two models give different losses: in the first, lack of staff becomes fraud; in the second, it becomes unfair refusal.

The figures for expired alerts remain useful, because they do not depend on the outcome. The money losses do not. When you read a study on holding payments, look for that line before copying the conclusion. And look for it in your own bank's code: what happens to the case nobody opened?

# agora
## The late-score plan on one sheet
One page, signed before the first outage. The example is Banco Alameda's, with invented numbers.

| Question | Alameda's answer |
|---|---|
| When does the plan start? | Full score missing at 200 ms, payment by payment |
| What decides in its place? | Reduced score; then amount, what is usual for the account and a new destination |
| Ceiling per payment with no score at all | R\$300 |
| Ceiling per account, adding what went through without a score | R\$500 every 24 hours |
| The bank's ceiling | R\$20,000 an hour of expected loss; above that, only with confirmation |
| Who can be held? | Only with a recorded suspicion, and the screen states the deadline and the option to cancel |
| What happens at the end of the deadline? | Rejected, with a message and an invitation to try again |
| Sign that the plan became routine | More than 2% of payments in 15 minutes: call the engineers |
| Checking afterwards | Late scores within 1 hour; held payments with no outcome within 2 days |
| Owner of the rule and expiry | Director of risk; expires in 6 months or after each outage |

The ceilings stay **out** of any public page and out of code that everyone can read. The person being held is told the kind of reason, and not the limit.

## The message for someone left waiting
Write it before you need it. This one follows what the Pix requirements ask, telling the person about the extra review and offering to cancel [@requisitosux, p. 7], and adds what someone at the chemist's wants to know.

**Your Pix of R\$900 to Ana Lima is under review.** The amount and the destination are unusual for your account. We will answer by 14:32. The money is still in your account.

- *It was me, you can send it.* This speeds up the review.
- *I want to cancel.* You will not be charged.
- *Someone asked me to make this payment.* We will talk to you now.

If the review is not finished by 14:32, the payment will **not** be made, and you can try again or talk to a person on the number on your card.

Three choices in that message have reasons. The time is a clock, and not "soon". The third option speaks to someone who is being deceived at that minute, without accusing anyone. And the reason is true and does not reveal the limit.

## Exercises
::: exercicio 1. A thousand flags
In 1 million payments, the fraud rate is 0.02%. The model catches 70% of frauds and is mistaken about 0.05% of honest payments. How many honest people are held for each fraud caught? What is the precision?
:::
::: solucao
Frauds: 200. Caught: 140. Honest: 999,800, and 0.05% of them is about 500. That is 3.6 honest people per fraud caught. Precision: $140/640 \approx 22\%$. Note that the fraud rate here is twice the one used in the text, and the mistake rate is half.
:::

::: exercicio 2. The model that is "99.8% right"
A company offers a model with 99.8% accuracy. Fraud is one in 10,000. Compare it with a model that never flags anyone.
:::
::: solucao
Never flagging anyone gets only the frauds wrong: accuracy of 99.99%. The model on offer is wrong **twenty times more often** (0.2% against 0.01%). That does not prove it useless, because the errors are of different kinds. It proves that accuracy is no good for comparing. Ask for recall and mistake rate, measured on your bank's data and from a period after training.
:::

::: exercicio 3. The delay that accuses
The score is late for 0.5% of honest payments and 4% of frauds. The base rate is one in 10,000. (a) What is the chance of fraud among late ones? (b) If holding costs R\$15 and a fraud that gets through costs the amount of the payment, above what amount is it worth holding? (c) And if the team uses the base rate?
:::
::: solucao
(a) The odds are multiplied by $4/0.5 = 8$. From one in 10,000 they go to about eight in 10,000, or 0.08%.

(b) It is worth holding when $p\,v > (1-p)\,15$. With a chance of 0.0008, $v > 15/0.0008$, about R\$18,750.

(c) With the base rate, the limit would come out near R\$150,000. The team would let through eight times more money per payment than its own criterion says.

The high limit is surprising. It says that, on lateness alone, it is almost never worth holding **a person**. The plan needs another signal, such as the reduced score, and not more people at the desk.
:::

::: exercicio 4. The silence of the refused
Of 400 refused payments, 90 were confirmed as fraud, 130 as honest and 180 had no answer. The team calls 60 of the silent ones, drawn at random, and finds 45 honest. What can be said now?
:::
::: solucao
Before: the share refused by mistake was between $130/400 = 32.5\%$ and $310/400 = 77.5\%$. With no new assumption, the certain interval is now $175/400 = 43.75\%$ to $295/400 = 73.75\%$, because 120 silences remain.

Since the 60 were **drawn at random**, you can go further: about 75% of the silent ones are honest, and the central estimate is $(130 + 0.75 \times 180)/400 \approx 66\%$, with the uncertainty of a sample of 60. Two caveats: those who did not pick up the phone are part of the problem, and a person can lie on the phone. The random draw is what permits the sum. Sixty chosen from those who called to complain would not.
:::

::: exercicio 5. The Friday outage
The outage lasts 90 minutes. Cases reach the desk at 12 a minute, with 48 analysts and 6 minutes per case. The deadline is 30 minutes. From which minute do cases start to expire? How many expire if the rule does not change?
:::
::: solucao
The desk finishes $48/6 = 8$ a minute. The longest wait is $30 - 6 = 24$. So $t^* = 24 \times 8/(12-8) = 48$ minutes.

Those arriving between 48 and 90 find a wait of over 24 minutes. That is $42 \times 12 = 504$ cases. If an expired case leaves the queue without being served, the desk stays busy with cases near the limit, and some of the 504 are saved: the desk serves 8 a minute and loses the 4 in excess, about 168. The answer depends on the **order of service and on what is done with expired cases**, and that is why the sheet has to say so. The change of rule should come before minute 48, and not after the first complaint.
:::

::: exercicio 6. How much the second floor can save
Prove that, if the second floor releases a share $r_H$ of the honest payments and $r_F$ of the frauds it received, the chance of fraud among those it **keeps** is higher than among those it received if, and only if, $r_H > r_F$. What does this say about a second floor that releases at random?
:::
::: solucao
Let $f$ and $h$ be the numbers of frauds and honest payments received. The ratio of fraud to honest goes from $f/h$ to
$$ \frac{(1-r_F) f}{(1-r_H) h} . $$
It increases if, and only if, $(1-r_F)/(1-r_H) > 1$, that is, $r_H > r_F$ (assuming $r_H < 1$). Releasing at random gives $r_H = r_F$, and the ratio does not change: it spends time, shortens the queue and does not improve the decision. Measuring $r_H$ and $r_F$ separately is the test of whether the desk sees something the model did not.
:::

## A qualifying case
::: exercicio 7. The night at Cooperativa Ipê Roxo
The cooperative, which is fictional, processes 50,000 Pix payments a day. Estimated fraud is one in 10,000. The facts:

- The model catches 70% of frauds and is mistaken about 0.2% of honest payments.
- Three analysts work from 8 a.m. to 10 p.m. Each case takes 10 minutes. A fifth of payments happen between 10 p.m. and 8 a.m.
- The legal team holds that article 20 of the LGPD does not apply, because a person clicks "confirm". The median time for that click is 4 seconds.
- The board proposes that, at night, everything scoring 0.95 or more be rejected automatically, "because nobody is watching".
- Accounts opened less than three months ago are held five times more often. The data team replies that the model "does not use age or income".
- Six in every ten people refused never answer the notice.
- The scoring service is down for about 40 minutes on the fifth working day, when salaries are paid. During those minutes, everything is approved.

Write the recommendation on one page, with the sum that supports it and what you still need to know.
:::
::: solucao
There is no single answer. A good one goes through these points.

**The day's sum.** There are 5 frauds a day. The model catches 3.5 and holds 100 honest people. Precision near 3%. At night there are about 21 cases, 20 of them honest.

**The board's proposal fails on arithmetic before it fails on law.** Rejecting automatically at night refuses almost only honest people. What is missing is the precision **above 0.95**, which nobody reported, and that is the first question. Even with high precision there, the score raises a suspicion and does not give it a foundation.

**The night is already an automatic rejection, with nobody having decided it.** The deadline is 60 minutes at that time, and nobody is working. Every case expires, and expiring means rejection. Twenty-one cases of 10 minutes are three and a half hours of work. One person on duty can manage on average. The cheaper alternative is to send medium scores to the member for confirmation and keep the person for the rest.

**Four seconds is not a review.** If the person sees nothing beyond the score and changes no decision, it becomes hard to maintain that the decision is not solely automated. The lesson does not settle the legal argument. It recommends acting as if the article applied: a path for review, clear information, a record of reversals.

**"It does not use age" answers the wrong question.** The fivefold difference is a fact, and the cause may be the more spread-out score of new accounts. There may also be more fraud among them. The two causes call for opposite remedies, and the test that separates them is to measure mistakes and recall by group, with mature labels.

**Six silences in ten** leave the rate of mistaken refusals almost unknown. Calling a random sample costs little and changes the conversation.

**The fifth working day is predictable.** Approving everything at a known time is the most dangerous plan in the case. Use the reduced score, ceilings per account and extra capacity on that day.

**Marking criteria.** Base-rate sum done and used to turn down the proposal (3 points). Noticing that the night already rejects on its own (2). Separating the two causes of the difference between groups and proposing the test (2). A plan for the fifth working day with a ceiling that does not depend on the rate (1). Treating silences as an interval, and not as precision (1). Saying what is still unknown and what belongs to the legal team (1). Answers that solve the case with "a better model" lose points.
:::

## A small piece of research you can do
**Question.** How often do your system's decisions go out without the full information, and does anyone notice?

**Method.** Choose a service that decides something about people within a short deadline. For two weeks, record for each decision which sources answered and how long they took. In a test environment, switch off one source at a time and compare the decisions with those of an ordinary day, on the same requests.

**Data.** For each source, the share of decisions made without it and the share of decisions that changed.

**What the result allows.** Ranking the sources by the effect they have, and finding those that go missing in silence. A source whose absence never changes anything is a candidate for leaving the path.

**Threats to validity.** Test requests do not have the mix of real ones. Switching off one source at a time does not show what happens when two fail together. And decisions that changed are not decisions that got worse: to know that, you have to wait for the labels.

# lembrar
## What is firm and what is a bet
| Statement | What it rests on |
|---|---|
| With very rare fraud, precision depends almost only on the mistake rate | Arithmetic, proved |
| A calibrated score, in time, does not make the decision worse on average | Proof in this lesson |
| Without an answer from the refused, there is only an interval for the error | Proof in this lesson |
| Reject when suspicion is founded or when the deadline has passed | Rule, read on 29 December 2026 |
| A reduced model beats filling in gaps | 15 data sets, none on fraud |
| Spreading staff by time of day cuts expired cases | One simulation, not peer reviewed |
| People review well when they see something new and have time | This lesson's inference, from studies with few participants or from another field |

## Today's debate: how much friction should a payment have?
**For more time.** The scam that persuades the victim leaves no technical trace, and only a conversation undoes it. The United Kingdom went in that direction. A 2024 regulation allowed banks to delay a payment for up to **four working days**, with reasonable grounds for suspicion, in order to speak to the customer or to third parties. The government explained, in its note on the near-final version, that the bank must say that there is a delay, why, and what the person can do [@hmt2024, p. 9]. That is far more than Pix's 30 or 60 minutes.

**Against.** Four days without being able to pay the rent is a certain harm, to avoid a probable one. With a precision of 7%, thirteen in every fourteen waits fall on someone who did nothing. And a long deadline reduces the pressure to have people at the desk.

**This lesson's reading.** Time helps only if it is used to learn something new. Half an hour with a phone call is worth more than four days of queueing. Before asking for a longer deadline, measure how much of the current one is review and how much is waiting.

## Hold by a fixed limit, or decide with the queue in view?
The second discussion is technical. A fixed limit is the better one to explain and to audit. A rule that tightens with the queue makes better use of a team when it is small. In the simulation by Zeimarani and colleagues, with ample staff the fixed limit lost less money. With half the team, the two were tied. An advantage of the adaptive rule, which had appeared with four analysts, was **not confirmed** when the authors repeated it with new random draws [@pixsim2026, p. 14-15]. They published the failure, and that gives more confidence in the rest.

There is a cost the simulation does not measure. With a rule that looks at the queue, two identical payments meet different fates depending on the hour. Explaining that to the person who was held, or to an auditor, is harder.

## Open problems
::: aberto Who should go to which analyst
The FiFAR data set was published because there was no public base for studying how to share cases between people and models with limited capacity. It has 50 **synthetic** analysts [@alves2023, p. 1]. **Investigate:** repeat with records from real analysts, with consent. **Threat:** analysts who know they are being watched change their pace.
:::
::: aberto When to update, with late labels
Kothandaraman compares calendars and alarms with a single update allowed and warns that the result does not prove calendars are better in general [@kothandaraman2026, p. 1]. **Investigate:** repeat with several updates and with labels that arrive bit by bit, as in Pix. **Threat:** synthetic data has the delay someone programmed.
:::
::: aberto Guarantees when the decision erases the outcome
Recent methods promise to control error under certain conditions of regularity. Refusing a payment breaks those conditions, because nobody ever sees what would have happened. PixSim's authors point this out and keep the truth of each simulated transaction so that it can be tested [@pixsim2026, p. 4]. **Investigate:** how much random approval is needed to recover a guarantee. **Threat:** approving a suspicious payment by lot has a victim on the other side.
:::

## For Monday morning
1. Ask for yesterday's log and count how many decisions went out without the full score. If nobody can answer, start there.
2. Ask what happens to the held case nobody opened. Read it in the code, and not in the document.
3. Divide held payments by confirmed ones. Say the number aloud as people: "twelve honest people for each scam".
4. Measure the median time of each review and the number of reversals this month.
5. Read the message a held person receives. Read it standing up, in a hurry, like someone at the till.

## What would change this lesson's mind
- An experiment with real analysts showing that a quick review, with no new information, corrects mistakes as well as a slow one.
- A regulation from the data protection authority that defines review, or a solely automated decision, in another way.
- A change by the Central Bank in what happens at the end of the authorisation deadline.
- Public data showing that most of those refused in silence really were frauds. Haste in refusing would be more defensible, and the second floor, smaller.

When not to use this design: if the decision can wait minutes without harming anyone, do not put it inside the authorisation. The best late-score plan is not to have a short deadline where it serves no purpose.
