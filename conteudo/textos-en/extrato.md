# ideia
## "Statement" is a word with eleven owners
The first pass said that the journey ends only at the switch-off. It left out **of what**. At Banco Alameda, which is fictional, the first week of the project went on a question that sounded silly: who reads statements?

Iara, the architect, expected three answers. She came back with eleven.

| Who reads | How they reach the old system | How often |
|---|---|---|
| App and website | Through the facade | All day |
| Cash machine | Through the facade | All day |
| Branch counter | Through the facade, on an old screen | All day |
| PDF file used to prove income | Through the facade | Every day |
| Sharing through Open Finance, the Brazilian open banking scheme | Through a service of its own, which reads the old system | Every day |
| Telephone service | A screen of the old system | Every day |
| Month-end close | Straight from the table | Monthly |
| Complaints desk | Straight from the table, by query | When there is a complaint |
| Fee report for the board | Straight from the table | Half-yearly |
| Yearly statement of fees and interest | Straight from the table, in February | Yearly |
| Disaster recovery rehearsal | The whole old system | Yearly |

The first four are the journey the customer sees. The other seven are the reason the old system exists. **A facade sees only those who go through it.** Five of these eleven readings went straight to the table or started up the whole system.

```svg alt="App, cash machine and branch go through the facade to the old statement system. The month-end close, the yearly statement and the complaints desk reach the old system by dashed arrows, without the facade" legenda="Blue: those the facade can see. Dashed pink: those that go straight there. The facade dashboard can show 100% on the new system with the three lower arrows still alive."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="8" y="12" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="83" y="34" font-size="15" text-anchor="middle" fill="#e6edf3">App</text><path d="M158 29L196 71" stroke="#6aaeff" stroke-width="2.5"/><rect x="8" y="54" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="83" y="76" font-size="15" text-anchor="middle" fill="#e6edf3">Cash machine</text><path d="M158 71L196 71" stroke="#6aaeff" stroke-width="2.5"/><rect x="8" y="96" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="83" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">Branch</text><path d="M158 113L196 71" stroke="#6aaeff" stroke-width="2.5"/><rect x="196" y="52" width="86" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="239" y="76" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Facade</text><path d="M282 71L303 71" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M312 71l-12 -7v14z" fill="#facc15"/><rect x="312" y="34" width="80" height="218" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="352" y="138" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Old</text><text x="352" y="158" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">system</text><rect x="8" y="146" width="166" height="34" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="91" y="168" font-size="15" text-anchor="middle" fill="#e6edf3">Month-end close</text><path d="M174 163L303 163" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/><path d="M312 163l-12 -7v14z" fill="#f472b6"/><rect x="8" y="188" width="166" height="34" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="91" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">Yearly statement</text><path d="M174 205L303 205" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/><path d="M312 205l-12 -7v14z" fill="#f472b6"/><rect x="8" y="230" width="166" height="34" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="91" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">Complaints desk</text><path d="M174 247L303 247" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/><path d="M312 247l-12 -7v14z" fill="#f472b6"/><text x="243" y="152" font-size="15" text-anchor="middle" fill="#f472b6">around it</text></svg>
```

The middleware case told by Ian Cartwright, Rob Horn and James Lewis ends like this: everything replaced, traffic on the new system, and important reports no longer adding up. They read an internal table nobody had listed [@cartwright2021]. The same authors gave a name to this type of reader, which gathers data from many areas to support decisions and sinks roots into the structure of the old system [@cartwright2022].

## Four moments when someone says "it is finished"
The word "done" has owners too. Each area closes the project on a different day, and none of them is lying.

::: definicao Migrated journey
Let $K$ be the set of those who read the journey, $V$ the old system and $N$ the new one. The journey is **migrated** when the four conditions hold at the same time:
1. **Traffic:** every request from every $k \in K$ is answered by $N$.
2. **Data:** $N$ does not depend on $V$ to answer.
3. **Obligation:** everything $V$ kept because of law, contract or audit has another place and another person responsible.
4. **Bill:** $V$ is switched off, with no licence, no machine and nobody on call.
:::

The definition belongs to this lesson. The order matters: the second is the one change capture disguises. With 100% of traffic on the new system, Alameda's statement was still born in the old database and arrived as a copy. If the old one stopped, the new one would go on being quick, correct and frozen at the last good hour.

A corollary avoids a row in a meeting. The statement is a reading of movements that **another** system records. While the current account records in the old system, condition 2 is not met for the whole journey. What the statement project can close is its own part: programs, screens, derived tables and routines. Saying so in month 1 avoids promising, in month 8, to switch off a machine that has other residents. The whole sequence for a bank is the subject of [aula:ondas].

## The statement is a document, and Brazilian rules say what goes in it
Anyone who treats the statement as a screen misses the requirement that is cheapest to meet. Several rules mention it by name. The reading below was done on 29 December 2026, in the texts of the Banco Central, Brazil's central bank, and serves to know which questions to take to the legal area. It does not replace their answer.

| What the rule asks for | Where | What it changes in the migration |
|---|---|---|
| For individuals, two statements a month free of charge, covering the last 30 days, at the counter or at a self-service machine, and free enquiries over the internet | [@cmn3919, art. 2] | The cash machine is part of the journey, not a leftover |
| A fee charged has to appear on the statement clearly, with a standard name for priority services | [@cmn3919, art. 17] | "Fee" trimmed to fit the column is a defect, even with the right amount |
| By 28 February, a consolidated statement for the previous year, with fees, interest and charges month by month | [@cmn3919, art. 19] | There is a reader that shows up **once a year** |
| Clear wording on statements, with dates, amounts and charges; identification of whoever received the payment; timely supply | [@cmn4949, art. 4] | Text and delay are requirements, alongside the amount |
| Records of operations kept for at least ten years, counted from the first day of the year after the operation | [@bcb3978, art. 28 and 67] | Switching off is not deleting |
| End-to-end audit trails of processing, with a defined retention time | [@cmn4893, art. 3, § 7] | The comparison and the change of route leave a trail as well |
| At least twelve months of history when transactions are shared | [@conjunta1, art. 5, § 5] | The slice of data in the new system cannot be 90 days |

The last row has a detail that appears only in the manual. Version 8.0 came into force on 3 November 2026. It asks for the description of a shared transaction to be, as a general rule, the same one the person sees in the history on the app or website [@bcb759]. So changing "RENT PMT" to "Rent payment" on the new screen also changes what another bank receives. An improvement in wording became a change of contract between institutions.

## What belongs to the neighbouring lessons
Why statements, and not balances or transfers, is a conversation for [aula:primeirajornada]. Comparing answers has its own lesson, [aula:sombra], and so does moving the database with a load and capture, [aula:migrarbanco]. Deciding who writes belongs to [aula:fonteverdade]. The point of no return belongs to [aula:corte]. The piece that diverts is in [aula:fachada], and the cost of keeping two systems, in [aula:dualrun].

Here those pieces appear together, in a single case, in the order in which they hurt.

# imagine
## The gate, the night route and the terminal's drawer
The move between terminals gets the essential right: the last to leave is the one hardly anyone sees.

It misleads on one point. The night route runs once a month, and anyone who waits a month will meet it. Statements have a route that passes only in February. No guard at the gate, however watchful, would see it in October.

It also misleads about what is being closed. An empty terminal is a building. An old system is a building with a drawer: ten years of tickets that someone may ask for. Locking the gate with the drawer inside settles the works and creates a problem for whoever comes to ask.

And the picture hides those who get lost on the new route. The sign changed colour, the stop changed sides, and the person who had learnt the way by heart goes home. In the figures, she appears as "falling use of the old channel", which is what the project wanted to see.

# preveja
## "No differences means no errors"
Caio, from technology, was right to celebrate: 60 thousand answers compared in a day, none of them different. What does that zero guarantee?

Medicine has faced the same question. Is an operation carried out on a few dozen people with no complications safe? Ernst Eypasch and colleagues reminded surgeons of a short sum. When nothing bad has been seen in $n$ cases, the risk may still be as high as about $3/n$, with 95% confidence [@eypasch1995]. We read the abstract, and the sum is worked out again further on.

With 60 thousand comparisons, the ceiling is 5 in 100 thousand. It looks like nothing. Over 6 million enquiries a day, that is **300 wrong statements** a day, all of them compatible with the zero on the spreadsheet. The zero says as much about the size of the sample as about the system.

## "Two minutes of delay catch few people"
The second guess treats the delay and the enquiry as unconnected. On payday, they have the same cause.

Arna Olafsson and Michaela Pagel studied people who follow their accounts through a finance app. The abstract of the work says that the **arrival of income makes people log in**. It also says that attention rises when there is money in the account and falls when there is debt [@olafsson2017]. It is a group that chose to use that app, not the population of a bank.

The consequence for Alameda is ours. The salary that clogs the copy is the same one that makes people open the statement. **The worst delay and the largest audience arrive on the same morning.** A monthly average hides them both. Whoever decides by the average is planning for the 17th.

## "Nobody used it, so it can be switched off"
The third prediction confuses two sentences: *I saw no use* and *there is no use*. Between them stand a meter, a period and a set of doors being watched. The app vanished from the log because it had migrated. The complaints desk could have vanished because its query never went through the log.

At Meta, the tool that removes unused programs joins two searches: who **refers** to the component in the code and who really **called** it, from operational logs [@meta2023b]. The two fail in different places. The company says that, even so, there are mistaken removals that become lessons. And, when a door still receives a single request a day, the decision to close it **does not belong to the tool**: it belongs to the business [@meta2023a].

That is exactly what happened in month 10 at Alameda. The request said "nobody used it in 7 days". The sentence was correct and answered another question.

# rodar
The first pass showed one morning. Here is the whole journey, with five programs that run on your machine, with no network. The bank, the people and the amounts are invented.

```svg alt="Stepped bars: inventory in months 1 and 2, shadow in 3 and 4, 1% and 25% from 5 to 7, 100% from 8 to 10, pauses in 11 and 12, archive and end from 13 to 15" legenda="Traffic reaches 100% in month 8. The journey ends in month 15. Almost half of the time comes after the party."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="10" y="14" width="47" height="24" rx="6" fill="#a9b7c6" fill-opacity=".35" stroke="#a9b7c6" stroke-width="2.5"/><text x="65.4" y="32" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">inventory</text><rect x="61" y="46" width="47" height="24" rx="6" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="116.19999999999999" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">shadow</text><rect x="112" y="78" width="72" height="24" rx="6" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2.5"/><text x="192.39999999999998" y="96" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">1% and 25%</text><rect x="188" y="110" width="72" height="24" rx="6" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2.5"/><text x="268.6" y="128" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">100%</text><rect x="264" y="142" width="47" height="24" rx="6" fill="#f472b6" fill-opacity=".35" stroke="#f472b6" stroke-width="2.5"/><text x="254.0" y="160" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">pauses</text><rect x="315" y="174" width="72" height="24" rx="6" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="304.79999999999995" y="192" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">archive, end</text><text x="21.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="122.6" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="198.79999999999998" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="249.6" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="325.79999999999995" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">13</text><text x="376.59999999999997" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">month</text></svg>
```

## Months 1 and 2: the list, and the log that did not exist yet
The team ran three searches, because each one sees a type of reader. The **job schedule** showed the month-end close and the half-yearly report. The **database access log** showed the complaints desk and a service account with no owner. **Conversations** showed the yearly statement. The person who mentioned it was Lurdes, who has produced it for nine years: "I start the program in the second week of February. The rest of the time, I don't even remember it exists."

The search revealed another defect. The access log kept 90 days. A yearly reader is invisible to a log that forgets after three months. Moacir changed the retention to 14 months the same day. **It was the cheapest decision in the project, and it was worth something only if taken at the start:** nobody can log the past.

## Months 3 and 4: in the shadow, the first week is about the comparator
The new system started receiving a copy of each enquiry, with nobody seeing the answer. On the first day, 38% of the answers were different. Hardly any because of a wrong sum.

```python rodar
old = [
    ("05/06", "RENT PMT", -1200.0),
    ("05/06", "FEE ACCT PKG", -29.9),
    ("05/06", "SALARY", 3100.0),
]
new = [
    ("2028-06-05", "Salary", 3100.0),
    ("2028-06-05", "Rent payment", -1200.0),
    ("2028-06-05", "Package", -29.9),
]
NAMES = {
    "RENT PMT": "Rent payment",
    "SALARY": "Salary",
    "FEE ACCT PKG": "Fee: account package",
}


def tidy_old(line):
    date, text, amount = line
    day, month = date.split("/")
    return f"2028-{month}-{day}", NAMES[text], amount


def compare(a, b):
    only_old = sorted(set(a) - set(b))
    only_new = sorted(set(b) - set(a))
    return only_old, only_new


print("equal without tidying?", old == new)
former, recent = compare(map(tidy_old, old), new)
print("left over in the old:", former[0][1])
print("left over in the new:", recent[0][1])
totals = [sum(v for *_, v in side) for side in (old, new)]
print("same total?", round(totals[0] - totals[1], 2) == 0)
```

Once date, order and names are tidied, one line is left over. The amount matches. The total matches. What is missing is the word **fee**. A comparator that looked only at amounts would call the answers equal, and the bank would have a screen that hides a charge.

Tidying before comparing is necessary, and each act of tidying is a difference you decided not to see. The list of them needs an owner and a reason, because it becomes part of the agreement. At Alameda, the "reason" column on the line about order said: "the order within the same day has no meaning". Rosa, from customer service, disagreed. Many people check from top to bottom with a notebook in their hand. The order was restored.

## Month 5: what a zero is worth
No differences in a thousand comparisons and none in six million are two different pieces of news. The sum comes from a question: what error rate $p$ would still have a 5% chance of not showing up in $n$ draws? It is the one that solves $(1-p)^n = 0.05$.

```python rodar
ENQUIRIES = 6_000_000


def ceiling(n):
    return 1 - 0.05 ** (1 / n)


print("  compared   error ceiling   errors a day")
for n in (1_000, 60_000, 1_500_000, 6_000_000):
    errors = ceiling(n) * ENQUIRIES
    print(f"{n:10}   1 in {1 / ceiling(n):8.0f}   {errors:12.0f}")

print("\nshadow days until 3,000 cases of each type")
for kind, one_in in (
    ("ordinary account", 1),
    ("joint account", 40),
    ("account with a block", 20_000),
    ("change of holder", 100_000),
):
    print(f"{kind:20} {3_000 / (ENQUIRIES / one_in):8.1f}")
```

The first table shows why the shadow comes before the 1%. In the shadow, every enquiry is compared, and one day of zeros limits the errors to three a day. At 1%, it would be 300.

The second table is the more useful one. Cases do not come in equal amounts. A day in the shadow gives certainty about the ordinary account and almost none about the change of holder, which would take 50 days to gather three thousand examples. The team chose not to wait: it built a collection of these rare cases and ran it through both systems at night. **Errors tend to live where the sample is small.**

The sum assumes cases drawn at random and independent. A defect that appears only on the last day of the month is neither of those things. That is why the shadow went through two month-ends before anyone spoke of 1%.

The climb to 1% started with people who work at the bank. It is a good start, because they know how to describe a defect, and a poor portrait. They all get their salary on the same day, from the same payer. Hardly any have a joint account with their parents, a shop account or a court block. Almost all use a new telephone. That week's zero said little about the town. So the stage had two halves: two weeks of employees, to hear accounts, and two of people drawn from every band of account, to measure. How to choose the group is the subject of [aula:coorte].

## Month 6: the morning of the 130 seconds, from the inside
Moacir explained that the queue grows on payday. His sum can be redone. The capture applies 3,000 movements per second. On a calm day, 1,200 arrive. On the 5th, 4,000 arrived per second, for six and a half minutes.

```python rodar
CAPTURE, CALM, PEAK = 3000, 1200, 4000


def simulate(capture):
    queue, worst, above = 0, 0, 0
    for second in range(1200):
        arrives = PEAK if 60 <= second < 450 else CALM
        queue = max(0, queue + arrives - capture)
        delay = queue / capture
        worst = max(worst, delay)
        above += delay > 5
    return worst, above


print("capture per second   worst delay   time above 5 s")
for capture in (3000, 3500, 3900, 3950, 4500):
    worst, above = simulate(capture)
    far = f"{above / 60:.1f} minutes"
    print(f"{capture:18}   {worst:9.1f} s   {far:>14}")
```

```svg alt="Chart of the delay. It stays at zero, climbs in a straight line from 1 to 7.5 minutes up to 130 seconds while salaries land, and falls until about 11 minutes. A dashed line marks the limit of 5" legenda="Yellow band: more arrives than the capture applies. The delay stops climbing only when it ends, and still takes minutes to come down."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="22" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Delay of the copy, in seconds</text><path d="M46 40V196H390" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="77" y="40" width="203" height="156" fill="#facc15" fill-opacity=".12"/><text x="150.0" y="58" font-size="15" text-anchor="middle" fill="#facc15">salaries land</text><path d="M46.0 196.0H77L280 46.5L389 192.6" stroke="#fb8b8b" stroke-width="3.5" fill="none"/><path d="M46 190.2H390" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="38" y="51.5" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">130</text><text x="38" y="188.25" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">5</text><text x="77.2" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">1 min</text><text x="280.0" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">7.5</text><text x="384.0" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">11</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">minutes since measuring began</text></svg>
```

The 130 of the first pass comes from there: $390 \times (4000-3000)/3000$. And the table says something that surprised Caio. Raising the capture by 17%, to 3,500, still leaves almost a minute of delay. Only near 3,950 is the 5-second limit respected. **The 5-second tolerance hardly helps:** for a long peak, the capture needs the size of the peak, not of the average. "Line by line" shows the general rule.

The peak lasted six and a half minutes. The delay stayed above the limit for almost ten. Anyone who looked at the traffic at ten past nine saw everything normal and concluded that the problem was over.

## Month 7: how many people see the old data
The 5-second limit seemed too strict to finance. How much do you lose with 30? The answer depends on when people check. Suppose 30% of enquiries come right after a movement by the same person, and that the gap between the movement and the enquiry averages ten minutes.

```python rodar
from math import exp

ON_NEW = 1_500_000
RIGHT_AFTER, MEAN = 0.30, 600

print("delay   enquiries missing the recent movement")
for delay in (5, 30, 130, 600):
    chance = 1 - exp(-delay / MEAN)
    stale = ON_NEW * RIGHT_AFTER * chance
    print(f"{delay:3} s   {stale:12.0f}")
```

With 5 seconds of delay all day long, about 3,700 enquiries do not show what the person has done a moment ago. With 30, it is 22 thousand. With 130, close to 88 thousand. It is a portrait of the worst case, since the delay does not last all day. The shape teaches: at the start of the curve, each second weighs the same, and **there is no number below which nobody notices**. The limit is a choice about how many Rosas will answer the telephone.

The capture was reinforced to 4,500 in month 7, and the following 5th went by with a maximum delay of 2 seconds. The move to 100% came in month 8.

## Month 10: the request to switch off, and the window
Traffic had been on the new system for two months. The team looked at 7 days and saw nobody. The program repeats the search with different windows, counting the days since each reader's last use.

```python rodar
last_use = {
    "month-end close": 12,
    "complaints desk": 40,
    "app": 61,
    "half-yearly report": 97,
    "yearly statement": 242,
    "disaster rehearsal": 324,
}
already_moved = {"app"}

for window in (7, 35, 100, 400):
    seen = [name for name, days in last_use.items() if days <= window and name not in already_moved]
    print(f"{window:3} days: {len(seen)}", ", ".join(seen))
```

```svg alt="Six dots on a timeline: month-end 12 days ago, complaints desk 40, app 61, half-yearly 97, yearly statement 242 and disaster rehearsal 324. Below, bars of 7, 35 and 100 days" legenda="Each bar shows how far back a window can see. Not even the 100-day one reaches the two pink dots on the left."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="22" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Days before the request to switch off</text><circle cx="377" cy="54" r="7" fill="#6aaeff"/><text x="362.84" y="59" font-size="15" text-anchor="end" fill="#e6edf3">month-end, 12</text><circle cx="351" cy="80" r="7" fill="#6aaeff"/><text x="336.8" y="85" font-size="15" text-anchor="end" fill="#e6edf3">complaints, 40</text><circle cx="331" cy="106" r="7" fill="#6aaeff"/><text x="317.27" y="111" font-size="15" text-anchor="end" fill="#e6edf3">app, 61</text><circle cx="298" cy="132" r="7" fill="#6aaeff"/><text x="283.78999999999996" y="137" font-size="15" text-anchor="end" fill="#e6edf3">half-yearly, 97</text><circle cx="163" cy="158" r="7" fill="#f472b6"/><text x="176.94" y="163" font-size="15" text-anchor="start" fill="#e6edf3">yearly statement, 242</text><circle cx="87" cy="184" r="7" fill="#f472b6"/><text x="100.68" y="189" font-size="15" text-anchor="start" fill="#e6edf3">disaster rehearsal, 324</text><path d="M388 216H381" stroke="#fb8b8b" stroke-width="6"/><text x="373.49" y="221" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">7-day window</text><path d="M388 238H355" stroke="#facc15" stroke-width="6"/><text x="347.45" y="243" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">35-day window</text><path d="M388 260H295" stroke="#34d399" stroke-width="6"/><text x="287.0" y="265" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">100-day window</text></svg>
```

With 35 days, the repair in the first pass, the month-end close appears. It is a great step forward, and it leaves four readers in the dark. Not even a 100-day window reaches two of them. The rule "longer than the longest cycle you know of" still holds. The point is the **know**: it was Lurdes, not the log, who warned about February.

## Months 11 to 15: the end in five afternoons
**Month 11.** On an announced date, the old system was down for an hour, on a Tuesday. Nobody rang. The following week, for a day. The complaints desk rang at 10:20: their query had been copied into a second spreadsheet, which nobody had listed.

**Month 12.** A whole week down, across the month-end. Silence. The month-end close already read from the new system.

**Month 13.** February was still missing. Waiting would cost another month of two systems, and an error would show up only on the eve of the deadline. The team did something else: it produced **the previous year's** yearly statement on the new system and compared it with what had been delivered to people. They found one difference. The old system added up overdraft interest by the day it was debited. The new one, by the day it accrued. Lurdes took the question to the responsible area before any deadline was running.

**Month 14.** The yearly statement came out of the new system, on 20 February, with the old one stopped and still whole. The records that must last ten years went to an archive, with an index, an owner and a reading test done by someone from outside the project.

**Month 15.** Moacir deleted the programs of the old statement system, revoked the access rights and ended the contract. Rosa sent the group a photo of the last screen. Caio wrote the missing line in the diary: *finished.*

## The whole diary, in one table
| Month | Stage | What was proved | What was not yet known |
|---|---|---|---|
| 1 and 2 | Inventory | Eleven readers, by name | Whether there was a twelfth |
| 3 and 4 | Shadow | The sums right, over two month-ends | Whether people would understand the screen |
| 5 | 1% | The screen works for real people | The busy day |
| 6 | 25%, stopped | The capture cannot take the 5th | How much to reinforce |
| 7 | 25%, again | A payday within the limit | The whole volume |
| 8 to 10 | 100% | The whole volume | Who still read the old system by another way |
| 11 and 12 | Pauses | The twelfth reader: the second spreadsheet | February |
| 13 and 14 | Rehearsal and yearly statement | The rarest reader, a year ahead | Whether the archive would serve a stranger |
| 15 | End | Everything the definition asks for | What nobody thought of asking |

The last column is the one that keeps the team honest. Each stage answers one question and leaves another open, and the next one starts only when someone can write down what is still unknown. The last row does not get resolved. It is the reason for the 30 days with the machine stopped and whole.

# linhas
## The agreement on equality, written before the first test
The first line of the diary says "no different answers". Different in what? Without a definition, each difference becomes an argument, and whoever is in the greatest hurry wins. At Alameda, the agreement fitted on one sheet.

| Field | What counts as equal | What is not forgiven | Who decides |
|---|---|---|---|
| Amount of each movement | Equal to the penny | Nothing | Accounting |
| Balance shown | Equal, at the same reference moment | A balance with no time on it | Accounting |
| Number of movements | Equal | A line missing or repeated | Accounting |
| Order within the same day | The old system's | Moving from one day to another | Customer service |
| Text of the fee | The name of the service, in full | Losing the word that says it is a charge | Regulatory affairs |
| Who received the payment | Full name | An abbreviation that does not identify | Regulatory affairs |
| Other texts | May improve, with a published list | Changing without telling Open Finance | Product |
| Time of the movement | Same time in Brasília | A day swapped near midnight | Technology |

Notice the last column. Technology decides one line in eight. When it writes the agreement alone, the other seven come out with the opinion of whoever is programming. The trimmed fee was born that way: a careful person thought the word was redundant.

The midnight clause avoided a common defect. A movement at 23:58 in Brasília has another date on the universal clock. If the new system records in universal time and shows the day without converting it, the person pays on the 30th and reads the 1st. The amount is right, the total is right, and the month's statement is wrong.

## Three causes for a difference, and only one is a defect in the new system
The team at GitHub published a tool that runs the old and the new code side by side and records the mismatches. Their experience has a sentence every migration discovers for itself: usually the defect is in the new code, **sometimes it is in the old one, or in the data** [@toth2016]. They also wrote down why tests are not enough: production data has defects, people get used to what they see, and that becomes what is expected.

At Alameda, the differences fell into three boxes:

- **A defect in the new system.** Most of them. Repair and repeat.
- **A defect in the old system.** Since 2011, the old system had shown twice any refund made on the same day as the purchase. Nobody complained, because the balance was right.
- **A rule nobody wrote down.** The old system hid movements of one penny. It looked like a defect. It was an agreement from 2009, so as not to frighten people with test deposits.

The second box opens a real dilemma. Copying the defect keeps the equality and carries the error for ten more years. Correcting it breaks the comparison and changes, without notice, what a person sees. Cartwright, Horn and Lewis call the promise of "everything the same as the old one" a trap: the effort is greater than people imagine, and you end up rebuilding shortcuts that existed only because of limits long gone [@cartwright2021b].

The team's way out was to separate the two in time. **First the same, then better.** The double refund was copied, with a record number and a date. Two months after the 100%, it was corrected, with a notice on the screen. The comparison never had to live with a correction, and the correction never hid behind the migration. The price is writing a known defect on purpose. Anyone who does not accept that price has an honest alternative: correct it **in the old system** first, and compare afterwards.

## How much of the past to load
Capture brings what changes from today on. The statement also needs what has already happened. How much? The team's first answer was "90 days, which is what the app shows". Three readers on the list knocked it down.

- **Sharing** through Open Finance requires at least twelve months [@conjunta1, art. 5, § 5].
- The **yearly statement** in February needs the whole of the previous year. In February, that means up to fourteen months back.
- The **rehearsal** with the previous year, which was not even in the plan yet, needs one more year.

It ended up as 26 months in the new system, and the rest in the archive. The number came from the readers, not from the size of the disk. The load itself has its own difficulties, such as not letting an old row pass over a new one while the database goes on being written to. [aula:migrarbanco] deals with them.

One trap deserves a mention: the past was recorded by **earlier versions** of the old system. In 2024, the package fee had another code. Today's answers matched, and the 2024 statement came out without a name. The shadow did not see it, because hardly anyone looks up 2024 on an ordinary day. It was the collection of rare cases that found it.

## How many fields to load
The statement capture was already reading four registers in the old system. Together they have 310 fields. The statement uses 27. Dora, a data analyst, made a request that seemed to save everybody work: "Since the capture is open, bring everything. We will see later what is useful".

Her request has a history. The last time she needed a new field, Dora waited five weeks. Asking for everything at once is the sensible answer of someone who has learnt that each request joins a queue. Moacir, who runs the capture, liked it too: setting it to "all" takes a minute. Rosa, from customer service, recalled that two of those fields hold the reason for an account being blocked, typed by whoever took the call. Iara had to recommend, and managed none of the three.

| Path | What you gain | What you pay |
|---|---|---|
| Take all 310 | No new requests for a good while | 283 fields with no reader, which somebody has to describe, protect and delete on time |
| Take everything except what is sensitive | Almost the same comfort | Somebody has to find every sensitive field today, and guess tomorrow's |
| Take, **by name**, those that answer an approved question | The rest does not come in, even by accident | Each new field is a request, and free exploration ends |

Brazilian law helps with the choice. The principle of necessity limits processing to the minimum the purpose requires, with data that is relevant, proportionate and not excessive [@lgpd, art. 6, III]. "We will see later" is not a purpose.

There is also a reason to distrust the wish to take everything, and it applies to whoever designs as much as to Dora. Jiwoong Shin and Dan Ariely ran four experiments with a game of doors. When an option threatened to disappear, people spent effort and money to keep it, even when it seemed of little interest, and went on spending after being told about the results. The last experiment suggests that aversion to loss weighs more than a taste for flexibility [@shin2004]. We read the abstract. It was a computer game, and the bridge to the fields of a register is ours.

The argument has a limit, and it was Dora who found it: **"what is not captured today does not come back"**. A field that the old system keeps without history, such as the current status of the fee package, changes and wipes out what was there before. Refusing that field now means losing its past. Iara sorted the requests by that question, and not by taste. There were three fields without history and with a likely use. All three went in, with a written purpose and a date to leave if nobody used them.

The final choice was 30 fields: the statement's 27 and Dora's three. And it came with a commitment, because a short list is only fair when the way to lengthen it works. A request for a field gets an answer in **five working days**. If it takes longer, it goes on to the agenda of the director of data, and not into a second message. In three months, nine requests arrived. Six went in, two already existed under another name, and one waited for the department to say what it was for.

One group stayed out for a different reason. Dora wanted the fee revenue fields, and two systems held different values. Nobody had decided which of them counts. Loading both would suggest that this was a data matter. A missing definition is settled with whoever answers for the number, and that is in [aula:conflitonumero].

::: exercicio Dora asks for one more
Dora writes: "I need the occupation field, for a future study of profiles". Answer in up to five lines.
:::

::: solucao
"Dora, I can bring it in five working days if you tell me two things: which question the study answers and who will use the answer. If the study is still being designed, I suggest waiting, because occupation has a history in the old system and nothing is lost meanwhile. If you like, I will set up a talk to see whether a broader band would already answer it. It is recorded as an open request, with your name and today's date."

**Criteria.** Does it say what is missing for a yes, instead of refusing? Does it check whether waiting causes a loss? Does it offer a version with less detail? Does it record the request and give a date? Anyone who answered "data protection law does not allow it" used the law as a closed door, and got it wrong: it asks for purpose and proportion, and does not forbid the field.
:::

One step up, a principal measures the queue: if the five-day limit is missed every week, the rule becomes a toll, and people go back to asking for everything. A director asks the opposite of the usual question. Instead of "what data do we have?", "what data did we stop keeping this year?".

## The capture needs to be almost the size of the peak
The program for month 6 showed one case. The rule holds for any constant peak.

::: teorema How much the capture needs to apply
For a time $T$, $a$ movements arrive per second, and the capture applies $c$ per second, with $c < a$ and an empty queue at the start. The worst delay is $T(a-c)/c$. For it not to exceed $L$, it is necessary and sufficient that

$$ c \;\ge\; a\,\frac{T}{T+L}. $$
:::

::: demonstracao
The queue grows by $a-c$ per second and reaches its maximum at the end of the peak: $T(a-c)$ movements. The last to come in waits for all those ahead, applied at $c$ per second. Its delay is $T(a-c)/c$, and those that arrived earlier wait less. Requiring $T(a-c)/c \le L$ gives $Ta - Tc \le Lc$, that is, $Ta \le c\,(T+L)$. ∎
:::

With $T = 390$ seconds and $L = 5$, the fraction is $390/395 = 98.7\%$. The capture has to apply 3,949 of the 4,000. If the peak lasted ten seconds, the fraction would be $10/15$, and two thirds would be enough. **Tolerance helps in a short peak and vanishes in a long one.** A payroll is a long peak.

Three things are left out of the sum. Real arrivals are not constant, and what rules is the worst stretch. The queue may not be empty when the peak starts. And a capture that splits its work into several queues may have one of them full while the others are empty, if all the salaries come from the same company. The documentation of AWS's capture service warns that there is no promise of a maximum delay, and that it can reach minutes or more [@awsdms]. The 5-second limit is therefore a promise **by the bank**, resting on a piece that promises nothing. Someone has to measure it and have a plan for when it fails.

## "How old" has two rulers
Delay in seconds looks like the natural measure. Peter Bailis and colleagues, studying databases with copies, separated two questions. How long after the write does a read see it? And how many **versions** behind may it be [@bailis2012, p. 777]?

For statements, the second ruler is the one people feel. Someone who has not moved money since yesterday reads a perfect statement from a copy that is an hour behind. Someone who has this minute paid the rent is **one movement** behind with five seconds. Hence a finer rule than the global limit: the screen needs the old system only when **that account** has a movement the copy has not received yet.

Can you know that? Yes, if the write returns a sequence number, and the read says which number the copy has reached. The mechanics, with the guarantees and the proofs, are in [aula:lerescrita]. At Alameda it came in during month 7, only for people who had paid something in that session. The return to the old system, which used to carry 100% of payday enquiries, came to carry only the few that needed it.

## The p95 leaves five per cent out, and they have names
The new system's time was excellent: 95% of enquiries within 395 milliseconds. And the other 5%? That is 75 thousand enquiries a day with a quarter of the traffic. The right question is whether they are scattered or concentrated.

They were concentrated. An ordinary person has thirty movements a month. The bakery on the corner has four thousand. Its enquiry took six seconds on the new system and two on the old one, which had an index made for that fifteen years ago. The overall p95 did not move, because bakeries are fewer than 5% of enquiries. **A single measure per journey lets a whole group get worse in silence.**

The agreement gained a line: the p95 holds **for each band of account size**, and none may end up worse than it was. The same care serves the delay, the differences and the complaints. The sum of joining groups and losing what happens inside them comes back in several lessons of this course. Here it would cost the trust of people who use the statement to close the till at ten at night.

## An automatic return that does not keep going back and forth
The rule in the first agreement was: past 5 seconds, the facade returns to the old system. Delay, in real life, trembles. The team tested the rule with half an hour of measurements from an ordinary day.

```python rodar
readings = [3, 6, 4, 6, 4, 7, 9, 6, 4, 6, 3, 4, 2, 1, 1, 1, 1, 2]


def one_rule(delays, limit=5):
    side, switches = "new", 0
    for delay in delays:
        right = "old" if delay > limit else "new"
        switches += right != side
        side = right
    return switches


def two_rules(delays, leave=5, back=2, calm=3):
    side, switches, good = "new", 0, 0
    for delay in delays:
        good = good + 1 if delay <= back else 0
        if side == "new" and delay > leave:
            side, switches = "old", switches + 1
        elif side == "old" and good >= calm:
            side, switches = "new", switches + 1
    return switches


print("a single limit:        ", one_rule(readings), "switches")
print("leave at 5, back at 2: ", two_rules(readings), "switches")
```

With a single limit, the route switches eight times. For a person with the screen open, the payment appears, vanishes and reappears. That is worse than a statement with a constant delay, because it looks as if the bank had lost and found her money. With two limits, one for leaving and a stricter one for coming back, there are two switches. The technical name is **hysteresis**, the same trick as the thermostat that does not turn on and off at each tenth of a degree.

The other end still has to be checked. The automatic return sends people to the old system on the worst day of the month. In June, the old system was still big enough for that. In October, after two months without load, nobody knew. Every month, the team sent 10% of enquiries to the old system for ten minutes, on purpose. On the day that rehearsal stopped, the way back ceased to exist, and that was written in the diary with a date. It is the question of [aula:corte].

## The time on the screen is a small promise that gets kept
Rosa asked for the screen to show the time of the last update. The request looks like decoration. It is the only line in the project that speaks to people who do not know a project exists.

The text went through three versions:

1. "Data updated at 9:12." Correct. Rosa asked: *and the payment I made at 9:13?*
2. "Movements made after 9:12 may not appear." Better. It states the consequence.
3. "Paid a moment ago and it isn't here? It may take a few minutes to show up. **Do not pay again.** See the receipt." This was the one that stayed, and it appears only when the delay goes past the limit.

The third exists because of one person: the lady who paid the rent twice. The first two inform. The third avoids the harm. The receipt comes from the system that recorded the payment, not from the copy. If it came from the copy, it would make the same empty promise.

The Open Finance manual also treats the time as data: the shared balance carries the date and time of its last capture [@bcb759]. It makes sense for the customer to receive the same care as another institution.

## The shadow is a processing of personal data too
Sending a copy of each enquiry to the new system looks like an engineering detail. It is the statements of everyone at the bank in one more place, with one more team looking at differences. Whoever analyses the spreadsheet of mismatches sees someone's rent, chemist and salary.

Alameda took four precautions. The comparison runs **inside** the protected environment, and the spreadsheet receives the type of difference and a case number, with no name and no amount. Anyone who needs to open the case asks for access, and the access is recorded. The answers kept for comparison disappear after seven days. And the new environment received the same controls as the old one **before** the first copy, not after the 100%.

The sector's security rule asks for end-to-end audit trails of processing, with no exception for an environment under test in the passage we read [@cmn4893, art. 3, § 7]. The question for the responsible area is direct: *is the shadow on the bank's list of data processing activities?*

## The money for the end, set aside at the start
Whoever designs a nuclear plant has to think about the day it will be dismantled, to the point of allocating funds for it. Hyrum Wright uses this example to say that software is hardly ever thought of in that way: the culture rewards launching, and the end is left without an owner [@wright2020].

At Alameda, the reserve was modest and changed the outcome. The budget approved in month 1 had a line called "after the 100%": two people for five months and the ten-year archive. It could not be used for anything else. In month 9, with the party over, two new projects asked for Moacir and Caio. The line held on to them.

Without the reserve, the sum is familiar. People leave on the day traffic reaches 100%, the old system stays with whoever has time, and each month costs 240 thousand. **A migration that has money only up to the 100% was planned not to finish.**

## Who says "stop", and with what information
A limit with no owner is a suggestion. On the morning of the 130 seconds, Caio withdrew his own request, and that was luck: he was big enough to do it. The diary came to say who decides each step.

| Passage | Who authorises | Who can stop alone | Proof required |
|---|---|---|---|
| Shadow to 1% | Iara | Anyone on the team | Two month-ends with no open difference |
| 1% to 25% | Iara and Rosa | Rosa, Moacir or whoever is on call | Delay, time and differences by band of account |
| 25% to 100% | The director of channels | The same | A whole payday within the limit |
| 100% to pauses | The director of channels, with regulatory affairs and audit | Any area on the list | Every reader with a name and a destination |
| Delete | The same, in writing | Audit | Archive tested and 30 days of stopped machine |

The third column is the one that gives the others their strength. **Stopping has to be lighter than moving forward.** Moving forward takes a meeting. Stopping takes a message, and the explanation comes later. Rosa used that right once, in month 7, because of eight similar calls. It was a fault in the receipt, unrelated to statements. Nobody held it against her, and the next time she spoke up early again.

## Keeping ten years without keeping the system running
"We have to keep the old one because of the law" was the sentence most repeated in month 10. It mixes keeping the **record** with keeping the **system**. The circular requires information to be kept for at least ten years [@bcb3978, art. 67]. It does not require it to live on the 1998 machine.

The archive that replaced the old system has five properties, and each one answers a request someone will make:
- **Readable without the old program.** An open format, with the meaning of each field beside it.
- **Findable.** An index by account and by date. Ten years on tape without an index are ten lost years.
- **Complete and proved.** Count and total per month, checked while the old system is still running.
- **Watched.** Each enquiry is recorded, with a name and a reason. These are the statements of millions of people.
- **With an end.** The deadline runs out, and so does the data. Keeping it for ever is not prudence: it is a risk with no owner.

The acceptance test was done by someone from audit, outside the project. The request: "the March 2019 statement for such an account, with the fees". She took eleven minutes, without ringing anyone. If she had needed to ring Moacir, the archive would depend on Moacir, and month 15 would not have started.

# quebre
The first pass broke the journey with a short window. These are the other failures, in the order in which the calendar brings them. Those at Banco Alameda are invented. Those from outside have a source.

## The comparator that waited, and so did not see
Why did the comparison in month 6 give zero differences with a delay of 130 seconds? Because it was polite. Before comparing, it waited for the copy to catch up with the old system. That was a good idea in the shadow: without the wait, every delay would show up as a wrong sum, and the team would lose weeks.

But the wait erases from the result the question that mattered most to users. The comparator answered: *when the data arrives, is the sum right?* The lady with the rent asked: *now, is my payment there?* They are two measures, and each one needs its own number on the dashboard.

The lesson holds for any test in parallel. **Write beside each measure what it was built not to see.** In Alameda's diary, the line became: "differences: zero, not counting delay, improved wording and movements of one penny". The sentence turned out ugly and true.

## The zero that belonged to the meter
In month 9, the dashboard of old-system use showed zero for Open Finance. They celebrated for a day. The service had changed its credential, and the log counted by the old one. The use was still there, under another name.

Zero is the value of a measure that works and of one that has broken. To tell them apart, you need a signal that **should** appear. Moacir created a pretend reader: a program that queries the old system every day at 4 am, with a known name. If it vanishes from the dashboard, it is the dashboard that broke. On the day the old system is switched off, it will be the last to complain.

Meta uses another protection against its own meter. Besides graphs and logs, the tool looks for the component's **name** as plain text, across all the code, because there are calls assembled from pieces of text that no analysis recognises [@meta2023b]. It is a crude search, and its crudeness is its virtue.

## The last function was the one nobody saw
At a European airport, studied by Stefan Strobl in his doctorate, the replacement of the central flight system reached the point where the new one was already in charge. What still held the old one in place? Not the flights. It was what came **after** them: the extraction for accounting and the extraction for statistics [@strobl2019, p. 59].

The pattern repeats in Cartwright's middleware, with the board's reports, and at Alameda, with the yearly statement. The function left over has three marks: it runs from time to time, it reads straight from the database and it belongs to an area that was not at the opening meeting. A cheap routine follows. In month 1, invite those who **receive** figures, not only those who work the screens. Ask accounting, regulatory affairs, audit and the complaints desk: *what paper or file do you get from here, and who would complain if it did not arrive?*

Strobl also records that the airport project made an extensive analysis of the old system's usage logs to find hidden functions, and visited the people who worked with it [@strobl2019, p. 101]. The author counts these choices among the success factors, in a study of four cases, with no comparison group.

## The yearly statement that could not wait
Suppose nobody had spoken to Lurdes. The old system is switched off in November. In January, the year closes. In the second week of February, Lurdes starts the program, and there is no database to read. Two weeks are left until 28 February, with an obligation that names the date [@cmn3919, art. 19].

The ways out at that point are all bad: switch a dismantled machine back on, rebuild the rule from memory or put the statement together by spreadsheet. None has been tested, and the deadline does not move.

The team discussed three paths in month 10, with time in hand:

| Path | Cost | Risk left over |
|---|---|---|
| Wait for February with the old system on | Four months at 240 thousand: 960 thousand | The difference shows up only in February, with the deadline running |
| Switch off and redo if needed | Almost nothing now | Finding out at the worst time |
| Produce **last** year's statement on the new system and compare it with what was delivered | Three weeks of two people | A rule that changed this year is not tested |

They chose the third, with one addition: before comparing, Lurdes listed what had changed in the rule since then. That is how the interest criterion appeared in January, and not on 25 February.

The idea serves anything rare. **A yearly event does not have to be waited for: it can be repeated with last year.** Anyone with twelve months of history has twelve month-ends to rehearse.

## Who was left without a statement
The dashboard said that use of the cash machine fell by 9% in month 8. Caio read it as progress: people were moving to the app. Rosa asked to listen to the calls.

A master's study in Maranhão, in the north-east of Brazil, observed 12 older people, customers of the same bank, using self-service machines. All of them withdrew money and checked their balance. **Eight of the twelve** got their statement there. Half used the machine with someone's help [@castro2017, p. 85 and 86]. It is a small group, from one city, and does not measure the country. It shows **how** statements are used by people who are not on the app's dashboard.

The new screen on the cash machine had joined "balance" and "statement" in a single button, "My account". For whoever designed it, that was one screen fewer. For whoever had learnt the way by heart, or had received it by heart from a daughter, the statement had vanished. That was the 9% fall.

The repair was to bring the word back. The lesson about measuring is broader: in a migration, **falling use of a channel is ambiguous**. It may be people who changed their route or people who can no longer manage. You can tell only by following the same person: did those who stopped getting statements at the machine start checking somewhere else? At Alameda, a third did not.

The same study heard the reasons. Among people with fewer years of school, there was distrust of the machine: they did not believe the money would reach the other person, because they **did not see the delivery**. Among those with higher education, the fear was of being robbed [@castro2017, p. 92]. For someone who does not see the delivery, the paper statement is the delivery. Taking it out of the way, even for a month, takes the proof away.

The text has far-reaching consequences too. Flavia Carvalho asked 1,019 people what debit and credit are. Among the 480 with no training in accounting, there was strong agreement with the idea that debit is a debt and credit is a right. The author sees in this the influence of the law **and of the bank statement** [@carvalho2012]. We read the abstract. For whoever writes the labels on a statement, it is a warning: this sheet teaches millions of people what the words mean.

## The notice nobody obeys
In month 8, the team put on the old system the message "being retired, please use the new one". Two months later, the telephone service was still there.

Google's engineering book separates two types of retirement. The **advisory** one gives notice, has no deadline and hopes that people leave. The **compulsory** one has a deadline, a team and power. The reported experience is that the notice slightly reduces new uses and rarely makes anyone migrate [@wright2020]. The reason is cost: whoever changes their own work to leave the old system pays today, and the benefit belongs to another area.

The same chapter suggests two things that Alameda did. The team that wants to switch off **does the migration for the others**, because it learns on the first and repeats on the rest. And the old system goes down in announced pauses, longer each time, so that unknown dependencies appear while there is a way back [@wright2020]. The one-day pause found the complaints desk's spreadsheet. No log would have found it, because it read an exported file.

This technique has an ethical limit. The pause causes harm on purpose, and the harm should fall on those who can ring and be helped at once: internal areas, given notice, in working hours. Never on the customer at the cash machine.

## The old system that stayed "to be on the safe side"
In month 12, finance asked why not leave the machine switched off in a corner, "in case we need it". Switched off, it costs almost nothing.

It costs in four places. The licence contract goes on. The data of millions of people sits on a machine with no security fixes and nobody watching. The memory of how to switch it back on is lost within weeks, and the option of going back becomes fiction. And, while it exists, each doubt will be answered with "we'll switch it back on", which postpones a well-made archive. The full cost of that wait is in [aula:dualrun].

Iara's answer was a deadline: 30 days switched off and intact, after the archive passed the audit test. Thirty days because that was one month-end cycle. After that, delete.

## What the outside cases allow us to say
We looked for complete accounts of a statement migration, with the switch-off, told by someone who was not selling it. We did not find any in this search. What exists is similar and partial.

- **Stripe, 2017.** A migration of hundreds of millions of objects with the service running, in four steps, the last being to remove the old model [@stripe2017]. It is the company's own account, about data it controls entirely.
- **Green Button, 2020.** A case study of the strangler fig in a system named Green Button, published at a conference [@li2020]. We did not open the text, so it comes in only as a lead for reading.
- **Airport, 2019.** The switch-off that depended on accounting and statistics, in a thesis [@strobl2019].
- **Meta, 2023.** The removal of a whole product, told by the company, with the right order for deleting: first whoever uses, then what is used [@meta2023a].

None of them measures how long the switch-off took compared with the plan, nor how many readers appeared after the cut. The proportions in this text (half of the time after the 100%, five readers outside the facade) belong to an invented case. Use them as questions for your own.

## When not to follow this route
- **The old system will die along with the rest.** If the whole current account leaves within six months, a project for statements alone creates a copy that will be born and die in that period.
- **The bottleneck is the screen, not the system.** If the old system answers well and it is the wording that confuses, change the wording.
- **Nobody can look after the capture.** The whole design rests on it. With nobody on call for it, reading from the old system with a load limit is more honest.
- **The bank is small.** With 20 thousand accounts, a switch over a weekend, with a rehearsal and a way back, may cost less than fifteen months of care. [aula:bigbang] discusses that limit.

# agora
## The route, from the first day to the last
1. **Extend the retention of the access log to more than a year.** Do this before any design.
2. **List who reads, by three paths:** job schedule, access log and conversation. Ask those who receive paper, not only those who open screens.
3. **Write the agreement on equality**, field by field, with whoever decides each one.
4. **Decide how much of the past to load** by the reader who looks furthest back.
5. **Compare in the shadow for a complete cycle**, with a separate collection of rare cases.
6. **Climb in stages tied to conditions.** One of them has to be your worst day of the month.
7. **Change the route of each reader that goes around.** The project team makes the change for them.
8. **Rehearse with last year** everything that happens once a year.
9. **Pause the old system with notice:** an hour, a day, a week.
10. **Prove the archive with someone from outside.** Then delete, revoke, end the contract and write down the date.

Steps 7 to 10 are the ones that tend to be left without people. Reserve them in month 1, with their names in the plan.

## The sheet for each reader
One line per reader, filled in by whoever uses it. This is the one for the yearly statement.

| Question | Answer |
|---|---|
| Who is it? | Yearly statement of fees and interest |
| Who answers for it? | Lurdes; in her absence, Davi |
| How often? | Once a year, second week of February |
| How does it read today? | Straight from the movements table |
| What happens if it is missing? | The bank misses a regulatory deadline, on 28 February |
| Where does it go? | An enquiry on the new system, with 26 months |
| How was it proved? | Last year redone and compared, in January |
| When did it stop reading the old system? | 20 January, with a record |

The fifth line is the one that changes priorities. "Someone goes without a chart" and "the bank breaks a date" cannot have the same colour on the spreadsheet.

## The pause notice, ready to adapt
The pause teaches only if those who depend on the system know whom to ring. This is the text Alameda sent to the internal areas before the one-day pause.

"On 14 November, from 8:00 to 18:00, the old statement system will be down **on purpose**. We want to find out who still depends on it before we switch it off for good, in December. Customers will not be affected: the app, the website and the cash machines already use the new system. If your work stops, ring Moacir, on extension 4410. He will switch it back on within ten minutes and arrange the change with you. Ringing is helping: there is no silly complaint."

Five parts make the text work: the day and time, the intention, who will **not** be affected, a name with a telephone number and a time for the return that has already been measured. The last sentence counts too. An area that feels guilty for still using the old system does not ring. It finds a way round, and the way round shows up in February.

## A conversation about the last month
Finance asks to shorten it. "All the traffic has been on the new system for three months. Why am I still paying 240 thousand?"

Iara does not defend the process. She shows the list: eleven names, nine crossed out. "Two are missing. One is the complaints desk, which moves on Friday. The other is February. I can switch it off today. If I do, in February someone here will sign that we did not deliver the yearly statement. Or I can rehearse with last year in three weeks and switch off with that proved."

The finance director asks how much the three weeks cost. It is less than one month of the old system. She chooses the rehearsal and asks for one thing in return: that the list reach her every Friday, with the names. From then on, the list moved faster. **What unblocks the end of a migration is often a short list of names in the hands of whoever pays.**

## Exercises
::: exercicio What the zero is worth
A team compared 12 thousand answers and saw no difference. The system receives 800 thousand enquiries a day. What is the approximate ceiling of wrong answers a day, with 95% confidence? How many comparisons without a difference would it take to bring the ceiling down to 10 a day?
:::
::: solucao
By the rule, the rate may be as high as $3/12{,}000 = 0.00025$. Over 800 thousand enquiries, that is 200 a day. For 10 a day, the rate has to be $10/800{,}000 = 0.0000125$, and $3/0.0000125 = 240$ thousand comparisons. That is twenty times more, because the ceiling falls in the proportion in which the sample grows. Both sums assume cases drawn at random. If all 12 thousand came from one Monday, they say nothing about payday.
:::

::: exercicio The capture on the 5th
On payday 9,000 movements arrive per second for four minutes. The delay limit is 10 seconds. How much does the capture need to apply per second? And if the bank persuaded companies to spread the payments over twenty minutes, with the same total?
:::
::: solucao
$c \ge 9{,}000 \times 240/250 = 8{,}640$ per second. Spread out, the total is $9{,}000 \times 240 = 2{,}160{,}000$ movements in 1,200 seconds, or 1,800 per second. The capture needs $1{,}800 \times 1{,}200/1{,}210 \approx 1{,}785$. The change of schedule cuts the machine to a fifth, without touching a program. It is not always possible. It is worth asking before buying.
:::

::: exercicio Migrated or not?
Apply the four conditions to each situation: (a) 100% of traffic on the new system, which reads a copy kept by capture from the old one; (b) the old system switched off, with the disks in a storeroom, without an index; (c) everything on the new system, the archive proved, and a licence for the old one that renews itself in March.
:::
::: solucao
(a) Meets the traffic condition. It does not meet the data one, because the new system depends on the old one to stay up to date. If writing is still in the old system by decision, the statement project can close **its own part** and say so in those words. (b) Meets traffic and, perhaps, data. It does not meet the obligation: a record nobody can find is at nobody's disposal. (c) The bill is missing. It is the loose end most often forgotten, and the only one that sends an invoice.
:::

::: exercicio The window that does not reach
Prove that, if a reader uses the system every $P$ days, exactly, a window of $W \ge P$ days always sees it, on any date. Then show why, for a reader that turns up at random, on average once every $P$ days, no window gives certainty.
:::
::: solucao
If the uses happen on days $t_0, t_0+P, t_0+2P, \dots$, any interval of length $P$, closed at one end, contains exactly one of them. A window with $W \ge P$ contains such an interval. So the reader appears. ∎

For a random reader, with independent arrivals at a rate of $1/P$ per day, the chance of no use in $W$ days is $e^{-W/P}$. With $W = P$, it is 37%. With $W = 3P$, it is still 5%. It never reaches zero. The complaints desk is of this type. That is why the window is completed with conversation and pauses: they do not depend on the reader having turned up by chance.
:::

::: exercicio Copy the defect?
The old system shows a purchase in instalments with the date of the bill, not of the purchase. The new one shows the date of the purchase, which is the right one. The comparison reports 4% of differences. Write three options and say which one you would defend, with the reason.
:::
::: solucao
(1) Copy the defect now, with a record and a date for correcting it later. It keeps the comparison clean. (2) Correct the old system first. The comparison stays clean and the change is visible, but someone has to touch a system that is about to die. (3) Accept the difference by a rule in the comparator. It is the quickest, and it hides any other date error within those 4%.

The strongest defence depends on who is affected. If the wrong date makes someone miss the deadline for disputing a purchase, option 2, now. If it is no more than a nuisance, option 1. Option 3 serves only if the rule is narrow: it accepts the difference **only** when the new system's date equals that of the purchase, and reports everything else.
:::

## A case with more than one defensible answer
::: exercicio Qualifying case: the Pé de Serra Cooperative's statement
The Pé de Serra Cooperative, which is fictional, has 90 thousand members. The new statement has served 100% of the app for four months. The facts on your desk:
- The access log for the old system keeps 60 days. Two readers appear in that period: the month-end close and a service account nobody recognises, with one access a week.
- Today is 10 November. The yearly fee statement comes out in February, from a program written by someone who has retired.
- The old system costs 38 thousand a month. The contract renews for twelve months if nobody gives notice by 30 November. Leaving early costs four monthly payments.
- A third of the members get their statement from the cash machine at head office. The machine already uses the new system. Complaints rose by 20% in the month of the switch and went back to normal.
- The ten-year archive exists on backup copies. Nobody has tried to read them.
- The board wants to announce the end of the project at the general meeting on 15 December.

What do you recommend doing by 30 November, by the meeting and by March? What would you say at the meeting?
:::
::: solucao
**By 30 November**, the decision that cannot wait is the contract. There are two defensible positions. *Give notice* and accept the deadline as discipline: this is responsible only if there is a way to keep the old system for a few more months, on a monthly contract or a local copy. *Let it renew and leave later* has a clear sum: until March that is four monthly payments of use, 152 thousand, plus four of penalty, another 152 thousand, against 456 thousand for the whole year. The first question to the supplier is whether a four-month extension exists. Asking costs a telephone call, and it changes the problem.

**By the meeting:** find out about the account with no owner. A short, announced pause, in working hours, settles in a day what two meetings did not. Try to read one of the backup copies. Extend the retention of the log, even if late. Redo last year's yearly statement on the new system, because the author of the program has retired and the rule may exist only there. Seeking her out, with respect and pay, is a serious option.

**By March:** the yearly statement delivered by the new system, with the old one stopped and whole. After that, the archive proved and the end.

**At the meeting:** "the new statement serves everyone; the old system will be switched off in March, after the yearly statement". It is less festive and survives February. Announcing the end in December forces someone to choose, in January, between the truth and the promise.

**Marking criteria (10 points).** Sees that 60 days do not reach February (2). Treats the contract as the decision with a deadline and does the sum (2). Has a plan for the account with no owner that is not "switch off and see" without notice (1). Recognises that a copy never read is not an archive (2). Looks at the complaint from the third who use the cash machine, and asks whether things went back to normal because people learnt or gave up (1). Proposes a true sentence for the meeting (1). Says which fact would change the recommendation (1).
:::

## A research project that fits in one term
**Question.** After traffic reaches 100% on the new system, how much time goes by until the old one is switched off, and what explains the delay?

**Method.** A multiple case study, with 8 to 12 organisations. For each one, rebuild the dates of the four conditions from documents: the traffic dashboard, the last write to the old system, the acceptance of the archive, the end of the contract. Interview one person from technology, one from finance and one area that read by going around. Count how many readers were discovered **after** the 100%, and by what means.

**Data.** Public bodies are a good start, because contracts and amendments are published.

**Threats to validity.** Those who accept the interview tend to have finished well. Memory shortens what was dull. "Switched off" changes meaning between people, which is why the four conditions are measured separately. With 12 cases, you can propose explanations and not estimate proportions.

**What would count as a surprise.** Hidden readers being rare, and the delay coming almost entirely from contracts and a lack of people. The remedy would move from technique to budget.

# lembrar
## What is firm and what is a bet

| Statement | Basis |
|---|---|
| Zero differences in $n$ cases still allow a rate of up to $3/n$ | Proved, with cases drawn at random [@eypasch1995] |
| The capture needs to be almost the size of a long peak | Proved in this lesson, for a constant peak |
| A window shorter than the cycle may miss the reader | Proved in this lesson |
| Income makes people open their account | Observed among users of one app [@olafsson2017] |
| The last to leave tends to be accounting, statistics or an obligation | Few cases [@strobl2019; @cartwright2021]; nobody has measured how often |
| A notice with no deadline moves hardly anyone | Reported experience of one company [@wright2020] |
| There is a yearly and a ten-year obligation tied to statements | Text of the rule, read on 29 December 2026 [@cmn3919; @bcb3978] |
| Half of the time comes after the 100% | Only in the invented case |

## What is still debated
::: debate The same first, or better in one go?
Those who defend copying everything say that only then does the comparison prove anything. Cartwright, Horn and Lewis answer that full equality is an expensive trap, because nobody uses part of what gets copied, and that it may be legitimate in some cases [@cartwright2021b]. Google's book points out that, if the new system were identical, nobody would have a reason to move [@wright2020].

The positions speak of different things. For **amounts** and **obligations**, equality is the cheapest proof there is. For **screens** and **routes**, it preserves the weariness of 2009. A statement has both inside it, and the agreement by field exists so as not to choose a single answer. What is missing is evidence: in this search we did not find a comparison between migrations that copied and migrations that redesigned, with the same type of system.
:::

::: debate Show the delay or hide it?
Showing the time of the update is honest, and hands the person the work of interpreting it. Hiding it gives a clean screen and a nasty surprise. There is a third way, which is to have no delay for whoever has this moment made a payment. It costs more and is not always ready. Alameda used all three in different months. Whether a sentence on the screen really prevents a double payment is a question for an experiment, and the sentence in this lesson was not tested with anyone.
:::

::: limite How far this lesson goes
Banco Alameda does not exist. Its numbers were chosen so that the sums would be visible. The rules cited hold on the date of the reading, do not exhaust what a bank has to comply with and call for a reading by those who answer for them. Payment institutions follow rules of their own. The lesson deals with a reading journey. Migrating the one that **writes** changes the size of the problem.
:::

## Open problems, and how to investigate them
**Finding readers that do not identify themselves.** *Question:* what combination of schedule, log, code search and pause finds the most readers per day of work? *Method:* plant known readers in a rehearsal environment and measure how many each technique finds. *Threat:* planted ones are better behaved than real ones.

**Measuring the old read that someone noticed.** Bailis and colleagues show how to predict the chance of a read being behind [@bailis2012]. The other half is missing: when it is behind, who notices and what do they do? *Method:* cross the delay per account with the person's next action, such as repeating the payment or ringing. *Care:* these are bank data. Only with a legal basis, without identifying anyone and with approval from those who protect that data.

**Knowing when to stop keeping.** The ten-year archive has a planned end. *Question:* do organisations really delete on time? *Data:* published retention policies, compared with what audits find.

## What would make this lesson change its mind
- A survey in which readers outside the facade are rare. The two-month inventory would look excessive.
- An experiment showing that announced pauses cause more harm than the readers they reveal.
- A change in the rules. If the yearly statement ceases to exist, February leaves the story, and the method goes on: look for the rarest reader that **is left**.

## Three questions for Monday
1. *For how many days does our access log remember?* If it is less than a year, change it today. It is the decision you cannot recover later.
2. *What is the rarest reader of our journey, and who is its Lurdes?* If the answer is "there isn't one", the right area has not been asked yet.
3. *Who signs that it is finished, and what does that person need to see?* Write the four conditions in the plan, with a name on each.

The lady with the rent never knew there was a migration. On the 5th of the following month, she paid, opened the statement and saw the payment there. That was the project.
