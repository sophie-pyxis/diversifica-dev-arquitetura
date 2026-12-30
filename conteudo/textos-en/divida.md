# ideia
## What Cunningham said, and what was made of it
The metaphor was born in a two-page report, in 1992, about a program for investment portfolios. Ward Cunningham was arguing for writing early, with the understanding you have, and **rewriting soon** when the understanding improves. Shipping the first version is like going into debt. A little of it speeds things up, so long as it is paid back promptly. The danger is not paying: every minute spent on code that is not yet right counts as interest [@cunningham1992].

Notice what is not there. He is not talking about code done badly in a hurry. He is talking about code that was good for what was known. The debt is the distance between the program and what the team *has come to understand*.

Usage has grown far beyond that. Martin Fowler proposed two axes: a debt may have been taken on deliberately or inadvertently, and it may have been prudent or reckless. The most interesting corner is the prudent and inadvertent one, that of the good team that finishes the project and only then sees what the right design would have been [@fowler2009]. That is Cunningham's original case.

::: definicao Technical debt (Dagstuhl, 2016)
In 2016 a seminar brought research and industry together and reached a working definition. Technical debt is a collection of design or implementation constructs that suit the short term and set up a technical context able to make future changes dearer or impossible. It is a liability, actual or *contingent*, and its effect is limited to internal qualities of the system, chiefly how readily it can be maintained and evolved [@avgeriou2016, p. 112].
:::

Three words do heavy work in that sentence. **Contingent**: it may never be called in. **Internal**: a missing button is not debt, even if it hurts. **Constructs**: the debt lives in something you can point to.

## One principal, two kinds of interest
The same seminar separated parts that everyday conversation mixes up [@avgeriou2016, p. 113].

| Part | What it is | In the leaking roof |
|---|---|---|
| initial principal | what was saved by taking the shortcut | the cheap roof |
| current principal | what the repair costs today | today's building work |
| recurring interest | the extra paid on every change | the bucket |
| accruing interest | the cost of building more on top of what is not right | the stain that spreads |

The first two rows are hardly ever equal. The shortcut that saved three days may cost thirty to undo, because a great deal has come to depend on it. The last two call for different sums. The lesson's program treats interest as recurring and constant: 8 a month, every month. "Watch it run" shows what changes when it grows.

## Where the metaphor misleads people who know finance
Klaus Schmid devoted a paper to the limits of the metaphor and the risk of stretching it too far [@schmid2013]. Three differences change decisions.

**Interest does not run with time.** Fowler points out that it is charged only when somebody touches that part. Dreadful code that nobody touches costs nothing [@fowler2019]. So the first question about a debt is how many times a month people pass through it.

**Nobody signed the contract.** A bank tells you the rate beforehand. Here both principal and interest are estimates, often made by the person who wants to do the repair.

**You can choose never to pay.** If the system is switched off, the debt goes with it. A financial creditor does not accept that way out. It is what makes the system's remaining life the most important number in the sum.

## Neighbours that are not the same thing
**A code smell** is a visible sign in the text of the program, the subject of [aula:cheiro]. It may point to a debt or cost nothing at all.

**A defect** is wrong behaviour. It has somebody to complain about it.

**Machine learning's own kind of debt** takes forms that ordinary code does not, such as data that changes without notice. It is in [aula:dividaml].

**A recorded exception to a rule** is what you write when the decision is "accept". The next lesson, [aula:dividaregistro], deals with how to write it so that somebody comes back.

# imagine
The leak is right to separate the repair, done once, from the bucket, emptied for ever. It is also right to ask how long the association will stay in the building.

It hides who pays. The committee put off the roof. The cleaner empties the bucket. Software is similar: the decision to postpone is taken in a meeting, and the interest turns up in another team's day, sometimes years later. A sum that does not say *whose* time it is persuades few people.

It also suggests that every leak can be seen. Much debt appears as slowness, and slowness has many causes. Nobody looks at a six-day task and sees that it would have taken four.

# preveja
## The ugliest debt is seldom the dearest
Many people point first to the old report, because it is the worst code. The sum says to pay off the sign-up. The mistake has a cause that can be named: the principal is *visible*, it is in the open file, and the interest is the product of two numbers that are not there.

$$ \text{interest per month} = (\text{changes per month}) \times (\text{extra on each change}) $$

The report may charge two extra days per change. With one change every two months, that comes to a day a month. The sign-up charges one extra day, eight times a month. Code that is twice as bad charges eight times less.

The advantage of this separation is that the first factor can be measured. The project's history says how many times each file changed last year. The second remains an estimate.

## People value distant gains less
Suppose a week of work now will save days in the future. How many days must it save to be worth doing? If only the sum mattered, the answer would not change with the distance of the gain. Christoph Becker and colleagues put this to 33 people from two Greek companies, with horizons from 1 to 10 years. Nearly all asked for a larger saving over a longer horizon [@becker2019, p. 6]. Variation was wide: one person asked, for two years, for thirty times the effort invested [@becker2019, p. 7]. Three did not discount at all.

The study is small and uses an imagined case. It does not say whether discounting is a mistake. A ten-year project really may be cancelled first, and asking more of it is prudence. What it shows is that **two reasonable people, with the same days on the table, reach opposite decisions** because they disagree about the future, not about the code. Writing down the system's assumed life, as the lesson's program forces you to, brings that disagreement out.

## The reasons for not paying are hardly ever technical
Sávio Freire's thesis, at UFBA in Brazil, gathered answers from 653 professionals in six countries. Around 60% said that the debt they had in mind had not been paid. Among the 261 people who explained why, the reasons most often cited were focus on short-term goals (26%), lack of organisational interest (18%), lack of time (16%) and cost (13%). The complexity of the debt itself came in at 5% [@freire2023, p. 93-94].

These are the opinions of respondents about a case they chose. Even so, the list has a lesson for anyone about to ask for time: the discussion that decides is about deadlines and interest. Bringing an argument about the elegance of the code answers a question nobody asked.

## When the debt has an author, and she is in the room
Deadlines and interest decide more than complexity does. There is one more thing on the table, which none of the survey's answers names: somebody made the debt. The scene is composite and fictional, and the numbers are made up.

A company that maintains cold rooms hired Murilo to lead its technology. In his fifth week, he presents a list of eleven debts. The first says: "Technician dispatch: absurd bodge, done without thinking". Repair of 30 days, interest of 5 days a month. The sum is sound: it breaks even in six months.

Rosângela wrote the dispatch. She is sitting two chairs away from him. Nobody looks at her, and that is how everyone notices.

### The 19 days that are not on the list
In 2020, a competitor closed, and 1,200 cold rooms passed to the company overnight. Calls were being handed out by telephone. Rosângela built the dispatch in 19 days, with three shortcuts, and sent an email saying which they were. She asked twice to go back to them. Both answers were "after the quarter". Today there are 4,700 cold rooms.

It is the Cunningham case that opens this lesson, made worse by one thing: she **knew** which the shortcuts were, and said so. What was missing was someone to pay.

Murilo hadn't read the email, because nobody told him it existed. He was hired to speed up deliveries and has a quarter to show results. He has learned, in other places, that lukewarm text wins no budget.

Rosângela isn't spotless in this story either. Since March, the fixed table of technicians, one of the three shortcuts, has been sending calls to a person who left. She corrects it by hand every Monday and has told no one. After that slide, she is even less likely to.

### The adjective works, and that is the trouble
Nathan Cassee and colleagues showed 59 people who develop software some descriptions of technical debt, with and without negative language. Among those who agree with reading negativity as a sign of priority, the negative tone made the urgency score almost twice as likely to go up as to go down. Among those who disagree, the effect was close to none. And 67% said it was unacceptable to write like that to gain priority [@cassee2025, p. 18 to 22]. These are four descriptions, in an experiment, with a good deal of uncertainty in the estimates. The study looks at the tone about the **code**, and not about whoever wrote it.

So Murilo is partly right about the budget. What he left out of the sum is the price. Whoever took the next shortcut will hide it, and a list of debts depends on the people who know them.

| What to do with the line | Gains | Loses |
|---|---|---|
| Leave it as it is | quick attention from whoever decides | the information held by those who know |
| Take it off the list, to spare Rosângela | peace for a week | 5 days a month, and the truth |
| Rewrite it with a date, context and a number | a sum that stands up, and the email back on the table | time, and the image of the newcomer who sees everything |

Murilo goes to Rosângela in private and asks: "what did you know in 2020 that I don't?". She shows him the email. The next day, she shows him the table. The interest rises to 6 days, because the Monday correction wasn't in the sum.

The new line: "Dispatch. Built in 19 days, in 2020, to take on 1,200 cold rooms. Three shortcuts declared at the time. With 4,700, they cost 6 days a month. Repair: 30 days". At the next meeting, he says that the earlier sentence was his, and wrong.

Who does the repair is still open. Murilo wants Rosângela, who knows all of it. She doesn't want to: it would be another year as the owner of dispatch. They agree that someone else repairs it and she answers questions, four hours a week. The repair goes from 30 to 38 days. That is the price of the knowledge no longer living in one head.

::: exercicio Rewrite the line
The list says: "Parts report: a horror, nobody knows who let this through". You know that it was built in 2022, in eight days, for an inspection, and that today it costs 2 days a month. Rewrite the line in up to four sentences and say what you would ask first.
:::
::: solucao
One version: "Parts report. Built in 2022, in eight days, to satisfy an inspection, which it did. Today it costs about 2 days a month, because each new part means editing three places. Repair: to be estimated with whoever maintains it". First, I would ask whoever built it: "which shortcuts did you choose, and does any of them still protect something?".

**Marking, from 0 to 5.** Says what the shortcut bought (1). Gives today's cost with a cause that can be checked (1). Doesn't invent what it doesn't know, such as the principal (1). Doesn't judge a person or use an adjective in place of a number (1). Asks whoever built it before publishing (1). The "three places" cause is an example: if you haven't checked it, write "cause to be confirmed".
:::

**One step up.** A principal adds a column to the list of debts: "what this bought, and who accepted it". A director reads that column and finds her own signature. She was the one who said "after the quarter", twice. A debt without the name of whoever authorised it always looks like the fault of whoever typed.

# rodar
## When interest grows, the question changes from "whether" to "how often"
The lesson's sum assumes constant interest. It may grow, because new code copies and works around what it finds. William Levén and colleagues tested this in an experiment with 29 people, who extended systems carrying a lot of debt or little. In the system with much debt, the chance of duplicating logic that already existed was estimated to be 102% higher, for somebody with ten years of experience, and the analysis tool found 117% more problems in what was written [@leven2024, p. 22-23]. People were partly aware of it [@leven2024, p. 26].

Suppose, then, that monthly interest starts at zero after a clean-up and grows by $g$ days every month. A clean-up costs $P$. How often should you do it?

::: teorema The cheapest interval
Cleaning up every $T$ months, in continuous time, the average cost per month is
$$ C(T) = \frac{P}{T} + \frac{g\,T}{2} $$
and the minimum is at $T^* = \sqrt{2P/g}$, with cost $C(T^*) = \sqrt{2Pg}$.
:::

::: demonstracao
In a cycle of $T$ months, interest at instant $t$ is $g\,t$, and it adds up to $g\,T^2/2$. Adding the clean-up and dividing by $T$ gives $C(T)$. By the inequality between arithmetic and geometric means,
$$ \frac{P}{T} + \frac{gT}{2} \;\ge\; 2\sqrt{\frac{P}{T}\cdot\frac{gT}{2}} = \sqrt{2Pg} $$
with equality when $P/T = gT/2$, that is, $T = \sqrt{2P/g}$.
:::

At the best point the two pieces are equal: you spend as much on cleaning as on interest. That gives a rule that fits into a meeting. If in a year the team spent many more days on friction than on improvement, it is cleaning too little. If the reverse, it is cleaning too much.

```python rodar
from math import sqrt


def cost_per_month(interval, repair, decay):
    interest = sum(decay * month for month in range(1, interval + 1))
    return (repair + interest) / interval


repair = 12
print("decay/month  best interval  formula  cost/month  only at month 24")
for decay in [0.1, 0.5, 2.0]:
    best = min(range(1, 61), key=lambda t: cost_per_month(t, repair, decay))
    formula = sqrt(2 * repair / decay)
    cost = cost_per_month(best, repair, decay)
    late = cost_per_month(24, repair, decay)
    print(f"{decay:11} {best:7} months {formula:8.1f} {cost:11.2f} {late:17.2f}")
```

The program counts in whole months, which is why the best interval comes out close to the formula and not equal to it. The last column shows the price of waiting two years. With slow decay, next to nothing: 1.75 against 1.60. With fast decay, three times as much. **The urgency of cleaning depends on the speed of the decay, not on the size of the mess.**

```svg alt="Two sawtooth charts over 24 months: above, clean-ups every 7 months keep interest low; below, with no clean-up until month 24, interest climbs without stopping" legenda="Height is that month's interest, and the coloured area is what was paid. Compare the upper area with the lower one and count the dots: each costs one clean-up."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M46 110H380M46 222H380" stroke="#94a3b8" stroke-width="2"/><polygon points="46,110 141,88 141,110 236,88 236,110 332,88 332,110 372,100 372,110 46,110" fill="#1f3a5f" stroke="none"/><polyline points="46,110 141,88 141,110 236,88 236,110 332,88 332,110 372,100" fill="none" stroke="#6aaeff" stroke-width="3"/><polygon points="46,222 372,145 372,222 46,222" fill="#43262a" stroke="none"/><polyline points="46,222 372,145" fill="none" stroke="#fb8b8b" stroke-width="3"/><g fill="#facc15"><circle cx="141" cy="110" r="6"/><circle cx="236" cy="110" r="6"/><circle cx="332" cy="110" r="6"/><circle cx="372" cy="222" r="6"/></g><text x="46" y="28" font-size="15" fill="#6aaeff">every 7 months: interest stays low</text><text x="46" y="48" font-size="15" fill="#facc15">dot = one clean-up</text><text x="46" y="148" font-size="15" fill="#fb8b8b">every 24 months: interest climbs</text><text x="46" y="246" font-size="15" fill="#94a3b8">0</text><text x="372" y="248" font-size="15" text-anchor="middle" fill="#94a3b8">24</text><text x="205" y="248" font-size="15" text-anchor="middle" fill="#94a3b8">months</text></svg>
```

## How debt is paid in real life
Georgios Digkas and colleagues followed 57 Java projects from Apache week by week. Among the problems that did get fixed, almost 20% went in the first month and more than half in the first year. The rest have a tail that runs past ten years [@digkas2018, p. 10]. In most projects, however, fewer than 30% of the problems were fixed [@digkas2018, p. 11]. Anyone who reads only the first sentence concludes that debt is paid quickly. It describes the ones that were paid.

Large repairs are another species. James Ivers and colleagues surveyed 107 professionals about refactorings that take whole teams. The mean effort reported was above 1,500 staff days, and 71% had wanted to do one and could not, nearly always because new features came first [@ivers2022, p. 5]. The mean is pulled up by the largest cases, which range from tens to thousands of days. The message for the model is that $P$ does not have a single scale. Everyday repairs fit inside the tasks. The others compete with products for a budget.

## Paying little by little, where people pass
Fowler suggests paying the principal in instalments: with each change, spend a little more and leave that stretch better. The argument is attractive because it organises itself. The parts most often changed receive the most care, and they are the ones that charge the most [@fowler2019].

The rule has a limit, which the model helps to show. It works when the repair can be divided. Renaming, extracting a function, covering with a test: each piece already pays. Changing the format of a piece of data that twenty places read does not divide like that. Half of that change does not halve the interest; it raises it, because now there are two formats. For that case there is the previous lesson, [aula:paralela], which turns an indivisible repair into steps with a set end.

# linhas
## What if nobody knows how long the system will live?
The line `life = 12` is the most fragile in the program. Projects die early and outstay their welcome. Can you decide well without knowing that number?

The problem has already been studied under another name. Someone going skiing without knowing for how many days can hire the equipment daily or buy it once. Hiring is paying interest; buying is paying the principal; the snow running out is the system being switched off. Zvi Lotker, Boaz Patt-Shamir and Dror Rawitz call it the fundamental dilemma between renting and buying [@lotker2008, p. 503]. The idea is to compare the decision with that of somebody who knew the future, and to measure the worst possible ratio between the two costs.

::: teorema The break-even rule
Let the principal equal $n$ months of interest, with $n \ge 1$ a whole number. The strategy of paying interest for $n-1$ months and, if the system is still alive, doing the repair never costs more than $2 - 1/n$ times the cost of somebody who knows the future. No other fixed choice of month guarantees a smaller ratio.
:::

::: demonstracao
Count in units of one month's interest, so that the principal is worth $n$. Somebody who knows that the system will live $v$ months spends $\min(v, n)$. Somebody who decides to repair after $k$ months spends $v$, if $v \le k$, and $k + n$, if $v > k$.

Fix $k$. If $v \le k$ and $v \le n$, the ratio is 1. The worst situation for $k < n$ is for the system to last one month beyond the decision, $v = k+1$: the cost has already jumped to $k+n$, and the ideal is still as small as it can be, $k+1$. The ratio is
$$ \frac{k+n}{k+1} = 1 + \frac{n-1}{k+1} $$
which falls as $k$ grows. The smallest value with $k \le n-1$ is at $k = n-1$, and it is $(2n-1)/n = 2 - 1/n$.

If $k \ge n$, take $v = k+1$: the ideal spends $n$, and the ratio is $(k+n)/n \ge 2$. That is worse.
:::

```python rodar
def cost(life, pays_at_month, principal, interest):
    if life <= pays_at_month:
        return interest * life
    return interest * pays_at_month + principal


def worst_ratio(pays_at_month, principal, interest):
    ratios = []
    for life in range(1, 241):
        ideal = min(principal, interest * life)
        ratios.append(cost(life, pays_at_month, principal, interest) / ideal)
    return max(ratios)


principal, interest = 20, 2
print("pays after  worst case")
for month in [0, 5, 10, 20, 40]:
    print(f"{month:3} months {worst_ratio(month, principal, interest):8.1f} times the ideal")
best = min(range(61), key=lambda m: worst_ratio(m, principal, interest))
print("smallest worst case: pay after", best, "months")
```

With principal 20 and interest 2, we have $n = 10$. Paying on the first day may cost ten times the ideal, if the system dies the following month. Never paying has no limit. Paying after nine months guarantees, in the worst case, 1.9 times.

```svg alt="Chart of total cost against the life of the system: paying now is a straight line at 20; never paying climbs without limit; the break-even rule climbs with the interest until month 9, jumps to 38 and stays there" legenda="Pick a life on the bottom axis and go up. The lowest line is the best decision for that life. The green one is never the best after month 9, and never exceeds twice the best."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M50 26V206H384" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M50 134.0H375" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><path d="M50 206.0L362 33.19999999999999" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="3 5"/><path d="M50 206.0L167 141.2V69.19999999999999H375" fill="none" stroke="#34d399" stroke-width="3.5"/><g font-size="15" fill="#e6edf3" text-anchor="end"><text x="42" y="139.0">20</text><text x="42" y="74.19999999999999">38</text><text x="42" y="210.0">0</text></g><text x="167" y="225" font-size="15" text-anchor="middle" fill="#34d399">9</text><text x="362" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">24</text><text x="216" y="246" font-size="15" text-anchor="middle" fill="#94a3b8">months the system lives</text><text x="271" y="154.0" font-size="15" text-anchor="middle" fill="#facc15">pay now: 20</text><text x="163" y="60.19999999999999" font-size="15" fill="#34d399">break-even rule</text><text x="343" y="39.19999999999999" font-size="15" text-anchor="end" fill="#fb8b8b">never pay</text></svg>
```

The rule in words: **when the interest already paid gets close to the price of the repair, do the repair**. It does not ask you to predict the system's life. It asks you to write the interest down, which is a far more modest demand. It is also a good argument in a stalled meeting, because it turns "one day" into a number that is getting nearer.

Drawing the month of the decision at random, with the right distribution, brings the expected ratio down to about 1.58, and that is the best value possible [@lotker2008, p. 504]. Nobody is going to draw lots for the month of a refactoring. The result matters for another reason: it shows how much of the loss comes from not knowing the future, and not from deciding badly.

## When waiting is worth it, and when it is only postponement
The break-even rule protects against the worst case. If you have some idea of the odds, you can do better. The question that separates the cases is: **will waiting teach you anything?**

::: lema With no new information, there is no reason to wait
Suppose that each month the system has the same chance of being switched off, whatever its age, and that interest and principal are constant. Then the best decision is to repair now or never.
:::

::: demonstracao
If the system is alive in month $t$, the future ahead of it is equal, in probability, to the one it had in month 0. So the comparison between repairing and going on paying is the same in every month. If repairing is better in month $t$, it already was in month 0, and waiting only added $t$ months of interest. If it is not better in month 0, it will not be in any month.
:::

It remains to say which of the two. Let $q$ be the monthly chance of being switched off. The system gets to charge the $t$-th month of interest with probability $(1-q)^{t-1}$, and the expected total interest is

$$ j + j(1-q) + j(1-q)^2 + \dots = \frac{j}{q} $$

Repair now when $P < j/q$. The number $1/q$ is the average life in months, and it takes exactly the place of `life` in the lesson's program. Notice the shape of the sum too: each month is worth a little less than the one before, by a fixed factor. It is the same sum as that of somebody discounting the future at a constant rate. **Discounting may be only another way of saying that the project might not get there.** A team that discounts at 5% a month behaves like one that expects twenty months of life on average. Ask whether that is really what it expects.

Now the opposite case. In six months the company decides whether to buy a ready-made system. There is a one-half chance that the current one is switched off then, and one half that it lives for 36 months.

```python rodar
def expected(principal, interest, pay_at, scenarios):
    total = 0
    for chance, life in scenarios:
        if life <= pay_at:
            total += chance * interest * life
        else:
            total += chance * (interest * pay_at + principal)
    return total


scenarios = [(0.5, 6), (0.5, 36)]
for principal, interest in [(30, 3), (40, 2), (90, 2)]:
    plans = {"now": 0, "decide in month 6": 6, "never": 36}
    costs = {n: expected(principal, interest, m, scenarios) for n, m in plans.items()}
    text = ", ".join(f"{n} {c:.0f}" for n, c in costs.items())
    print(f"repair {principal}, interest {interest}: {text} -> {min(costs, key=costs.get)}")
```

Three debts and three answers. With a cheap repair, pay now: waiting costs more than it teaches. With a very expensive repair, accept. In the middle, the best choice is to **set the decision for month 6**. It beats the other two by eight days or more, and it does not come up in a conversation that allows only "pay" and "do not pay".

The lemma and the example say when "let us wait" is a decision. It is one when somebody can say *what* will become clear and *on what date*. Without that, it is postponement under a better name.

## Several debts, one budget
The program treats each debt on its own. With twenty days of slack and four candidates, the choice is a joint one. The habit is to sort by return per day invested and take from the top.

```python rodar
from itertools import combinations

items = {"sign-up": (12, 30), "report": (10, 24), "login": (10, 23), "search": (4, 5)}
slack = 20


def by_ratio():
    order = sorted(items, key=lambda i: items[i][1] / items[i][0], reverse=True)
    choice, used = [], 0
    for item in order:
        if used + items[item][0] <= slack:
            choice.append(item)
            used += items[item][0]
    return choice


def exact():
    groups = [
        g for n in range(5) for g in combinations(items, n) if sum(items[i][0] for i in g) <= slack
    ]
    return max(groups, key=lambda g: sum(items[i][1] for i in g))


for name, choice in [("best return first", by_ratio()), ("best set", exact())]:
    print(name, list(choice), "saves", sum(items[i][1] for i in choice))
```

The order loses by 12 days here. The sign-up has the best return per day, and it takes up so much room that it shuts out the best pair. This is the knapsack problem, and with few options you can test every set, as the program does. With debts that are small beside the total slack, sorting works well, because little room is left over. Distrust the order when a single item takes more than half of the quarter.

The number missing from the sum is usually another. Rodrigo Almeida and colleagues followed a Brazilian payments company for five months and asked the business and technology teams for priorities. Of the 58 debts linked to what the business considered most important, only 21 had a high technical priority [@almeida2020, p. 6]. Both lists were honest. One measured effort, and the other, what would stop if things went wrong.

# quebre
## The most quoted number, read slowly
"Developers lose 23% of their time to technical debt." The sentence comes from a serious study, by Terese Besker, Antonio Martini and Jan Bosch. It is worth seeing what it did.

For seven weeks, 43 people reported, twice a week, what share of their time they had lost. The mean was 23.1%. The standard deviation was 21.1%, the median 17.1%, and the commonest band was 0 to 10% [@besker2019, p. 16]. Between companies, the mean ran from 18.1% to 51.5% [@besker2019, p. 18]. In other words, using "23%" for *your* team is a guess dressed as a measurement.

The same team repeated the study at another company, with 47 people, asking about each task. The mean was 28.5% [@besker2019, p. 28]. The order of magnitude held. One detail did not: the activity most closely associated with the loss, which had been additional testing, moved to last place among those named [@besker2019, p. 29].

::: limite What these numbers measure
They measure **perception**. Nobody saw the debt-free version of the same work to compare. People estimated a difference between what they lived through and what they imagine. That does not invalidate the data: whoever works in the code is the best witness available. It does stop you from adding up those days as if they were hours on a clock.
:::

## Does bad code take longer? Four published answers
::: debate Size confounds everything
**Yes, and by a lot.** Adam Tornhill and Markus Borg analysed 39 proprietary codebases. In the files the tool rated worst, resolving a task took on average 124% more time, and there were 15 times more defects [@tornhill2022, p. 7].

**No, once size is taken into account.** Dag Sjøberg and colleagues hired six professionals to maintain four equivalent systems, with a program measuring the time spent in each file. None of the 12 smells studied increased effort significantly once file size and the number of changes were considered [@sjoberg2013].

**Yes, and the cost lies in the connections.** Daniel Sturtevant, in a thesis at MIT, followed 178 people at one company across eight versions of the product. He compared each person with themselves, according to whether they worked more or less in the system's highly interconnected core. In the core, the same person would produce about a third fewer lines in the usual mix of tasks, and a little over 40% fewer in features [@sturtevant2013, p. 128-129]. The abstract rounds that up to 50%.

**Hardly at all, for the rules of a common tool.** Valentina Lenarduzzi, Nyyti Saarimäki and Davide Taibi looked at 33 Java projects from Apache. Classes with violations changed slightly more, with a negligible effect, and had no more defects [@lenarduzzi2019, p. 19 and 21].
:::

All four may be right. They measure different things: a composite score per file, twelve isolated smells, the file's position in the network of dependencies, rules about style and error. The designs differ as well. Sjøberg's recorded real time, with six people. Sturtevant's takes out the differences between people, in a single company, and measures lines written, which are not value delivered; he himself recalls that complexity also brings benefits, and that he did not count them [@sturtevant2013, p. 151-152]. Tornhill's has thousands of files and does not control for size in its main tests; the authors checked that lines *added* had little relation to time [@tornhill2022, p. 2], which is not the same as the size of the file. They themselves point out that the cause may run the other way, with defects making the code worse, and one of them works for the company that sells the tool [@tornhill2022, p. 1 and 8].

The program shows how size misleads. In it, by construction, smells have **no effect whatever** on hours. Large files have more smells and take more hours, and that is all.

```python rodar
import random
from statistics import correlation


def files(n):
    draw = random.Random(7)
    items = []
    for _ in range(n):
        lines = draw.lognormvariate(5, 1)
        smells = lines / 60 + draw.gauss(0, 1)
        hours = lines / 40 + draw.gauss(0, 2)
        items.append((lines, smells, hours))
    return items


def partial(xy, xz, yz):
    return (xy - xz * yz) / ((1 - xz**2) * (1 - yz**2)) ** 0.5


lines, smells, hours = zip(*files(3000))
raw = correlation(smells, hours)
clean = partial(raw, correlation(smells, lines), correlation(hours, lines))
print(f"smells and hours: {raw:.2f}")
print(f"smells and hours, at the same size: {clean:.2f}")
```

The correlation of 0.95 vanishes when files of the same size are compared. A chart of smells against hours, without that correction, would convince any board of a cause that does not exist. This does not prove that smells are innocent in the real world. It proves that **that chart does not know the answer**.

```svg alt="Three boxes: file size points to smells and to hours; between smells and hours there is a dashed arrow with a question mark" legenda="Follow the solid arrows: size raises both. The dashed one is the cause people imagine when they see smells and hours rise together."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="125.0" y="24" width="150" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="53" font-size="15" text-anchor="middle" fill="#e6edf3">file size</text><rect x="17.0" y="154" width="130" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="82" y="183" font-size="15" text-anchor="middle" fill="#e6edf3">smells</text><rect x="253.0" y="154" width="130" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="318" y="183" font-size="15" text-anchor="middle" fill="#e6edf3">hours</text><path d="M164 72L108 146" stroke="#6aaeff" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(108 146) rotate(127)"/><path d="M236 72L292 146" stroke="#6aaeff" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(292 146) rotate(53)"/><path d="M147 178H243" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(243 178)"/><text x="200" y="166" font-size="24" text-anchor="middle" fill="#fb8b8b">?</text><text x="200" y="228" font-size="15" text-anchor="middle" fill="#fb8b8b">the arrow the chart suggests</text><text x="118" y="106" font-size="15" text-anchor="end" fill="#a9b7c6">raises</text><text x="282" y="106" font-size="15" fill="#a9b7c6">raises</text></svg>
```

## Neither tools nor averages escape
**The estimate of the repair.** A popular tool assigns minutes to each violation and adds them up. Saarimäki and colleagues asked 65 novice developers to fix problems in 15 projects and compared the times. The tool generally overestimated [@saarimaki2019]. Whoever presents "we have 340 days of debt" taken from a dashboard is adding up poor estimates of things that may charge no interest.

**Automatic indicators.** At Google, 117 metrics taken from the code and the process were compared with what people said was hindering them. No single one predicted the answers, and the linear models explained less than 1% of the variation. Ciera Jaspan and Collin Green offer a reason that goes beyond the quality of the metrics: debt is a relation between the present state and a *possible* one, and the possible one is not in the repository [@jaspan2023, p. 17]. Code in an old version of the language is not debt until there is a reason to leave it.

**The comparison between projects.** Jandisson de Jesus, in a thesis at the University of São Paulo, estimated interest by comparing the productivity of 1,814 open projects, with little debt and with much. The abstract highlights projects up to 59% less productive. The body of the work also reports the awkward part: in some groups, such as libraries, the projects with **more** debt were the more productive ones, and the overall correlation was low [@jesus2019, p. 137 and 144-145]. That is the kind of honesty many dashboards lack. An "up to 59%" without the rest of the table misleads.

## Mistakes in use, beyond the sum
- **Counting interest nobody pays.** A module with no changes in the last year charges nothing. The review by Lenarduzzi and colleagues, covering 44 studies on how to prioritise, concluded that most of them disagree on how harmful each problem is, and recommends combining the metrics with the judgement of people who know the system [@lenarduzzi2019slr, p. 29].
- **Calling everything debt.** If every request from engineering carries the name, the word stops separating the urgent from the desirable. Having to state the principal and the interest is a good filter.
- **Forgetting risk.** A library with no security fixes charges zero days a month until the day it charges everything. That does not fit into average interest. Treat it as a risk, with a probability and a loss.
- **Repairing and not checking.** If changes go on taking as long after the repair, the interest was something else. Write the prediction down first, so that you can be wrong in a useful way.

# agora
## Exercises
::: exercicio Four days or six
A feature would take 4 days in a tidy module and takes 6 in the current one. Tidying costs 5 days. From how many similar features does it pay to tidy first? The example is Fowler's [@fowler2019]; redo the sum supposing also that tidying removes only half of the extra.
:::
::: solucao
Without tidying, $n$ features cost $6n$. With tidying, $5 + 4n$. It pays when $2n > 5$: from the third onwards.

Removing half of the extra, each costs 5, and the sum becomes $5 + 5n < 6n$, or $n > 5$: from the sixth onwards. The expected effect of the repair weighs as much as its price, and it is the number people tend to be most optimistic about.
:::

::: exercicio How often
A round of cleaning costs 8 days. After it, friction grows by 1 day a month every month. What is the best interval? How much is lost by cleaning at half or at double that interval?
:::
::: solucao
$T^* = \sqrt{2 \times 8 / 1} = 4$ months, at a cost of $\sqrt{16} = 4$ days a month. With $T = 2$: $8/2 + 2/2 = 5$. With $T = 8$: $8/8 + 8/2 = 5$. Being wrong by a factor of two, in either direction, costs 25% more.

That tolerance is worth remembering. You do not need to know $g$ precisely; you need its order of magnitude.
:::

::: exercicio The break-even rule in practice
The repair costs 24 days and the interest is 3 days a month. At what point does the rule tell you to repair? What is the guarantee? If you knew for certain that the system will live at least two years, what would you do?
:::
::: solucao
$n = 24/3 = 8$. You pay interest for 7 months and repair straight after, at a worst-case cost of $2 - 1/8 = 1.875$ times the ideal. Knowing that the system lives 24 months, repair now: 24 days against 72.

The guarantee is what you buy when there is no information. When there is information, use it.
:::

::: exercicio A suspicious dashboard
A dashboard shows that the teams with the most "debt per file" deliver more slowly. Give two explanations in which debt does not cause the slowness, and say what data would separate each from the obvious explanation.
:::
::: solucao
**Size or age.** Large systems accumulate more warnings and are slower to change for other reasons. Compare files or systems of similar size, or include size in the model.

**Reversed cause.** A team with impossible deadlines delivers slowly and leaves problems along the way. Look at the order in time: did the debt grow before or after the slowness?

Neither adjustment equals an experiment. The most convincing one is to choose at random which modules will be repaired first and compare the two groups afterwards.
:::

::: exercicio When the interest is uncertain too (qualifying level)
The principal is $P$. The monthly interest is high, $a$, with probability $p$, or zero, with probability $1-p$. One month of ordinary work reveals which is the case, at the price of that month's interest. The system lives $L$ months, with $a L > P$. For which values of $p$ is it better to wait a month than to repair now? Compare also with never repairing.
:::
::: solucao
**Repairing now** costs $P$.

**Waiting a month and deciding** costs, if the interest is high, $a$ plus the smaller of $P$ and $a(L-1)$. Suppose $a(L-1) \ge P$, so that repairing still pays. If it is zero, it costs nothing. The expected cost is $p\,(a + P)$.

Waiting is better when $p(a+P) < P$, that is,
$$ p < \frac{P}{P+a} $$

**Never repairing** costs $p\,a L$. Since $aL = a + a(L-1) \ge a + P$, never repairing costs at least as much as waiting. So, among the three, the choice is only between now and a month from now.

Read the limit. With $P = 20$ and $a = 2$, it is $20/22 \approx 0.91$: even when you are 90% sure that the debt is expensive, measuring for a month is better. With $a = 20$, it falls to $0.5$. **Measuring pays when a month's interest is small beside the repair**, which is the common situation. That proves, within the model, the answer "measure first" in the lesson's challenge. $\blacksquare$
:::

## A research plan that fits into one term
**Question.** Are people right when they estimate the interest on a debt?

**Data.** In one team, choose ten stretches of code that somebody wants to repair. For each, ask three people for a range of interest per month. For eight weeks, record the time of each change in those stretches and in ten others of similar size that nobody complains about.

**Method.** Compare the difference measured between the pairs with the ranges. Count how many ranges contain the value. A good estimator is right about as often as promised.

**Threats.** Twenty stretches are few. People who record their time change the way they work. The stretches without complaints may differ for other reasons. A negative result still teaches: it would say that the team should pay for what it measures, not for what it feels.

# lembrar
## Measure, or ask?
::: debate Two ways to know how much is owed
**Measure the code.** Tornhill and Borg argue that a good score per file, linked to the time of tasks, gives the board a number it understands [@tornhill2022]. A 2026 study, in which both also take part, goes beyond the score and looks for the *friction* of change. The people consulted recognised the problem areas, with the caveat that its usefulness depends strongly on context [@tverdal2026, p. 1].

**Ask people.** Jaspan and Green tried the metrics, could not predict the answers and settled on a quarterly survey. They report a sharp fall in the share of people who say they are hindered, after a management effort [@jaspan2023, p. 17 and 19]. There is no comparison group: other things changed in the company over the same period.

**Why they differ.** The score measures what is written. The question measures what gets in the way. Neil Ernst and colleagues, surveying 1,831 people from three organisations, found that the most important source of debt is *architectural* decisions [@ernst2015]. Those leave hardly any trace in an isolated file.
:::

A reasonable combination, which is the lesson's own: use the project's history to learn *where change happens*, ask people *where it hurts*, and spend careful estimation only where the two lists meet.

## What is still open
::: aberto What the interest is really worth
**Question.** What difference in time is caused by one specific debt? The 2016 seminar already said that efforts to quantify principal and interest had proved difficult, and that effort data is missing from open projects [@avgeriou2016, p. 131-132]. The opposing results in the previous section show that the question remains.

**How to investigate.** Randomise the order of repairs across a set of modules and measure the time of changes before and after. **Threat.** Whoever does the repair learns the module, and the gain may come from that. **It would change the conclusion** to find the same gain among people who never saw the repair.
:::

::: aberto Which discount rate a team should use
**Question.** Is the discounting observed by Becker and colleagues prudence or bias? They leave open what causes the differences between people [@becker2019, p. 8-9].

**How to investigate.** Compare the stated discount with the actual frequency with which that company's projects are cancelled. **Threat.** Cancelled projects leave few records. **It would change the conclusion** to find that people discount at the same rate as projects die.
:::

::: aberto Debt written by machine
**Question.** If writing and rewriting code becomes much cheaper, the principal falls. Does the interest fall with it? The definition does not answer: part of the interest is *understanding*, and that still belongs to somebody. We did not find in this search a study that separates the two effects.

**How to investigate.** Repeat the experiment by Levén and colleagues with a coding assistant, measuring comprehension time separately. **Threat.** The tools change faster than the study.
:::

## What to take away
Debt is a statement about future changes. So it depends on how many changes there will be, how much extra each one costs and how much time is left. The first number is in the history. The second is written down. The third is hardly ever known, and the break-even rule protects people who do not know it.

If the decision is to wait, say what will become clear and when. If it is to accept, write it down. The next lesson, [aula:dividaregistro], is about that piece of paper.
