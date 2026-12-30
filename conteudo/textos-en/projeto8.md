# ideia
## A pipeline is a queue of choices that somebody will dispute
The first pass took a file all the way to a dashboard. Each stage looked technical: read, clean, add up. But "clean" means deciding what does not count, and "add up" means deciding what is the same thing. Whoever is affected by those decisions will turn up, and will ask.

::: definicao A pipeline that gives account
A pipeline **gives account** when it answers four questions about any number it publishes: where did each row that came in go; what happens if it runs again; what exactly does the name of the metric mean; and who decides when somebody disagrees.
:::

The first two are answered with code, and we are going to prove them. The third is answered with a conversation that later becomes code. The fourth is only answered by a person who **accepted** to answer. This project gives the four the same weight, because the lack of a single one already takes away trust in the dashboard.

## Six people around a file
The Boa Colheita food bank is fictional, and so are the people. You are working alongside Tainá.

| Who | What they do | What they want this week | What they fear |
|---|---|---|---|
| **Tainá** | builds the pipeline, part time | a number that does not change from room to room | being the judge of a fight that is not hers |
| **Caio** | looks after the lorries and the scales | to show the weight his team carries | the transport budget being cut |
| **Dulce** | runs the sorting room and the kitchen | "donated" to mean food on a plate | promising meals with expired food |
| **Evandro** | heads the Norte depot | to stay out of it | being exposed again |
| **Rita** | coordinates volunteers | to get on with this month's rota | answering for something she does not understand |
| **Helena** | runs the food bank | one number for the sponsor, on Friday 10 April | looking disorganised |

On Monday, the meeting stopped at one question: **how many kilos did we receive in March?** Caio said 1,260. Dulce said 880. Helena looked at Tainá: "which one is right?".

Look at it generously. Caio inflated nothing: it was what crossed his scales. Dulce hid nothing: it was what became food. Neither knew that they were answering a different question from the other. Until then, nobody had needed to know.

## A metric is a whole sentence, and the dashboard shows one word
::: definicao Metric
A **metric** is the answer to five choices: **what** is measured, in which unit; **which rows** go in; **which date** decides the period; **how** it is combined; and **for which decision** it exists. The name is only the nickname of that sentence.
:::

"Kilos received" leaves four choices open: with or without packaging, by arrival date or sorting date, with or without the expired food, with or without what was bought. Each has two answers, and all of them are reasonable. In "Watch it run", the program works out the sixteen combinations.

The fifth choice puts the others in order. If the decision is the size of the lorry, packaging weighs and expired food weighs, because the lorry carried both. If the decision is how many meals to promise, neither counts. **Before asking which number is right, ask what it is right for.** How to keep a definition in a single place is the subject of [aula:semantica], and the full investigation of two numbers is in [aula:conflitonumero].

## Whoever controls the data controls a piece of the conversation
There is a reason why this fight is not only about words. Lynne Markus studied the introduction of an information system in a large company and proposed looking at the distribution of power it carries inside. Access to information, she wrote, probably matters less than the ability to **control** access and to **define** what will be kept [@markus1980, p. 9]. And a system that makes a unit's performance visible tends to meet resistance in that unit, and support from those who would like to influence it [@markus1980, p. 10].

Read the table of characters again with that sentence in mind. A new dashboard does more than save spreadsheet work. It changes who can say "that is how it happened".

Marshall Van Alstyne, Erik Brynjolfsson and Stuart Madnick dealt with the same point through economics. Many efforts to centralise and standardise data failed, they say, usually because departments lacked **incentives** or needed more autonomy [@vanalstyne1993]. We read the abstract. The design question that follows fits into any data contract: **what does the unit that hands over the data gain from it?** If the answer is "nothing, and it may even lose", no automatic test will save Thursday's load.

# imagine
## The shelf of expired food has somebody looking at it
The food bank in the first pass is right to separate three gestures: write everything down, set aside with a reason, and only then add up. It hides three things.

- The shelf of expired food fills up in front of everyone. A quarantine table fills up in silence. Without a person and a day of the week to look at it, it becomes the place where problems are forgotten in an orderly way.
- The board at the entrance was written by somebody who is there and can be asked. The dashboard reaches the phone without a face.
- A box that did not arrive leaves an empty space on the floor. Data that did not arrive leave nothing. **The program does not miss them.** It adds up what there is and shows a number that looks the same as ever.

The third is the origin of the hardest part of this lesson: the depot that did not send its losses.

# preveja
## "One of the two is wrong"
It is almost everyone's first guess when faced with 1,260 and 880. It leads to a search for the culprit, and the search finds one: there is always some mistake in any spreadsheet. The program in the next part shows that the two totals come out of the **same six rows**, without a single typing error.

The better guess is another: "they answer different questions, until proved otherwise". It costs half an hour of conversation and, when it fails, it has already left the definitions in writing.

## "Whoever didn't send the data is hiding something"
The Norte depot did not send March's losses. In the meeting, somebody said "there's something going on there". Before agreeing, look at what happened with scientists, who sign a commitment to share.

Leho Tedersoo and colleagues looked for the data of 875 papers from two very prestigious journals. When they did not find them, they wrote and asked. Of 310 requests, 39.4% were met, 19.4% refused and **41.3% went unanswered** [@tedersoo2021]. Among the 65 people who explained the refusal, the reasons most often given were lack of time to search, 29.2%, lost data, 27.7%, and privacy or legal questions, 23.1% [@tedersoo2021].

Another group was more direct. Mirko Gabelica and colleagues wrote to the authors of 1,792 papers that declared "data available on request". Only 6.8% delivered [@gabelica2022, abstract].

Two lessons. "I'll send it if asked" is hardly a promise. And, among the reasons people **state**, the dull ones come first: time, loss, doubt about being allowed to send. They are reasons declared by those who answered; those who kept quiet may have others. The lesson goes to that other side in "Break it on purpose".

## "Everyone uses it, so somebody will look after it"
The dashboard of kilos is read by ten people. Ten interested people look like a guarantee of care. Game theory says the opposite, with a small model known as the volunteer's dilemma, proposed by Andreas Diekmann in 1985 and taken up by Joachim Krueger and colleagues [@krueger2016].

Each of the $n$ people decides alone whether to step forward. Stepping forward costs $c$. If nobody does, each one loses $L$, with $L > c$. A single person is enough.

::: teorema More people interested, more chance of nobody
In the equilibrium in which everyone behaves the same way, the chance that **nobody** steps forward is $(c/L)^{n/(n-1)}$, and it grows with $n$.
:::

::: demonstracao
Let $q$ be the chance that each person does not step forward. Whoever steps forward loses $c$ for certain. Whoever does not loses $L$ when the other $n-1$ do not either, which has chance $q^{n-1}$. If one of the options were better, everyone would choose it. Everyone stepping forward does not hold, because one of them would gain by leaving. Nobody stepping forward does not either, because one would gain by coming in. So the two are tied: $c = L\,q^{n-1}$, and $q = (c/L)^{1/(n-1)}$. The chance that nobody steps forward is $q^n = (c/L)^{n/(n-1)}$. As $n$ grows, the exponent $n/(n-1)$ falls towards 1. Since $c/L < 1$, the power increases.
:::

With the cost worth a fifth of the loss:

| people interested | chance that one person steps forward | chance that nobody does |
|---|---|---|
| 2 | 80% | 4% |
| 5 | 33% | 13% |
| 10 | 16% | 17% |

Real people are a little better than that. In one of Krueger's studies, 250 students imagined the dilemma with one other person. With the closest one, 87% said they would step forward, against 75% in the sum. With a distant person, 68%, against 50% [@krueger2016, study 1]. These were imagined scenes, with two people. The direction is useful: **closeness helps, and the size of the group gets in the way**.

The practical conclusion is short. Do not announce to the group "could somebody be the owner of the metric?". Ask **one** person, in private, and let that person be able to say no.

# rodar
## The same six rows give fifteen answers
Here are the six deliveries that touch March. One was a purchase, one expired, one arrived in February and was sorted in March, and another arrived in March and was sorted in April.

```python rodar
from itertools import product

# arrival, sorting (month.day), gross, net, kind, condition
rows = [
    (3.02, 3.02, 420, 400, "donation", "good"),
    (3.10, 3.11, 310, 290, "donation", "good"),
    (3.18, 3.18, 150, 140, "purchase", "good"),
    (3.30, 4.01, 260, 245, "donation", "good"),
    (2.27, 3.02, 200, 190, "donation", "good"),
    (3.20, 3.21, 120, 110, "donation", "expired"),
]


def kilos(net, sorting, only_good, only_donations):
    return sum(
        [
            r[3] if net else r[2]
            for r in rows
            if int(r[1] if sorting else r[0]) == 3
            and (r[5] == "good" or not only_good)
            and (r[4] == "donation" or not only_donations)
        ]
    )


def every_one():
    return [kilos(*c) for c in product([False, True], repeat=4)]


print(
    len(set(every_one())),
    "different answers,",
    "from",
    min(every_one()),
    "to",
    max(every_one()),
    "kg",
)
steps = [
    "Caio: all that crossed the scales",
    "no packaging",
    "by the sorting date",
    "without the expired",
    "without purchases: this is Dulce's number",
]
before = None
for n, step in enumerate(steps):
    value = kilos(*[i < n for i in range(4)])
    change = "" if before is None else f"{value - before:+}"
    print(f"{value:5} kg {change:>5}  {step}")
    before = value
```

Four yes-or-no choices give sixteen combinations, and fifteen different totals. None contains an arithmetic mistake. The difference between Caio and Dulce, 380 kg, splits into four steps, and each step has the name of a choice.

```svg alt="Staircase from 1,260 to 880 kilos: minus 75 for packaging, minus 55 for the sorting date, minus 110 for expired food and minus 140 for purchases" legenda="Each step is a choice, and not a mistake. The bars start at 700 kg so that the steps are visible. Red is the part nobody wanted to show."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="27" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Caio: on the scales</text><rect x="20" y="33" width="358" height="18" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="388" y="27" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">1,260 kg</text><path d="M378 51V81" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="75" font-size="15" text-anchor="start" fill="#e6edf3">packaging</text><rect x="330" y="81" width="48" height="18" rx="3" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="322.40000000000003" y="96" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">−75</text><path d="M330 99V129" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="123" font-size="15" text-anchor="start" fill="#e6edf3">sorting date</text><rect x="295" y="129" width="35" height="18" rx="3" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="287.2" y="144" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">−55</text><path d="M295 147V177" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="171" font-size="15" text-anchor="start" fill="#e6edf3">expired</text><rect x="225" y="177" width="70" height="18" rx="3" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><text x="216.8" y="192" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">−110</text><path d="M225 195V225" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="219" font-size="15" text-anchor="start" fill="#e6edf3">purchases</text><rect x="135" y="225" width="90" height="18" rx="3" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="127.19999999999999" y="240" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">−140</text><path d="M135 243V256" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="267" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Dulce: used</text><rect x="20" y="273" width="115" height="18" rx="3" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="388" y="267" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">880 kg</text></svg>
```

The size of each step depends on the order in which you go down, because some rows are hit by two rules. The sum of the four does not. The care needed to choose the order and state it is in [aula:conflitonumero].

## What Tainá answered Helena
"Which one is right?" asks for a judge. Tainá did not take the job. She drew the staircase, called Caio and Dulce to check the steps and only then wrote down three paths.

| Path | What it protects | What it costs |
|---|---|---|
| **Keep 1,260** | the comparison with last year, which used this rule without saying so | with packaging, 120 kg of expired and 150 kg of bought food appear as donations |
| **Keep 880** | the truth about what became food | it looks like a 30% fall, and Caio's work vanishes from the report |
| **Publish both**, with different names | each decision with the number that serves it | Helena spends the first five minutes of Friday explaining, and somebody will ask about the expired food |

The third was chosen, and in it the name did the work. Out went "kilos received", which both had been using. In came **`kg_on_the_scales`**, Caio's, and **`kg_used`**, Dulce's. The steps became a table in the pipeline, worked out again at every load.

The cost arrived. The sponsor asked about the 110 kg of expired food. Helena had the answer, because the staircase had forced her to look: it was a batch of yoghurt that had spent three days waiting for a lorry. The conversation ended in money for a refrigerated lorry on Saturdays. It could have ended badly. Showing the ugly part is a bet that the other person prefers to know.

## Seven rows go in, seven destinations come out
The first pass had a test called "nothing vanished". It compared the accepted rows and the quarantine with a table that was **already free of repeats**. The identical copies vanished before the count. It was a small thing, and it was a hole: nobody could say whether there had been one or a thousand.

The remedy is to change the question. Instead of filtering, give **every bronze row a destination**, with a name.

```python rodar
import duckdb

con = duckdb.connect()
con.execute("""
CREATE TABLE bronze AS SELECT * FROM (VALUES
  (1, '1', '2026-03-01', '40'), (2, '2', '2026-03-01', '-5'),
  (3, '2', '2026-03-01', '-5'), (4, '3', '2026-03-02', '25'),
  (5, '3', '2026-03-02', '28'), (6, '4', '?', '30'),
  (7, '5', '2026-03-03', '12')) AS t(line, id, day, kg)
""")
con.execute("""
CREATE TABLE destination AS
WITH v AS (
  SELECT *, row_number() OVER (PARTITION BY id, day, kg
                               ORDER BY line) AS copy_no,
         min(day || kg) OVER (PARTITION BY id)
      <> max(day || kg) OVER (PARTITION BY id) AS differs
  FROM bronze)
SELECT line, id, kg, CASE
  WHEN copy_no > 1 THEN 'repeated'
  WHEN differs THEN 'same id, different content'
  WHEN TRY_CAST(day AS DATE) IS NULL THEN 'unreadable day'
  WHEN coalesce(TRY_CAST(kg AS INT), 0) <= 0 THEN 'invalid weight'
  ELSE 'accepted' END AS destination
FROM v
""")
for name, n, which in con.execute("""
    SELECT destination, count(*), list(line ORDER BY line)
    FROM destination GROUP BY destination ORDER BY min(line)
""").fetchall():
    print(f"{n}  {name:29} rows {which}")
a, b = [con.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in ("bronze", "destination")]
print("arrived", a, "and have a destination", b)
```

Two rows deserve attention. Rows 4 and 5 have the same donation number, on the same day, with 25 and 28 kg. A `DISTINCT` does not merge them, because they are different, and the sum would come to 53. Which one holds? The program **does not know**, and the honest version is not to choose. Both go to a destination of their own, with a name that says what to ask.

::: teorema Conservation
If the destination is computed by a `CASE` with an `ELSE`, over all the bronze rows and without a join that multiplies them, then the counts per destination add up to the bronze count. The same holds for any column added up.
:::

::: demonstracao
A `CASE` returns the first true branch, or the `ELSE`. So each row receives one destination, and only one. The groups by destination do not overlap and cover everything. Adding per group and then adding the groups goes through each row exactly once.
:::

The order of the branches is a decision in disguise. Is a copy of a row with a negative weight "repeated" or "invalid weight"? Here the repeat comes first, because the question it raises is for the lorry's system, and not for whoever did the weighing. Write the order into the contract. It says **who is going to be bothered**.

## Who reads the quarantine?
With the destinations ready, Tainá asked the meeting who would look at them. Silence from ten people: the theorem from a moment ago, live. She changed the question and went to speak to one person at a time.

| Destination | Who resolves it | By when | Why this person |
|---|---|---|---|
| same id, different content | Caio | the same day | only he can look at the paper from the scales |
| invalid weight, unreadable day | whoever typed it, at the same depot | two days | the box is still there |
| repeated | Tainá | within the week | it is a sending fault |

Caio disagreed with "the same day": "on Fridays I'm on the road". It became the next working day. The quarantine limit in the contract changed because of that: on Fridays, it accepts twice as much. **A threshold that ignores the diary of whoever does the fixing only produces alarms.**

# linhas
## Running again is one function; correcting the past is two
Rebuilding the whole of gold, as in the first pass, has a quality that can be stated in one line. If gold is computed only from bronze, by a sum with no random draw and no clock, running it twice writes the same thing twice. Martin Kleppmann draws attention to the human gain in this: with the input untouched and the output replaced as a whole, code with a defect is fixed by going back a version and running it again [@kleppmann2017, p. 413-414]. Making a mistake stops being irreversible, and people lose some of their fear of touching things.

When the volume grows, you rebuild only what changed. That is where the next defect lives. Caio reports that donation 3, entered on day 2, was on day 1.

```python rodar
import duckdb


def scenario(days_to_rebuild):
    con = duckdb.connect()
    con.execute("CREATE TABLE silver (id INT, day INT, kg INT)")
    con.execute("INSERT INTO silver VALUES (1,1,40), (3,2,25)")
    con.execute("CREATE TABLE gold AS SELECT day, sum(kg) AS kg FROM silver GROUP BY day")
    # the correction: donation 3 was on day 1, and not on day 2
    con.execute("BEGIN")
    con.execute("UPDATE silver SET day = 1 WHERE id = 3")
    for day in days_to_rebuild:
        con.execute("DELETE FROM gold WHERE day = ?", [day])
        con.execute(
            "INSERT INTO gold SELECT day, sum(kg) FROM silver WHERE day = ? GROUP BY day", [day]
        )
    con.execute("COMMIT")
    return con.execute("FROM gold ORDER BY day").fetchall()


for name, days in [("only the day that came", [1]), ("the old day and the new", [1, 2])]:
    gold = scenario(days)
    print(f"{name:23} {gold} total {sum([kg for _, kg in gold])}")
```

Rebuilding "the day that came" leaves the donation counted on two days, and the total goes up to 90. The old day was left with nobody to tell it.

::: teorema Which days to rebuild
Let $g(d)$ be the sum of the rows of day $d$. Rebuilding the days in set $A$ gives the same result as rebuilding everything if $A$ contains every day that **gained, lost or had** a changed row.
:::

::: demonstracao
Take a day outside $A$. None of its rows changed, so $g(d)$ now equals the one before, which is the stored value. For a day in $A$, the value is worked out again with the current rows. All the days are right. The converse shows why the condition matters: if a day that lost a row stays outside $A$, the stored value still counts that row.
:::

The list of days to rebuild comes from comparing the old version of the row with the new one. A source that sends only the new version does not let you build it. That goes into the contract, as [aula:backfill] and [aula:incremental] show.

The human part is still missing. Monday's number changed on Tuesday. Whoever used Monday's needs to know. The rule Boa Colheita adopted: a correction that changes a published total by **1% or more** creates a line in the footer, "corrected on 7 April, donation 3 changed day", and a message to whoever downloaded the report. Below that, only the footer. Dulce wanted a notice for everything. Helena, for nothing. The 1% is an agreement, and not a discovery.

## The quarantine limit accuses the small ones
The first pass's contract stops the load above 40% in quarantine, a high number because the file had three rows. With real data, Helena's first idea was 10% for every depot: "it's fair, it's the same". The program asks how often a depot **with no problem at all**, with the usual 5% of defects, would go over that cap by chance.

```python rodar
from math import comb


def chance_of_more_than(k, n, p):
    return 1 - sum([comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1)])


def limit(n, p, false_alarm):
    k = 0
    while chance_of_more_than(k, n, p) > false_alarm:
        k += 1
    return k


usual = 0.05  # defects in a normal month
for n in [7, 40, 400]:
    k = limit(n, usual, 0.01)
    fixed = chance_of_more_than(int(0.10 * n), n, usual)
    print(
        f"{n:3} rows: fixed 10% cap, false alarm in",
        f"{fixed:.1%} of cases; worked out: {k} ({k / n:.0%})",
    )
```

In a delivery of 7 rows, a single defect already makes 14%. The equal cap accuses the small depot almost a third of the time, and almost never accuses the one with 400 by chance. Worse: at the large one, it only rings when the defects go past twice the usual. The same rule is hard on one and loose on the other.

The calculated cap asks something else of each size: "how many defects would be rare here, with 1% of false alarms?". It gives 2 in 7, 6 in 40 and 31 in 400. The sum assumes independent defects, and a whole batch typed in wrongly breaks that. Sebastian Schelter and colleagues, in the tool we cited in the first pass, compare each load with the **history** of the metric itself, through a fixed cap or through anomaly detection algorithms [@schelter2018, p. 1787].

Choosing 1% is a decision about people too. A false alarm uses up Caio's morning, and an alarm that does not ring leaves Dulce with food counted wrongly. The two sat down and chose. Tainá only worked out what each option cost each of them.

## The line of the contract that the computer does not fulfil
The first pass's `CONTRACT` had `"owner": "Rita"`. Tainá wrote it. Rita found out on Wednesday, when a volunteer took a photo of the board and asked: "Rita, why did March go down?".

She went straight to Tainá. She was not angry. She was worried: "I look after the rota. If they ask why expired food doesn't count, I don't know what to say. Can you take my name off?"

The tempting reaction would be to talk her into it. Tainá apologised for not having asked and took the name off there and then. Only afterwards did she explain what she was looking for, in three sentences that she herself had never written:

- **what the owner decides:** what counts as "used", when a new case comes up;
- **what she does not do:** she does not fix the pipeline, type anything in or chase the depots;
- **how much it costs:** some two hours a month, until 30 September.

Rita thought about it for a day. She answered that she would accept, on two conditions: Caio as her deputy during holidays, and Helena handing over to someone else the monthly T-shirt report, which took three hours of her time. Helena agreed. **New responsibility with nothing taken away is a present that the person pays for.**

The contract started to store the acceptance, with an end date.

```python rodar
from datetime import date


def status(contract, today):
    owner = contract.get("owner")
    if owner and owner["accepted"] and today <= owner["until"]:
        return True, f"{owner['name']} decides {owner['decides']}"
    if today <= contract["no_owner_until"]:
        limit = f"{contract['no_owner_until']:%d/%m}"
        return True, f"NO OWNER until {limit}, being checked"
    return False, "nobody answers for this number"


rita = {
    "name": "Rita",
    "accepted": False,
    "decides": "what counts as used",
    "until": date(2026, 9, 30),
}
term = {"no_owner_until": date(2026, 4, 17)}
accepts = term | {"owner": rita | {"accepted": True}}
asked = term | {"owner": rita}
cases = [
    ("Rita was never asked", asked, 10, 4),
    ("the term is over", term, 20, 4),
    ("Rita accepted", accepts, 20, 4),
    ("the mandate ran out", accepts, 1, 10),
]
for name, contract, day, month in cases:
    release, text = status(contract, date(2026, month, day))
    action = "publish" if release else "hold"
    print(f"{name}: {action}. {text}")
```

Notice the first case. Without an owner, the dashboard **still publishes** for a week, with the truth in writing: "NO OWNER until 17/04". Tainá would have preferred to hold everything until there was a name. Caio disagreed: "if the board disappears, the spreadsheet comes back". The choice has a price on both sides.

| Choice | Gains | Loses |
|---|---|---|
| hold without an owner | nobody uses a number with no one to answer for it | people go back to spreadsheets, and the pipeline loses its audience |
| publish with the notice and an end date | the number stays in use, and the gap is visible | for a few days, somebody may decide with it |

The end date is the part that makes the second one work. A notice without a date turns into wallpaper.

And why not Dulce, who understands the subject better than anyone? Because her sorting room is judged by this number. People measured by a definition should not decide it alone. Dulce is **heard** on every change, and the decision is Rita's. The five decisions that a piece of data asks for are in [aula:donos].

## The invitation, part by part

| Part | In the invitation to Rita | If it is missing |
|---|---|---|
| why her | "you see the four depots and are not measured by the number" | it looks as if she got the leftovers |
| what she decides | "what counts as used" | she imagines she decides everything, or nothing |
| what she does not do | "no fixing, no chasing" | every defect becomes her problem |
| the cost and the end | "two hours a month, until September" | today's yes lasts for ever |
| what leaves her desk | "the T-shirt report" | she accepts and does not do it |
| a no that is possible | "if it doesn't work, I'll look for someone else" | you collect a yes that is worth nothing |

The last is the hardest to say, and the one that gives value to the rest. If Rita had refused, the message would be useful: perhaps nobody wants to answer for this definition because it is of no use to anybody. In that case, the right thing is to switch the dashboard off.

**One step up.** A **principal** sees that Rita's name went into the contract without going through her because the contract template **had a field and did not have an acceptance**. She would change the template, for every team. A **director** sees something else: two numbers circulated for a year, and the organisation worked, until the sponsor asked. She does not ask for "a single truth". She asks which three numbers the board uses to decide, gives those an owner, with paid time, and leaves the others in peace.

# quebre
## Zero in place of silence rewards whoever kept quiet
Helena asked for one more thing: the loss at each depot. Three sent it. Norte did not. Anyone building the dashboard in a hurry writes `coalesce(lost, 0)`, so that the sum does not fail.

```python rodar
import duckdb

con = duckdb.connect()
con.execute("""
CREATE TABLE received AS SELECT * FROM (VALUES
  ('Norte', 340), ('Sul', 300), ('Leste', 280), ('Oeste', 260)
) AS t(depot, kg);
CREATE TABLE loss AS SELECT * FROM (VALUES
  ('Sul', 12), ('Leste', 9), ('Oeste', 15)) AS t(depot, kg);
CREATE VIEW together AS SELECT r.depot, r.kg AS came_in,
  p.kg AS lost
  FROM received r LEFT JOIN loss p USING (depot);
""")
print("with zero in place of silence:")
for name, rate in con.execute("""
    SELECT depot, 100 * coalesce(lost, 0) / came_in AS rate
    FROM together ORDER BY rate""").fetchall():
    print(f"  {name:6} {rate:.1f}%")
low, high, missing = con.execute("""
    SELECT 100 * sum(coalesce(lost, 0)) / sum(came_in),
           100 * sum(coalesce(lost, came_in)) / sum(came_in),
           list(depot) FILTER (lost IS NULL)
    FROM together""").fetchone()
print(f"saying what is known: from {low:.1f}% to {high:.1f}%,", "not reported:", *missing)
```

With the zero, Norte becomes the **best** depot in the food bank. It did nothing for that, and the other three see on the board that telling the truth put them at the bottom of the list. Next month, who will send the most?

`NULL` is not zero, as [aula:null] says. Here the confusion goes beyond the sum: it changes what it pays to do.

The last line of the program shows the alternative. Knowing nothing about Norte, its loss is between 0 and everything that came in there. The food bank's total is between 3.1% and 31.9%. The range is wide and uncomfortable, and it is the truth. **It shows how much the missing information is worth.** A dashboard that says "3.1%" hides precisely that.

```svg alt="Three readings of the food bank's loss: a point at 3.1%; a range from 3.1% to 31.9%; a narrow range from 5.2% to 6.4%" legenda="The red point looks more precise and falls outside the green range: it is confidently wrong. The yellow range shows how much asking was worth."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="24" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">loss for the whole food bank, in %</text><text x="24" y="56" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">zero in place of silence</text><path d="M24 80H376" stroke="#33465a" stroke-width="2"/><circle cx="57" cy="80" r="7" fill="#fb8b8b"/><text x="376" y="56" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">3.1%</text><text x="24" y="118" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">what is known without Norte</text><path d="M24 142H376" stroke="#33465a" stroke-width="2"/><rect x="57" y="132" width="311" height="20" rx="4" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="376" y="118" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">3.1% to 31.9%</text><text x="24" y="180" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">with Norte's 14 crates</text><path d="M24 204H376" stroke="#33465a" stroke-width="2"/><rect x="80" y="194" width="14" height="20" rx="4" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="376" y="180" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">5.2% to 6.4%</text><text x="24.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="132.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="240.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="348.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text></svg>
```

## Why Evandro kept quiet
Tainá did not send a reminder with Helena in copy. She got a lift on Thursday's lorry.

Norte's scales for discarded food had been broken since January. Evandro had asked for the repair twice. That was the simplest explanation, and it was true. It was not the only one.

Last year, the list of losses was read out loud in a meeting, with Norte in first place. Two weeks later, he lost two helpers. "Every number I send comes back as a cut", he said. And there was a third thing: nobody had actually **asked** in so many words. The message said "send the losses when you can".

These are three situations, and research helps to separate them. Catherine Connelly and colleagues defined **knowledge hiding** as something that happens in the face of a request, and saw three forms: answering sideways, explaining why it is not possible, and playing dumb. All three were more common where **trust** was missing [@connelly2011, abstract]. Keeping to yourself what nobody asked for is another thing. Plínio de Garcia, in a thesis with Brazilian software development teams, uses the prior request as the line that separates the two [@garcia2021, p. 49-50]. In his interviews and questionnaire, feeling part of the group, trusting and expecting reciprocity went together with less withholding [@garcia2021, p. 141 and 146].

A 2025 meta-analysis brings the numbers together. The fairer the environment seemed, the less people hid, with a correlation of −0.36, in 6 studies with 1,316 people. Abusive supervision went together with more hiding, 0.45, in 8 studies [@zhang2025, table 2]. These are correlations between questionnaire answers, and most of the studies came from Asia. It is not possible to say what causes what.

Put that together with Markus's sentence about exposed performance. Evandro is not a question of character. He is a person who learned, from one example, what happens to those who show.

## When silence speaks
"If he didn't send it, it must be bad." There is a whole theory about that sentence, and it says **under which conditions** the sentence is true. In Paul Milgrom's model, a seller may leave out part of what he knows, and the buyer assumes that the part left out is unfavourable [@milgrom1981, abstract]. The version for depots, with the proof, is this lesson's.

::: teorema Silence unravels
Each depot knows its loss and can show it. The reader knows that, and attributes to those who keep quiet the **average** loss of those who keep quiet. Then, for as long as there are silent depots with different losses, one of them gains by showing.
:::

::: demonstracao
Among the silent ones, take the one with the smallest loss. If they are not all equal, its loss is smaller than the group's average. By showing, it comes to be seen with its true loss, which is better than the average. So it leaves the silence. The average of those who stay gets worse, and the argument repeats, until only the worst are left.
:::

The program plays the rounds. In the second part, one condition changes: half of the depots **have no scales**, and the reader knows it.

```python rodar
losses = [1, 2, 3, 4, 5, 6]  # % at each depot, kept secret


def assumed(silent, no_scales):
    having = [(1 - no_scales, p) for p in silent]
    lacking = [(no_scales, p) for p in losses]
    weight = sum([w for w, _ in having + lacking])
    return sum([w * p for w, p in having + lacking]) / weight


def rounds(no_scales):
    silent = losses
    while True:
        mean = assumed(silent, no_scales)
        print(f"  silent {silent}, readers assume {mean:.1f}%")
        still = [p for p in silent if p >= mean]
        if still == silent:
            return
        silent = still


print("everybody has scales, and the reader knows it:")
rounds(0)
print("half have no scales:")
rounds(0.5)
```

With scales everywhere, only the worst stays silent, and its silence already says everything. With half lacking scales, the chain stops early. The depots with losses of 4, 5 and 6% stay quiet, mixed in with those that have no means of measuring. The honest depot without scales pays for a suspicion that belongs to others. This second sum is the lesson's.

And real people? Ginger Jin, Michael Luca and Daniel Martin put the game into the laboratory. Those with good news showed it. Those with bad news kept quiet. And the readers were **not suspicious enough**, for as long as they did not receive repeated feedback on their own mistakes [@jin2021]. We read the abstract. In other words, silence works, and it works because the reader fills the gap with optimism. That is what the `coalesce` did.

The consequence for design fits into one sentence: **absence has to appear with a name, and so does its reason**. "Did not report" and "has no means of measuring" are two things. If the dashboard does not separate them, those without scales look like those who hide.

## What changed in the pipeline and in the rule
Evandro had been counting discarded crates: 14 in March, 25 to 40 kg in all. Tainá asked whether he would send **that**. He would, on one condition: "don't put me in a ranking".

| Change | Where | What it costs |
|---|---|---|
| loss accepted as a range, with its origin: `weighed`, `estimated`, `no means of measuring` | table and contract | longer queries; the total becomes a range |
| Norte appears as "7% to 12%, by crates" | dashboard | it is ugly, and needs explaining |
| a request in writing, with what for, by when and who will see it | message on the 25th | ten minutes a month of Tainá's |
| for three months, no comparing of depots by name outside operations | Helena's rule | if there is real diversion, it takes longer to appear |
| repair of the scales before the next reminder | purchase | money that was not in the plan |

With Norte's range, the food bank's loss is between 5.2% and 6.4%. The uncertainty fell from almost 29 points to little more than 1, because of a lift and fourteen crates.

The fourth row was the most disputed. Dulce was against it: "if the loss is food, I want to know whose it is". She has a point. Hiding the name protects those who made an honest mistake and also those who did it on purpose. Helena kept the rule for three months, with one written exception: a suspicion of diversion does not wait, and goes to investigation, away from the dashboard. If in July the losses are still unexplained, the rule falls.

And Evandro? He sent April's. He did not become another man. He sent it on the last day, with one row fewer than requested. Tainá thanked him for what came, asked about the row, and the scales arrived in May.

## The other side: sometimes they really are hiding
Generosity is a starting point, and it has to accept proof to the contrary. Jelte Wicherts and colleagues asked for the data of 49 psychology papers from people who had signed that they would show them. Only 21 authors sent something. Twelve promised it for later, and six years on had not sent it. Among those who did not share, there were **more errors** in the published numbers and weaker evidence [@wicherts2011]. It is an association, in 49 papers. The authors do not know whether anyone noticed their own mistakes. The same untidiness may produce both things.

Three signs ask you to stop having the conversation alone: the answer changes each time you ask; the data disappear after being requested in writing; whoever asks receives a threat. Keep the records, with dates, and take them to the integrity channel or to audit. Do not investigate a person on your own account, and do not publish suspicion on a dashboard. Whoever builds the pipeline shows what is missing. Saying why it is missing, when the answer is serious, is the work of those with a mandate to find out.

## Where this project stops
- **Personal data.** If the source has the names of donors or of those who receive food, "keep everything as it came" stops being good advice without an end date and a legal basis. See [aula:papeldado].
- **An owner with a name and no power.** Rita can only decide because Helena said, in front of everyone, that the word is hers. Without that, the acceptance is decoration.
- **A test that becomes a target.** If the depots are chased about the percentage in quarantine, somebody will learn to type in a plausible weight. The test measures the file, and not the person. The lesson [aula:goodhart] shows what happens when that is forgotten.
- **The cost falls on those at the front line.** Nithya Sambasivan and colleagues interviewed 53 artificial intelligence practitioners in three regions of the world. In 32.1% of the cases there were conflicting incentives: collecting data was extra work, poorly paid, for nurses, rangers and farmers who already had another job [@sambasivan2021, p. 8-9]. Before asking Evandro for one more field, ask what he stops doing in order to fill it in.

# agora
## Exercises
::: exercicio 1. Complete the sentence
A library's dashboard shows "loans in May: 412". Write the five choices that the name hides and give one decision for which your version is useful.
:::

::: solucao
An example: it counts **each book that goes out**, and not each person; do renewals count? **no**; what holds is the **date of borrowing**, in local time; the three branches are combined by **adding**; it is useful for deciding **how many people put books back on the shelves**. To decide on buying new books, renewals would start to count, because they show demand. If the decision changes nothing in your sentence, the sentence is still vague.
:::

::: exercicio 2. Why the total does not depend on the order
On the staircase from Caio to Dulce, the "no packaging" step is worth 75 kg when it comes first. Work out what it is worth when it comes last. Then explain why the sum of the four steps is always 380.
:::

::: solucao
At the end, the other three choices have already been made: what is left is the good donations sorted in March, rows 1, 2 and 5. Their packaging weighs $20 + 20 + 10 = 50$ kg. The step goes from 75 to 50 because the purchase, the expired food and April took their packaging away with them. The sum does not change because the steps cancel in a chain: each intermediate value appears once being added and once being subtracted, and the first and the last remain, $1260 - 880$.
:::

::: exercicio 3. Find the hole in the conservation
One colleague joins the destinations table to the depots table with a `JOIN`, to show the depot's name, and the total goes from 7 to 9. Another uses a `LEFT JOIN` with a `WHERE` on the depot's name, and the total falls to 6. What happened in each case, and which assumption of the theorem failed?
:::

::: solucao
In the first, some depot appears more than once in the table of names, and its rows were multiplied: "without a join that multiplies them" failed. In the second, one row had no depot, the name came as `NULL`, and the `WHERE` discarded it: the count was no longer over **all** the rows. The fix is to guarantee one row per depot, with a constraint, and to put the condition in the `ON`. More in [aula:joindup].
:::

::: exercicio 4. The silence theorem, with a tie
In the rounds program, with half lacking scales, the 4% depot sits exactly on the assumed average, 4.0%. What changes if only **a quarter** have no scales? Run it with `0.25` before answering and explain in two sentences.
:::

::: solucao
The silent ones are now 5 and 6%, and the assumed average settles at 4.5%. With fewer people legitimately without data, silence weighs more heavily against those who keep quiet, and the 4% depot prefers to show. Buying scales, therefore, also improves the information from those who **already** had them.
:::

::: exercicio 5. Written answer: the request for data
Write to Evandro asking for April's losses, in up to 100 words. You know about last year's meeting and the broken scales.
:::

::: solucao
One possible answer: "Evandro, I need Norte's April losses by the 5th. Crates are fine, as in March; I'll mark them as estimated. They go to two places: the food bank's total, with no depot name, and the purchase list, to make the case for the scales. Who sees Norte's number: you, Helena and me. If anyone asks for a comparison between depots before July, I'll tell you before I answer. What were you unable to measure this month?"

**Marking, from 0 to 5.** The request is unmistakable, with a date and a feasible format (1). It says what for and who will see it (1). It deals with the fear without making a speech about it (1). It promises only what the writer can keep (1). It ends with a question that brings new information (1). Zero on the fourth criterion for anyone who promised "nobody will use this against you": that is not in your hands.
:::

::: exercicio 6. Spoken answer: the meeting about the two numbers
You have 60 seconds to open the meeting with Caio, Dulce and Helena. Record it.
:::

::: solucao
"Both March numbers are right, and they answer different questions. Caio's, 1,260, is what crossed the scales. Dulce's, 880, is what became food. The difference, 380, has four parts, and both of them have checked it: packaging, date, expired food and purchases. I need one decision today: I propose publishing both, with different names. That means explaining 110 kilos of expired food to the sponsor. Helena, shall we publish like that, or would you rather have one on Friday and the other later?"

**Marking, from 0 to 5.** The first sentence disarms the search for a culprit (1). Each number comes with its meaning, in the listeners' words (1). The difference is explained in parts (1). The cost of the proposal is stated without anyone asking (1). It ends with a decision, addressed to whoever decides (1). Anyone who reveals in public a mistake of Caio's or Dulce's without having told that person first loses a mark.
:::

::: exercicio 7. Written answer: saying no to being the owner
Now you are Rita, and the invitation came with nothing leaving your desk. Answer in up to 70 words, without closing the door.
:::

::: solucao
"Tainá, thank you for asking this time. As it stands, I'm saying no: I already leave at seven three days a week, and a number whose owner doesn't answer is worse than one without an owner. I would accept if the T-shirt report left my desk and if it ran until September. If that's not possible, I suggest Caio, who knows the subject; ask him first. Can you let me know by Friday?"

**Marking, from 0 to 5.** The no is clear (1). The reason speaks of the consequence for the number, and not only of tiredness (1). It says under which condition it would be a yes (1). It points to another path without pushing, by telling the person named or asking for that person to be asked (1). It has a date (1).
:::

::: exercicio 8. Qualifying case: the school that was never absent
A fictional case. A network of 40 schools pays for school meals by attendance. The dashboard shows average attendance: 91%. You build the pipeline and find the following.

| Fact | Value |
|---|---|
| schools that sent data every day | 31, averaging 88% |
| schools with days not sent, which the dashboard counts as 100% | 9 |
| meal funding | in proportion to attendance |
| person named as "owner" of the data | left in 2024 |
| schools without a stable internet connection, among the 9 | 5 |

**Jandira**, from the education department, needs to publish today. **Otto**, from finance, says that correcting it now cuts meals for those who can least afford to lose them. **A head teacher** has already rung to ask "what are you going to do with this". What do you publish today, what do you propose for the month, and who becomes responsible?
:::

::: solucao
**The numbers.** With 31 schools at 88% and 9 at about 100%, the average of all of them is $(31 \times 88 + 9 \times 100)/40 = 90.7$, the dashboard's 91%, assuming schools of the same size. The zero from before has turned here into a hundred, and the defect is the same: silence was filled in with the value **most favourable** to whoever kept quiet.

**Today.** Publish "88% in the 31 schools with complete data; 9 schools with partial data, being checked". Do not publish the list of nine. Do not change the funding today: data being checked do not cut food.

**This month.** Separate the reasons: 5 may have been unable to send. Offer another means, such as a photo of a paper sheet or sending the next day. Mark each day as sent, no means of sending or no answer. Ask whoever looks after the funding rule what to do with a day without data; one way out is to use the school's own average for a short time, with an end date. The data team is not the one that decides this.

**Who answers.** Do not put Jandira in the field because she is in the room. Invite a person who is not paid by the number, with an acceptance, an end date and time. Until then, the dashboard says "no owner until" a date.

**Defensible answers that differ.** Tell the nine schools before publishing, even if it delays things by a day, or publish today without names and tell them straight afterwards. The first protects the relationship. The second keeps the date. Say which of the two losses you accept.

**Marking, from 0 to 5.** It shows where the 91% comes from (1). It publishes without inventing and without exposing (1). It separates those who could not from those who would not (1). It protects the meals and says who decides the rule (1). It treats ownership of the data as an invitation, and not as a form to fill in (1). Anyone who accuses the nine schools of fraud gets 2, at most.
:::

## A small study that fits into two months
**Question.** Does showing "did not report" on the dashboard, instead of zero, increase what is sent in the following period? **Method.** In a real system with 20 or more units that send data, draw half at random for a dashboard that shows the absence with its reason and half for the usual dashboard, for two months. **Measure.** Days with complete data, and the share of reasons given. **Threats.** The units talk to each other; twenty are few, and only a large effect shows; and the novelty of the board may wear off. **Ethics.** Tell them all beforehand, do not use the result to punish and agree how to stop if somebody is exposed.

# lembrar
## What is still open
::: aberto Does a data owner improve the data?
Almost every guide says to name an owner. In this search, we did not find an experiment that randomly assigned data sets to have an owner or not and measured quality afterwards. **How to investigate:** in an organisation that is going to name owners gradually, draw the order at random and compare the defects of those that already have one with those that do not yet. **Threat:** naming usually comes together with attention from management. **What would change this lesson:** seeing that the gain disappears when the name goes in without time set aside.
:::

::: aberto What people say and what they do
The reasons for refusal in Tedersoo are declared ones. The hiding measured in Zhang's meta-analysis is too, by questionnaire [@tedersoo2021; @zhang2025]. Records of requests and answers in teams, read with consent, would say more. Nobody likes to answer that they hide things.
:::

::: aberto How much uncertainty can a dashboard bear to show?
The range from 3.1% to 31.9% is honest and almost useless for deciding. The one from 5.2% to 6.4% is useful. Between the two there is a point at which people stop reading the range and go back to asking for "the number". Where it lies, and whether the shape of the drawing moves it, is an open question for anyone who works with [aula:painel].
:::

## For Monday morning
- Faced with two numbers, draw the staircase between them before looking for the mistake.
- Give each row a destination with a name, and each destination a person and a day.
- Look for `coalesce(…, 0)` in your queries. In each one, ask who gains from that zero.
- Open the contract and look at the names in the "owner" field. Ask one of those people whether they know.
- Before chasing a piece of data, go and see how it is measured. Take the question, and not the reminder.
