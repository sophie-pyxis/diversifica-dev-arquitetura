# ideia
## A wave is a purchase of proof, with a receipt
In the first pass, Banco Alameda, which is fictional, ordered five waves so that each one delivered what the next demanded. Here the case continues, with more numbers and more resistance. All of the bank's amounts are invented. The Brazilian rules are real and were read on 29 December 2026. This lesson explains migration design and is not legal advice: before deciding, talk to those who look after regulation and to your legal team.

The word "wave" usually means "a piece of the work". In that sense, dividing into waves is slicing the schedule. The sense that makes a sequence defensible is a different one.

::: definicao Wave, in this lesson
A wave is a step with six parts written down before it begins: an exposed **group**, a **change**, the **proofs it demands**, the **proof it delivers**, the **resting state** in which the bank can stay if everything stops there, and the **ceiling** on time and money. If a part is missing, the step is a task.
:::

The fifth part is the one that most often disappears. A wave that ends with half the data on each side, a temporary bridge and three people checking spreadsheets may have completed the task. But nobody can live there.

The idea of small steps is old. In 1993, Michael Brodie and Michael Stonebraker described a migration by increments in which each step asks for few resources, takes a short time and produces a specific result. If a step fails, **the step** is repeated, and not the project [@brodie1993, p. 3]. One of the two cases they tell is that of a banking system [@brodie1993, p. 11]. The same text warns where the difficulty lies: choosing independent increments, putting them in order and dealing with the dependencies between them [@brodie1993, p. 4]. That is where this lesson begins.

## "Current account" is nine promises, and they do not move house together
"Migrating the current account" sounds like one thing. Before drawing any waves, Iara brought operations, customer service, legal and accounting together for an afternoon, with one question: what does the bank promise to someone who has an account? The list filled the board.

| Promise | What happens if it fails | In which wave it changes owner |
|---|---|---|
| Tell the balance and the statement | The person decides wrongly about their own money | Reading in 2; truth, account by account, from 3 onwards |
| Receive and send Pix at any hour | A purchase refused at the supermarket till | 3, 4 and 5 |
| Credit wages and benefits | The week's money does not arrive | 4 and 5, away from pay day |
| Pay what was scheduled | A fine, the power cut off, a bad credit record | Travels with the account |
| Calculate overdraft, interest and fees | Wrong charges on a mass scale | Proved in 1; counts from 3 onwards |
| Comply with court freezing orders | An order disobeyed, or the wrong person's money frozen | 4 and 5, with a test of its own |
| Open and close accounts | An account open on one side and closed on the other | Last to leave the old system |
| Report to the regulator and the tax authority | Figures that disagree | Sum of both sides until 5 |
| Keep the history | Evidence lost in a court case | Continues after 5 |

Pix is Brazil's instant payment scheme. The table changes the plan in three ways.

**What is scheduled travels with the account.** The wave does not move a balance. It moves a balance and **future commitments**: direct debits, a bill set for the 10th, an instalment. A correct balance with an incomplete list of scheduled payments is a broken account that nobody notices until the due date.

**Some promises have no small group.** Reporting requires adding up both sides from the first account moved. For that row, the wave of 2 thousand staff is already the whole migration.

**The last row never ends.** The end of wave 5 is not the end of record keeping.

The list also decides who goes into each wave. Staff have wages credited in the bank itself, a recent phone and little chance of a court order. They prove the way back. They do not prove row six.

## Why an account has one owner at a time
A question comes up early: why not leave the same account on both sides for a while, with the balances synchronised? The Pix rule helps to answer. When someone sends a Pix to another bank, the payer's bank has to **identify that there is enough balance and block the amount** before settlement begins [@bcb1, art. 36]. The service runs 24 hours a day, every day of the year [@bcb1, art. 3].

If two systems keep the same balance, both can say "there is enough" in the same second, for two different payments. The money goes out twice. That is why the plan divides **accounts** between the sides and never divides **an account**. Each account lives in one place, with a date and time for its move. The lessons [aula:fonteverdade] and [aula:bidirecional] show the mechanism and what goes wrong without it.

The choice has a cost: transfers between an account on each side cross a bridge. How many cross depends on who was moved, and [aula:coorte] teaches how to count those ties.

## Neighbours that look after the rest
Choosing the first journey belongs to [aula:primeirajornada]; who goes in first, to [aula:coorte]. The number that releases a wave, and who measures, recommends and signs, belong to [aula:gateonda]. The night of the change is in [aula:corte], the forbidden days in [aula:diascriticos], the daily check in [aula:reconciliar] and the progress report in [aula:medirmig]. The statement of this same fictional bank has a lesson of its own, [aula:extrato].

What is left is what none of them settles alone: **why this order, how long to insist and how to hold that position in front of whoever signs the cheque.**

# imagine
## What the circus shows and what it hides
The convoy is right about the essentials: the second one leaves only when the first reports that there is power, and each stop allows a smaller show. It is the idea of a resting state in one picture.

It hides three things.

**The circus stops while it changes town.** The bank does not. It is as if the show went on in the old town, with an audience, while the big top goes up in the new one, and each spectator were taken from one stand to the other without missing an act.

**The cloth elephant does not complain.** Those who travel in a bank's last convoy tend to be the ones with the oldest account, the password on paper and the monthly visit to the branch. Calling them "the heaviest piece" would be unfair. They are heavier **for the project**, because the project left what they need until later.

**On the road, the bridge falls or it does not.** In the bank, the worst failure is partial: 40 entries that did not come back, across 2 thousand accounts, and everything else perfect. The circus has no picture for that. It is the case this lesson discusses, because it is what happened on Tuesday.

# preveja
## Almost everyone gets wave 3 right and Olavo's question wrong
The question in the first pass has an exact answer: wave 3 is the last to run. Olavo, the director, asks another in the same meeting: "so when does it end?". The room answers in chorus: 18 months, plus one or two for the attempts.

Write your guess before going on. **What is the chance that the plan fits under the 20-month ceiling?** Most people say something between 60% and 80%. With moderate assumptions about delay, the sum in the part "Watch it unfold" gives **28%**.

## "The test with a few people has already shown the proportion"
A small wave shows that something exists. It shows badly **how much**.

The British government lived through this when it closed old social benefits and moved households to a new one. The initial plan assumed that 3% would not make the crossing. The first test sent 499 letters: 439 households, 88%, claimed the new benefit. When the crossing grew in scale, the numbers changed again: of 148,700 closed cases, 21% did not claim. The department redid the plan and began to assume 26% for one of the groups and 4% for the others [@nao2024, p. 34].

Look at the four numbers in order: 3, about 10, 21, 26. The small test already contradicted the plan. And it still got the scale wrong, for a reason it carried within itself: of the 51 households that did not claim, 49 received **one** particular old benefit [@nao2024, p. 34]. The big wave started precisely with that group, because the cases looked more straightforward [@nao2024, p. 29].

Two lessons for Alameda. A wave's average depends on who was in it. And the "straightforward" group was straightforward for the system, not for the people.

## "It has failed twice; this time it will work"
It is Bruna's sentence, and almost everyone has said it. It mixes two situations.

If the team **found the cause**, the earlier failures say little about the next attempt. If it only changed something and wants to see, each failure is information about the team itself: perhaps the problem is larger than it thinks. The plainest sum treats the chance of success as unknown and corrects it with each result. Someone who began with no opinion, at 50%, should believe 33% after one failure and **25%** after two.

The question that separates the two cases fits on one line: "which test, run today, would show the defect happening and then no longer happening?". Without that test, the third attempt is a bet.

## "The last wave is the smoothest, because we already know everything"
The fifth wave has 5.7 million accounts, nineteen times the fourth. The program has already run, and the proofs already exist. What grows in the last wave is not the technical risk. It is everything that does not grow with the program: the contact centre, the printing of letters, the people who explain things in the branch. Further on, a sum shows that Alameda's plan did not fit inside its own contact centre, and nobody had noticed.

# rodar
## In what order to buy the proofs
Alameda's sequence looks inevitable once it has been explained. It is worth testing against the others. Each wave has a duration, a cost of 400 thousand a month and a chance of revealing something that **stops the plan**. The chances are estimates invented for the lesson; in a real project they come from people who have done something similar, and after an argument.

| Wave | Months | Chance of stopping the plan |
|---|---|---|
| Shadow | 4 | 25% |
| Enquiries | 3 | 5% |
| Staff | 2 | 20% |
| 5% of customers | 3 | 15% |
| Everyone | 6 | 5% |

If the plan is going to stop, it is better to find out early and having spent little. So the question becomes: which order spends least, on average, until it reaches the end or stops? The program lists every order that respects the requirements and, at the end, the one that would win if there were no requirements at all.

```python rodar
from itertools import permutations

# wave: (months, chance of stopping the plan, needs first)
waves = {
    "shadow": (4, 0.25, ()),
    "enquiry": (3, 0.05, ("shadow",)),
    "staff": (2, 0.20, ("shadow",)),
    "5%": (3, 0.15, ("staff",)),
    "all": (6, 0.05, ("5%", "enquiry")),
}
MONTH = 0.4


def allowed(order):
    place = {w: i for i, w in enumerate(order)}
    return all(place[a] < place[w] for w in order for a in waves[w][2])


def spend(order):
    going, total = 1.0, 0.0
    for w in order:
        months, stops, _ = waves[w]
        total += going * months * MONTH
        going *= 1 - stops
    return total


rows = sorted((spend(o), o) for o in permutations(waves) if allowed(o))
for value, order in rows:
    print(f"{value:.2f}m", " > ".join(order))
free = min(permutations(waves), key=spend)
print("no requirements:", f"{spend(free):.2f}m", " > ".join(free))
```

The result is uncomfortable. Alameda's order, with enquiries in second place, is the **dearest** of the three allowed: 4.92 million on average, against 4.69. The difference is 230 thousand. By the logic of proof, enquiries should come almost at the end. They cost three months and hardly ever stop anything.

The best free order starts with staff and leaves the shadow until later. It would mean writing colleagues' money with a calculation nobody had checked. The model does not know that this is unacceptable, because it counts only the project's money. That is what the requirements are for.

::: teorema When nothing holds the order, compare cost with the chance of stopping
Let there be $n$ independent tests, with cost $c_i > 0$ and chance $q_i$ of stopping the plan, with $0 < q_i < 1$. The expected spend until stopping or finishing is smallest when the tests are done in increasing order of $c_i / q_i$.
:::

::: demonstracao
Take any order and two neighbouring tests, $a$ and then $b$. Let $s$ be the chance of reaching them. The part of the expected spend that depends on the order of the two is $s\,[c_a + (1-q_a)c_b]$. Swapped, it would be $s\,[c_b + (1-q_b)c_a]$. What comes before does not change, and neither does what comes after, because the chance of passing both is $(1-q_a)(1-q_b)$ either way. The first order is better or equal when $c_a + (1-q_a)c_b \le c_b + (1-q_b)c_a$, that is, $q_b c_a \le q_a c_b$, or $c_a/q_a \le c_b/q_b$. If an order has neighbours that break this rule, swapping them does not increase the spend. Repeating this leads to the increasing order, which is therefore optimal.
:::

The result is more than sixty years old. Hylton Boothroyd published it in 1960, in two pages, for items that have to pass a series of tests [@boothroyd1960]. With requirements between the tests, the problem changes in nature. Wenchao Wei, Kris Coolen and Roel Leus gather what is known: there is an efficient solution when the requirements form a forest, and the general case is NP-hard [@wei2013, section 3]. For five waves that does not matter: the program tries all 120 orders in an instant. For a portfolio of eighty systems it does, and nobody should promise "the optimal order".

And average spend is not the only respectable criterion. Aline Saettler, in a master's dissertation at PUC-Rio, studies problems of this kind looking at the expected cost and the **worst-case** cost at the same time, because most of the work in the area had chosen only one of the two [@saettler2013, p. 5]. A director thinks in the same way: the average matters, and the worst case is what gets them dismissed.

## Why Alameda pays 230 thousand more, and is right to
If the sum says that enquiries should wait, is the sequence wrong? No, but now it needs a better argument than "each wave proves something". Buy enquiries early for two other reasons.

**The resting state.** Suppose staff fails for good. In the cheap order, the bank stops with a finished shadow, a way back that does not work and nothing live for customers. In the chosen order, it stops with 6 million accounts using a faster enquiry. Wave 2 is the insurance against ending empty-handed. The premium is 230 thousand on average.

**The patience of those who pay.** Long projects with nothing visible are vulnerable at the first budget cut. This argument is the lesson's, not the model's. Bruna knows it well: it was the fast enquiry that saved her campaign.

The difference between the two defences is large. The first says "the order is self-evident", and falls apart when someone redoes the sum. The second says "the order costs 230 thousand more, and with it we bought a place to stop". **A decision becomes stronger when it shows its own price.**

```svg alt="Three 18-month bands with the five waves in different orders. The cheapest spends 4.69 million on average, the middle one 4.77 and the chosen one 4.92" legenda="Each block is a wave, with width proportional to its months. The number on the right is the average spend until stopping or finishing. The chosen one costs more and puts wave 2 live before the first risk of writing money."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="16" y="36" font-size="15" fill="#a9b7c6" text-anchor="start">cheapest</text><text x="384" y="36" font-size="15" fill="#a9b7c6" text-anchor="end">4.69m</text><rect x="17" y="44" width="70" height="34" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="52" y="67" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">1</text><rect x="89" y="44" width="34" height="34" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="106" y="67" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">3</text><rect x="125" y="44" width="52" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="151" y="67" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><rect x="179" y="44" width="52" height="34" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="205" y="67" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><rect x="233" y="44" width="106" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="286" y="67" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><text x="16" y="102" font-size="15" fill="#a9b7c6" text-anchor="start">in between</text><text x="384" y="102" font-size="15" fill="#a9b7c6" text-anchor="end">4.77m</text><rect x="17" y="110" width="70" height="34" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="52" y="133" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">1</text><rect x="89" y="110" width="34" height="34" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="106" y="133" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">3</text><rect x="125" y="110" width="52" height="34" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="151" y="133" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><rect x="179" y="110" width="52" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="205" y="133" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><rect x="233" y="110" width="106" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="286" y="133" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><text x="16" y="168" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">chosen</text><text x="384" y="168" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">4.92m</text><rect x="17" y="176" width="70" height="34" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="52" y="199" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">1</text><rect x="89" y="176" width="52" height="34" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="199" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><rect x="143" y="176" width="34" height="34" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="160" y="199" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">3</text><rect x="179" y="176" width="52" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="205" y="199" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><rect x="233" y="176" width="106" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="286" y="199" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><text x="16" y="238" font-size="15" fill="#a9b7c6" text-anchor="start">1 shadow, 2 enquiry, 3 staff, 4 clients, 5 everyone</text></svg>
```

## And if the guesses are wrong?
The chances in the table came out of a conversation. Someone will say that 5% for enquiries is optimistic. Instead of defending the number, work out **how much it would have to change** for the order to change.

Enquiries cost 1.2 million. Staff costs 0.8 and stops the plan with a chance of 20%, a ratio of 4. By the theorem, putting enquiries first would pay, on money alone, only if $1.2/q < 4$, that is, if their chance of stopping the plan were above **30%**. Nobody in the room believes that. The conclusion "enquiries come early for another reason" survives any reasonable guess.

Do the same with customers. The 5% wave has a ratio of 8. Staff stays ahead as long as its chance is above 10%. There is less room here, and the requirement of a rehearsed way back decides before the sum does.

This is the most honest use of a model with invented numbers: it does not tell the truth, it tells you **which number needs to be argued about**. At Alameda, the argument worth having was about the shadow's 25%. If the old system's calculation were well documented, the chance would be lower, and four months of shadow would be too dear. The team went to check. The most recent documentation was eleven years old.

## Eighteen months was the best case
The plan adds up the duration of each wave: $4+3+2+3+6 = 18$. It is a sum of durations **with no delay at all**. Suppose each wave ends on time half the time, slips one month in 30% of cases, two in 15% and three in 5%. That is an average slip of 0.75 months a wave, which many people would call optimistic.

```python rodar
plans = {"shadow": 4, "enquiry": 3, "staff": 2, "5%": 3, "all": 6}
delay = {0: 0.50, 1: 0.30, 2: 0.15, 3: 0.05}


def chances():
    dist = {0: 1.0}
    for months in plans.values():
        new = {}
        for t, p in dist.items():
            for d, q in delay.items():
                end = t + months + d
                new[end] = new.get(end, 0) + p * q
        dist = new
    return dist


def within(cap, dist):
    return sum(p for t, p in dist.items() if t <= cap)


dist = chances()
mean = sum(t * p for t, p in dist.items())
print("plan:", sum(plans.values()), "months; mean:", f"{mean:.2f}")
for cap in (18, 20, 22, 24, 26):
    chance = within(cap, dist)
    print(f"up to {cap} months ({cap * 0.4:.1f}m): {chance:.0%}")
```

There is a 3% chance of finishing in 18 months. The average is 21.75. And the chance of fitting under the ceiling of 8 million is **28%**. The board approved the plan with a ceiling it breaks in seven out of ten possible futures.

```svg alt="Bars with the chance of the plan ending in each month, from 18 to 28. The first three, up to 20 months, add up to 28 per cent. The others add up to 72 per cent" legenda="Green: futures that fit under the ceiling. Pink: futures that break it. The approved plan, 18 months, is the smallest green bar. Invented delays, the same as in the program."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M20 196H384" stroke="#a9b7c6" stroke-width="2"/><rect x="28" y="174.4" width="24" height="21.6" rx="2" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><text x="40" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">18</text><rect x="60" y="131.3" width="24" height="64.7" rx="2" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><rect x="92" y="86.0" width="24" height="110.0" rx="2" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><text x="104" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><rect x="124" y="61.0" width="24" height="135.0" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><rect x="156" y="66.9" width="24" height="129.1" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><text x="168" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">22</text><rect x="188" y="95.2" width="24" height="100.8" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><rect x="220" y="130.3" width="24" height="65.7" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><text x="232" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">24</text><rect x="252" y="159.7" width="24" height="36.3" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><rect x="284" y="179.0" width="24" height="17.0" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><text x="296" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><rect x="316" y="189.2" width="24" height="6.8" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><rect x="348" y="193.7" width="24" height="2.3" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><text x="360" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">28</text><path d="M120 196V44" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="112" y="38" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">ceiling: 20 months</text><text x="66" y="92" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">28%</text><text x="66" y="112" font-size="15" fill="#34d399" text-anchor="middle">fits</text><text x="328" y="92" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">72%</text><text x="328" y="112" font-size="15" fill="#f472b6" text-anchor="middle">overruns</text><text x="200" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">months to the end of wave 5</text></svg>
```

There was no bad faith. Each wave, on its own, has a 50% chance of being on time, and everyone feels that as "likely". For the whole to be on time, all five have to get it right: $0.5^5 = 3\%$. A master's dissertation at the Federal University of Pernambuco records a real case: a data migration with an imposed deadline of eight months, completed in eighteen [@mendonca2009, p. 101].

And the model is kind. In it, the worst possible delay is 15 months. Bent Flyvbjerg and colleagues gathered 5,392 technology projects and compared actual with estimated cost in 4,677 of them. They found another shape: many small overruns and a fat tail, with some enormous ones. The risk is greater than managers and researchers used to suppose [@flyvbjerg2022, p. 607-608, 615]. The lesson [aula:atraso] deals with that. The consequence here is practical: ask for a ceiling that fits 22 to 24 months, or reduce the scope. Asking for 8 million and hoping is putting off the same conversation until month 19.

## How much the third attempt has to be worth
Go back to the room. The way back has failed twice. Each attempt costs 400 thousand and a month. The program shows how the chance of success should fall with each failure, for three degrees of initial confidence, and how much the way back has to be worth for the third attempt to pay for itself.

```python rodar
beliefs = {
    "no idea": (1, 1),
    "confident": (4, 1),
    "very": (9, 1),
}
for name, (right, wrong) in beliefs.items():
    row = []
    for failures in range(4):
        row.append(right / (right + wrong + failures))
    text = "  ".join(f"{p:.0%}" for p in row)
    worth = 0.4 / row[2]
    print(f"{name:10} 0, 1, 2, 3 failures: {text}")
    print(f"{'':10} after 2, it must be worth {worth:.2f}m")
```

The rule behind it is Laplace's: the estimated chance is $\frac{a}{a+b+k}$ after $k$ failures in a row, where $a$ and $b$ sum up the initial confidence. Someone with no opinion has to believe that the way back is worth at least 1.6 million. Someone who began very confident needs 530 thousand.

Now compare that with what the way back buys. Without it, wave 4 does not start, and the whole plan after wave 2 loses its meaning. The value is several million. **On money alone, insisting is worthwhile**, and Bruna is right on that point.

What holds the decision back are two things the sum does not have. The ceiling: the third attempt takes the forecast to 8.4 million, and whoever signs needs to know beforehand. And the cause: if nobody has found it, the number $a$ was invented to give the desired result. The rule of three failures does not say that the third is irrational. It says that, from there on, **insisting stops being the team's decision**. It passes to whoever set the ceiling, with the design reopened. The lesson [aula:matar] studies this kind of rule from the inside.

## The contact centre is a part of the system
What remains is to check whether the waves fit those who serve the public. Suppose that 6% of the accounts moved generate a contact in the following days: "my balance has changed colour", "I can't find the receipt". On the first day 30% of those contacts arrive, and each day brings 70% of the day before. The centre can take 3 thousand extra contacts a day.

```python rodar
CAPACITY = 3000  # extra contacts the team can take in a day


def days_queueing(accounts, rate=0.06, peak=0.30, fall=0.70):
    new = accounts * rate * peak
    queue = top = 0.0
    day = 0
    while new > 1 or queue > 0:
        day += 1
        queue = max(0.0, queue + new - CAPACITY)
        top = max(top, queue)
        new *= fall
        if queue == 0 and new < CAPACITY:
            break
    return round(top), day


for accounts in (2_000, 150_000, 300_000, 1_000_000, 5_698_000):
    top, days = days_queueing(accounts)
    print(f"{accounts:>9} accounts: queue {top:>6}, days: {days}")
```

With 2 thousand or 150 thousand accounts, nobody waits from one day to the next. With wave 4's 300 thousand, more than 3 thousand people are left without an answer on some day, and the queue takes five days to clear. The whole of wave 4, all at once, already fails.

The largest batch with no queue comes from a division: $3{,}000 / (0.06 \times 0.30) \approx 167$ thousand accounts. So wave 4 is two batches of 150 thousand. And wave 5, with 5,698,000 accounts, is 35 batches. One a week makes eight months. The plan had set aside **six**.

Nobody got the sum wrong, because nobody had done the sum. The way out is not to squeeze the batches. It is to find out in wave 4 what the contact rate really is, and to work on bringing it down. For 26 weekly batches to fit in six months, the rate has to stay below 4.5%.

Here the plan changes. Wave 4 now owes a **second proof**: "no more than 4.5% of accounts generate a contact". Without it, wave 5 starts and clogs. It is the kind of requirement that appears only when someone from customer service is in the room. Rosa was.

# linhas
## The five waves, with the six parts filled in
This is the sheet Iara took to the board after the difficult week. The changes from the first plan are in bold.

| Wave | Group | Demands | Delivers | Resting state |
|---|---|---|---|---|
| 1 Shadow | Nobody sees it | Nothing | Same calculation, with **a closed month and a replayed year-end** | The old system rules everything; the new one can be switched off in a day |
| 2 Enquiries | 6 million, read only | Same calculation | Fast answers | The old one rules; the new enquiry stays live indefinitely |
| 3 Staff | 2 thousand accounts | The previous two | Way back rehearsed, **including scheduled payments** | Return the 2 thousand to the old one; **staying mixed is not rest** |
| 4 Customers | **Two batches of 150 thousand** | Way back rehearsed | A clean month and **contact below 4.5%** | 5% on the new side for up to six months, with a team for both sides |
| 5 Everyone | **26 weekly batches** | Clean month and contact rate | Old system unused | Between any two batches, for up to a month |

Read the last column first. It is the one that changes the conversation with whoever pays: in each row, it says where the bank lives if the money runs out.

```svg alt="Five steps going up, one per wave. Four have a solid green outline and are places to stop. The third, staff, is dashed and is only for passing through" legenda="Climb from left to right. On a green step the bank can stay for months. On the dashed one, colleagues' accounts are on a new side whose way back does not work: either the way back is proved or you go down to step 2."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M14 180H82V210H14Z" fill="#17302a" stroke="#34d399" stroke-width="2"/><text x="48" y="170" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">shadow</text><text x="48" y="201" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><path d="M89 150H157V210H89Z" fill="#17302a" stroke="#34d399" stroke-width="2"/><text x="123" y="140" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">enquiries</text><text x="123" y="174" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><path d="M164 118H232V210H164Z" fill="#3a2233" stroke="#f472b6" stroke-width="2" stroke-dasharray="6 5"/><text x="198" y="108" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">staff</text><text x="198" y="142" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><path d="M239 86H307V210H239Z" fill="#17302a" stroke="#34d399" stroke-width="2"/><text x="273" y="76" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5%</text><text x="273" y="110" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><path d="M314 52H382V210H314Z" fill="#17302a" stroke="#34d399" stroke-width="2"/><text x="348" y="42" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">everyone</text><text x="348" y="76" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">5</text><text x="14" y="232" font-size="15" fill="#34d399" text-anchor="start">green: you can stay</text><text x="386" y="232" font-size="15" fill="#f472b6" text-anchor="end">pink: passing through</text></svg>
```

## Wave 1: the shadow has to see what hardly ever happens
Four months of shadow see four month-ends. They do not see the turn of the year, the annual tax statement or the day the interest rate changes. Waiting for those would cost 400 thousand a month. The alternative is to **replay the past**: run last December's entries through the new system and compare with what the old one published. The technique is in [aula:sombra].

Wave 1's proof is "same calculation". The same is not the same as right: if the old system has been rounding wrongly for twenty years, the new one passes only if it repeats the error. The team found three cases like that. It decided to repeat two and correct one, with legal in the room, because correcting the third changed the amount charged to customers. A good shadow produces decisions, and not only a green scoreboard.

**This wave's stopping criterion.** If after two months the list of causes of difference is still growing, the problem is that nobody knows what the old system does. That calls for interviews, not for more comparison.

## Wave 2: reading looks harmless
Enquiring does not damage data. It can damage a decision. If the copy that feeds the enquiry runs twenty minutes late on a pay day, the person sees a balance that no longer exists and makes a purchase that will be refused. The lesson [aula:extrato] shows an episode of this kind in this same bank. That is why the "fast answers" of the first pass need a companion: **how old the data may be**, and what the screen shows when it goes beyond that.

Wave 2 has the best resting state in the plan. The bank could stay in it for years. That is an advantage and a danger, because the relief of having something finished can drain the energy from the rest. The remedy is to write, at the moment of approval, that wave 2 does **not** settle the reason for the project, which is the difficulty of changing the old system.

## Wave 3: what "the way back failed" means, exactly
On Tuesday, some entries did not come back. The team's report had to answer five questions before any new attempt.

1. **How many, and of what kind?** There were 40 entries, all of them scheduled debits created after the move.
2. **Was the money wrong or the record incomplete?** The balances matched. Future commitments were missing.
3. **Did someone find out or did someone complain?** The check found 31. Nine were found by colleagues, two days later. **It is the most serious fact on the list.**
4. **Was the cause demonstrated?** After the first failure, no: there was a suspicion. After the second, yes: the way back copied scheduled payments by the date the contract was created, and not by the date of the schedule.
5. **What else uses the same path?** Savings groups, insurance and monthly donations.

The third answer changes the proof demanded. "Way back rehearsed" now means: all the promises on the list come back, **and the check finds, on its own, whatever did not**. A rehearsal in which the way back works and nobody tested whether the check would find a failure proves half. You can test it by planting ten errors on purpose.

Staff are colleagues, and that has an awkward side. They did not choose the bank that pays them in the way a customer chooses, and they may not feel free to complain. Alameda asked for volunteers, with a channel that did not go through their managers and a written promise to cover any loss the same day. There were enough accounts for the test.

## Wave 4: the group that looks like the difficult ones
Five per cent of customers could be 300 thousand young people with a new phone and a plain account. The proof would come out beautifully and would not serve the other 95%. The wave's composition goes on the sheet: joint account, minor with a guardian, small company account, person served in a branch, account under a court order, account idle for years, each with a **minimum**. How many of each, and why to draw lots within each type, belongs to [aula:coorte].

The Brazilian rule reinforces the point. Relations with customers must include fair and equitable treatment, taking into account their profiles and **associated vulnerabilities** [@cmn4949, art. 3]. In this lesson's reading, that weighs against two common designs: leaving until the end, with no plan, those who depend on the branch; and using as guinea pigs those least able to complain. The rule also requires that the information needed for the customer's decision be clear and precise [@cmn4949, art. 4]. A notice saying that "improvements have been made" does not help someone whose direct debit was affected.

If the migration touches the rules by which the account works, the contract may need to change, because that is where the features of the account, the ways of moving money and the procedures for closing it are set out [@cmn4753, art. 4]. Changing the system without changing any of that is the calmer case. Legal has to confirm which of the two is yours.

## Wave 5: twenty-six small doors
"Everyone" is not one step. It is 26 batches of about 219 thousand accounts, and each could be the last for a month. Two rules keep the routine from lulling the team to sleep.

**The next batch is decided by the previous one, not by the calendar.** Whoever signs looks at the dashboard on Thursday to release Monday.

**The difficulty is not left until the end.** Each batch takes its share of the hard cases. If they pile up, batch 26 becomes a new project, with the whole of the old system kept on because of it.

And the wave's proof is not "everyone on the new side". It is the old system **unused**: no writing, no enquiry, no overnight job, over a cycle that includes the rarest event. The dismantling has its own budget from the start. In the British system that settles payments between banks, plans for dismantling the old one were among the readiness criteria for the launch, and the removal was largely complete four months after it began [@nao2025, p. 43].

## After the last wave, the history is still being kept
The old system goes off, and the duty to keep records remains. The anti-money-laundering rule requires customer identification records to be kept for **at least ten years**, counted from the first day of the year after the relationship ends, and records of transactions, counted from the first day of the year after the transaction [@bcb3978, art. 67]. An entry made in March 2027 has to be available until the end of 2037. Other areas have other periods, and the longest one wins.

So the plan has a sixth line, which is not a wave: **take the history to a place where it can be read without the old system**, and prove it by retrieving an entry from nine years ago, against the clock. If that line is missing, the bank keeps a whole system running as a bookshelf.

## What the regulator expects to see along the way
The waves are the bank's decision. The rules we read do not say how many there should be or in what order. They ask for things that a good sequence produces anyway.

| What the rule asks for | Where it is | What serves as evidence in the plan |
|---|---|---|
| Identify **beforehand** the risks of significant changes in processes and systems | Resolution 4.557, art. 7, V [@cmn4557] | The sheet of waves, dated before wave 1 |
| Impact analysis, continuity strategies and plans, with tests | Resolution 4.557, art. 20 [@cmn4557] | The rehearsal of the way back and what it found |
| Check the provider's capability before contracting relevant cloud or processing services | CMN Resolution 4.893, art. 12 [@cmn4893] | The assessment report, with open points |
| Notify the Central Bank of the contract within **ten days** after it | CMN Resolution 4.893, art. 15 [@cmn4893] | The receipt |
| Foresee scenarios of interruption and of **replacing the provider** | CMN Resolution 4.893, art. 19 [@cmn4893] | Each wave's resting state |

CMN is Brazil's National Monetary Council. There is a detail the schedule tends to forget. The contract for the cloud service is signed months before wave 1, and the ten-day period runs from **that**, not from the migration. And the rule changed in December 2025, with new control requirements [@cmn4893]. A wave planned in 2025 to happen in 2027 has to be read again against the text of the day. Put a line in the plan: "read the rules again before each wave", with a name.

This table is a starting point, read on 29 December 2026. It does not list everything that applies to a bank, and it does not replace those who answer for it.

## The stopping charter, written beforehand
Three different stops usually hide in the same word. Alameda separated them, because they call for different speeds and different people.

| Stop | What triggers it | Who decides | How fast | What happens |
|---|---|---|---|---|
| **Protection** | One customer account wrong, with no known cause | Whoever is on call, alone | Minutes | No new account goes; the batch's accounts return if the way back is proved |
| **Design** | The same proof failed three times, or the list of causes keeps growing | Iara and Denise propose; Olavo signs | Days | The plan goes back to the table, and the resting state becomes home |
| **Money** | The **forecast** passes the ceiling | The board | One meeting already in the diary | Reduce the scope, close in a resting state or raise the ceiling in writing |

Three sentences of that charter took work and deserve copying.

**"One person can stop it. To start again, it takes two."** Stopping has to be cheap. The asymmetry is deliberate.

**"The forecast, not the spend."** The ceiling triggers when the future sum passes it, with the spending still halfway. Waiting for the money to run out is losing the options.

**"Stopping ends nobody."** Closing a project has consequences for those who work on it. If the person who presses the button loses their job for it, the button does not exist.

## One person stopped, and it was nothing
The sentence "one person can stop" is comfortable to write and hard to uphold the following Monday. The scene is composite and fictional, in another organisation, with invented numbers.

A motorway operator is replacing the system that charges tolls by tag. There are 18 toll plazas, in six waves of three. The third wave goes in on a Thursday, the eve of a public holiday. At 5.40 pm, Janete, the duty supervisor, sees in the check 11 passages charged twice, out of 4,200. Nobody knows the cause. The stopping letter is clear: a wrong charge with no known cause, and the duty supervisor stops. She stops.

On Saturday the cause turns up. A maintenance contractor's car had **two tags** on the windscreen and had gone through eleven times. No driver lost anything. The next free date is four weeks away, and the delay costs 180 thousand reais.

Valmor, the operations director, drops by her office on Monday at 8 am. He is cordial. "You did what was written. Next time, ring me first."

### What was known at 5.40 pm
To judge Janete by the maintenance car is to judge her with Saturday's information. Do the sum again with Thursday's.

The three plazas would take 360 thousand passages over the holiday. If 11 in 4,200 were the true rate, that would be about **940 double charges**. The team put the cost of letting a real defect run through the holiday at 1.2 million: refunds, the contract penalty and a wave undone in a hurry. Stopping costs 180 thousand. So stopping pays whenever the chance that the defect is real is above $180/1{,}200 = 15\%$.

And what was that chance? In the two earlier waves and the rehearsals, eight alarms of this kind had been investigated. Two were defects. That gives 25%, from a small sample. **The same sum that recommends stopping predicts three needless stops for each right one.** Whoever writes the rule buys the whole package.

### "Ring me first" might even be a good rule
Valmor does not want to hide defects. He answers to the public authority for the date, and he learned of the stop from an outside phone call. The request deserves a sum, and not a frown.

| For every eight alarms | Needless stops | Defects that get through | Cost |
|---|---|---|---|
| Janete stops on her own | 6 | 0 | 1.44 million |
| She rings first, and the call avoids 4 of the 6 stops but lets 1 of the 2 defects through | 2 | 1 | 1.74 million |
| She rings first, and the call avoids all 6 and lets none through | 0 | 0 | 0.36 million |
| Nobody stops | 0 | 2 | 2.40 million |

The third row would be excellent. It supposes that, at 5.40 pm on the eve of a holiday, a director with the date on his mind judges better than the check does. He may. But the phone call changes the question. Janete stops asking "is this wrong?" and starts asking "am I sure enough to bother Valmor?".

One aggravating factor has been measured. Sriraj Aiyer and colleagues repeated a classic experiment online with 692 people: the same medical decision, described with a good or a bad ending. The ending changed the mark given to the **decision** by a good deal. It did so even among people who said the result ought not to count [@aiyer2023]. These are written scenarios, with no boss and no money. The warning suits Valmor: he may believe he is judging the rule, and be judging Saturday.

### What was agreed
Iolanda, who answers for the sequence of waves, brings the two together. It is left like this: Janete stops on her own, and **then** rings. A second person has one hour to look for the cause, with a short list that begins with "is it one of our cars?". If it is found, the wave resumes the same day, with both signatures. Valmor is told within ten minutes, by message, and will never again hear it from outside.

Would that have saved that Thursday? Perhaps. The hour of searching needs a second person on duty on the eve of a holiday, and somebody missed a family trip during the next wave. The rule will also go on stopping for nothing. Iolanda writes it into the plan: "we expect three false alarms for each true one, until we have better data".

One thing was missing, and it fits in no letter. At Wednesday's meeting, with thirty people in the room, somebody makes a joke about "Janete's holiday".

::: exercicio What Valmor says on Wednesday
Write what Valmor says, in six sentences at most, straight after the joke. The 180 thousand is real, and everybody knows it.
:::
::: solucao
One version: "We stopped on Thursday because of my rule, and it worked. At 5.40 pm there were double charges with no explanation, and I would have stopped too. It cost 180 thousand, which comes out of the project's budget and not out of Janete's. I asked her to ring me before stopping. I take that back: she stops, and then tells me. What changes is that now somebody looks for the cause in the first hour."

**Marking, from 0 to 5.** Defends the decision with what was known at the time (2). States the cost and where it falls (1). Corrects in public the sentence said in private (1). Announces an improvement in finding the cause, and not in the courage to stop (1). Lose one point for treating Janete as a heroine: the next person needs to think that stopping is part of the job.
:::

**One step up.** A principal counts the stops. If six waves go by without a single needless one, they suspect that the button is not being used. A director looks at that sentence from 8 am on Monday. Said kindly, by the person who signs the appraisals, "ring me first" revoked a rule the whole board had approved, and nobody recorded the change. The stopping letter is worth whatever its signatory says after the first mistaken stop.

# quebre
## Swapping the order is the visible mistake; these are the others
In the first pass, Bruna proposed customers before staff and multiplied by 150 the number exposed to the first way back. It is a mistake you can see on the board. The ones that bring down approved plans are more discreet.

## The wave that ended nowhere
The team finished wave 3 with 1,960 accounts on the new side and 40 returned to the old one by hand, "for now". Three months later, nobody can say why those 40 are there. They have a routine of their own, a spreadsheet and a person who checks. It is a state that was not designed and that now has to be maintained.

A real case shows the same failure on the scale of a country. In 2022, the United States tax authority suspended six modernisation initiatives in order to use the money on more urgent priorities. Two were essential to replacing the system that holds the taxpayers' accounts. The teams went to other projects, and the dates became unknown [@gao2023, p. 21]. Suspending may have been right. What the episode teaches is that **every long sequence will be interrupted at some point for a reason that has nothing to do with it**: a budget, an election, a crisis. The question of the resting state is for that day.

The contrast comes from the Bank of England. The replacement of the settlement system was divided into **transition states**, each with new functionality and able to operate on its own if the later ones were delayed or did not take place [@nao2025, p. 40]. There were four replans along the way [@nao2025, p. 20], and the design allowed for stopping between one state and another.

::: exemplo The Monday test
For each wave, complete the sentence: "if the project is cancelled the following Monday, on Tuesday the bank…". If the answer contains the words "temporary", "manual" or "for now", the wave does not have an end yet.
:::

## The saving that was only a change of date
Postponing a wave looks neutral. In the British benefits programme, the government decided in 2022 to postpone until 2028 the crossing of those who received a benefit because of difficulty in working, in order to save about 1 billion pounds in payments. The estimate **excluded** the effect on the costs of implementation, including that of restarting the activity in 2028 [@nao2024, p. 10]. And the saving existed because, taken as a whole, those people would receive more in the new system. The department estimated that 51% of them would be better off in it, by about 130 pounds a month [@nao2024, p. 11].

The case is a hard one, because it shows the two sums that vanish when someone says "let's leave that group until later". The cost of putting the team together again. And what the people in the group **go without** while they wait. At Alameda, the last group goes without the real-time enquiry, without the recalculated overdraft and with the more fragile system. The last wave is not neutral. Someone is paying for it with waiting.

## The condition nobody closes
"Approved, with reservations" is the politest way to skip a proof. In the second week, someone proposed releasing wave 4 "on condition that the way back is fixed by the end of the month". It sounds prudent. It swaps two things round: the proof stops being a **requirement for starting** and becomes a **task along the way**.

From then on, the pressure changes sides. Before, those who wanted to move forward had to show the proof. Now, those who want to stop have to justify interrupting 150 thousand accounts that are doing well. The plan's rule is short: **a proof that is demanded admits no condition**. If the board wants to waive it, it may, under that name: "we waive the proof of the way back, and we accept that, if there is an error, customers will wait". Few people sign that sentence. Whoever does may have a good reason, and then it is on record.

## Five green reports and one red plan
Each wave has someone responsible, and each of them reports its own state. In the sum, nobody said that the plan did not fit inside the contact centre, because nobody owns the sum.

David Ford and John Sterman studied why projects come close to the end on time and then stall. Their model shows that overlapping more phases, together with the usual reactions to schedule pressure, aggravates the delay and degrades quality [@ford2003, p. 177]. In Alameda's plan, the temptation appears when time runs short: starting wave 4 while wave 3 is being repaired. Both would go faster, and wave 4 would carry wave 3's defect to 300 thousand people.

The remedy is a one-line role: **who answers for the whole sequence**, with the authority to say that five greens add up to a red. At Alameda it is Iara. She needs an hour a week with customer service, accounting and legal, which are the areas where the sum shows.

## The insurance that was expensive, and was paid
Keeping the way back possible has a price, and sometimes it is alarming. At the European airport studied by Stefan Strobl, in a thesis at the Vienna University of Technology, the central system could not stop for more than an hour without closing a runway, and within four hours the whole airport would shut. The team chose a migration in parts, with a long parallel run and a practically immediate way back to the old system. Strobl calls that way back an insurance policy and records that the overhead was **substantial** [@strobl2019, p. 55-56].

It is the best argument against this lesson, and it deserves to be taken seriously. Eighteen months with two systems cost 7.2 million in the plan, and Alameda could spend that money otherwise. There are smaller banks for which a well-rehearsed switch over a bank holiday is the right decision. The lesson [aula:bigbang] shows under what conditions. **Waves are not a virtue. They are insurance**, and those who buy insurance should know the premium, the cover and the excess.

## Who pays for the chosen order
Every sequence shares out risk and waiting. In Alameda's plan, staff ran the first risk. The chosen 5% run the second. The last ones stay for more than a year on the system that the bank itself considers hard to maintain.

Write that on the sheet and answer three questions. Could those exposed first refuse? Do those left until last know why, and until when? If something goes wrong, who does the chasing: the customer or the bank? The third has an answer that Alameda put into its internal commitment: **the bank finds out, tells the person and corrects it before they ring**. When it cannot, that is because the check failed, and that triggers the protection stop. The commitment has a monthly cost, and it goes into the forecast along with the machines.

## When not to use this design
**Few accounts.** A cooperative with 8 thousand members can rehearse everything and switch over a weekend. Five waves would cost more than the risk.

**The old system is about to fall.** If the supplier ends support in six months, 18 months of waves is an impossible choice. Reduce the scope until it fits, and accept a larger switch.

**The calculation rule will change at the same time.** If the aim is also to redesign the products, the shadow is no use, because there is nothing to compare with. Separate them: first the same product on the new system, then the new product.

**Nobody wants to live in the resting state.** If the honest answer to the Monday sentence is always "we could not stay there", the waves are slices of a single switch. Plan it as one.

# agora
## The page that went to the board
Olavo has forty minutes and three other items. This is the text Iara sent the day before, with the numbers from this lesson. The case is fictional.

**Decision requested.** Choose between three paths, by Friday: (A) a third attempt at the way back, with a new ceiling of 9.6 million; (B) stay at wave 2 and close; (C) reduce the scope to new accounts.

**Recommendation.** A, because the cause was demonstrated at the second failure. If the third fails, we move to B without another meeting.

| | A: third attempt | B: stay at wave 2 | C: new accounts only |
|---|---|---|---|
| Forecast | 8.4 million; range from 8.4 to 10 | What has been spent, plus returning the 2 thousand | No date for ending |
| The customer gains | Everything, at the end | Fast enquiry, already live | Only those who arrive now |
| The worst case | Another 400 thousand and a month, and we go to B | The old system stays hard to change | Two systems for ever |
| What would change our mind | The cause not being confirmed in Thursday's test | A new risk in the old system | A new ceiling, with a deadline |

**Where the 9.6 comes from.** With the same model of delays, and waves 4 and 5 still to come, there is a 93% chance of fitting under it. With 8.8 million it would be 55%.

**What we do not know.** The customers' contact rate. We assumed 6%, and the plan fits into six months of weekly batches only at 4.5% or less. Wave 4 measures that.

**What has changed since approval.** The ceiling of 8 million had a 28% chance of being enough, and we did not say so. The mistake was ours.

**Who is against, and why.** Denise prefers B: she thinks the check still does not find every failure. Her argument is in the annex, written by her.

Five lines do the work. The recommendation comes with an **exit condition**. The worst case of each path is in the same table. What is not known has a name and a date for being known. The mistake was stated by those who made it. And the disagreement was written by the person who disagrees, not summarised by someone who had lost patience with her.

## The rejected options deserve their best defence
Those who decide trust a recommendation more when they see that the others were taken seriously. The test is this: someone who favours the rejected option would read your paragraph and say "that is exactly what I think".

**Switching everything over a bank holiday.** The best defence: it ends 18 months of two systems, which are the plan's largest cost; it removes the bridge, the double checking and the batches; and it concentrates the bank's attention on one date, instead of wearing it out for a year and a half. What weighs against it, at Alameda: the way back would have been tested for the first time with 6 million accounts, and we know what happened with 2 thousand. What would make us choose it: three complete rehearsals in a row, with the way back, and a holiday long enough to undo it.

**Taking the old programs to another machine.** The best defence: it is the shortest path, it preserves a calculation that has worked for decades and it cuts a good part of the infrastructure bill. Of five modernisations studied by Khadka and colleagues, the two that did this saved a great deal and kept the old language [@khadka2015, p. 484-485]. What weighs against it: the reason for the project is the difficulty of change, and that would travel too. What would make us choose it: if the problem were the price of the machine, not the time it takes to launch a product.

**Doing nothing.** This option is usually missing from the paper. The best defence: the old system works, the money earns more elsewhere and the technology of three years from now will be better. What weighs against it: the team that knows the old system is retiring. If that is not true in your case, take the option seriously.

## Thursday's test
Olavo agreed to discuss option A only after seeing the cause. The scene is short, and it was the one that decided.

**Denise:** "I took 200 test accounts and created scheduled payments on different days. With yesterday's program, the way back loses 11. All of them are old contracts with a new schedule."

**Iara:** "That's the cause we suspected. And with the correction?"

**Denise:** "Zero. And I planted ten errors of other kinds. The check found all ten."

**Olavo:** "So it's settled?"

**Denise:** "It's demonstrated in 200 accounts that I made up. I know the cases I know. The third attempt is for the ones I don't."

**Olavo:** "And why would you still rather stop at wave 2?"

**Denise:** "Because nine colleagues found errors that we didn't. If I'm wrong, it costs an extra month. If you're wrong, it costs the trust of people who trust us."

Denise's answer did not win. It went into the annex, and it changed one line of the plan: the third attempt now included savings groups, insurance and donations, which use the same path. A disagreement that is properly heard improves the decision that goes against it.

## Ten minutes on your feet
1. **One minute: the decision.** "I need you to choose between three paths. I recommend the first, with one condition."
2. **Two minutes: where we are.** The shadow and the enquiries are worth money today. The way back failed twice, among staff, and no customer was affected.
3. **Two minutes: why in this order.** "The cheapest order on paper is another one. We are paying 230 thousand more, on average, to have a place to stop. We are in it now."
4. **Three minutes: the money, as a range.** "It will cost between 8.4 and 10 million. The most likely is close to 9."
5. **One minute: the exit.** "If it fails, we stop at wave 2, and I will not ask again."
6. **One minute: silence.** Let the first question come.

The fourth item frightens the person presenting. Giving a range feels like weakness. Anne Marthe van der Bles and colleagues tested this with news items, in five experiments with 5,780 people. Those who were given the uncertainty along with the number perceived more uncertainty, and trust fell **little**. The fall came mainly from saying in words that "there is uncertainty". With a **numerical range**, the effect was close to zero: $-0.03$ standard deviations, against $-0.21$ in the version with words [@vanderbles2020]. These are news readers, not boards approving a budget; the transfer is this lesson's. Even so, the practical choice is clear: say "between 8.4 and 10", and never "it may vary a little".

## Eight questions that will come, and what to answer
**"Why not do it all over a bank holiday?"** Because the way back would be tested for the first time with 6 million accounts. We already know it failed twice with 2 thousand.

**"Why not start with the most profitable customers?"** Because they are also the ones we lose most by if the way back fails. They got the fast enquiry in wave 2.

**"You said 8 million and now you say 9. What guarantees it won't be 12?"** Nothing guarantees it. Twelve would take twelve months of delay, and we stop long before: the forecast is reviewed every month, and the ceiling is triggered by the forecast.

**"The supplier guarantees that it works."** Ask for the guarantee in the form of proof: let them run the way back with our accounts, in front of us, with ten planted errors.

**"Another bank did it in a year."** Ask how many accounts, what stayed on the old side and when the last invoice was paid. The answer is often the one from the progress report, and not the one about the shutdown.

**"And if I say no to everything?"** Then we stay at wave 2. It is a safe place, and the expense of keeping both sides ends. The cost changes address: each new product goes on taking months, because the old system is hard to change.

**"Will the regulator accept it?"** The rules we read ask for risk identified beforehand, continuity that has been tested and notice of relevant contracts. The table is in the annex, and the last word belongs to legal and to the regulatory team.

**"Would you bet your job on this?"** It is a bad question, and it deserves a good answer: "I bet that we will know early if I am wrong, and that finding out will cost little. That is why we designed it this way".

## On Monday, in one hour
1. **Ten minutes.** Write your plan's waves in a column. Beside each, the proof it delivers. Where there is no proof, write "task".
2. **Ten minutes.** Complete for each one: "if they cancel on Monday, on Tuesday we…".
3. **Fifteen minutes.** Add up the durations. Ask each person responsible for the best, the likely and the worst case. Add up the likely ones. Compare with the ceiling.
4. **Fifteen minutes.** Ring customer service. How many extra contacts a day can they take? Divide.
5. **Ten minutes.** Write the three stops, with a name and a time. Send them to whoever signs, before any of them is needed.

## Exercises
::: exercicio 1. What is missing from this wave?
"Wave 2: in April, migrate the business accounts of the southern region." Which of the six parts are present? Rewrite the whole wave, inventing what is missing.
:::
::: solucao
There is a group and a change. The date is not a ceiling. What is missing is the proof demanded, the proof delivered, the resting state and the ceiling. One possible version: "Group: 12 thousand accounts of companies in the south, with at least 500 that run a payroll. Demands: way back rehearsed, including scheduled payments. Delivers: one complete payroll with no difference. Rest: the 12 thousand on the new side for up to four months, with a bridge for transfers. Ceiling: three months and 900 thousand." If your proof is "accounts migrated successfully", try again: that describes the task.
:::

::: exercicio 2. The free order, by hand
Three independent tests: A costs 6 and stops the plan with a chance of 30%; B costs 2 and stops it with 20%; C costs 3 and stops it with 5%. (a) What is the order with the lowest expected spend? (b) Calculate the spend for that order and for the reverse one. (c) Now B requires A. What changes?
:::
::: solucao
(a) The ratios are $6/0.3 = 20$, $2/0.2 = 10$ and $3/0.05 = 60$. Order: B, A, C. (b) B, A, C: $2 + 0.8 \times 6 + 0.8 \times 0.7 \times 3 = 8.48$. C, A, B: $3 + 0.95 \times 6 + 0.95 \times 0.7 \times 2 = 10.03$. (c) The allowed orders are A-B-C, A-C-B and C-A-B. A-B-C: $6 + 0.7 \times 2 + 0.7 \times 0.8 \times 3 = 9.08$. A-C-B: $6 + 0.7 \times 3 + 0.7 \times 0.95 \times 2 = 9.43$. The best is A-B-C. The requirement costs $0.60$ on average, and that is the most it is worth paying to remove it.
:::

::: exercicio 3. The chance of the whole
A plan has $n$ waves, each with a chance $p$ of being on time, independent of each other. (a) What is the chance that all of them are? (b) For $n = 5$, which $p$ gives 80% for the whole? (c) Delays usually share a cause: the same team, the same supplier. Does that raise or lower the chance of all being on time, with the same $p$? And the chance of a very large delay?
:::
::: solucao
(a) $p^n$. (b) $0.8^{1/5} = 95.6\%$ for each one. (c) It raises the chance of all being on time: in the extreme where all five depend on a single cause, the chance is $p$, and not $p^5$. It also raises the chance of an enormous delay, because when one slips the others tend to slip. The average does not change; the range widens. That is why a common cause is good news for someone looking at "everything on time" and bad news for someone who has to pay for the worst case.
:::

::: exercicio 4. When the planted proof fails
To test the check, the team plants 10 errors. The check finds 8. (a) What is the estimate of the chance of finding an error? (b) If the real way back produced errors and the check found 31, how many do you estimate in all? Compare with the 40 in the case. (c) What assumption lies behind this, and how can it fail?
:::
::: solucao
(a) 80%. (b) $31/0.8 \approx 39$, close to the 40. (c) It assumes that the planted errors are as visible as the real ones. Whoever plants chooses errors they can imagine, and the real ones include those nobody imagined. In the case, the nine that escaped were all of one kind, scheduled payments. If no planted error is of that kind, the estimate comes out optimistic. Ask for the errors to be planted by someone from outside the team. With ten, the margin is wide: 8 out of 10 is compatible with a real chance between about 44% and 97%.
:::

::: exercicio 5. The batch that fits
The centre can take $K$ extra contacts a day. A batch of $N$ accounts generates $rN$ contacts in all, a fraction $f$ of them on the first day, and the flow falls by a ratio $g$ each day. (a) Show that there is no queue if $N \le K/(rf)$. (b) With a batch every 7 days, the next batch meets leftovers from the previous one. Show that, in steady state, the first day receives $rfN/(1-g^7)$. (c) Redo Alameda's sum with $K = 3{,}000$, $r = 6\%$, $f = 30\%$ and $g = 0.7$.
:::
::: solucao
(a) The first day is the worst, because the flow falls. If $rfN \le K$, no day goes beyond capacity. (b) The batch from $j$ weeks ago still sends $rfN\,g^{7j}$. The sum is geometric: $rfN(1 + g^7 + g^{14} + \dots) = rfN/(1-g^7)$. (c) $g^7 = 0.082$. The largest batch falls from 167 thousand to $167 \times (1 - 0.082) \approx 153$ thousand. That is 38 batches for 5.7 million, and not 35. The lesson's sum was generous. Note too that $f/(1-g)$ should be 1 if all the contacts arrive at that rhythm: $0.3/0.3 = 1$. The numbers are consistent.
:::

::: exercicio 6. Defend the order you did not choose
Write the best possible defence of the order shadow, staff, 5%, enquiries, everyone. Then say which fact would make you adopt it.
:::
::: solucao
A good defence: it spends 230 thousand less on average; it reaches the greatest risk, the way back, three months sooner; it avoids building a read copy that will be redone when the accounts change place; and it prevents the premature relief of "we have already delivered something". Facts that would make it better: the present enquiry already being good, so that the customer would not notice the difference; the budget being guaranteed by law or contract, so that nobody needs a visible result; or the chance of staff stopping the plan being well above 20%.
:::

## A case in which the proofs disagree
::: exercicio 7. Qualifying question: Banco Jatobá and the wave nobody wants
Banco Jatobá is fictional, with 2 million deposit accounts. It is in month 13 of 20. Waves 1 to 3 are finished. Wave 4, with 100 thousand accounts, has been running for six weeks.

**The numbers.** Differences in the check: zero over the last 30 nights. Contacts: 7% of accounts, against 4% assumed. Among people over 70, 19%. The way back was rehearsed five months ago, before the new system gained an automatic investment feature. The cost forecast is 11.2 million, with a ceiling of 11. The old system's contract renews for 24 months unless notice is given within 45 days, and the penalty for renewing and leaving midway is 1.5 million.

**The voices.** The finance director wants to give the old supplier notice now: "zero differences in 30 nights". The head of customer service wants to stop for six weeks and redo the screens. The architect wants to repeat the rehearsal of the way back, which takes three weeks. The product director points out that automatic investment already has 22 thousand customers, all on the new side. Legal asks what will be said to those over 70.

Write the recommendation on one page: what is known, what is not known, the decision, the date and the exit.
:::
::: solucao
**What is known, and how much it is worth.** Zero differences proves what the check looks at. Does it look at automatic investment? If it was set up before that feature, 22 thousand accounts may be out of its reach. The way back is **not proved**: the proof aged when the system gained a feature the old one does not have. An account with automatic investment has nowhere to go back to. The contact rate has almost doubled, and the average hides a group at 19%.

**The trap in the deadline.** Giving the supplier notice within 45 days closes the way back after the contract ends. Not giving it costs up to 24 months or 1.5 million. The decision looks binary and is not: ask for a price to renew for six or twelve months. There is an earlier question: how much is really left? From 100 thousand to 2 million, with 7% contact, the sum of the batches has to be redone.

**One defensible answer.** Do not start new batches. In three weeks, repeat the rehearsal with accounts that hold investments, and decide what "going back" means for them: closing the investment, keeping it on the new side or not allowing the way back and accepting that in writing. In parallel, redo the two screens that generate most contact and open a personal service for those over 70, with notice by letter and telephone. On day 30, decide the contract with the results in hand and a quotation for a short renewal. Ask now for a ceiling of 12.5 million, with the range.

**Another defensible answer.** Give the old supplier notice now, negotiating an expensive monthly extension, on the grounds that a 24-month renewal would remove all the pressure to finish. Whoever defends this has to say that they are buying haste, and show the plan for the case in which the way back fails in the rehearsal.

**Answers that do not pass.** "Thirty nights with no difference, go ahead." Using the 7% average without mentioning the 19%. Treating people over 70 as the problem, instead of treating the screens and the channel. Ignoring automatic investment. Asking for another 200 thousand and pretending that the rest is under control.

**Marking criteria (10 points).** Saw that the proof of the way back has expired (2). Asked what the check does not cover (1). Separated the average from the group and proposed action for it (2). Treated the contract as a decision with alternatives and did the sum (2). Defined the resting state during the three weeks (1). Said what is not known and when it will be (1). Gave the exit, with a name and a ceiling (1).
:::

## A research project that fits in one semester
**Question.** In migrations done in waves, do the plans say which proof each wave delivers, and does that change what happens when a wave fails?

**Method.** Multiple case study, with 6 to 10 migrations, completed or interrupted, in organisations from one sector. For each, collect the approved plan, the minutes of go-ahead decisions and the actual schedule. Two people classify each wave by this lesson's six parts, without talking to each other. Interview those who proposed, those who signed and those who served the public.

**Data.** Documents and interviews. In public bodies, part of this can be requested under freedom of information law.

**Threats to validity.** Those who tell the story already know the ending. Well-written plans may come from organisations that are better at everything. Abandoned migrations leave less paper. Compare memory with the minutes, and look actively for the interrupted cases.

**What would already be a contribution.** A description of where the projects stopped when they were interrupted, and whether it was possible to stay there.

# lembrar
## What is firm and what is a bet
**Firm**, because it is proved: with no requirements, the order with the lowest expected spend follows the ratio between cost and chance of stopping; with requirements, that order may not be possible; and the chance of five deadlines being met is far smaller than that of each one.

**Firm**, because it is in the rules read on 29 December 2026: the risks of significant changes are identified beforehand; the contracting of relevant cloud services is notified within ten days; records of transactions are kept for at least ten years.

**Reasonable**, because public cases point the same way: small tests get the scale wrong; postponing a group has a cost the spreadsheet forgets; long programmes are interrupted for outside reasons.

**A bet**, because we found no measurement: that planning by proofs gives a better result than planning by deliveries. The argument is logical, and the experience of people who work in this supports it. That is not evidence.

## What is still being argued about
::: debate Deliver value early or discover the risk early?
**Value early.** A project with nothing live is the first to be cut. Wave 2 bought time and trust.

**Risk early.** Each month spent before the hardest proof may be thrown away. The sum about the order shows a difference of 230 thousand, and in larger projects it is larger.

**How to decide.** Ask what threatens your project more: running out of money for lack of results, or finding out late that it does not work? At Alameda, the board was new and the budget annual. With a guaranteed budget and unknown technology, reverse it.
:::

::: debate Is the rule of three failures good, or is it superstition?
**It is good.** It was written beforehand, anyone can understand it and it takes the decision away from people who are exhausted.

**It is superstition.** Three does not come out of any sum. Two failures with a demonstrated cause are less serious than one failure with no explanation.

**A better version.** Count only the failures **with no demonstrated cause**, and let the money ceiling take care of the rest. At Alameda, the count would be one, not two. The board would still be called, because the ceiling was broken.
:::

## Open problems, and how to investigate them
::: aberto How do you add up proofs that age?
**Question.** How much is a proof of the way back from five months ago worth today? **Method.** Record, across several migrations, the changes made to the system between two rehearsals and the result of the second. **Threat.** Those who rehearse often also change things with more care. **What would change the conclusion:** if the chance of failing the second rehearsal does not depend on the changes, the proof expires with time, and a calendar would be enough.
:::

::: aberto What is a good order when the chances are guesses?
**Question.** Does the optimal order change much when the chances of stopping are estimated by optimistic people? **Method.** Simulate with chances drawn around the guess and count in how many cases the chosen order is still among the best two. **Data.** The guesses, before, and what happened, after. **Threat.** Few organisations write the guess down.
:::

::: aberto Who is left until last, in real banks?
**Question.** Does the order of the waves repeat inequalities of income, age and region? **Method.** Compare the date of crossing with the customer's profile, in aggregated data. **Threat.** It is sensitive information and seldom published; a study would need an agreement with the institution and care with privacy.
:::

## What would make this lesson change its advice
A set of account migrations in which a single switch, fully rehearsed, had caused less harm than waves, for banks of the same size. It would also change if the cost of running both turned out, in practice, to be far greater than planned: the policy would no longer be worth the premium.

## If you keep four sentences
1. **A wave buys a proof and ends in a place where you can live.**
2. **Show the price of the order you chose.** The defence becomes stronger.
3. **Add up the delays before you ask for the ceiling, and give the range in numbers.**
4. **To stop, one person. To start again, two.**
