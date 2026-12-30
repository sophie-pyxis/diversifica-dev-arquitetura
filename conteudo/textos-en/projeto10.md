# ideia
## A dossier is a list of promises, and each one has an owner
The first pass took a change from request to production with four numbers: a peak of 3,000 per second, the loss of one zone, at most 0.5% errors and recovery in 20 minutes. What remains is to ask where each number comes from, what it assumes and who signs it.

::: definicao Requirement, assumption and owner
A **requirement** is an inequality you can check: error of the new version $\le 0.5\%$; recovery time $\le 20$ minutes. Each one depends on **assumptions**, such as "failures are independent" or "someone answers within 5 minutes". The **owner** is the person who can change the number and who answers for it if it is not met. A requirement with no owner is a wish with a unit of measurement.
:::

The technical design takes care of the inequalities. This text takes care of the assumptions too, because almost all of them are about people: who decides at 3 am, who opens an access, who asks the supplier for more capacity, who accepts a little more error to meet a date.

## Six people and one request
Alameda Bank is fictional, as are the people and the two suppliers, Nimbo and Cirro.

| Who | What they do | What they want | What they fear |
|---|---|---|---|
| **Nadir** | owns the payments platform project; you work with her | a platform that stands up after the launch | signing numbers that do not depend on her |
| **Tadeu** | an engineer; has run systems on Nimbo for eight years and is on the on-call rota | Nimbo, which he knows | being a beginner again, at night, on a payments system |
| **Quitéria** | answers for security | Pix isolated, and access with an end date | a leak with her name on the approval |
| **Noemi** | looks after purchasing and contracts | a choice she can justify | signing for three years without knowing how to leave |
| **Valdir** | coordinates the on-call team | rested people and a button that works | a handsome launch that breaks the team |
| **Ingrid** | runs the payments department | the launch on 1 March | explaining a second postponement to the board |

Read the fear column before the request column. None of them is wrong, and the six do not fit into the same design unless someone gives way.

## "Limit" means three things in this room
The word comes up in every project meeting, and each person hears something different. Separating the three avoids half of the arguments.

| Limit | The question | Who can change it |
|---|---|---|
| **of capacity** (quota) | how much does the supplier let us use? | the supplier, on request |
| **of error** | how much fault do we accept before turning back? | whoever answers for the customer and whoever answers for operations |
| **of access** | who can do what, where and until when? | security, with whoever is asking |

All three have the same shape: a number, an owner and a cost on both sides. Too tight, and it blocks people at work. Too loose, and it lets through what should have stopped. That is why they are negotiated. Only what regulation fixes stays off the table, and the next section shows that even this has to be read with care.

## What regulation takes out of the negotiation
Resolution CMN 4.893, from Brazil's National Monetary Council, asks, for communication on the financial system's network, for the Pix environment to be physically and logically isolated from the other systems, with a dedicated, separate instance when contracted cloud is used. It also asks for multiple factors for administrative access, and forbids service providers from having access to the private keys used to sign messages [@cmn4893, article 3-A].

That settles one argument before it begins: "putting Pix in the account that already exists" is not a cheap option, it is an option outside the rule. And it opens another: what counts as "physical" in a rented cloud is an interpretation, and the one who makes it is the compliance team, in writing. This lesson is not legal advice. The habit it teaches is to separate into three lists what is **required**, what is **house policy** and what is **preference**. A great deal of preference dresses up as a requirement when the meeting heats up.

# imagine
## The bus does not choose the garage, and nobody drives alone
The new route from the first pass gets the essentials right: measure, rehearse empty, start with a single bus. It hides three people.

- **Whoever sold the buses.** The model decides the parts, the workshop and who knows how to repair it. Changing supplier after three years is not changing buses: it is changing garages.
- **Whoever holds the key to the gate.** The 5 am rehearsal happens only if someone opens up. If the request arrives at 4.50, the blame will fall on whoever keeps the key.
- **Whoever drives in the second week.** The empty test measures the streets. It does not measure the driver on the tenth day in a row.

The analogy also misleads on a technical point. A broken bus stops on a hill, and everyone sees it. A bad version of software keeps moving, with 1% errors, and shows up only for whoever counts.

# preveja
## "Our choice was technical"
Ask a team why it chose a technology and attributes will come: performance, cost, scale. Klara Borowa and colleagues asked 63 practitioners in a more open way and interviewed 13. The most cited reason was ease of development, given by 23 of them. Prior knowledge tied with performance, at 14 each, 22%. Portability, which is the ability to leave, was mentioned by 2 [@borowa2023, p. 8 and 9].

The study does not treat familiarity as a flaw. It is information: people who know a tool make fewer mistakes at the start. The problem is when it **does not appear in the minutes**. A criterion nobody declares can be neither weighed nor challenged.

There is a second reason that is rarely said aloud. In another survey, with 591 professionals, 82% of those in technical roles believed that using trending technology makes them more attractive to future employers, and 60% of those who hire admitted that fashion influences the job adverts [@fritzsch2021, p. 5]. It is a convenience sample, and a belief is not a choice. Notice the incentive, though: the career of the person deciding and the interest of the organisation can point in different directions, with no bad faith on anyone's part. In Tadeu's case, the pull is towards the known. In someone else's, it would be towards the new.

## "A lunch does not change my opinion"
Nimbo invited Tadeu to a three-day event, with travel and hotel, a month before the decision. He told Nadir straight away, and is convinced that it carries no weight.

Medicine has studied a small version of this scene. Among almost 280 thousand doctors in the United States, those who received **one** meal paid for by the maker of a drug prescribed that drug more than their colleagues did. The average value of the meal was under twenty dollars. The odds ratio ran from 1.18 to 2.18 depending on the drug [@dejong2016]. It is an association: the maker may invite those who already prescribed. The authors say so in so many words, and we read only the abstract.

The study does not prove that Tadeu will be influenced. It shows that "I am not influenced" is not a measurement. Since the doubt cannot be settled inside anybody's head, settle it outside: the bank pays for the trip, or it waits until after the signature.

## "They are going to say no"
Nadir put off the access request for two weeks, because she is certain that Quitéria will refuse. The prediction has a known bias. A review of studies in which participants made requests to more than 14 thousand strangers found that people who ask underestimate the chance of hearing yes by 48% on average. The reason proposed is that the person asking does not notice how awkward it is to refuse [@bohns2016].

Use it with care. They were small requests, face to face, and we read the abstract. Quitéria's job includes saying no, which changes the odds. And the mechanism itself carries an ethical warning: if people accept out of awkwardness, **a yes extracted at the door of the room is worth little**. Ask early, in writing, with room for a refusal. What the study knocks down is postponing out of certainty.

## "If it goes wrong, the blame will fall on whoever chose differently"
Florian Artinger and colleagues asked 950 managers in a public administration about the ten most important decisions of the past year. On average, 2.5 of them had been **defensive**: the person knew which option was better for the organisation and chose another, which protected them. The cause that stood out most was the way the team treats failure, looking for someone to blame or looking for a cause [@artinger2018]. We read the abstract. These are people's own answers, in a single public body.

Choosing a supplier is a natural home for this phenomenon. Staying with the best known one rarely earns a reprimand. So the minutes need a sentence that makes the choice defensible **in either direction**: what the options were, what was known, who decided and what would change it.

# rodar
## Seventeen minutes on average, and twenty-two per cent past the limit
The dossier from the first pass adds four steps: notice 5, decide 5, scale 4, check 3. That makes 17, and the limit is 20. But each step varies, and the RTO is a promise about the bad day. Valdir supplies what the on-call team knows by heart, in chances made up for the lesson: two times in ten, deciding takes 12 minutes, because someone with authority has to be found.

If the steps are independent, the distribution of the total is the **convolution** of the distributions: for each total, you add the products of the combinations that lead to it. With few values, the exact sum can be done.

```python rodar
from fractions import Fraction as F


def add(a, b):
    c = {}
    for x, p in a.items():
        for y, q in b.items():
            c[x + y] = c.get(x + y, 0) + p * q
    return c


def die(text):
    """'3:5 5:3 11:2' = 3 min in 5 of 10 times, and so on."""
    pairs = [t.split(":") for t in text.split()]
    return {int(m): F(int(v), 10) for m, v in pairs}


notice = die("3:4 5:4 9:2")
decide = die("2:5 5:3 12:2")
agreed = die("1:8 3:2")
scale = die("3:5 4:3 6:2")
check = die("2:4 3:4 5:2")


def report(name, steps):
    total = {0: F(1)}
    for step in steps:
        total = add(total, step)
    mean = sum(m * p for m, p in total.items())
    within = sum(p for m, p in total.items() if m <= 20)
    print(
        f"{name}: mean {float(mean):.1f} min,",
        f"within 20 in {float(within):.1%},",
        f"worst {max(total)}",
    )


report("someone decides on the spot", [notice, decide, scale, check])
report("decision agreed beforehand ", [notice, agreed, scale, check])
```

The average is the same as in the dossier, close to 17. And the limit is met 77.8% of the time. A sum of averages says nothing about the risk of overrunning.

Now the important part. The program changes **one** step, the decision, and nothing in the infrastructure. If the authority to move region is agreed beforehand, the limit is met 98.6% of the time. No new machine buys that.

```svg alt="Minutes to recover, in four bands. Deciding on the spot, 22% of times go past 20 minutes. With the decision agreed beforehand, 1%" legenda="Solid bar: someone decides on the spot. Outlined bar: decision agreed beforehand. Look at the last band, outside the 20-minute limit. Invented chances."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M300 40V240" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="300" y="30" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">limit: 20 min</text><path d="M16 212H384" stroke="#4b5b6b" stroke-width="2"/><rect x="22" y="172" width="34" height="40" rx="3" fill="#6aaeff"/><text x="39" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">17%</text><rect x="64" y="99" width="34" height="113" rx="3" fill="#0f1419" stroke="#34d399" stroke-width="3"/><text x="81" y="93" font-size="15" text-anchor="middle" fill="#e6edf3">47%</text><text x="60" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 12</text><rect x="116" y="115" width="34" height="97" rx="3" fill="#6aaeff"/><text x="133" y="109" font-size="15" text-anchor="middle" fill="#e6edf3">40%</text><rect x="158" y="120" width="34" height="92" rx="3" fill="#0f1419" stroke="#34d399" stroke-width="3"/><text x="175" y="114" font-size="15" text-anchor="middle" fill="#e6edf3">38%</text><text x="154" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">13 to 16</text><rect x="210" y="163" width="34" height="49" rx="3" fill="#6aaeff"/><text x="227" y="157" font-size="15" text-anchor="middle" fill="#e6edf3">21%</text><rect x="252" y="180" width="34" height="32" rx="3" fill="#0f1419" stroke="#34d399" stroke-width="3"/><text x="269" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">13%</text><text x="248" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">17 to 20</text><rect x="304" y="159" width="34" height="53" rx="3" fill="#fb8b8b"/><text x="321" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">22%</text><rect x="346" y="209" width="34" height="3" rx="3" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="363" y="203" font-size="15" text-anchor="middle" fill="#e6edf3">1%</text><text x="342" y="234" font-size="15" text-anchor="middle" fill="#fb8b8b">21 or more</text><rect x="40" y="258" width="16" height="16" rx="2" fill="#6aaeff"/><text x="62" y="271" font-size="15" fill="#e6edf3">on the spot</text><rect x="212" y="258" width="16" height="16" rx="2" fill="#0f1419" stroke="#34d399" stroke-width="3"/><text x="236" y="271" font-size="15" fill="#e6edf3">agreed before</text></svg>
```

What stands between the first line and the second is a half-hour conversation between Valdir and Ingrid. Today, only she can authorise the move to another region, because coming back is expensive and customers notice. She is right to want control. He is right not to want to wake a director at 3 am to confirm what the dashboard shows.

The agreement the two of them reach: the person on call decides alone **when three written conditions are true** (two zones with errors above the limit for 3 minutes, a healthy warm standby, no data change in progress). Outside them, they ring. Ingrid gets the message in the same minute and does not question the decision that night. The cost is real: at some point, someone will move region without needing to, and the director will have to stand up in public for a decision she did not take.

The model assumes independent steps. In a big outage they are not: whoever is slow to notice tends to be slow to check. Treat the 98.6% as a ceiling until the rehearsal measures it.

## How many zones? The sum has a valley floor
The first pass showed that three zones, with capacity to lose one, call for 50% extra. Where does that number come from, and why not four zones?

::: teorema The spare capacity for losing a zone
With peak $P$ and $N \ge 2$ equal zones, each zone needs $P/(N-1)$ so that the remaining $N-1$ can serve everything. The capacity running is $P\,\frac{N}{N-1}$, and the spare is $\frac{1}{N-1}$ of the peak. If each unit of capacity costs $c$ and each zone has a fixed cost $f$, the cost $C(N) = cP\frac{N}{N-1} + fN$ has its minimum, with $N$ treated as a real number, at $N^* = 1 + \sqrt{cP/f}$.
:::

::: demonstracao
With one zone lost, $N-1$ remain, and the condition $(N-1)\,x \ge P$ gives $x \ge P/(N-1)$. The spare is $\frac{N}{N-1} - 1 = \frac{1}{N-1}$. For the minimum, write $\frac{N}{N-1} = 1 + \frac{1}{N-1}$. Then $C'(N) = -\frac{cP}{(N-1)^2} + f$, which is zero when $(N-1)^2 = cP/f$. The second derivative, $\frac{2cP}{(N-1)^3}$, is positive for $N > 1$, and the point is a minimum.
:::

```python rodar
from math import sqrt

PEAK, PER_THOUSAND, FIXED = 3000, 20, 9


def cost(zones):
    """Thousands a month: capacity to lose one zone,
    plus the fixed cost of each zone."""
    running = PEAK / (zones - 1) * zones
    return running / 1000 * PER_THOUSAND + FIXED * zones


for zones in (2, 3, 4, 5, 6):
    spare = zones / (zones - 1) - 1
    print(f"{zones} zones: spare {spare:4.0%},", f"cost {cost(zones):6.1f} thousand")
A = PEAK / 1000 * PER_THOUSAND
print("bottom of the curve near", round(1 + sqrt(A / FIXED), 2))
```

Four zones come out 1 thousand cheaper than three, less than 1%. The valley floor is shallow, and at that point the sum stops being in charge. The team already runs three, the chosen region offers three, and Valdir would have one more to rehearse. Three it is, and the dossier says why: **when the difference is smaller than the error of the estimate, decide by what people can operate**.

The capacity has to be running before the failure. The AWS documentation calls this static stability and gives the reason: creating machines in the middle of a failure depends on the control plane, which may be in trouble at the same time [@awsestatica2026].

## Who chose the 0.5% error limit?
Ingrid prefers a loose limit, so that the launch does not stop for nothing. Valdir prefers a tight one, because he is the one who deals with the consequences. The discussion went round in circles for a week, until someone did the sum.

A good version fails 0.1% of the time for reasons that are not its own. The bad one fails 1%. You look at $n$ requests, and the release stops if errors go past the limit. There are two ways of being wrong: stopping a good version and letting a bad one through. Both come from the binomial distribution.

```python rodar
from math import exp, lgamma, log


def up_to(k, n, p):
    """Chance of at most k errors in n requests."""

    def one(i):
        return exp(
            lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) + i * log(p) + (n - i) * log(1 - p)
        )

    return sum(one(i) for i in range(k + 1))


GOOD, BAD = 0.001, 0.010
print("requests | limit | false stop | slips through")
for n in (200, 1000, 5000):
    for limit in (0.002, 0.005):
        k = int(n * limit)
        false_stop = 1 - up_to(k, n, GOOD)
        slips = up_to(k, n, BAD)
        print(f"{n:8} | {limit:5.1%} | {false_stop:10.2%} |", f"{slips:13.2%}")
```

Read the table in pairs of rows. With 200 requests, any limit is poor: the 0.5% one lets the faulty version through four times in ten. With 5,000, both limits are right almost always. **They were fighting over the limit, and what decided was the number of requests observed.**

The cell in the first wave receives 150 requests a second at peak, and 5,000 take 33 seconds. At 4 am, with 1% of that traffic, they take close to 56 minutes. The agreement changes shape: the limit stays at 0.5%, as Ingrid wanted, and the wave moves on only after 5,000 requests, as Valdir needed. The cost is speed: releasing in the small hours, which looked safer, became much slower.

Two warnings. The model assumes independent errors, and real errors come in bursts, so 5,000 requests tell you less than it seems. And some faults are not about errors but about value: a double charge answers "success".

## Waves protect only against what shows up in time
How long should you wait between waves? It depends on when the fault appears.

```python rodar
CELLS, REQUESTS_MIN = 20, 180_000


def exposed(waves, wait, delay):
    """Requests that go through a bad version until roll-back.
    The fault shows `delay` minutes after the first wave."""
    total = 0
    for i, cells in enumerate(waves):
        start = i * wait
        end = min(start + wait, delay)
        if i == len(waves) - 1:
            end = delay
        if end > start:
            total += (end - start) * cells / CELLS
    return round(total * REQUESTS_MIN)


for delay in (5, 45):
    print(f"fault visible in {delay} min")
    for name, waves, wait in [
        ("all at once       ", [20], 0),
        ("1-3-10-20, 10 min ", [1, 3, 10, 20], 10),
        ("1-3-10-20, 60 min ", [1, 3, 10, 20], 60),
    ]:
        print(f"  {name} {exposed(waves, wait, delay):>9,}")
```

If the fault appears within 5 minutes, the first wave deals with it, and waiting longer does not help. If it takes 45 minutes, waits of 10 let 3.96 million requests through, almost half of what would go through with no waves at all. Waits of an hour cut that to 405 thousand.

Microsoft described the system that decides on Azure's releases. Most catastrophic problems appeared within the first hour, and the text shows one case noticed more than 32 hours later. So the system watches two windows, a fast one and another of 30 days [@li2020, p. 5 and 6 of the file]. The paper also tells how trust was built: teams went from doubting the tool's decisions to enforcing them, and the authors point to false alarms as what makes people stop listening [@li2020, p. 3 of the file]. It is the account of those who built it.

A one-hour wait between four waves takes the release to three hours, plus the last observation. Ingrid asks whether every change needs all that. It does not: Nadir proposes short waits for a change of wording and long ones for whatever touches balances. Whoever releases does the classifying, and a second person checks it.

# linhas
## Ask for access as if you were writing a contract
To measure the waves, Nadir needs to read metrics and logs from the Pix trial environment. The official route takes ten days. The launch is five weeks away, and she has already lost two waiting for courage.

| Path | What it gains | What it costs |
|---|---|---|
| Ask for "administrator access to the environment", which covers everything | a single request | Quitéria refuses, rightly, or approves and is left with a risk nobody sized |
| Use Valdir's account, "only today" | it starts now | the log lies about who did what; if something happens, the responsibility falls on him |
| Ask for exact actions, place and time, with proof that the rest stays closed | a request Quitéria can read in two minutes | Nadir has to find out first what she really uses; if she forgets something, she asks again |

The second option is the most common, and the lesson is clear: do not do it. Besides breaking the house rule, it takes from Valdir the protection that the log gives him.

The third path fits in a small program. It simulates a policy and is not that of any supplier.

```python rodar
from datetime import datetime, timedelta

START = datetime(2027, 2, 1, 9, 0)
REQUEST = {
    "who": "nadir",
    "actions": {"read-metric", "read-log"},
    "where": "pix-trial/",
    "until": START + timedelta(hours=8),
}


def allowed(request, who, action, resource, when):
    return (
        who == request["who"]
        and action in request["actions"]
        and resource.startswith(request["where"])
        and START <= when < request["until"]
    )


at_11, at_18 = START.replace(hour=11), START.replace(hour=18)
cases = [
    (True, "nadir", "read-metric", "pix-trial/queue", at_11),
    (False, "nadir", "sign", "pix-trial/queue", at_11),
    (False, "nadir", "read-log", "pix/queue", at_11),
    (False, "nadir", "read-metric", "pix-trial/queue", at_18),
    (False, "tadeu", "read-metric", "pix-trial/queue", at_11),
]
for expected, who, action, resource, when in cases:
    got = allowed(REQUEST, who, action, resource, when)
    assert got == expected, (who, action, resource)
    print("yes" if got else "no ", who, action, resource, f"{when:%Hh}")
```

The four lines of the request are who, what, where and until when. What makes it good is the **four refusals** that were tested: signing, reading production, using it after 6 pm, use by another person. Whoever asks shows that they have already thought about what could go wrong. Whoever approves does not have to imagine it alone.

The text that goes with it is short: "Quitéria, I need to measure the waves of the Pix trial on 1 February, from 9 am to 5 pm. The request below only reads, only in the trial, and ends by itself. I tested four things it does not allow. What is missing for you to feel comfortable? If you would rather I looked at it together with someone from your team, that works too."

Quitéria answers with a condition Nadir had not seen: the trial logs may contain Pix keys of employees who ran tests, and that is personal data. The access comes through in a day, with the fields masked. **The objection improved the request.** That is why it opens with the question, not with the hurry.

## What is known about the people on both sides of the counter
**On the side of those who ask.** Iacovos Kirlappos, Simon Parkin and Angela Sasse analysed 118 interviews in a large multinational. Everyone showed they knew that the information in their work matters, and 108 described measures they took on their own to protect it. When the official rule did not fit the work, they invented another, with their line managers taking part. The authors call this shadow security. It does not come from carelessness, and even so it protects badly: each team invents its own, and the official department never finds out [@kirlappos2014, p. 3, 5 and 6].

**On the side of those who approve.** Jonas Hielscher and colleagues interviewed 14 security managers and consultants, with twenty years of experience on average, linked to organisations based in German-speaking countries. They knew that security gets in the way of work and that this creates risk. They hardly measured that friction, and said they had no room to deal with it, because they are held to compliance [@hielscher2023, p. 1, 7 and 9]. The study cannot be generalised, and its own authors say so. It changes the reading of the scene: when Quitéria looks rigid, she may be tied to an indicator that nobody negotiated with her.

**Discontent is part of security.** Rodrigo Hickmann Klein, in a master's dissertation at PUCRS, in Brazil, found a relationship between the discontent of the people who use the systems and secure behaviour [@klein2014]. We read the abstract, which does not give the size.

The consequence for the design: the ten-day wait is a **poor** security control, and that can be shown to Quitéria in her own language. Each day in the queue pushes people towards the borrowed account. Nadir proposes a fast track, of one day, for requests that only read, only in the trial and expire by themselves, with a monthly review by sample. Quitéria accepts for two months, and says she will close it if she finds one request wrongly classified. That is fair.

## Saying "I prefer" out loud
Now the supplier. Noemi asks for a scoreboard. The team agrees on five criteria, with weights before scores, and arrives at this.

```python rodar
from fractions import Fraction as F

SCORES = {
    "recovery in 20 min": (4, 4),
    "separate instance": (4, 4),
    "cost over 3 years": (3, 4),
    "leave in 6 months": (2, 4),
    "team already runs it": (5, 2),
}
WEIGHTS = {
    "recovery in 20 min": 30,
    "separate instance": 25,
    "cost over 3 years": 20,
    "leave in 6 months": 10,
    "team already runs it": 15,
}


def board(weights):
    total = sum(weights.values())
    return [F(sum(weights[c] * SCORES[c][i] for c in weights), total) for i in (0, 1)]


nimbo, cirro = board(WEIGHTS)
print(f"Nimbo {float(nimbo):.2f}  Cirro {float(cirro):.2f}")
for criterion in WEIGHTS:
    rest = {c: p for c, p in WEIGHTS.items() if c != criterion}
    a, b = board(rest)
    lead = SCORES[criterion][0] - SCORES[criterion][1]
    if lead == a - b or (a - b) * lead >= 0:
        print(f"{criterion:21} no weight changes the winner")
        continue
    w = (b - a) / (b - a + lead)
    print(f"{criterion:21} ties at weight {float(w):.0%}")
```

Nimbo wins by 3.75 to 3.70. Hasty minutes would say "winner: Nimbo". Read the lines that follow. For each criterion, the program asks: at what weight would the two tie, if the others kept their proportions to each other? The criterion "team already runs it" weighs 15% and ties at 14%. **The whole decision rests on one percentage point of familiarity.** Here is how the sum works: if $D$ is the lead on the other criteria and $G$ the lead on the criterion under examination, the score is $(1-w)D + wG$, and it is zero at $w = D/(D-G)$.

```svg alt="Line of the lead held by Nimbo against the weight of familiarity. Below 14% Cirro wins; above it, Nimbo. The team used 15%" legenda="Move to the right: the more weight on what the team already runs, the more Nimbo leads. The point used sits right beside the tie."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="50" y="36" width="330" height="94" fill="#16304f" fill-opacity=".5"/><rect x="50" y="130" width="330" height="86" fill="#123a2e" fill-opacity=".6"/><text x="62" y="60" font-size="16" fill="#6aaeff" font-weight="700">Nimbo wins</text><text x="368" y="204" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">Cirro wins</text><path d="M50 130H380" stroke="#a9b7c6" stroke-width="2"/><path d="M50 201L380 44" stroke="#facc15" stroke-width="4"/><circle cx="199" cy="130" r="6" fill="#0f1419" stroke="#facc15" stroke-width="3"/><circle cx="215" cy="122" r="6" fill="#facc15"/><text x="189" y="120" font-size="15" text-anchor="end" fill="#facc15">tie: 14%</text><text x="225" y="152" font-size="15" fill="#e6edf3">used: 15%</text><text x="50" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="380" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">30%</text><text x="215" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">weight of “team already runs it”</text></svg>
```

Nadir could use this to beat Tadeu in the meeting. Instead, she shows it to him first: "Nimbo wins because you know it. That is a real reason, and I want to write it down as such. Will you help me put a price on it?".

Tadeu relaxes a little. He was expecting to hear that he was attached to it. And he names the price: "three months until I can answer for Cirro at night without fear. And I do not want to be the only person who knows". The second sentence was the most important of the week, and nobody would have heard it in a debate about which cloud is better.

There is a technique for this, tested on a small scale. Borowa and colleagues trained architects to list drawbacks of their own solution, consider more than one option and name risks. Across 16 pairs compared, the share of biased statements fell from 50% to 23%. The training reduced fixation on the first idea and optimism; it did not detectably reduce the search for confirmation. And in two of the pairs the result got worse [@borowa2025, p. 6 to 8 of the file]. The sample is small, and each pair compares two different people. Treat it as a hint.

Nadir uses the twenty-minute version: Tadeu writes the best argument **for Cirro**, and whoever prefers Cirro writes the best one for Nimbo. Both sign the text they did not want to write.

## The decision, and what it cost
The bank stays with Nimbo, for three years. The minutes say: "what decided it was the team's experience, worth about three months. On the criteria of cost and of leaving, Cirro was better". Three conditions turn the weakness into work with an owner.

1. **Leaving is tested.** Once a quarter, someone other than Tadeu restores the data and brings up the minimum service outside Nimbo. If the estimate goes above six months of work, the subject returns to the board.
2. **Knowledge is shared.** Two people go on call alongside Tadeu until June.
3. **The trip is paid for by the bank**, or it does not happen. Noemi writes this for every supplier, not as a message to Tadeu.

**What was lost.** Cirro's lower cost over the three years. The chance for other people to learn something new, which one of them wanted very much and said so. And Tadeu lost the comfort of being indispensable, which he would not call a comfort.

The thickness of the rope deserves a number from outside. The British competition regulator concluded that fewer than 1% of customers switch cloud each year, and pointed to technical barriers and to the fees for taking data out [@cma2025, p. 5]. That may be satisfaction, and it may be captivity; the number does not separate the two. Ricardo Ramos de Oliveira, in a thesis at the University of São Paulo, tackled one slice of the problem: a layer that lets you swap the supplier of testing without rewriting the tests [@oliveira2017]. Layers like that also tie people down, only it is those who maintain them. Measuring the rope, strand by strand, is in [aula:lockin].

## The quota is not on the diagram, and it can stop the launch
Capacity for 4,500 per second is needed, and the new account is born with permission for 1,500, in made-up numbers. The spare for losing a zone, which the theory called for, exists only if the supplier allows it to be switched on.

Raising a quota is a negotiation with a queue. At AWS, for example, the documentation says that small increases are usually approved automatically, that large ones go to support and take time, that they can be denied or approved **in part**, and that they get no priority [@awscota2026]. Other suppliers have rules of their own, and Nimbo's are fiction.

Four things move the request along, in the author's practice:

- **The number with the sum beside it.** "Peak of 3,000, three zones, loss of one: 4,500", not "we need more".
- **The date on which you need to test**, which comes before the launch date.
- **What we will do if half of it comes.** With 3,000 running, the bank launches with no spare for losing a zone. It is Ingrid who accepts that risk, not the team in silence.
- **The same question for the second region.** The warm standby scales in 4 minutes on paper. If the quota there is 1,500, it stops at a third.

Notice the last one. The dossier's 4 minutes assumed a permission that nobody had asked for.

## The table: put the subjects together rather than fight over one
In the last but one week, everything outstanding depends on two people. Ingrid wants the date. Quitéria wants the isolation finished and reviewed, and the review runs until 10 March. Discussing only the date has a winner and a loser. Nadir puts four subjects on the table.

| Subject | Ingrid | Quitéria | The agreement |
|---|---|---|---|
| date | 1 March, very important | after the review | first wave on 1 March, with one cell and employees only; customers from the review onwards |
| isolation | indifferent to the method | not negotiable | own account ready before any payment |
| access to the trial | fast | with an end date and a log | one-day track, for two months |
| who stops the release | wants to be consulted | wants anyone to be able to stop it | stopping is free; resuming takes two people |

Ingrid has something to tell on 1 March. Quitéria signs nothing before the review. The isolation row was not traded for anything: **what is a requirement does not come in as currency**. The theory of trading across subjects is in [aula:negociar].

A table between departments has a difficulty that a table between two people does not: each one answers to a group that is not in the room. Hillie Aaldering and Shirli Kopelman studied representatives whose groups asked for cooperation or for toughness. When both groups were of the same kind, the cooperative ones reached better results. When a representative of a cooperative group faced one of a tough group, they ended up with less [@aaldering2021]. These are experiments with people playing the part of representatives, not real departments of a company.

That changes the preparation. Before the meeting, Nadir asks each of them: "what will you need to tell your team when you walk out of here?". For Ingrid: that the date was kept. For Quitéria: that nobody went over the head of the review. The agreement is written with those two sentences inside it. This is no trick: both are true. If one of them were not, the sentence would be a trap for the person repeating it.

## One step up
A **principal** notices that the whole project depended on three limits requested late. They propose that every initiative should begin with a page of limits: capacity, error and access, each with an owner, today's number, the number needed and the days of waiting. And they make sure that the preference of those who operate has a legitimate place in the decision, so that it need not wear a disguise.

A **director** looks at the ten-day wait and at Quitéria's indicator. If security is held only to compliance and product only to the date, the two will always meet at the end, tired. They set a goal shared by both departments and accept, in public, that the on-call team may decide at 3 am without ringing them.

# quebre
## The network was closed, and the door was another one
The repair in the first pass took Pix off the hub, and the `assert` began to watch the routes. Two weeks later, Quitéria asks a question: "who can **release** to Pix?". The program now brings together two kinds of path: by network and by role, that is, who can take on whose identity.

```python rodar
import networkx as nx

g = nx.DiGraph()
network = [("billing", "hub"), ("reports", "hub"), ("entry", "pix")]
role = [("billing", "pipeline"), ("pipeline", "publisher"), ("publisher", "pix")]
g.add_edges_from(network, by="network")
g.add_edges_from(role, by="role")

network_only = nx.DiGraph(network)
print("by network:", sorted(nx.ancestors(network_only, "pix")))
print("by any way:", sorted(nx.ancestors(g, "pix")))
path = nx.shortest_path(g, "billing", "pix")
for a, b in zip(path, path[1:]):
    print(f"  {a} -> {b} ({g[a][b]['by']})")
cut = nx.minimum_edge_cut(g, "billing", "pix")
print("edges to cut:", len(cut))
```

By network, only the entry point reaches Pix, as before. Through roles, billing reaches it too: it triggers the release pipeline, the pipeline takes on the publisher role, and the publisher writes to Pix. The old test is green and the isolation has a hole in it.

```svg alt="Billing has no network route to Pix. It triggers the pipeline, which takes on the publisher role, which writes to Pix" legenda="Broken grey line: the network, closed. Red line: the roles, open. The test from the first pass looked only at the grey one."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="14" y="34" width="110" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="69.0" y="60" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">billing</text><rect x="284" y="34" width="102" height="40" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="335.0" y="60" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Pix</text><rect x="14" y="160" width="110" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="69.0" y="186" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">pipeline</text><rect x="230" y="160" width="130" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="295.0" y="186" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">publisher</text><path d="M126 54H186M222 54H280" stroke="#a9b7c6" stroke-width="3"/><path d="M194 42l20 24M214 42l-20 24" stroke="#34d399" stroke-width="4"/><text x="204" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">network</text><path d="M69 76V152" stroke="#fb8b8b" stroke-width="3"/><path d="M69 158l-6-12h12z" fill="#fb8b8b"/><text x="80" y="122" font-size="15" fill="#fb8b8b">triggers</text><path d="M126 180H222" stroke="#fb8b8b" stroke-width="3"/><path d="M228 180l-12-6v12z" fill="#fb8b8b"/><text x="176" y="170" font-size="15" text-anchor="middle" fill="#fb8b8b">takes on</text><path d="M332 158V84" stroke="#fb8b8b" stroke-width="3"/><path d="M332 78l-6 12h12z" fill="#fb8b8b"/><text x="322" y="122" font-size="15" text-anchor="end" fill="#fb8b8b">writes</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M69 76V180H332V80"/></circle><text x="200" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">no route, and still a path</text></svg>
```

What the program works out is the **transitive closure**: the set of nodes with some path to the target. One edge missing from the model erases paths without leaving a trace. So a proof of reach holds for the model, and the model has to come from a complete snapshot of the configuration, not from anyone's memory. AWS built a tool of this kind for networks, which translates the configuration into logic and answers questions such as "can any machine be reached from the internet through this port?" [@backes2019, p. 234]. It covers the network. Roles call for another specification.

The last line of the program says that, to separate billing from Pix, one edge is enough. But it does not say **which**, and there the conversation between people returns. Cutting "billing triggers the pipeline" delays the billing team, which did not even know about the problem. Cutting "publisher writes to Pix" stops Pix. Nadir proposes a separate pipeline for Pix, with two people approving. The billing team loses nothing, and the Pix team gains one more task, for ever. It is the right price in the right place: the one who owns the protected environment pays.

And how do you tell it? "Billing could release to Pix" becomes, in the corridor, "billing tried to release to Pix". The message says: "our shared pipeline allowed this from the start; there is no sign that it was used, and the path was closed today".

## A scoreboard that arrives at the agreed result
The scoreboard can be used back to front. If someone wants Nimbo, they add criteria similar to "team already runs it": "time to the first environment", "tools already bought", "internal documentation". Each one is true. The four measure almost the same thing, and familiarity goes from 15% to 40% without anybody writing 40.

There are three defences, in order of cost. **Weights before scores**, with a date. **Criteria that are not relatives**: if two rise and fall together by construction, merge them. **The threshold in the minutes**: the words "ties at 14%" let any reader judge the margin. The story of how weights are built to favour someone is in [aula:ponderar].

The opposite failure exists too. A team so worried about looking neutral that it chooses the option nobody can operate, "because the scoreboard said so". The scoreboard does not answer the phone at 3 am.

## When the no takes too long, another yes appears
Imagine that Nadir had not insisted, and that the access had taken its ten days. Valdir, with good intentions, exports the trial logs to a shared spreadsheet. Nadir works all week. The employees' Pix keys sit in a file that fifty people can open.

Nobody was irresponsible out of contempt. It is the pattern of the 118 interviews: the protection invented by the team looks sufficient to whoever invented it, and nobody outside knows it exists [@kirlappos2014, p. 6]. If you find one of these, **do not start with a telling-off**. Close access to the file, tell security and the privacy team the same day, because exposed personal data comes with rules and deadlines, and only then ask what made the official route impossible. If the first question is "who did this?", the next spreadsheet will have a less obvious name.

## What these studies do not guarantee
We did not find, in this search, a study that observes the real choice of a cloud supplier and measures how much personal preference weighed. What there is are questionnaires, interviews and a small experiment with architects. The bridge from the doctors' lunch to Tadeu's trip belongs to the lesson, as does the one from requests to strangers to the request to Quitéria. The experiments with representatives use parts handed out by the researchers. And the numbers in the waves program come from a model in which errors are independent, which is rarely true in production. Use the research to ask better questions, and the rehearsal to answer them.

# agora
## Exercises
::: exercicio 1. Losing two zones
A service has a peak of 2,400 per second and four zones. How much does each zone need running to withstand the loss of one? And of two? Generalise to losing $k$ of $N$ and work out the spare. Who should decide between $k = 1$ and $k = 2$?
:::

::: solucao
Losing one: $2400/3 = 800$ in each, 3,200 in total, spare of 33%. Losing two: $2400/2 = 1200$ in each, 4,800 in total, spare of 100%. In general, each zone needs $P/(N-k)$, and the spare is $\frac{N}{N-k} - 1 = \frac{k}{N-k}$. The sum belongs to engineering. The choice of $k$ belongs to whoever answers for the loss from stopping and for the cost of not stopping, because it trades certain money every month for a rare risk.
:::

::: exercicio 2. Where to buy minutes
Two steps: noticing takes 4 minutes half of the time and 10 the other half; restoring takes 6 or 12, also half and half. The limit is 18. Work out the chance of meeting it. You can pay for noticing always to take 4, or for restoring always to take 9. Which do you choose?
:::

::: solucao
The totals are 10, 16, 16 and 22, each with a chance of $1/4$. The limit is met 75% of the time. Noticing always in 4: totals 10 and 16, 100%. Restoring always in 9: totals 13 and 19, 50%. The second option **keeps the average** of 9 and makes the result worse, because it removed the variation that was helping. Look at the chance of meeting the limit, not at the average of the step.
:::

::: exercicio 3. The criterion holding the decision up
Two options, A and B. On the other criteria, with the weights rescaled, B wins by 0.30. On the criterion "contract already signed", A wins by 2.70. At what weight do the two tie? The team used 12%. What do you write in the minutes?
:::

::: solucao
$w = 0.30/(0.30 + 2.70) = 10\%$. At 12%, A wins. The minutes: "A wins because of the contract already signed; at a weight below 10%, B would win. The contract ends in 14 months, and the comparison will be redone 6 months beforehand". The second sentence matters more than the first: this criterion has a date on which it loses its value.
:::

::: exercicio 4. Written answer: the access request
You need to investigate why a customer's reports come out with wrong amounts. The person in security is busy and has already refused two requests from your team. Write the request, in up to six sentences.
:::

::: solucao
One version: "I need to find out why the report for customer 214 comes out with the wrong total; they have a meeting with us on Thursday. What I am asking for is to read three tables, only that customer's rows, without the name and document columns, until Wednesday at 6 pm. I do not need to write anything or see other customers, and I tested on a copy that the rule refuses both. I know that two requests of ours were refused; if the reason applies here again, tell me and I will change the design. If you would rather someone on your team ran the queries and passed me the result, that solves it too. Can you answer me by midday tomorrow, even if it is 'this is missing'?"

**Marking, from 0 to 5.** Says what it is for, with a real date (1). Limits action, place and time (1). Shows what is left out, with a test (1). Offers a path in which you do not even receive the access (1). Acknowledges the history and asks for an answer by a given time, without threatening to escalate (1). Anyone who asks for "temporary administrator access" gets 2 at most, however polite.
:::

::: exercicio 5. Spoken answer: your own preference
In the meeting to choose, someone says: "you only defend option B because you want to learn B". It is half true. Answer in up to 45 seconds.
:::

::: solucao
One version: "Partly, yes, I would like to learn B, and it is good to have that said. So do not use my score alone. What holds B up without me are two items: the cost over three years and the test of leaving, which Lia ran. What counts against it is that nobody here operates B, me included, and that is about four months. If you give more value to the four months, A is the right choice, and I will work on it. May I read the best argument in favour of A before we vote?"

**Marking, from 0 to 5.** Admits the true part without grovelling (1). Separates what stands up without your opinion (2). States the cost of your own option (1). Shows what would change your mind and accepts losing (1). "That is a personal attack" loses points, even when the tone was poor: tone is discussed later, in private.
:::

::: exercicio 6. Written answer: the limit between two departments
Sales wants the release to stop only at 2% errors; customer service wants 0.1%. You have 800 requests an hour in the first cell. Write the proposed agreement, in up to six sentences.
:::

::: solucao
One version: "With 800 requests an hour, 0.1% is less than one error an hour, and any single failure would stop the release. As for 2%, it is 16 people an hour with a problem before anyone acts. I propose stopping at 0.5%, measured over at least 2,400 requests, which makes three hours in the first cell. If there is any double charge, we stop at the first one, without waiting for the sum. Sales gains a release that does not stop by chance, and customer service, the certainty that a real fault does not reach the second cell. We review it together after five releases, with the number of false stops and of faults that got through."

**Marking, from 0 to 5.** Translates both percentages into people or requests (1). Shows that the quantity observed counts as much as the limit (1). Deals separately with the fault that allows no tolerance (1). Says what each department gains and what it gives up (1). Sets a review with a measure (1). The average of 2% and 0.1%, with no explanation, earns zero on the first two items.
:::

::: exercicio 7. Qualifying case: the seat allocation service
Fictional case. A school transport cooperative covering 80 towns is going to replace the system that allocates seats and routes. The deadline is the start of term, nine weeks away. The facts do not line up.

- **Heitor**, who runs the current system, argues for cloud X. He holds a certification paid for by X and said so when he was asked.
- The scoreboard gives X 3.9 and Y 3.8. The criterion "support in Portuguese" weighs 20%, and was added only at the second meeting, at Heitor's suggestion. Mothers and fathers ring the cooperative, not the cloud.
- **Renata**, from security, requires a six-week review before any child's data goes in. The contract takes four.
- The initial quota on both clouds covers 30 towns. Asking for more takes "from days to weeks".
- **Otília**, who chairs the cooperative, promised it to all 80 towns, at a general meeting.

Deliver a decision, the plan for the nine weeks and what to say to Heitor, to Renata and to Otília.
:::

::: solucao
**The decision.** X and Y are both defensible. What is not defensible is the scoreboard as it stands: the criterion added later measures something that hardly touches the people who use the service. Remove it or reduce its weight, work the sum out again in front of everyone and write down the threshold. If X stays ahead because of Heitor's knowledge, say so, with the price in weeks: within nine weeks, knowing how to operate is worth a lot. If Y moves ahead, its gain has to pay for the learning within the deadline.

**The plan.** Six weeks of review and four of contract, one after the other, make ten, and do not fit into nine. In parallel they fit, if the review starts with the design and invented data, before the signature. Renata has to say whether she accepts, and which items can close only with the contract in hand. The quota request goes out on the first day there is an account, with a partial answer allowed for: 30 towns at the start, the other 50 on the current system until the quota arrives. That means keeping two systems running, and the cost falls on Heitor. Ask him.

**The conversations.** To Heitor, in private and before the meeting: "the certification is in the minutes because you told us, and that helps you. The support criterion is going to come out, and I would rather you proposed it". To Renata: "the length of the review is not under discussion. The order is. What can you look at without the contract?". To Otília: "80 towns on the first day depends on a quota we do not control. We can promise 30 with confidence, and a date for the others. Do you want to give the news now, with eight weeks' notice, or wait for the answer?".

**Marking, from 0 to 5.** Deals with the late criterion without accusing Heitor (1). Notices that six plus four goes past nine and proposes what can run in parallel, with Renata's agreement (1). Has a plan for a partial quota (1). Takes the bad news to Otília early and with an option (1). Keeps the children's data out until the review, even under pressure from the date (1). This last item, when missing, brings the question down to zero.
:::

## A small study that fits in two months
**Question.** Does declaring a preference before scoring change the scoreboard? **Method.** Prepare a fictional case with two clouds and a two-page dossier. Half of the people first write "which one do you prefer and why"; the other half go straight to weights and scores, and state their preference only afterwards. **Measure.** The distance between the scores of the preferred option and of the other, and how many criteria each person adds. **Size.** With 50 people per group, only a medium difference, close to half a standard deviation, has a good chance of appearing. **Threats.** Writing the preference down may fix it rather than moderate it, and that is a possible result, not a defect. With no real consequence, people take more risks. **Ethics.** No suppliers with whom the participants have a contract, and no individual scores returned to management.

# lembrar
## What is still open
::: aberto How much of the choice is preference?
We know that architects mention prior knowledge as often as performance [@borowa2023, p. 8] and that many people believe trending technology helps a career [@fritzsch2021, p. 5]. What is missing is a link between what is said and what is bought. **How to investigate:** gather minutes of choices with their weights and ask, before the result, for each voter's preference. **Data:** real decisions, with permission. **Threat:** those who agree to take part already keep good minutes. **What would change this lesson:** finding that the declared preference predicts the winner better than the criteria do.
:::

::: aberto Measuring the friction of security
Security managers say they do not measure how much protection gets in the way, and it has been proposed that this should become an indicator [@hielscher2023, p. 1 and 7]. Which number to use without creating an incentive to approve everything is an open question. Days of waiting, on their own, reward the rubber stamp. One way out worth testing is a pair: days of waiting and requests wrongly classified in the sample.
:::

::: aberto Proving reach when the configuration changes all the time
Logic answers well about a snapshot of the network [@backes2019]. A cloud with daily releases is a film, with network, roles and secrets changing together. The design question is where to put the proof: before each change, at the risk of blocking everyone, or after it, at the risk of leaving a window open.
:::

## For Monday morning
- For each number in the dossier, write down who can change it and what it assumes.
- Add distributions, not averages, before you promise a recovery time.
- Look for the step that depends on finding someone with authority. Agree the decision before the bad night.
- Make the access request with four tested refusals, and start with the question "what is missing for you?".
- Declare the preference, yours first, and work out the weight at which it decides on its own.
- Ask for the quota in the week the design is born, with a plan for getting half.
- Before negotiating between departments, ask what each person will have to tell their own team.
