# ideia
## A platform is a promise that the sum can be redone
The first pass put together three layers and a gate. What is missing is a precise statement of what they promise. Without it, there is no safe way to touch anything: not the code, not the spending, not the work of whoever came before.

::: definicao Platform, input and redoing
Call $B_t$ everything that has reached bronze up to night $t$: a collection of rows, repeats included, from which nothing is deleted. **Silver** is $P_t = f(B_t)$ and **gold** is $G_t = g(P_t)$, where $f$ and $g$ are queries. The promise is this: for any night $t$ still kept, any authorised person can work out $g(f(B_t))$ again and arrive at the same $G_t$.
:::

Three properties hold the promise up, and each of them can be lost without any error message.

- **Determinism.** The same input gives the same output. The query may not use the time on the clock, a random draw or an order that changes.
- **Idempotence.** Running twice leaves everything as if it had run once. Deleting gold and writing it again has this property. Adding the news to the total does not.
- **Preserved input.** Bronze keeps what arrived. If someone cleans it to save space, the promise holds only up to the date of the cleaning.

The Basel Committee, which brings bank supervisors together, asks for something similar in another language: risk data should be reconciled with the bank's sources, including accounting data where appropriate, and the controls around them should be as strong as those for accounting data [@bcbs2392013, paragraph 36]. The text addresses large banks. The scale model borrows the idea and does not comply with the standard.

## Five people around the same number
Banco Alfa is fictional, and so are the people. The model from the first pass is going to replace, little by little, a load that already exists. That is where the project stops being only technical.

| Who | What they do | What they want | What they fear |
|---|---|---|---|
| **Iara** | has owned the new platform for two months; you work beside her | for the model to become a platform | being remembered as the one who broke the accounts figure |
| **Otávio** | wrote the old load three years ago, alone, and still looks after it | for nobody to lose what it protects | seeing his own work turned into an example of waste |
| **Benedita** | works in accounting and signs the month-end close | a number that adds up on the 1st, at 8 am | finding out in public about a difference that did not start with her |
| **Samir** | looks after technology costs | to explain to the board why the bill went up | looking as if he controls nothing |
| **Joana** | runs the credit department | to see arrears before they become losses | being the last to know, as happened two years ago |

On Monday, Samir sends Iara a slide for Thursday's meeting, which forty people attend. The title is "The ten biggest data costs". The first line reads: *credit portfolio load, 19,404 reais a month, author: Otávio*. Below it, a kind request: "you know this area, can you confirm it can be optimised?".

The sentence looks like a technical question. It is also an invitation to judge a colleague in front of forty people. Iara reads the code and sees, within five minutes, what Samir suspected: the load deletes gold and rebuilds everything, with a year of history, every hour.

## Spending has three owners, and the bill knows one
Keep the distinction that organises this lesson. It is our own reading, put together for this case.

::: definicao Who asked, who built, who pays
Every data cost starts as a **request** ("I want to see it hourly"), goes through a **build** ("delete and rebuild") and lands on a **budget**. Those are three questions, almost always with three different people. The bill and the repository show clearly only the second: the resource that was switched on and the name of whoever created it.
:::

When the author's name sits beside the amount, the natural reading is that the author spent it. Before accepting that reading, ask who requested the frequency, who uses the result and what the build protects. At Banco Alfa, the three answers are going to change the technical decision. How to share the bill between departments belongs to [aula:showback]. What matters here is the step before: showing the spending without blaming the wrong person, or better, without looking for someone to blame.

# imagine
## The real bridge already has people crossing it
The scale model gets one important thing right: it separates the doubt about the fit from the doubt about the weight. Rules are cheap to discuss on a tabletop.

It misleads in three ways.

- **The old bridge is in use.** Otávio did not leave ruins. He left a bridge that works every night. Whoever builds the new one beside it inherits the duty to know why the old one has an extra pillar.
- **In the model, there is no wind.** The bank's source resends files, corrects old amounts and runs late. The model from the first pass has a single load.
- **Nobody charges a toll.** Rebuilding a five-row table costs nothing. Rebuilding a year of history twenty-four times a day shows up on the bill, with a name beside it.

The extra pillar deserves a working rule: **before you remove a part that looks spare, find out which bad night put it there.** If nobody knows, that does not prove it is spare. It proves that a question is missing.

# preveja
## "If everyone sees who spends most, everyone will spend less"
This is the prediction behind Samir's slide, and it is not absurd. Showing information often changes behaviour. What the prediction leaves out is the direction.

Avraham Kluger and Angelo DeNisi gathered the studies on giving people feedback. On average, performance improves. In more than a third of cases, it gets worse [@kluger1996]. Their explanation is that the effect weakens when attention leaves the task and turns to the person. A number with a name beside it, on a screen in front of forty people, pulls attention to exactly that place. We read the abstract, and the link to the slide is ours.

Two field experiments come closer to the scene.

**Doctors.** In a health system in the United States, 199 primary care physicians were allocated at random, by clinic, to three groups. All of them received their own preventive care results by email. Two groups also received a comparison with colleagues. After five months, the comparison had not improved performance in a way that the statistics could detect. It lowered job satisfaction and increased burnout, and the effect on satisfaction was still there four months after the end. In the group where managers were trained to give support, the harm did not appear [@reiff2022].

**Lorry drivers.** A haulage company drew lots, by site, for whether each driver would see only their own performance or other people's too. Showing other people's worked better where the culture was individual. Where the company had already preached teamwork, it worked **worse** [@blader2019]. The university's press release adds a useful detail: when the list carried an ID number in place of the name, there was hardly any reaction [@nyustern2015].

None of the three says "hide the spending". They say that comparing people in public is an intervention with a side effect, and that the effect depends on what management has already said about the team. Doctors and drivers are not data engineers. The effect of a price shown without a ranking is another subject, with its own evidence, in [aula:showback].

## "Whoever wrote this did not know what they were doing"
This is the prediction of anyone who opens old code. It has two ingredients that have been studied.

The first is **judging the decision by the end of the story**. In a registered replication with 692 people, the same medical decision got a worse score when the patient ended up badly [@aiyer2023]. Today we know the frequency turned out expensive. Whoever switched it on, on a Friday in the middle of a crisis, did not have that column.

The second is **explaining our own acts by the situation and other people's by their character**. The surprise in this case is worth knowing. The idea is famous, and a meta-analysis of 173 studies found an asymmetry close to nil on average. It showed up under specific conditions, among them when the event was negative [@malle2006]. A high cost pointed out in a meeting is a negative event. So the caution applies here, and the general law does not.

## "Expensive queries are rare and strange"
The third prediction is technical. People hunting for waste imagine a monster: one huge query, written once by someone distracted. An analysis of the fleet of Amazon Redshift, an analytical database in the cloud, paints another picture. About 80% of the queries were repeats, and those running for more than an hour repeated almost always, on practically every cluster of machines [@vanrenen2024, p. 3700 and 3701]. The study was written by the company's own people, with data that they cannot open up in full.

The practical consequence is large. If the expensive part is what repeats, the first question stops being "how do I make this faster?" and becomes "**how many times does this need to run?**". One is answered by reading code. The other is answered by talking to whoever asked.

# rodar
## The biggest saving is not in anybody's code
Iara starts with the sum, using three ways of building the same gold. The numbers are made up for the lesson: the source delivers one file a day; reading a file costs seven cents of a real; starting the machine costs the same as reading twenty files.

```python rodar
START, PRICE = 20, 0.07


def per_month(times_a_day, files):
    """Starting the machine costs the same as reading 20 files."""
    return 30 * times_a_day * (START + files) * PRICE


def reais(amount):
    return f"{amount:9,.0f}"


for years in (1, 3):
    days = 365 * years
    all_sunday = 30 / 7 * (START + days) * PRICE
    six_nights = per_month(6 / 7, 5)
    print(f"history of {years} year(s), reais a month")
    print(f"  everything, hourly    {reais(per_month(24, days))}")
    print(f"  everything, nightly   {reais(per_month(1, days))}")
    print(f"  window of 5 + Sunday  {reais(six_nights + all_sunday)}")
```

Read the first two lines before the third. Running once a night, **with Otávio's code exactly as it stands**, takes the bill from 19,404 down to 809 reais. That is 96% less. The window, which is the elegant optimisation and the one Iara was itching to write, takes off another 648 reais a month.

Now add what the bill does not show. If the window takes two weeks of work, at 6 thousand reais a week in made-up amounts, it pays for itself in 12,000 ÷ 648 ≈ 18.5 months. With three years of history, the monthly difference rises to 1,962 reais, and the same work pays for itself in six months. So the honest answer is "not yet", with a written trigger: review when the history passes two years, or when the night's load no longer finishes in time for the close.

```svg alt="Bars of monthly cost: hourly, 19,404 reais; nightly, 809; window, 160. The gap between the first and the second belongs to the request; between the second and the third, to the build" legenda="Compare the two drops. The large one came from whoever asked for the frequency, and the small one from how the code was written. Invented amounts, with one year of history."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#e6edf3" font-weight="700">everything, hourly</text><rect x="16" y="38" width="290" height="30" rx="4" fill="#fb8b8b"/><text x="314" y="59" font-size="16" fill="#fb8b8b" font-weight="700">19,404</text><text x="16" y="112" font-size="15" fill="#e6edf3" font-weight="700">everything, nightly</text><rect x="16" y="122" width="12" height="30" rx="3" fill="#facc15"/><text x="38" y="143" font-size="16" fill="#facc15" font-weight="700">809</text><path d="M306 76V137H100" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M92 137l12-6v12z" fill="#6aaeff"/><text x="306" y="158" font-size="15" fill="#6aaeff" text-anchor="end">the request: 18,595</text><text x="16" y="196" font-size="15" fill="#e6edf3" font-weight="700">window of 5, plus Sunday</text><rect x="16" y="206" width="3" height="30" fill="#34d399"/><text x="38" y="227" font-size="16" fill="#34d399" font-weight="700">160</text><text x="100" y="227" font-size="15" fill="#c084fc">the build: 648</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">reais a month, invented amounts</text></svg>
```

Notice who appears in each bar. The difference between the first and the second belongs to the **request**. The difference between the second and the third belongs to the **build**. Samir's slide put the whole amount beside the name of Otávio, who answers for the smaller part.

## Nobody asked for it to be switched off
Iara asks Samir who requested the hourly load. He does not know. She looks for the change in the repository's history and finds a line from two years ago, on a Friday at 7.40 pm, with the comment "at the board's request, during the arrears crisis".

She talks to Joana. The director remembers it well: for six weeks arrears grew day by day, and she learned from the newspaper what she should have learned from the dashboard. She asked for hourly updates. The crisis passed. "I thought you had gone back to normal."

Nobody did wrong. Joana asked for what she needed. Otávio delivered on a Friday night. One phrase was missing from the request: **until when**. Every request for freshness should be born with an end date, because switching on has an owner, and switching off usually has none.

How much is it used today? Iara counts the times the dashboard is opened by **hour of the day**, without looking at who opened it: almost all at 8 am and 2 pm. The choice of column matters. Counting by person would answer the same question and create a record of who works when, which nobody asked for and which frightens people with good reason.

## When you can move forward with the news alone
Before turning the window down, Iara wants to understand what it puts at risk. The question has a theory behind it, that of **incremental maintenance**: rather than working out the whole query again, work out only what changed in the result.

Treat the table as a collection with counts: each row has a number of copies, and adding two tables adds the counts. A query $Q$ is **linear** when $Q(B + \Delta) = Q(B) + Q(\Delta)$. For such queries, the incremental version is the query itself, applied to the news [@budiu2023, section 1].

- **A sum by segment is linear.** Yesterday's total plus the total of today's file gives today's total. The work is proportional to the file, not to the history.
- **Removing repeats is not.** Call $D$ the query that leaves one copy of each row, and take a table with a single row $x$. A file arrives with the same row. Then $D(x + x) = x$, but $D(x) + D(x) = 2x$. The equality fails on the smallest possible example.

Contract `c3` from the first pass is that example. Line 16 of the program, with its `DISTINCT`, is the point at which the model can no longer move forward with the news alone. To stay incremental, it would have to remember what it has already seen, and that memory has to be stored, checked and deleted by someone.

Commercial systems do this work. A 2026 paper, written by Databricks, describes the mechanism that decides, at each update, between rebuilding everything and applying the difference. In a standard load test, with eight tables, the incremental form won on six [@yadav2026, p. 11 of the file]. Two out of eight did better, or no worse, by rebuilding everything. This is the supplier's research on its own product, and even so the lesson holds: **"delete and rebuild" is a design option, and sometimes it is the right one**.

## The "worst of the week" is partly a lottery
Samir wants a weekly ranking. Suppose twelve loads that spend, on average, the same. The measured spend wobbles: a bigger file, a slow machine, a repeat run. How often is this week's number one also next week's number one?

```python rodar
import random


def week(chance, truth, noise):
    """Measured spend: the usual amount times that week's luck."""
    return [v * chance.lognormvariate(0, noise) for v in truth]


def repeats(truth, noise, weeks=4000):
    chance = random.Random(9)
    worst = []
    for _ in range(weeks):
        measured = week(chance, truth, noise)
        worst.append(measured.index(max(measured)))
    pairs = zip(worst, worst[1:])
    return sum(a == b for a, b in pairs) / (weeks - 1)


equal = [100.0] * 12
similar = [100.0 + 3 * i for i in range(12)]
one_dear = [100.0] * 11 + [300.0]
print("is this week's worst also next week's?")
for name, truth in [("12 equal", equal), ("12 similar", similar), ("one truly dear", one_dear)]:
    print(f"{name:14} {repeats(truth, 0.3):.0%}")
```

If the twelve are equal, the exact answer is one in twelve, 8.3%. The proof fits in one sentence: the weeks are independent, and whichever load is worst this week has the same chance of being worst next week as each of the other eleven. With similar loads, the picture hardly changes. Only when one really is three times dearer does the ranking point to the same place every week. And in that case, nobody needed a weekly ranking to find out.

A board that swaps the name at the top by chance embarrasses someone by chance. The following week that person "improves", also by chance, and management concludes that shame works. The model assumes independent weeks; real loads have trends, and that is why the way out is to show the range over several weeks in place of a position.

# linhas
## The fence Otávio put up, and the night it was born
Iara has enough to answer Samir. She has yet to speak to Otávio. She can do it in three ways.

| Path | What it gains | What it costs |
|---|---|---|
| Confirm the slide and send the proposed change | speed; Samir gains an ally | Otávio finds out on Thursday, in front of forty people, and what he knows arrives too late |
| Change the schedule without telling him, because it is one line | the saving starts today | if something fails at 3 am, he is the one who wakes up, without knowing what changed |
| Speak to him first, with the sum in hand, and ask Samir to hold the slide | the history of the load enters the decision | a day and a half; Samir goes without the round number; Otávio may disagree |

She chooses the third and writes:

"Otávio, Samir asked me whether the portfolio load can be made cheaper. I read the code and saw that it rebuilds everything on every run. I imagine there is a reason, and I wanted to know what it is before I answer. The heaviest part of the bill is the frequency, and that does not seem to have started with you. Do you have half an hour today?"

The message says who asked, describes what she saw without an adjective, assumes a reason and already separates the request from the build. It contains no praise used as a tactic.

The answer comes in ten minutes: "There is a reason. In March three years ago the source sent the same file twice. The portfolio total doubled for two days, and Benedita heard about it from the board. Since then I delete and rebuild. If you add only the news, that comes back".

That is idempotence, described by the person who paid for it. **The code that looked naive was a scar.** And the words "Benedita heard about it from the board" explain why the subject is still tender for two people.

## Line 16 carries the same scar
The `DISTINCT` in the scale model deals with the repeated file, but only with exact repetition. Otávio points to the case the model does not see: the source sometimes corrects an amount **for an old date**. A row arrives today that changes day 6. And Benedita, called into the conversation, adds: a court-ordered renegotiation can arrive forty days late.

Now the window can be judged with the right question. When does rebuilding only the last few days give the same result as rebuilding everything?

::: teorema When the window is right
Each row has a reference date $r$ and an arrival date $a \ge r$. The correct gold for day $r$ on night $t$ is $G_t(r)$, the sum of the amounts with that reference that have arrived by $t$. The procedure with window $k$ rebuilds, on each night $t$, the days $r > t - k$, reading only the files that arrived after $t-k$, and leaves the others as they were. The result is correct on every night and for every day **if and only if**, for each $r$, the sum of what arrived from $r+k$ onwards is zero at every moment. In particular, it is correct if no row is late by $k$ days or more.
:::

::: demonstracao
**The files read are enough for the days rebuilt.** If $r > t-k$, every row with reference $r$ arrived at $a \ge r > t-k$, and is therefore in a file that was read. So, while the day is inside the window, the stored value is $G_t(r)$.

**What happens when the day leaves the window.** Day $r$ is rebuilt for the last time on night $r+k-1$. From then on the value stands still at $G_{r+k-1}(r)$. For $t \ge r+k$, the difference from the correct value is
$$ G_t(r) - G_{r+k-1}(r) = \sum_{\substack{\text{rows with reference } r \\ r+k \,\le\, a \,\le\, t}} \text{amount}. $$
The procedure is right exactly when this sum is zero for every $r$ and every $t \ge r+k$. If no row has $a - r \ge k$, the sum is empty.
:::

The program checks the reasoning with an invented source. Almost everything arrives within 4 days. Every nine days a correction arrives 12 days late.

```python rodar
TODAY = 40


def daily_file(day):
    """What arrived that day: pairs (reference day, amount)."""
    delays = [0, 0, 1, 2, 4] + ([12] if day % 9 == 0 else [])
    return [(day - d, 100 + 10 * i + day) for i, d in enumerate(delays) if day > d]


def build(today, since):
    """Rebuilds the reference days from `since` onwards."""
    total = {ref: 0 for ref in range(since, today + 1)}
    for day in range(since, today + 1):
        for ref, amount in daily_file(day):
            if ref >= since:
                total[ref] += amount
    return total, today - since + 1


def nights(window):
    gold, read = {}, 0
    for today in range(1, TODAY + 1):
        new, n = build(today, max(1, today - window + 1))
        gold.update(new)
        read += n
    return gold, read


right, everything = nights(TODAY)
print(f"rebuild all: {everything} files read in {TODAY} nights")
for window in (1, 3, 5, 13):
    gold, read = nights(window)
    wrong = [d for d in right if gold[d] != right[d]]
    print(f"window {window:2}: {read:3} read,", f"{len(wrong):2} wrong days", wrong[:4])
```

The window of 5 looks excellent: it reads less than a quarter of the files and gets only three days wrong in forty. Those three are exactly the late corrections, 6, 15 and 24. And the window of 13 gets everything right, as the theorem foretold for delays of up to 12.

What decides the size of the window, then, is a fact about the world, which is not in the code. Benedita knew it. **Had Iara measured the delays over a quiet month, she would have chosen 5, with a handsome chart and a guaranteed error.**

```svg alt="Sixteen days in a row. The last five are in the window and are rebuilt. A correction arrives today and points to a day twelve places back, outside the window, which stays wrong" legenda="Green: days rebuilt tonight. The file that arrived today brings a row for the red day, which the window does not rebuild. The error stays there until the full Sunday load."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><rect x="16" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="39" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="62" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="85" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="108" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="131" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="154" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="177" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="200" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="223" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="246" y="70" width="19" height="34" rx="3" fill="#26303c" stroke="#4b5b6b" stroke-width="2"/><rect x="269" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="292" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="315" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="338" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="361" y="70" width="19" height="34" rx="3" fill="#1b4a3a" stroke="#34d399" stroke-width="2"/><rect x="85" y="70" width="19" height="34" rx="3" fill="#43222a" stroke="#fb8b8b" stroke-width="3"/><path d="M370 66C340 14 130 14 95 58" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M95 68l-5-13 11 1z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M370 66C340 14 130 14 95 58"/></circle><text x="230" y="22" font-size="15" text-anchor="middle" fill="#facc15">correction 12 days late</text><text x="95" y="128" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">stays wrong</text><path d="M269 116H380" stroke="#34d399" stroke-width="3"/><text x="324" y="136" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">window of 5</text><text x="380" y="160" font-size="15" text-anchor="end" fill="#e6edf3">today</text><text x="200" y="188" font-size="15" text-anchor="middle" fill="#a9b7c6">each box is a reference day</text></svg>
```

## On Spark, line 16 is also the one that travels most
The model runs on one machine. When volume calls for a cluster, the rule in SQL carries over, and the cost moves elsewhere. What weighs most is what crosses the network when rows are regrouped, the subject of [aula:shuffle]. You can predict what travels without starting a cluster.

Take $n$ rows in $p$ partitions, and $s$ segments. In the sum by segment, each partition first adds up what it has and sends at most one row per segment. At most $p \cdot s$ rows travel, however large $n$ is. In the `DISTINCT` of whole rows, each partition removes only the repeats it holds itself. If almost nothing repeats, almost all of the $n$ travel.

With 100 million rows, 200 partitions and 2 segments, the sum sends up to 400 rows, and the `DISTINCT` close to 100 million. Otávio's protection is, on Spark too, the expensive part. A cheap path exists: spotting the repeated **file** before reading its rows, by comparing a fingerprint of the content. But that catches only a whole file sent twice, not a repeated row inside a new file. The saving changes which error you agree to let through, and so the question goes back to Otávio and Benedita: "has the source ever repeated single rows?".

## Line 20: publishing more often costs money and reveals people
Joana agrees to go back to nightly. But she asks: "and what if I want it every fifteen minutes in a new crisis?". Money is half of the answer. The other half is the "at least three contracts per group" protection, from the challenge in the first pass. It protects **one** publication. Look at two in a row.

```python rodar
def publish(portfolio, minimum=3):
    groups = {}
    for contract, (segment, balance) in portfolio.items():
        groups.setdefault(segment, []).append(balance)
    return {s: (len(v), sum(v)) for s, v in groups.items() if len(v) >= minimum}


portfolio = {
    "c1": ("boat", 900),
    "c2": ("boat", 400),
    "c3": ("boat", 250),
    "c4": ("boat", 700),
    "c5": ("home", 500),
    "c6": ("home", 300),
    "c7": ("home", 800),
}
at_1000 = publish(portfolio)
del portfolio["c4"]
at_1015 = publish(portfolio)

print("10:00:", at_1000)
print("10:15:", at_1015)
for segment in at_1000:
    n1, t1 = at_1000[segment]
    n2, t2 = at_1015[segment]
    if n1 - n2 == 1:
        print(f"whoever left {segment} owed {t1 - t2}")
```

Both tables follow the rule, and the difference between them shows one person's balance. The phenomenon is called a differencing attack. The general theory is harsh: Irit Dinur and Kobbi Nissim showed that almost exact answers to too many sums allow almost the whole database to be rebuilt, and that avoiding it takes noise that grows with its size [@dinur2003]. We read the abstract. For the scale model, the lesson is more modest. **The fresher the dashboard, the fewer people change between two snapshots, and the more each change points at someone.** A contract that still leads to a person remains protected by Brazil's data protection law [@lgpd2018, articles 5 and 12], and the one who defines the protection is the privacy team, not Iara.

The design changes because of this. The crisis dashboard shows movement in bands ("up between 1% and 2%") in place of the total to the cent. Joana needs direction, not the balance.

## The right file in the wrong place costs money too
Part of the bill really does belong to the build. The Delta log keeps the smallest and the largest value of each column in each file, and the engine skips a file that cannot contain what you are looking for. See how many files each question touches.

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

for day in range(1, 4):
    batch = pa.table(
        {
            "arrived": [day] * 3,
            "contract": [f"c{n}" for n in (1, 5, 9)],
            "balance": [100 * day, 50, 10 + day],
        }
    )
    write_deltalake("lake/bronze", batch, mode="append")


def touched(table, column, value):
    actions = pa.table(table.get_add_actions(flatten=True))
    pairs = zip(actions[f"min.{column}"].to_pylist(), actions[f"max.{column}"].to_pylist())
    return sum(low <= value <= high for low, high in pairs)


def all_rows(table):
    read = table.to_pyarrow_table(engine="datafusion")
    return sorted(map(str, read.to_pylist()))


def snapshot(name):
    table = DeltaTable("lake/bronze")
    print(
        name,
        len(table.file_uris()),
        "files;",
        "day 3 touches",
        touched(table, "arrived", 3),
        "and c5 touches",
        touched(table, "contract", "c5"),
    )
    return table


table = snapshot("as it arrived:")
before = all_rows(table)
table.optimize.compact()
table = snapshot("compacted:    ")
after = all_rows(table)
print("same content?", before == after, "| version", table.version())
```

Since each file is one day of arrival, searching by day touches one file. Searching by contract touches all of them, because they all run from `c1` to `c9`. Merging the three into one helped the second question and took from the first the chance to skip. The creators of Delta describe the same trade-off: with a single order, searching on the first column reads almost nothing, and searching on the others gains nothing [@armbrust2020, p. 3421]. The arrangement itself belongs to [aula:layout].

What matters for the project is in the last line. Compacting **touches every file** and may not change any data. The program checks it by comparing every row, in order and with repeats. On a large table, the same test is written with `EXCEPT ALL` in both directions, as in the gate in the next part. It is the proof Iara will take to Otávio for any change: "this is your result, row by row, before and after".

## Evidence has a use-by date too
The challenge in the first pass wrote, beside gold, the version of silver, the rows read and the difference. That allows the sum to be redone "while that version exists". Complete the promise with four items: the version of **bronze**, the version of the **code**, the **parameters** (90 days, minimum of 3) and **who accepted** the difference, if there was one.

The last item is the one that tends to be missing. A tolerance accepted at 7.50 am on the 1st by "the team" was not accepted by anybody. With a name, Benedita knows whom to ask in June, and that person knows they will be asked.

And someone has to decide how long to keep it. Deleting old versions saves storage and, from that day on, turns a sum that can be redone into a sum that is remembered. The balance with the right to have personal data erased is in [aula:vacuum].

## The board Samir was able to show
On Wednesday, Iara and Samir redo the slide. He is not the team's enemy. He has to explain a bill that went up, and the ranking was the tool he had to hand. The new version gives him something better: a decision.

| On Monday's slide | On Wednesday's board | Why it changed |
|---|---|---|
| author: Otávio | product: credit portfolio; frequency requested by the Credit Department | the line points to whoever can decide |
| 19,404 reais | 19,404 today; 809 with one run a night | the number comes with its way out beside it |
| "biggest cost" | range over the last eight weeks | one week's position is partly chance |
| (nothing) | **what it protects**: repeated file and late correction, written by Otávio | whoever cuts knows what they are cutting |
| (nothing) | seen by the person responsible on: Tuesday | nobody finds out in the meeting |

There are two things the board does not do. It does not hide the amount: forty people saw 19,404 reais. And it does not protect anyone from a difficult conversation. If someone had been asked to switch it off and had not done so, that conversation would exist, in private and with the person. The board only refuses to **hint** at that conversation in public.

## What was decided, and the price
1. The load runs once a night, in full, with Otávio's code. He and Iara both sign the change of schedule.
2. There is a **crisis mode**: Joana switches it on, the load runs hourly and switches itself off after five days. Each day costs about 647 reais, and the amount appears on the screen before she turns it on.
3. On the 1st, the load runs at 5 am, and the gate compares it with the accounts before 8 am. If it does not match, Benedita is told before the board of directors.
4. The window stays designed and turned down for now, with the trigger in writing.

**What was lost.** Joana lost the feeling of a live dashboard, and in a new crisis she will see the first night several hours late. Iara lost the project she would have enjoyed most: the window would have made a fine talk. Samir lost the slide with impact. And the saving of 648 reais a month was left on the table, on purpose.

Credit is decided too. The report on the saving says: "18,595 reais a month, with the request reviewed by Joana, the survey by Samir, the protection rule by Otávio and the sum by Iara". It is true, and next time all four will pick up the phone.

## What research says about criticising someone's work
Three findings help, and none of them is about data costs.

**Criticism hurts more when the idea has become part of the person.** Four studies by Carsten De Dreu and Daan van Knippenberg found that we value an argument more when it is ours, and that opposition to it triggers defence: competitive communication, retaliation, a worse view of the other. The effect shrank when people knew they would have to explain **how** they reached the position [@dedreu2005]. Asking Otávio to write "what it protects" puts this mechanism to everybody's use: he accounts for his reasoning, not for himself.

**Vague, harsh criticism costs the relationship.** In a questionnaire with 93 software practitioners, more than half had received, in the past year, negative criticism that did not specify the problem, and almost a quarter, inconsiderate criticism. People do not agree among themselves: some prefer the dry sentence, because it is quicker to understand. In the sample, women found destructive criticism less appropriate and were less willing to go on working with whoever gave it [@gunawardena2022, p. 1, 15 and 16]. These are imagined scenes and a small sample. The practical conclusion does not depend on gender: "this rebuilds everything every hour" is specific; "this is absurdly expensive" is not.

**Most reviews hurt nobody.** At Google, 57% of people reported some negative experience with code review at least once a quarter, and the most common complaint was **delay** [@egelman2020, p. 4 and 7 of the file]. Friction between people existed and was rare. It is worth remembering before you write four careful paragraphs to say that an index is missing. Too much padding also suggests that there is something terrible in the box.

## One step up
A **principal** sees that the same case will happen again with another load. The rule they propose fits on one line of the form: every request for freshness above once a day has a name, a reason and an end date. And they ask for the cost report to be organised by decision, not by author.

A **director** notices that Otávio looked after the number that holds up their department, alone, for three years, and that he appeared on a slide only when it became expensive. The greater risk was not on the bill. It was in there being one person only. They also wonder how many of their other urgent requests are still switched on, because nobody feels comfortable asking a director: "do you still need it?".

# quebre
## A gate that looks only at the total lets almost everything through
The gate from the first pass compares one number with another. It caught the repeated row. Here is an error it does not catch: contract `c3` changed segment by mistake on its way to silver.

```python rodar
import duckdb

duckdb.sql("""CREATE TABLE source AS FROM (VALUES
    ('c1','home',500), ('c2','car',200),
    ('c3','home',300), ('c4','car',100))
    AS t(contract, segment, balance)""")
duckdb.sql("""CREATE TABLE silver AS FROM (VALUES
    ('c1','home',500), ('c2','car',200),
    ('c3','car',300), ('c4','car',100))
    AS t(contract, segment, balance)""")


def differs(columns):
    key = f"SELECT {columns}, sum(balance) AS s FROM"
    end = "GROUP BY ALL" if columns != "'all'" else ""
    a, b = f"{key} source {end}", f"{key} silver {end}"
    return duckdb.sql(f"""
        ({a} EXCEPT ALL {b}) UNION ALL
        ({b} EXCEPT ALL {a}) ORDER BY ALL""").fetchall()


print("total:   ", differs("'all'"))
print("segment: ", differs("segment"))
print("contract:", differs("contract, segment"))
```

The total matches, the segments do not. How much each gate can see is something you can count.

::: teorema What each gate does not see
Take $n$ contracts and a vector $e = (e_1, \dots, e_n)$ with the balance error of each one. The gate on the total approves when $\sum e_i = 0$. The invisible errors form a space of dimension $n-1$. The gate by segment, with $s$ fixed and non-empty segments, approves when the sum is zero in each of them, and leaves a space of dimension $n-s$ invisible. The gate by contract approves only $e = 0$.
:::

::: demonstracao
Each condition "the sum of this group is zero" is a linear equation. Groups with no contract in common give independent equations, because each uses variables that the others do not. With $s$ independent equations in $n$ variables, the set of solutions has dimension $n - s$. The total is the case $s = 1$. The gate by contract is the case $s = n$, and only zero is left.
:::

With a thousand contracts and two segments, the gate on the total leaves 999 directions of error invisible, and the one by segment, 998. The improvement looks ridiculous in dimensions and is large in practice, because errors do **not** spread evenly. Swapping a segment, losing a file and repeating a row are common faults, and two of them show up in the segment. The theorem counts what is possible. Choosing the gate takes knowing what is likely.

Why not always check by contract? Because accounting does not hold contracts in the same form: Benedita works with ledger accounts and segments. A gate compares two sides, and the detail available is that of the coarser side. Agreeing with her on the level of the comparison was a negotiation, not a choice of Iara's.

There is a detail about people in this theorem. When the gate by segment stopped the load for the first time, the difference was on the **accounting** side, which had classified a batch by hand. Iara rang Benedita before writing in the channel. A gate does not say who was wrong. It says that two sides disagree, and the automatic message should repeat exactly that: "risk and accounts differ by 300 in the home segment".

## The test that approves the wrong program
Iara is going to touch the code, and Otávio asks: "what does your test catch?". It is the best question of the week. One way to answer is to spoil the program on purpose and see whether the test notices. The technique is called mutation testing: each spoiled version is a mutant, and a good dataset "kills" them all.

João Batista de Souza Neto studied, in a thesis at the Federal University of Rio Grande do Norte, which mutants make sense in Spark programs, and built a tool to apply them [@souzaneto2020]. The paper that followed has a classification of faults in which ours appear: wrong filter, wrong aggregation, wrong handling of repeated data [@souzaneto2021, p. 20]. Here are four mutants made by hand.

```python rodar
import duckdb

RIGHT = """SELECT segment, sum(balance)::INT AS total,
    sum(CASE WHEN days > 90 THEN balance ELSE 0 END)::INT
    AS overdue FROM (SELECT DISTINCT * FROM t)
    GROUP BY segment ORDER BY segment"""
MUTANTS = {
    "no DISTINCT": ("SELECT DISTINCT *", "SELECT *"),
    ">= instead of >": ("days > 90", "days >= 90"),
    "overdue doubled": ("ELSE 0 END", "ELSE balance END"),
    "contract dropped": ("DISTINCT * FROM t", "DISTINCT * FROM t WHERE balance > 0"),
}
DATASETS = {
    "poor": [("c1", "home", 500, 0), ("c2", "home", 300, 120)],
    "with traps": [
        ("c1", "home", 500, 0),
        ("c2", "home", 300, 120),
        ("c2", "home", 300, 120),
        ("c3", "home", 70, 90),
        ("c4", "home", -40, 95),
    ],
}

con = duckdb.connect()


def run(query, rows):
    con.execute("CREATE OR REPLACE TABLE t(contract TEXT, segment TEXT, balance INT, days INT)")
    con.executemany("INSERT INTO t VALUES (?, ?, ?, ?)", rows)
    return con.sql(query).fetchall()


for name, rows in DATASETS.items():
    right = run(RIGHT, rows)
    alive = [
        mutant
        for mutant, (old, new) in MUTANTS.items()
        if run(RIGHT.replace(old, new), rows) == right
    ]
    print(f"{name}: {len(alive)} of 4 pass unseen")
    print("  ", alive)
```

The poor dataset is the one most of us write first: two well-behaved contracts. Three faults get past it. The second has four traps, and each was born in a conversation: the repeated row came from Otávio, the delay of exactly 90 days came from Joana, the negative balance came from Benedita, who knows about reversals.

**A test set keeps what people know.** If the only author of the tests is whoever wrote the code, they keep only what that person had already imagined.

## When good intentions do damage
Here are four ways to fail that the care taken in this lesson can produce.

- **Advance notice turns into asking for permission.** Speaking to Otávio first is fair. Giving him a veto over the whole bank's bill is not. The message has to say what is open (the how) and what is not (the bill must come down).
- **The name disappears and nobody decides.** Taking the author off the board without putting someone responsible on it swaps shame for neglect. The line has to point to whoever can decide.
- **"What it protects" becomes an eternal excuse.** Protections age too. Every six months, Otávio and Iara ask whether the source still resends files.
- **The saving becomes a target.** If Samir starts to be measured by reais cut, someone will switch off the month-end load in a quiet month. [aula:antifinops] shows how that story ends.

And there is the case in which the generous explanation is wrong. Sometimes a person was told, could have changed it and did not. The conversation is then a different one, in private, with facts and dates, and [aula:conversadificil] deals with it. Start from the plainest explanation because it is usually the right one and because erring on the other side costs more. Do not hold on to it against the facts.

## What these studies do not guarantee
No study cited here measured data teams facing a cost report. We did not find one in this search. The bridge between doctors, drivers, code reviewers and Otávio belongs to the lesson. The experiment with doctors stopped after five months because of the pandemic, and its own authors had not predicted the negative effect [@reiff2022]. The one with lorry drivers comes from a single company. And the safest conclusions are those that say what **not** to expect: that showing names in order of spending is a neutral measure.

# agora
## Exercises
::: exercicio 1. Which of the two savings?
A load runs every 30 minutes and reads 80 files. Use the lesson's prices: 7 cents a file, and starting costs the same as 20. Work out the monthly cost today, with one run every 6 hours, and with the code reading 8 files at today's frequency. Which change comes first?
:::

::: solucao
Today: $30 \times 48 \times 100 \times 0.07 = 10{,}080$ reais. Every 6 hours: $30 \times 4 \times 100 \times 0.07 = 840$. Same frequency, with 8 files: $30 \times 48 \times 28 \times 0.07 = 2{,}822.40$. The frequency saves more and requires no rewriting. It requires something else: finding whoever asked for the 30 minutes. If the answer is "a fraud alarm depends on it", the second change moves to the front, even though it saves less.
:::

::: exercicio 2. Linear or not?
Say which queries can be updated with the new file alone, and what has to be stored for the others: (a) number of contracts by segment, with no repeats in the input; (b) average balance; (c) largest balance; (d) how many **distinct** contracts.
:::

::: solucao
(a) Linear: add. (b) The average is not linear, but the sum and the count are; store the pair and divide at the end. (c) The largest accepts news without rereading anything, as long as nobody deletes or corrects; if the largest is corrected downwards, you need to know the second, and the history has to be read again. (d) Requires remembering every code already seen, or accepting an approximate count. The design question is the same in all of them: who looks after that memory?
:::

::: exercicio 3. The window with a correction that cancels out
Show, with three rows, that the window of $k$ days can be right even when rows arrive more than $k$ days late. Then explain why you should not count on it.
:::

::: solucao
Take $k = 3$. Day 1 receives 100 on the right date. On day 10 two rows arrive together, one of +40 and another of −40, with reference 1. The sum of what arrived from $r + k$ onwards is zero at every moment, and the theorem says that the value left standing, 100, is still right. If the two arrived on different days, it would be wrong between one and the other. Do not count on it, because the test would pass thanks to a coincidence at the source, not to a property of the program.
:::

::: exercicio 4. Written answer: the first message
You look after data costs. A table owned by a colleague, Dalva, reads the whole history on every query, and your manager asked for "a solution by Friday". Dalva does not know yet. Write the first message, in up to six sentences.
:::

::: solucao
One version: "Dalva, I was asked to look at the cost of the deliveries table, and the answer is due on Friday. I saw that the queries read the whole history, about 400 files at a time. Before proposing anything, I wanted to know why it ended up this way and who depends on it today. It is already decided that the bill has to come down; how is open, and you know the table. Can we look at it together tomorrow morning? If not, tell me who else knows it, and I will show you what I find before I send it."

**Marking, from 0 to 5.** Says who asked and the deadline, without hiding it (1). Describes the fact with a number and no adjective (1). Asks about the reason and the users (1). Separates what is decided from what is open (1). Guarantees that she will see it before the others (1). Take a point off for praise used as a tactic or for "it is not your fault", because the phrase brings fault into the conversation.
:::

::: exercicio 5. Spoken answer: the request for a ranking
In your meeting with the board, someone says: "I want to see the list of who spends most, with names. Transparency is one of our values". Answer in up to 60 seconds.
:::

::: solucao
One version: "All the amounts will be on the screen, with nothing cut. I propose that each line shows the product and who decides the frequency, in place of the name of whoever wrote the code. In the largest case, 96% of the spending came from an urgent request made two years ago, not from the program. With the author's name, we would have charged the wrong person. And a weekly ranking changes its number one by chance when the amounts are similar. If there is someone who was told and did not act, I will bring you that case in private. May I show the first two lines this way now?"

**Marking, from 0 to 5.** Agrees with the value of transparency and keeps the numbers (1). Offers a ready alternative, not only a no (1). Uses a fact from the case (1). Says what happens when there really is individual responsibility (1). Ends with a request that can be answered on the spot (1). Anyone who answers with three studies and no proposal gets 2 at most.
:::

::: exercicio 6. On the other side of the table
Now the code is yours. Someone who has recently joined writes in the team channel: "found an absurd query in the sales load, who did this?". It was you, a year ago, and there was a reason. Answer in the channel, in up to four sentences.
:::

::: solucao
One version: "It was me, in January last year. It rereads everything because the source used to send corrections without warning; the case is in this record. I do not know whether it still does, and it is worth checking before changing it. If you like, we can look at it together this afternoon, and the change can be yours."

**Marking, from 0 to 5.** Owns up to it without apologising beyond the fact (1). Gives the reason with proof (1). Admits that the reason may have expired (2). Leaves room for the other person to do it (1). Replying to "absurd" costs a point: the whole channel starts to follow the quarrel and forgets the load. If the tone happens again, the conversation is in private.
:::

::: exercicio 7. Qualifying case: the library network
Fictional case. A network of 60 libraries builds a loans table every night. The bill is 9,000 reais a month and rising. Four facts are in conflict.

- **Lázaro**, who owns the load, says it rebuilds everything because libraries in the countryside send files up to 25 days late, when the internet goes down.
- **Priscila**, from finance, measured the delays for October: 99.8% arrived within 3 days. She proposes a window of 3 and wants to present the saving of 7,000 reais next week.
- The six libraries that run late are the ones that depend most on the grant paid per recorded loan. The grant is worked out on the 5th.
- **Odete**, who coordinates the network, said in a meeting that "Lázaro always has a reason not to change".

Propose the design, what to take to each person, and what to say to Odete.
:::

::: solucao
**The design.** The window of 3 goes wrong exactly where the error takes money from those who have least. The phrase "99.8%" measures rows, and the damage is measured in grant money. There are at least three defensible designs: (a) a window of 3 every night and a full load on the 4th, before the grant; (b) a window of 26 every night, which by the theorem is right for delays of up to 25; (c) by arrival: rebuild only the days that received a new row, however late. Option (c) is the most precise and has the most new code to look after. Option (a) is the cheapest to build and leaves wrong numbers between the 5th and the following 4th for those who run late: it needs a notice on the screen. Any of them will do if it comes with the sum and with a month of proof that it equals the full load.

**The people.** To Lázaro: the question about the 25 days, and authorship of the rule in the record. To Priscila: the table by library, before the presentation, so that she does not announce 7,000 reais that will not exist; and a part of the saving that is certain. To the six libraries: someone asks whether they know that the file runs late and what it costs them. They were not in any meeting.

**Odete.** Neither defend Lázaro's character nor agree with the sentence. Bring the fact: "this time his reason is six libraries that would lose grant money. What he did not do was write it down anywhere, and I could not find it either". The sentence corrects the injustice and names a real failing.

**Marking, from 0 to 5.** Notices that the average hides the six libraries (1). Proposes a design with its cost and risk stated (1). Gives a way to prove equality (1). Warns Priscila before the presentation, without exposing her (1). Answers Odete with a fact, flattering and attacking nobody (1).
:::

## A small study that fits in two months
**Question.** Does the same cost report prompt different proposals when the line carries the name of whoever wrote it or the product and who decides? **Method.** Write a fictional report on six loads and draw lots for two versions among people who work with data. Ask for three savings proposals and the first message each person would send. **Measure.** Count how many proposals touch the code and how many touch the request; two people, unaware of the version, classify the messages. **Size.** With 60 people per version, a difference between 30 and 55% has a good chance of showing up; differences of 10 points do not. **Threats.** An imagined scene; those who agree to take part may already care about the subject; the assessor may recognise the version from the text. **Ethics.** No real reports, and no names that resemble those of the team.

# lembrar
## What is still open
::: aberto Showing cost in data teams
We know something about doctors, drivers and energy use. We did not find, in this search, an experiment with data engineering teams that separates three things: seeing the amount, seeing your own name and seeing your position among colleagues. **How to investigate:** draw lots among teams, with consent, for a report by product or one by author, and measure spending, requests for help and departures from the team over six months. **Threat:** teams talk, and those who did not get the list hear about it. **What would change this lesson:** finding that the author's name reduces spending with no cost to people and without hiding risks.
:::

::: aberto Choosing automatically between rebuilding and updating
Incremental maintenance has a general theory [@budiu2023]. Choosing between it and a full rebuild is still a cost estimate that goes wrong: in the supplier's own evaluation, the mechanism chose well on seven of eight tables [@yadav2026, p. 11 of the file]. And no such model includes what this lesson added by hand: how many people know how to keep each version running at 3 am.
:::

::: aberto Privacy in dashboards that refresh
The minimum per group protects one snapshot. For a sequence of snapshots, theory says that you have to add noise or limit the questions [@dinur2003]. How much noise a director of credit accepts before she stops trusting the dashboard is a question about people that still needs study.
:::

## For Monday morning
- Faced with a high cost, ask in this order: who requested it, who uses it, what it protects, who built it.
- Before optimising someone's code, do the sum with the code intact and another frequency.
- Every request for freshness is born with a reason and an end date.
- Find the reason for the part that looks spare. If it has expired, remove it together with whoever put it there.
- Change a load with proof of equality in both directions, counting repeats.
- Show the whole amount, with the way out beside it, and never let anyone discover their own name on the screen.
