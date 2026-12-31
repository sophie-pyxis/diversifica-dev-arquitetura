# ideia
## The word "trace" hides four questions
When Helena says "I want to trace the 25%", each person in the room hears something different. Nádia thinks of source tables. Breno thinks of the rule. Cícero thinks of the contract that changed. All three are right, and that is why the conversation starts crooked.

| question | who usually asks | what has to be kept |
|---|---|---|
| **Where did it come from?** | whoever is looking for an error | the path of the tables back to the origin |
| **How did it look on the day?** | whoever audits or judges a decision | the rows known up to the cut-off date, and that day's rule |
| **Who weighed most?** | whoever is going to act | how much each contract moves the number |
| **Why did it change?** | whoever presents the next report | the difference between two publications, shared out by cause |

The first question has a lesson of its own, [aula:catalogo]. This one deals with the other three, which circle around **one** published number.

::: definicao Traceable indicator
A number published together with four things: the day it refers to, the day on which it was known, the version of the rule and the rows that went in. With all four, another person reaches the same number without asking anything of whoever made it.
:::

```svg alt="The number 25% at the centre, tied to four boxes: which day, known when, which rule, which rows" legenda="Cover one box with your hand and try to rebuild the 25%. It cannot be done with any of them missing."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">What travels with the number</text><circle cx="200" cy="136" r="46" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="200" y="145" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">25%</text><path d="M68 76L200 136" stroke="#6aaeff" stroke-width="2"/><path d="M332 76L200 136" stroke="#f472b6" stroke-width="2"/><path d="M68 200L200 136" stroke="#c084fc" stroke-width="2"/><path d="M332 200L200 136" stroke="#34d399" stroke-width="2"/><circle cx="200" cy="136" r="46" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="200" y="145" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">25%</text><rect x="8" y="48" width="120" height="56" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="68" y="72" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">which day</text><text x="68" y="93" font-size="15" text-anchor="middle" fill="#e6edf3">30/06</text><rect x="272" y="48" width="120" height="56" rx="9" fill="#3d2033" stroke="#f472b6" stroke-width="2"/><text x="332" y="72" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">known when</text><text x="332" y="93" font-size="15" text-anchor="middle" fill="#e6edf3">30/06</text><rect x="8" y="172" width="120" height="56" rx="9" fill="#2e2142" stroke="#c084fc" stroke-width="2"/><text x="68" y="196" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">which rule</text><text x="68" y="217" font-size="15" text-anchor="middle" fill="#e6edf3">v3</text><rect x="272" y="172" width="120" height="56" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="332" y="196" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">which rows</text><text x="332" y="217" font-size="15" text-anchor="middle" fill="#e6edf3">C1 C2 C3</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">Take one away, and nobody can rebuild it.</text></svg>
```

The definition is ours. It is more demanding than "having lineage" on one point and less so on another. It does not ask for a drawing of every system in the bank. It asks that **this** number can be rebuilt by somebody who does not like you.

## The two dates have names, and the idea has some age
Database research has separated two axes for decades. **Valid time** says when the fact holds in the world: C3 was at 100 days on 30 June. **Transaction time** says when the database found out: 5 July. A table that keeps both is called bitemporal. Christian Jensen and Richard Snodgrass, in a panorama from 1999, noted that a wide range of applications deal with information that changes over time, and that the products of the day gave little help [@jensen1999].

In Brazil, Solange de Souza defended at the University of São Paulo, in 1998, an object model in which each value carries four marks: start and end of validity, start and end of the transaction [@souza1998]. The SQL language gained temporal tables in its standard only at the end of 2011 [@kulkarni2012].

Our sheet has a reduced version, with two marks per row. The lesson [aula:ibscbs] shows the complete record in a tax case, in which the rule changes before anybody knows. Here the question is different: what does this buy for whoever **publishes** a number?

## Two clocks are missing, and one belongs to whoever decided
The two dates speak of the contract and of the database. Neither speaks of the committee. It met on 8 July, with a report printed on the 7th, made with the cut-off of the 5th. Those are two more dates, and the difference between them has caused a good deal of confusion.

| clock | for C3 | who writes it |
|---|---|---|
| when the fact held | 30 June | the Credit area |
| when the bank knew | 5 July | the database clock |
| how far the report looked | 5 July, 8 p.m. | the publication record |
| when somebody decided with it | 8 July | the minutes |

Suppose a correction comes in on the 6th. The bank already knew when the committee decided. The **committee** did not. To say "the bank knew" is true and, for judging the decision, unfair. To say "the committee did not know" is true and raises the right question: why did the report of the 7th not carry what came in on the 6th?

That is why the record goes stapled to the minutes. It is what ties the third clock to the fourth. Without that tie, two years later, somebody will have to guess which version was on the table.

## Economics stumbled over this before the banks did
Governments publish the quarter's growth, correct it the following month, correct it again the following year, and redo everything when the method changes. For a long time, researchers used the latest version to judge old forecasts and decisions. It is like assessing Breno by what was known in July.

Dean Croushore and Tom Stark, at the Federal Reserve Bank of Philadelphia, decided to put together what existed on each date: the **vintage** of the data, as they call it. They typed in statistics from old publications for years, with the help of interns. The hard part was not the typing. It was finding out what was known in each month, because many publications did not say when the revision had come out [@croushore2000, p. 5 and 6]. One measure they followed, American business investment in the first half of the 1990s, grew 5.7% a year in the 1995 vintage. In the 1999 vintage, 2.7% [@croushore2000, p. 9].

Athanasios Orphanides took the next step. He rebuilt the recommendations of a well-known interest rate rule with what the American central bank knew **at the time**. They differed considerably from those obtained with revised data, and the revised version told a misleading story about past decisions [@orphanides2001].

Keep the sentence for your next audit. **Using corrected data to judge an old decision is not rigour. It is another mistake, with the look of rigour.**

## "More than 90 days" is a rule, and the rule has an owner
Alameda's indicator adds up balances more than 90 days late. The number 90 did not fall from the sky. In the Brazilian rule on risk management, an exposure becomes a **problem asset** when it passes ninety days late **or** when there are signs that it will not be paid in full without resorting to collateral [@cmn4557, art. 24]. The accounting rule for banks uses the same mark, and requires a **shorter** period if there is evidence that the capacity to pay has already fallen [@cmn4966, art. 3º, § 1º].

Read the "or" with care. It changes the whole lesson. A contract 40 days late, renegotiated because the person cannot pay, may be a problem asset under the rule and stay **outside** Breno's indicator. Both numbers may be right. They answer different questions, and the name has to say which.

And there is the way out. Being up to date again does not return the contract to the healthy list at once. There must be no instalment overdue, and payments on time for a period that shows improvement, under criteria written beforehand [@cmn4966, art. 3º, §§ 4º and 5º]. A system that looks only at "days late today" has no way of complying with that. It needs **history**.

::: limite An architect's reading
Both resolutions were read on the central bank's portal on 30 December 2026, in the articles cited. The translation into data is ours. Whether a contract is a problem asset in your institution is decided by the area responsible, with the rule of the day in hand.
:::

## What Basel asks for, and what is our choice
The 2013 document does not speak of two dates. It asks that every aggregation process be documented and explained, automatic or manual; that there be an inventory of validation rules; and that errors be identified, reported and explained [@bcbs2392013, pars. 39 and 53]. It also asks for an inventory of risk data items, with reference to the concepts used in the reports [@bcbs2392013, par. 67].

The European guide of 2024 goes deeper on one point: it wants complete and up-to-date lineage, at the level of the attribute, for the risk indicators in scope. And it gives the reasons, among them finding the origin of a problem quickly and letting somebody from outside validate [@ecb2024, p. 10 and 11]. In January 2026, the Committee recorded that this is still one of the hardest parts, because of old systems and of lineage that changes all the time [@bcbsnl2026].

The date of knowledge, the version of the rule and the seal we shall see further on are **our way** of meeting the "explained". There are others. The test is the same for all of them: ask somebody from outside to rebuild June's number.

## The indicator as a product, with a written promise
In data circles, a product is something people consume with confidence because there is an owner and an agreement. A risk indicator deserves that treatment more than many a table. Alameda's agreement fits in seven lines.

| item | what is promised |
|---|---|
| name | share of the balance more than 90 days late |
| **is not** | the problem asset of the regulation; that has another rule and another owner |
| owner | Ivone, director of risk |
| comes out | 5th working day, by 10 a.m. |
| comes with | date of the fact, cut-off date, version of the rule, list of contracts |
| how it changes | a new rule only with 30 days' notice and the past recalculated beside it |
| republished when | the correction crosses a band of the limit, or moves 1 point or more |

The "is not" line avoids half the quarrels. The rest of the idea of a data product is in [aula:dataproduct]. The principles that ask for this are in the previous lesson, [aula:bcbs].

# imagine
## The logbook keeps the mistake, and that is what makes it useful
**Where it is right.** The wrong position of ten o'clock is still legible. If the boat hit something at eleven, whoever investigates needs to know where the crew **thought** they were. The correction at two explains the sea. The note at ten explains the decision.

**Where it misleads.** On the boat, the same person sees the error and writes the correction. At the bank, Cícero finds out, Breno publishes, and the committee has read it. The correction may be kept in perfect order, and nobody who decided with the old number ever hears of it.

**What it hides.** The logbook has one page a day, and the indicator has two hundred thousand contracts. Rereading the whole logbook is possible. Rereading the portfolio is not. So having the rows is not enough: somebody must have agreed **which questions** the record answers quickly.

There is also a difference of courage. Nobody tears the page out of the logbook because it would be seen. Changing a value in a table leaves no hole. Paper protected by being hard to erase. In a system, that protection has to be built.

# preveja
## We predict that we will judge the decision, and we judge the outcome
In June the committee saw 25% and kept the credit policy. In July, with 50%, somebody asks: "how did they not notice?". Whoever asks believes they are assessing the decision.

Jonathan Baron and John Hershey tested this in 1988. They described decisions taken under uncertainty, such as a medical treatment, and changed only the ending. With the same reasoning and the same information, people found the reasoning better when the outcome was good. And, when asked, many said that the outcome should **not** count [@baron1988].

The original experiment was small. Sriraj Aiyer and colleagues repeated it in 2023, registered in advance and with 692 people, and the effect came back, larger. It came back even among those who stated that the outcome should not weigh [@aiyer2023].

That gives an unexpected value to the cut-off date. It does not serve the audit alone. **It protects people.** Without the line "known on 30 June", Breno's only defence is to say that he did not know, and that sentence sounds bad even when it is true.

## We predict that corrections cancel out
Three corrections a month, some up, some down. In the end it comes to the same. That is an assumption, and it can be tested with what the bitemporal table already keeps.

Count the last corrections that moved the indicator and write down only the sign. If each had the same chance of going up or down, eight corrections in a row upwards would happen once in $2^8 = 256$. If that is what you found, do not call it bad luck. The entry process errs to one side: perhaps a payment posted to the wrong contract is discovered only when somebody complains, and those who complain are those who were charged too much.

**The direction of the corrections is an indicator of the indicator.** Whoever overwrites will never know it, because they threw the first version away.

## We predict that the number rises when the portfolio gets worse
It usually does. But it is a division, and the denominator moves too.

```svg alt="Three bars with the same red part of 50 and a growing blue part. The share falls from 25% to 16.7% and 11.1%" legenda="Look at the red: it does not change. The percentage improves because the bar gets longer."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Growing makes the number fall</text><rect x="20" y="50" width="31" height="36" fill="#fb8b8b"/><rect x="51" y="50" width="93" height="36" fill="#6aaeff"/><text x="154.0" y="75" font-size="20" text-anchor="start" fill="#facc15" font-weight="700">25%</text><rect x="20" y="112" width="31" height="36" fill="#fb8b8b"/><rect x="51" y="112" width="155" height="36" fill="#6aaeff"/><text x="216.0" y="137" font-size="20" text-anchor="start" fill="#facc15" font-weight="700">16.7%</text><rect x="20" y="174" width="31" height="36" fill="#fb8b8b"/><rect x="51" y="174" width="248" height="36" fill="#6aaeff"/><text x="309.0" y="199" font-size="20" text-anchor="start" fill="#facc15" font-weight="700">11.1%</text><text x="20" y="252" font-size="15" text-anchor="start" fill="#fb8b8b">red: 50 overdue, always the same</text><text x="20" y="274" font-size="15" text-anchor="start" fill="#6aaeff">blue: loans still too new to be late</text></svg>
```

If the bank lends a great deal in one quarter, the share overdue **falls**. A new loan has not had time to run ninety days late. The old portfolio may be the same, or worse, while the line on the chart goes down and the leadership celebrates.

::: teorema How far one contract moves the rate
Let $r = B/T$ be the rate, with $B$ the overdue balance and $T$ the total balance. Adding a contract with balance $s$ changes the rate by $\dfrac{s\,(b - r)}{T + s}$, where $b$ is 1 if it is past the limit and 0 if it is not.
:::

::: demonstracao
The new rate is $\frac{B + s b}{T + s}$. Subtracting $\frac{B}{T} = r$, the numerator becomes $B + sb - r(T + s) = B + sb - B - rs = s(b - r)$, because $rT = B$.
:::

Read the result aloud. A good contract always pulls the rate down, in proportion to its size. One large new contract can hide ten small overdue ones. That is why Breno's indicator comes out with a second one beside it: the rate for contracts **more than a year old only**. The two together say more than either of them.

## We predict that the number of days is a fact
Days late looks like a measurement made by a clock. Underneath, it depends on choices: to which instalment is a partial payment applied? Does a holiday count? When does a renegotiation reset the count? Two honest teams reach different days for the same customer.

And it depends on who is looking. In the United States, certain state banks are examined in rotation, now by the state supervisor, now by the federal one, on a calendar fixed in advance. Sumit Agarwal and colleagues used the rotation as an experiment. Under the federal supervisor, who was stricter, the **same** banks declared more overdue loans [@agarwal2012]. The portfolio did not change with the visitor's badge. What changed was the care, or the candour, of whoever filled in the form.

When you trace an indicator to its origin, you arrive at a field filled in by a person. It is worth asking what happens to that person when the number is bad.

# rodar
## The number came back, and the person behind it is another one
The story in the short part had a third act. The payment posted to C3 by mistake belonged to somebody. On 12 July, Cícero found out to whom: C2. With the payment in the right place, C2 had never passed 90 days. It stood at 88.

The program keeps the five rows and answers the same question from three dates.

```python rodar
rows = [
    ("C1", "30/06", "30/06", 100, 0),
    ("C2", "30/06", "30/06", 50, 95),
    ("C3", "30/06", "30/06", 50, 10),
    ("C3", "30/06", "05/07", 50, 100),
    ("C2", "30/06", "12/07", 50, 88),
]


def order(day):
    d, m = day.split("/")
    return m, d


def indicator(fact, known, limit=90):
    holds = {}
    for contract, f, s, balance, late in rows:
        if f == fact and order(s) <= order(known):
            holds[contract] = (balance, late)
    bad = sum(s for s, a in holds.values() if a > limit)
    return bad, sum(s for s, _ in holds.values())


for known in ["30/06", "05/07", "12/07"]:
    bad, total = indicator("30/06", known)
    print(f"30/06 seen on {known}: {bad}/{total} = {bad / total:.0%}")
```

```svg alt="Grid of three contracts by three dates. On 30 June only C2 is over 90 days, 25%. On 5 July, C2 and C3, 50%. On 12 July only C3, 25%" legenda="Read across the bottom first: 25, 50, 25. Then compare the first and last columns. The number came back; the person behind it is another one."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The same day, seen on three dates</text><text x="112" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">30/06</text><rect x="62" y="70" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="112" y="95" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 90</text><rect x="62" y="116" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="112" y="141" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">over 90</text><rect x="62" y="162" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="112" y="187" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 90</text><text x="112" y="244" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">25%</text><text x="224" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">05/07</text><rect x="174" y="70" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="224" y="95" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 90</text><rect x="174" y="116" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="224" y="141" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">over 90</text><rect x="174" y="162" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="224" y="187" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">over 90</text><text x="224" y="244" font-size="26" text-anchor="middle" fill="#f472b6" font-weight="700">50%</text><text x="336" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">12/07</text><rect x="286" y="70" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="336" y="95" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 90</text><rect x="286" y="116" width="100" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="336" y="141" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 90</text><rect x="286" y="162" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="336" y="187" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">over 90</text><text x="336" y="244" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">25%</text><text x="18" y="95" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">C1</text><text x="18" y="141" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">C2</text><text x="18" y="187" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">C3</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">Two equal numbers, two different customers.</text></svg>
```

Twenty-five, fifty, twenty-five. Whoever looks only at the chart concludes that there was a scare and everything went back to normal. Look at the rows. In June, the bad contract was C2. On 12 July, it is C3. **The same 25% speaks of another person.**

And there were twelve days in which C2 was treated as someone who does not pay, while owing nothing late. Perhaps there was a collection call. Perhaps a card was refused. The indicator will never show that. The list of contracts does.

For that reason the number's record carries the list of rows. Comparing two publications by value is too little. Compare the **sets**.

## Why append-only works, and overwriting does not
The next two sentences seem plain after the example. They are worth proving, because one of them is the argument you will use against haste.

::: teorema What was published can be rebuilt for ever
If rows are only added, each with the date $s$ on which it became known, and if the rule of each publication is kept, then the number published with cut-off $k$ can be recalculated, identical, on any later date.
:::

::: demonstracao
The calculation with cut-off $k$ uses the set $L_k = \{\text{rows with } s \le k\}$ and the rule $g$. After $k$, only rows with $s > k$ come in, and none goes out. So $L_k$ is the same on any later date, and so is $g(L_k)$.
:::

::: teorema Overwriting erases the question, and not only the answer
If the table keeps only the current value, there is no procedure that recovers the published number, however clever it may be.
:::

::: demonstracao
Consider two stories. In the first, C3 had 10 days and was corrected to 100. In the second, C3 had 100 from the start. June's publications are 25% and 50%. The final table is identical in both. Any procedure that reads only the table returns the same answer for the two, and is wrong in at least one.
:::

The first proof has two hidden conditions, and that is where projects fail. **"None goes out"** falls on the day somebody runs a clean-up. **"The date on which it became known"** falls when the system lets a person type that date. It has to come from the database clock, and nobody should be able to write it, not even with good intentions.

## What does keeping everything cost?
The objection from Lauro, in Sales, comes up at every meeting: "we are going to pay to store rubbish". Do the sum with him.

With 200 thousand contracts and 1 in every thousand changing per working day, that is 200 new rows a day. In a year of 252 working days, 50,400 rows more: **25%** on top of the initial table. A complete daily photograph would keep $252 \times 200{,}000 = 50.4$ million, some two hundred times more.

The real cost lies elsewhere: the query gets harder, and new people make mistakes. Whoever forgets the cut-off filter adds up both versions of C3 and publishes a balance of 100 where there is 50. The defence is a ready-made view, "portfolio as known on…", which takes the date and does the filtering. Most people should never touch the table underneath.

## How much will June still change?
If corrections do not cancel out, you can forecast their size. Insurers have done this for a long time, because an accident in June goes on producing claims in August. They put the data in a triangle: each row is a month, each column is how much time has passed since publication. The traditional method is called *chain ladder* [@englandverrall2002]. It assumes one thing only: new months will mature as the old ones did.

The program uses six invented months of Alameda's indicator, in per cent. January was published at 21.0 and, three months later, stood at 22.0.

```python rodar
published = {
    "Jan": [21.0, 21.4, 21.9, 22.0],
    "Feb": [22.0, 22.6, 23.0, 23.1],
    "Mar": [23.1, 23.4, 24.1, 24.2],
    "Apr": [23.8, 24.5, 24.9],
    "May": [24.4, 24.8],
    "Jun": [25.0],
}


def step(lag):
    rows = [v for v in published.values() if len(v) > lag + 1]
    before = sum(v[lag] for v in rows)
    after = sum(v[lag + 1] for v in rows)
    return after / before


factor = 1.0
for lag in range(3):
    f = step(lag)
    factor *= f
    print(f"from month {lag} to month {lag + 1}: x {f:.4f}")

print(f"June published: 25.0; expected after 3 months: {25.0 * factor:.1f}")
up = [v[-1] > v[0] for v in published.values() if len(v) > 1]
print(f"revisions upwards: {sum(up)} of {len(up)}")
```

June's 25.0% should become about 26.2% after three months, if nothing odd happens. The five rows with any revision went up, all of them. The freshly published number is, in a predictable way, **optimistic**.

That allows a better sentence than "subject to revision": "25.0% today; going by the record, something near 26 in September". And it allows a better question than "who got it wrong?": why does the first month always come in low? The likely cause is prosaic, such as payments that go in before arrears are checked.

::: limite The jump the triangle does not see
The method sees **normal** maturing. The correction of C3, which doubled the number, is in no row of the past. With six months of data the forecast is fragile, and one unusual month changes the factors. Show the range between the smallest and the largest case ever seen, and not only the point.
:::

## From what size is it worth publishing again?
Each new version costs something: somebody prepares it, somebody checks it, and a whole committee rereads it. Call that cost $F$. Not publishing also costs, because somebody decides with the old number. Suppose the damage grows with the size of the correction, at a rate of $h$ per point.

::: teorema The threshold for republishing
With these two costs, it is worth publishing again when the correction $|\Delta|$ exceeds $F/h$.
:::

::: demonstracao
Republishing costs $F$. Not republishing costs $h\,|\Delta|$. The second is larger exactly when $|\Delta| > F/h$.
:::

If a new version costs 6 hours of work in all, and each point of error costs, in Ivone's judgement, 5 hours of decisions to redo, the threshold is 1.2 points. Alameda rounded it to 1.

The sum is small on purpose. Its value lies in forcing both estimates to appear. And it shows where it fails: near the 30% limit, the damage takes a **jump**, because half a point changes the whole decision. There the straight line does not hold. That is why the agreement has a line of its own for a change of band, at any size.

You can also bring $F$ down instead of arguing over $h$. If the record fills itself in and the comparison of lists is automatic, a new version costs one hour, and the threshold falls to 0.2.

## Three causes, six orders
In August, the indicator went from 25.0% to 33.3%. Three things had changed: C3 was corrected to 75 days, C1 received a new loan of 100, and the leadership changed the rule from 90 to 60 days. Ivone wants one sentence: "how much was each thing?".

The program applies the three changes in every possible order.

```python rodar
from itertools import permutations


def rate(contracts, limit):
    bad = sum(s for s, a in contracts.values() if a > limit)
    return 100 * bad / sum(s for s, _ in contracts.values())


def world(done):
    c = {"C1": (100, 0), "C2": (50, 95), "C3": (50, 10)}
    if "correction of C3" in done:
        c["C3"] = (50, 75)
    if "growth of C1" in done:
        c["C1"] = (200, 0)
    limit = 60 if "60-day rule" in done else 90
    return rate(c, limit)


causes = ["correction of C3", "growth of C1", "60-day rule"]
share = {c: [] for c in causes}
for order in permutations(causes):
    done = []
    for cause in order:
        before = world(done)
        done.append(cause)
        share[cause].append(world(done) - before)

print(f"from {world([]):.1f}% to {world(causes):.1f}%")
for cause, v in share.items():
    print(f"{cause:16} from {min(v):+.1f} to {max(v):+.1f}, average {sum(v) / len(v):+.1f}")
```

The correction of C3 is worth zero or twenty-five points, depending on the order. And that is fair. With the 90-day rule, going from 10 to 75 changes nothing. With the 60-day rule, it changes everything. The two causes exist only **together**.

The problem of order, with the solution of the average, is in [aula:conflitonumero]. For a risk indicator, I add a choice that avoids most of the arguments: **separate the rule first, always**. Recalculate the past with the new rule, show the two series side by side, and only then speak of what the portfolio did. In the example, June with the 60-day rule stays at 25.0%. The 8.3 points are left for C3, which added 25, and for the growth, which took away 16.7.

A rule is a decision by people inside. The portfolio is the world. When both appear in the same bar, somebody always reads the rule as an improvement.

::: exemplo The sentence Breno took
"Under the new rule, June would be the same 25.0%. From there to August, the correction of C3 added 25.0 points, and C1's new loan diluted 16.7. What is worrying is C3. What improved the number was lending more."
:::

## A seal for the published number
One piece is missing. Helena trusts Nádia. The next auditor may not. How do you show that June's record was not tidied up in September?

```python rodar
import hashlib
import json


def seal(record):
    text = json.dumps(record, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


rule = "balance over 90 days late / total balance"
june = {
    "number": "25%",
    "fact": "2025-06-30",
    "known": "2025-06-30",
    "rule": rule,
    "rows": [["C1", 100, 0], ["C2", 50, 95], ["C3", 50, 10]],
}
kept = seal(june)
print("June's seal:", kept)

june["rows"][2][2] = 100
print("does it match after the swap?", seal(june) == kept)
june["rows"][2][2] = 10
print("does it match with the row back?", seal(june) == kept)
```

A digest function turns any text into a short sequence, and one different comma changes the whole sequence. Change 10 to 100, and it does not match. Put it back, and it does. Nobody needs to keep a secret copy of the record: you keep the seal.

The detail that decides is **who** keeps it. If it is the data team, in one of the data team's tables, whoever alters the record alters the seal along with it. Send it to the committee's minutes, which are signed on the day and filed by another area. The seal comes free, and the minutes already existed.

::: limite What the seal does not prove
It proves that the record is the same one. It does not prove that it was right. A wrong number, sealed in June, is still wrong, with great certainty.
:::

# linhas
## June's record, filled in
Each row of the case's sheet brings four pieces of information. The publication needs a few more. This is the record that goes with the 25%, as it went into the minutes.

| field | value | why it is here |
|---|---|---|
| indicator | share of the balance more than 90 days late | full name, no acronym |
| value | 25.0% (50 of 200) | with the numerator and the denominator |
| date of the fact | 30 June | which day we are talking about |
| cut-off date | 30 June, 8 p.m. | what was known |
| rule | version 3, in force since February | with the text attached, and not a link that changes |
| rows | 3 contracts, list attached | to rebuild without asking |
| manual adjustments | none | "none" in writing is worth more than a missing field |
| outside the sum | the finance company's cards, 4% of the balance | what the number does not see |
| check | total matches accounting on 30 June | against another source |
| who calculated, who checked | Breno; Nádia | two people |
| seal | b3c71896f26a | in the committee's minutes |

The "manual adjustments" field deserves care. When there is one, it becomes a line: value, reason, who approved it, until when it holds. The European guide asks for precisely that, a trail for manual changes and corrections while they exist [@ecb2024, p. 12]. An adjustment is no disgrace. An **invisible** adjustment is.

## What Helena does with the record
It is worth seeing the work from the other side of the table. With the record in hand, Helena does not start with the sum.

First, she checks the **seal** against the minutes. If it does not match, she stops there. Then she chooses two rows from the list and follows both to the origin: one that went into the numerator and one that stayed out. The second teaches more. Whoever wants to improve a number rarely touches what is inside; they leave something out.

Next, she looks for what the record **says it does not see**. The finance company's cards are 4% of the balance. She asks how late they would be. If nobody knows, that goes into her report, and not as Breno's failure: he declared the gap.

Only then does she redo the sum, and it takes two minutes.

The order is the lesson. An experienced auditor spends her time on what **could** have been chosen, and little on arithmetic. If your record answers for the choices, the visit ends early. The eight steps of proof, from the weakest to the strongest, are in [aula:tresLinhas].

## Six words that describe any origin
In 2013, the consortium that looks after web standards published a vocabulary for describing where things come from. It fits in three nouns and a few verbs: **entities** are the things, **activities** are what happened, **agents** are those responsible. An entity is generated by an activity, which used other entities and was carried out by an agent [@provdm2013, section 2.1].

The correction of C3, written that way:

| sentence | kind of relationship |
|---|---|
| the second row of C3 **derives** from the first | revision |
| it was **generated** by the payments check of 5 July | generation |
| the check **used** the core statement and a customer's complaint | usage |
| the check was **carried out** by Cícero | association |
| Cícero **acted on behalf** of the Credit area | delegation |

The last line looks like a detail and settles a quarrel. Cícero did not correct the contract on his own account. When somebody asks "who touched this?", the answer has a name **and** an area that answers for it.

You do not need to adopt the standard to use the idea. You need each corrected row to answer the five questions. Lucas Veloso, in a dissertation at the Federal University of Minas Gerais, showed a low-friction path to this in laboratory systems: the trail is collected close to the database, by a mechanism separate from the rest, so as not to get in the way of whoever uses the screen [@veloso2024, p. 65]. It is a good rule for banks too. **A trail that depends on somebody remembering to fill it in has holes on the busy days**, which are the days the audit wants to see.

## Who went into the sum is not who weighed on it
The list of rows says who took part. For a filter, that is enough. For a sum or a rate, something is missing.

Yael Amsterdamer, Daniel Deutch and Val Tannen explain why aggregations are a case apart. If you want to keep beforehand the result for each subset of rows that somebody may remove, the cases grow exponentially. Their way out is to record also **how the value was calculated**, and not only which rows remained [@amsterdamer2011, p. 1 and 2 of the PDF].

For Breno's rate, the pocket version is the theorem in the "Predict" part. With $r = 25\%$ and $T = 200$, removing C2 takes the rate to zero, and removing C1 takes it to 50%. **The contract that does most to hold the number down is the one that is up to date.** On the list of rows, the two look the same.

Ester Livshits and colleagues studied the fairest way to share responsibility between rows, with the same idea of an average over every order. For common queries, the exact sum may be intractable, and the picture improves a great deal when you accept an approximation with a controlled error [@livshits2021, p. 2]. In the practice of a bank, nobody needs this for two hundred thousand contracts. The twenty largest and "the rest" are usually enough for an honest conversation.

## The republishing agreement, with numbers
The hard question in the case was when to republish. Deciding on the spot is the worst way, because on the spot everybody has an interest. Alameda wrote this in February, with no bad number on the table.

| what happened | what is done | how quickly |
|---|---|---|
| the correction changes the **band** of the limit | new version, with individual notice to whoever received the first | same day |
| it moves 1 point or more, within the band | new version, beside the previous one | 2 working days |
| it moves less than 1 point | a note in the next report | up to 30 days |
| the list of contracts changes and the number does not | notice to the Credit area, because of the customers | same day |
| nobody knows how much it changes | notice that a correction is under way | same day |

The first line follows the idea of materiality in the Basel document: what matters is what would change the judgement of whoever decides [@bcbs2392013, par. 23]. The three corrections of an ordinary month fall on the third line, and the committee does not get tired.

The **fourth** line is the one almost nobody writes. On 12 July the number went back to 25%, and by any criterion of value there would be nothing to say. Only, C2 was being chased for money it did not owe.

The fifth exists because of what comes next.

## The rule has versions too
Nádia keeps the rule the way she keeps the data: she only adds. Each version carries the text in plain language, the formula, who approved it, since when it holds and **to which dates of the fact** it applies.

The last piece of information avoids a common confusion. A rule approved in August may hold from August on, or may rewrite the past. Both choices are legitimate, and they produce very different charts. If the leadership says "from now on it is 60 days", ask: "is the June we show in December the 90-day one or the 60-day one?". If nobody knows, show both.

Dean Croushore and Tom Stark saw the effect on a national scale. One of the largest revisions in the American series did not come from new data. It came from a change in the **method** of calculation, in 1996 [@croushore2000, p. 8 to 11].

## Leaving "overwrite" behind without stopping the month-end close
Nádia's team did not start from zero. It had a table that was overwritten, two reports a month and nobody to spare. The path that worked had five steps.

1. **One photograph a month, starting now.** It does not solve everything, it costs an afternoon, and it stops the loss.
2. **A table of changes alongside.** Every alteration to contracts goes into it, with the database's hour. The old table stays the same, and the reports do not even notice.
3. **Rebuild last month by both paths.** By the old table and by the table of changes. While they differ, nobody switches anything. The differences usually point to alterations made outside, by people with good reasons.
4. **Change the source of the indicator**, and of nothing else.
5. **Rehearse an audit request**, with a stopwatch, before announcing.

Step 3 is the one you feel like skipping. It is where, at Alameda, a month-end routine turned up that rounded days late downwards. Nobody was hiding it. Nobody remembered it.

The past before the first photograph does not come back. Say so on the first day, with the date, so that nobody finds out in an audit.

## What you do not keep, even if you could
Keeping everything for ever runs into people. C2's row says that a person was in arrears, and they were not. Data protection law gives a right to correction, and asks that nothing be kept beyond what is necessary. The risk record asks that nothing be erased. The two demands fit together with three precautions.

- **The indicator does not need the name.** Keep the contract code, and the link to the person somewhere else, with separate access.
- **The wrong row stays marked as wrong.** Whoever consults C2's history sees the correction along with it, and not a stray 95 days.
- **The period ends.** When the retention period is over, delete the rows and keep the record, the seal and the totals. From that day, June can no longer be rebuilt, and that must be in writing.

The period and the legal basis are decided by whoever answers for privacy and by the legal department. The design is in [aula:lgpd].

## A name for the spreadsheet, in four steps
The spreadsheet of agreements had no owner. Putting a name on it is tempting and usually goes wrong, because the person receives the blame and nothing else.

1. **Find out who opens it.** The server log shows it: three people from Collections and one from Risk.
2. **Ask what would break if it vanished.** One of them, Ondina, can answer in detail. She is the owner in fact, and perhaps nobody had noticed.
3. **Offer before asking.** Half a day a week, a trained substitute, and her name on the indicator's record.
4. **Only then** agree a kept version, who may alter it, and a check against the core.

If Ondina's manager does not release the half day, the honest entry on the map is "no owner, risk accepted by Ivone until October". A risk with a name and a date is better than an owner on paper.

# quebre
## The eighty-ninth day
A limit at 90 days creates a strange place in the calendar. On day 89, a phone call is worth a great deal. A minimum instalment paid, a new contract that settles the old one, and the count goes back to zero. The indicator stays quiet. The problem goes on, under another contract number.

This has been measured outside Alameda. Joe Peek and Eric Rosengren studied Japan in the 1990s and found that firms in **worse** condition were more likely to receive additional credit. In that way, troubled banks avoided recognising the loss on their own balance sheets. The behaviour was more common in banks close to the minimum capital [@peek2005].

Laura Blattner, Luísa Farinha and Francisca Rebelo found something similar in Portugal, after an unexpected European demand for capital. The banks affected cut credit and, at the same time, redirected it to firms in difficulty whose losses were **underreported**. The authors created a method to detect that underreporting contract by contract. The cost did not stay in the banks: they calculate that the misallocation accounted for about 22% of the country's fall in productivity in 2012 [@blattner2023].

Neither study talks about systems. They talk about what Nádia's systems could see, if somebody asked. A histogram of days late in which the column from 85 to 90 is double its neighbours is a trace. A contract that is born on the day another dies, with the same customer and the same balance, is another.

::: limite Renegotiating is not hiding
Much renegotiation is the best thing to do, for the bank and for whoever owes. The rule deals with it: restructuring because of difficulty is, in itself, a sign of a problem, whatever the number of days [@cmn4966, art. 3º, § 2º]. The mistake is not in renegotiating on day 88. It is in the number pretending that nothing happened.
:::

## Five days until the committee
**Thursday, 3 July, 11 a.m.** Cícero finds the swapped payment. He tells Nádia: C3 should go from 10 to 100 days. One check is still needed, and will be ready on Saturday.

**11.40.** Nádia does the sum, for herself alone. The indicator goes from 25% to 50%. The limit approved by the board is 30%. The committee meets on Tuesday the 8th, and on the agenda is the renewal of the credit line that Lauro, the commercial director, has been negotiating for four months. Above 30%, the line cannot be renewed.

**2 p.m.** Lauro appears at her desk. He heard from Cícero, at lunch. He is kind. "This is not confirmed yet, right? Then let us do it properly. Finish the check calmly and record it on Wednesday. Nobody is asking anybody to lie."

It is true that nobody is. His sentence even has a piece of reason in it: an unconfirmed correction should not change the official number.

**2.20 p.m.** Breno, who answers for the indicator, turns pale. He wants to send an e-mail to everybody, now, with 50% in the subject line. Two months ago, he was taken to task in public over an error. This time he wants to be the first to say so.

**3 p.m.** Nádia asks for an hour. Neither of them is her manager. Both will need her afterwards.

What she has is the date of knowledge. The bank **knew of the doubt** on the 3rd. It will know the value on the 5th. Those are two facts, and each can be written down on the day it happened. If she records it on Wednesday the 9th, the row will say "known on 9 July", and it will be false, because the check ended on Saturday. The system's clock does not argue. Neither does the log of the check.

That takes the decision out of the place where Lauro had put it. He spoke of **calm**. What is at stake is a wrong date in a record that exists in order to have the right one.

Honest paths remain, at different prices.

**Say today that there is a doubt, with no number.** "A correction is being checked that may change the indicator's band. Answer on Saturday." It is the fifth line of the agreement. The price: four days of rumour, and Lauro starts the meeting weakened by something that may not be confirmed.

**Tell Ivone first, director of risk and owner of the indicator, and let her decide how the committee finds out.** It respects the lines of authority. The price: if Ivone prefers to wait, Nádia will have to choose again, from a worse position.

She does both, in order. At four she speaks to Ivone, for ten minutes, with one sheet: what is known, what is missing, when it will be ready, what changes if it is confirmed. She takes Lauro's request along with it, said in his words and with no adjective. At half past four she goes to Lauro's office.

"I told Ivone that a check is under way. I wanted you to know it from me. The value comes out on Saturday, and the row goes in on Saturday, because that is when we will know. What I can do for you is something useful: if C3 is confirmed, by Monday I will separate how much of the limit is C3 and how much is the rest of the portfolio. Perhaps the committee can renew with a condition, instead of refusing."

Lauro does not thank her. He asks whether the separation could be ready on Sunday.

On Tuesday, the committee saw 50% and the separation. It put the renewal off for three weeks. On the 12th, the payment went to the right place, C2 dropped to 88 days, and the indicator went back to 25%. The line was renewed on the 29th, with a limit per customer that had not existed before. Lauro lost three weeks. He gained a number the committee believes.

And if Nádia had waited until Wednesday? The number would have doubled **after** the approval, with the wrong date in the record and her name underneath.

::: exercicio When it is no longer politics
Change one fact. On Thursday, Lauro says: "if this appears before Tuesday, I will remember it in your appraisals. And I do not want any of this in writing". What changes in Nádia's conduct? Write what she does in the next two hours and what she should **not** try to solve alone.
:::
::: solucao
The nature of the case changes. Before, there was pressure over timing with a defensible argument. Now there is a threat and a request to hide information from whoever decides about risk. That is not negotiated with a good sentence.

In the two hours: write down the conversation with date, time and the words used; keep the check and the date as they are; tell Ivone or, if there is doubt about her, the compliance area, internal audit or the whistleblowing channel. Do not argue with Lauro again without a witness. Do not copy customers' data for self-protection. Do not alert the supervisor on her own account before hearing whoever has that duty, unless the internal channels fail; then, seek legal advice.

**Marking, from 0 to 5.** Recognises that the case has changed in kind (1). Preserves the true date (1). Records facts, and not judgements (1). Uses a channel that does not go through Lauro (1). Says what she will not do alone (1). "Give way now and correct it on Wednesday" scores zero: it is exactly what was asked.
:::

**Someone at principal level** notices that the scene was settled in February, when the republishing agreement was written by people in no hurry. In July, Nádia did not need the courage to invent a rule. She needed a little to keep one that already existed. **Whoever sits in senior management** notices something else, and it is about the committee itself. A single limit of 30%, which refuses everything on one side and allows everything on the other, gives any commercial director a reason to fight over a decimal place. A limit with three bands, and a conversation in each, buys more truth than any system.

## The call to C2
One person is missing from this story. Contract C2 belongs to Benedita, who has a stationery shop. She paid on time. The payment landed in C3, and for twelve days the bank treated her as owing for more than ninety days. A supplier refused her credit. She does not know why.

On Monday the 14th, Cícero has the corrected number, the right report and a list of tasks. "Tell C2" is not on it. The system shows the contract in order, and the case seems closed.

Lauro thinks it better not to call: "she has not even noticed. We will create a problem". The argument has something prudent in it. A badly made call frightens people, and may become a lawsuit.

Cícero thinks about what the table shows. If Benedita one day asks for her own data, she will see two rows: 95 days, 88 days, with the reason. She will read on her own that the bank knew and did not say. He takes the case to the legal department and to the privacy team, with a closed question, "what are we obliged to say, and who else was this sent to?", and calls the same day.

"Mrs Benedita, this is Cícero, from Banco Alameda. You paid correctly, and we recorded it on somebody else's contract. For twelve days, yours appeared in arrears. It has been corrected. I want to know whether this caused you any problem, and to send you in writing that the mistake was ours."

She tells him about the supplier. The letter goes out that afternoon, with the text the legal department approved.

What does this call have to do with BCBS 239? The fourth line of the agreement, the one that warns when the list changes and the number does not, was written after it. The indicator aggregates people. **Whoever traces from the number to the row needs, now and then, to take one more step.** Which notices are compulsory depends on the law and on the case, and the decision belongs to the legal department.

## The perfect path of a wrong number
Nádia's team proudly shows the map of the indicator: from the committee's screen to the field of the contract, without a gap. A visitor asks the question that spoils the afternoon: "and is the field right?".

It is traced. It comes from the credit system, which received it from the core, which received it from a file, in which the payment was tied to the wrong contract. Every step worked. The map shows with great clarity where the error walked.

Origin and accuracy are two things, and one of the questions in "To remember" already said so. What the path gives is **speed** when something is wrong. In 2023, supervisors tied the two together: without complete lineage, banks found it harder to detect defects [@bcbs2023, p. 5]. Detecting is still the work of a check, with an outside source.

## The version that stayed in somebody's drawer
June's report went to eleven people on the committee. On 5 July, all eleven received the second version. Three weeks later, a presentation to investors carried "25% overdue in June". Nobody on the committee had made it. An analyst in Planning had copied the number from a colleague who had received it from a member of the committee.

The Basel Committee treats distribution as a principle of its own: the report reaches the right people, with confidentiality, and the bank confirms from time to time that they receive it [@bcbs2392013, pars. 72 and 73]. The text thinks of who **should** receive. Life adds those who received without being meant to.

Chasing copies does not work. What helps is to make the number travel with its own identification. "25% (June, known on 30/06, v3)" is ugly and survives two copies. The analyst would have seen the date and asked whether there was another. And a short address beside it, which always leads to the newest version with the list of the earlier ones, solves the rest.

The rule of thumb: **if a number can be copied, the date goes glued to it.** The footer is left behind at the first copy.

## The record nobody manages to use
There is the opposite excess. Three dates per row, a version of everything, a table with six billion records, and the query for June takes forty minutes. Only one person knows how to write it. When that person leaves, the bank goes back to the PDF.

Signs that it has gone too far:

- the question "June as it was" was asked twice in three years, and the team keeps the structure for every table;
- experienced people get the cut-off filter wrong;
- nobody has rehearsed rebuilding an old publication since the rollout.

The repair is to narrow it. Two dates for the few tables that hold up published numbers and decisions somebody may contest. A monthly photograph for the rest. And one rehearsal every six months: draw an old publication by lot and rebuild it.

## Who pays for the traceable sum
- **The customer who was on the list by mistake.** C2 deserves to hear it from the bank, without having to ask. Include that in the fourth line of the agreement, or it becomes internal hygiene.
- **Whoever corrects.** Cícero found the error, and the indicator got worse on the day he worked well. If his area is measured by the indicator, he has learnt not to look. Count corrections found as merit.
- **Whoever published the first number.** Breno did not get it wrong, and he will hear that he did. The cut-off date defends him if somebody reads it aloud.
- **Whoever queries.** Two dates double the chance of getting the filter wrong. The time to teach is a cost of the project.

## When not to use this recipe
**The number decides nothing and nobody contests it.** One photograph a month is enough.

**The data never changes after being recorded.** A sensor reading, for instance. One date already tells the story.

**The law requires deletion.** If an erasure was requested and is due, a perfect record is no excuse. See [aula:apagardelta].

**The basics are missing.** If nobody agrees on the indicator's rule, versioning five different rules preserves the confusion with great care.

# agora
## One hour on Monday
1. **Choose a number published three months ago** and try to rebuild it, without help from whoever made it. Thirty minutes, by the clock.
2. **Note where you stopped:** was it the date, the rule, the rows or the permission that was missing?
3. **Ask whoever published it** whether the number would change with what is known today. If the answer is "I do not know", you have found your project.
4. **Look at the last eight corrections** and write only the sign of each.
5. **Fill in a record** for the next publication, with "outside the sum" and "manual adjustments".
6. **Propose the republishing agreement** while there is no bad number on the table.

::: exemplo What Nádia found on the first try
"I tried to rebuild March. I stopped after 12 minutes: the rule changed in February, and the report does not say which of the two it used. With the old one, it gives 22.4%. With the new one, 23.1%. What was published was 23.1%, so it was the new one. I found out by luck: if both had given the same, I would have been right without knowing why. I propose putting the version of the rule in the footer from this month. Cost: one line."
:::

## Phrases for when the number changes
- **"Did you get it wrong in June?"** "In June, with what was known, it came to 25%. Here are the rows. On 5 July we learnt about C3."
- **"So which is the right number?"** "Right for which question? What you saw when you decided, or what we know today?"
- **"Can it not wait until the meeting is over?"** "The date on which we knew is the one that goes in. What I can bring forward is the separation by cause."
- **"Put only the rate, the rest confuses people."** "I will put the rate in large type and one line underneath: for which day, known when, which rule."
- **"Who changed this?"** "The Credit area, on 5 July, because of a swapped payment. It is on the row."

## Exercises
::: exercicio 1. Which question is this?
Say whether it is origin, state on the day, weight or change. (a) "Why did July go up three points?" (b) "Which contracts did the committee see when it approved?" (c) "Does this balance come from the core or from the spreadsheet?" (d) "If I solve one customer, which solves most?"
:::
::: solucao
(a) Change. (b) State on the day, and the word that decides is "see", in the past. (c) Origin. (d) Weight. In (b), answering with today's list is the mistake of the part called "Break it on purpose": the updated table answers another question.
:::

::: exercicio 2. Three dates
Contract D has a balance of 80. The bank learnt on 30 September that it was 20 days late; on 4 October, that it was 95; on 9 October, that it was 60. The other contracts add up to 320, with 40 more than 90 days late. Calculate the indicator for 30 September as seen on 30 September, 5 October and 10 October.
:::
::: solucao
The total is 400 on all three dates. On 30 September, D does not count: $40/400 = 10\%$. On 5 October, the row of the 4th holds: $120/400 = 30\%$. On 10 October, that of the 9th holds: $40/400 = 10\%$. The first and the last are equal, and even so there was nearly a week in which customer D appeared to be more than 90 days late. The record has to tell that week.
:::

::: exercicio 3. How much one contract weighs
A portfolio has a total balance of 1,000 and a rate of 6%. (a) A new contract of 200 comes in, up to date. What is the rate? Use the theorem and check with the direct sum. (b) How much new credit, up to date, would have to come in for the rate to fall to 4% with nobody paying anything? (c) What do you put in the report beside the rate?
:::
::: solucao
(a) $\frac{200\,(0 - 0.06)}{1{,}200} = -0.01$, so 5%. Directly: $60/1{,}200 = 5\%$. (b) $60/(1{,}000 + x) = 0.04$ gives $x = 500$. (c) The overdue balance as an amount, 60, which did not change, and the rate for contracts more than a year old only. A report that shows the fall from 6% to 4% without that tells the truth and misleads.
:::

::: exercicio 4. The sign of the corrections
In the last ten corrections, nine raised the indicator. (a) If going up and going down were equally likely, what is the chance of nine or more upwards? (b) What does that prove? (c) Give two explanations that involve no bad faith.
:::
::: solucao
(a) $\frac{10 + 1}{2^{10}} = \frac{11}{1{,}024} \approx 1.1\%$. (b) That balance is a poor assumption here. It does not prove intention. And, if you looked at twenty indicators and brought the oddest one, the chance of finding one like this grows a great deal. (c) An error that raises days late is discovered quickly, because the customer complains, and is corrected before publication; what is left for later is those that lower it. Or the payments file arrives in batches, and the last batch of the month is always checked in the following week.
:::

::: exercicio 5. Prove the missing condition
The theorem of rebuilding assumes that no row goes out. Suppose a routine deletes rows whose date of knowledge is more than five years old. (a) Which publications can no longer be rebuilt? (b) Show that keeping the totals per band of days late allows you to rebuild the number, but not to answer a change of rule.
:::
::: solucao
(a) Those with a cut-off $k$ for which some row with $s \le k$ was deleted. That includes **recent** publications, if an old contract had its last row more than five years ago. That is the trap: the routine has to preserve the last valid row of each contract. (b) With totals in the bands "up to 90" and "more than 90", the rate is a division between them. For 60 days, you would need to know how much of the "up to 90" band is past 60, and two different portfolios have the same totals. No calculation separates them.
:::

::: exercicio 6. Rewrite the footnote
The report carries: "Data subject to revision". Write a note of up to three lines that a person can use.
:::
::: solucao
One possible note: "Position on 30 June, with what was known at 8 p.m. that day; rule version 3. Does not include the finance company's cards, 4% of the balance. In the last twelve months, later corrections changed this number by 0.6 point on average, and the largest was 25 points."

**Marking, from 0 to 4.** Cut-off date (1). What was left out, with its size (1). The history of revisions in numbers (1). Somebody from outside understands it without help (1). "Subject to revision" scores zero: it protects the writer and does not inform the reader.
:::

## A qualifying case: the rate that fell at the right time
::: exercicio 7. What do you tell the board?
Cooperativa Barro Alto, fictional, lends to farmers. You were called in to look at the overdue rate, which fell from 9.0% to 5.8% in two quarters. The facts:

1. The total balance went from 400 to 560 million in the period.
2. The balance more than 90 days late went from 36 to 32.5 million.
3. There were 214 renegotiations, adding up to 21 million; 160 of them were signed when the contract was between 80 and 90 days late.
4. In April, the rule started to exclude contracts "under negotiation" from the overdue amount. There is no record of who approved it.
5. The drought in the period was the worst in ten years.
6. The commercial manager says that renegotiation saved families. The chair of the cooperative is going to announce the fall at the general meeting, in 12 days.
7. The table is overwritten. There are monthly photographs since January.

Write one page to the chair: what the number says, what it does not say, what can be rebuilt and how quickly, and the sentence you suggest for the meeting.
:::
::: solucao
**What a good text notices.** The fall has three parts mixed together. *Growth:* if the overdue amount had stayed at 36, the rate would already be $36/560 = 6.4\%$; from 9.0% to 6.4% was dilution alone. *Rule:* those "under negotiation" went out, and the size of that is not in the facts. *Renegotiation:* 21 million, with three quarters signed at the edge of the 90 days. Adding 32.5 and 21 would give 53.5 million, or 9.6%, and **that sum would be wrong too** if part of the 21 was already overdue or has gone back to paying. It is a ceiling, and serves to show that the sign is not certain.

**One defensible page.** *What the number says:* the overdue share under the current rule is 5.8%. *What it does not say:* whether the farmers are better off. *What can be rebuilt:* with the monthly photographs and both rules, the series since January, in five working days; the past before January cannot. *What is missing:* knowing how many of the 214 paid the first two instalments after renegotiating. *Request:* who approved the April change, and why.

**About the people.** The manager may be entirely right: in a drought, renegotiating is his work. Say that before speaking of the edge. The problem is not that he called on day 85. It is that the indicator does not show that he called.

**A sentence for the meeting:** "The overdue share fell to 5.8%, largely because we lent more. In the year of the drought we renegotiated 214 contracts, and at the next meeting we will tell you how many are up to date."

**It is also defensible** to ask for the announcement to wait, if the chair agrees. It costs the celebration, and avoids a public correction later.

**Criteria, from 0 to 10.** Separates dilution with a sum (2). Treats the change of rule as part of the fall (2). Does not add 32.5 and 21 without a caveat (1). Recognises the possible merit of renegotiation (1). Says what can and cannot be rebuilt, with a deadline (2). Offers the chair a true sentence that she can say (2). Speaking of fraud with these facts takes three points away.
:::

## A research project that fits in one term
**Question.** Does showing the cut-off date beside the number reduce the blame placed on whoever published it, when the correction arrives?

**Method.** Everybody reads the same case: a report with 25%, a correction to 50% and a decision that went wrong. By lot, the report carries the number alone, the number with the cut-off date, or with the date and the history of revisions. Ask for a mark for the quality of the publisher's work and for a decision: keep, guide or remove.

**Data.** About 300 answers, 100 per version. Register the design beforehand.

**Threats.** A paper case is colder than life. People from audit and from other areas may react differently; draw lots within each group. And, if everybody gives a high mark, the scale has left no room for the effect to appear: test it first with twenty people.

# lembrar
## What is firm and what is a choice
**Firm.** Append-only, with a date of knowledge and the rule kept, allows you to rebuild what was published; overwriting does not: there is a proof of both. The weight of a contract on the rate has a formula. The two Brazilian resolutions use ninety days **or** signs that there will be no full payment [@cmn4557, art. 24; @cmn4966, art. 3º].

**Measured.** The outcome contaminates the judgement of the decision, in an experiment repeated with 692 people [@aiyer2023]. Banks declare more arrears under a stricter supervisor [@agarwal2012].

**Our own choice.** Two dates per row, the seal in the minutes, the agreement in five lines, the rule separated before the portfolio. Basel asks that the process be documented and explained, and leaves the how open.

**How far we read.** Of the 21 works in this lesson, 9 were read only in the abstract, among them the studies on supervisors, on Japan and on Portugal. We describe no more of them than the abstract carries.

## The discussion: one official number or a series of versions?
Some defend the view that republishing destroys trust. A committee that receives three versions of June stops believing in all of them. The argument is a serious one, and the experience of government statistics answers it in part: revisions on a known calendar become routine. What frightens people is a revision without notice.

On the other side, those who want everything open ask for each correction to appear on the panel, at once. The panel becomes a seismograph, and nobody tells a tremor from an earthquake.

The way out we chose lies in the middle and depends on an agreement written beforehand: few versions, with a reason, and the history of revisions always in view. **Trust does not come from never changing. It comes from changing in the way that was agreed.**

## Open problems
- **Sharing responsibility between millions of rows.** For sums and counts over common queries, there are results on when the calculation is feasible and when only an approximation is. For other aggregations, the authors themselves say the picture is far less complete [@livshits2021, p. 2 and 3].
- **How much revision is normal?** We did not find a public survey of how much banks' risk indicators change after publication. Government statistics have whole series about that.
- **Rebuilding a number that came from a model.** If the rule is a trained statistical model, keeping the rule means keeping the model, the training data and the program. How much of that is needed to "rebuild" is still under discussion.
- **Detecting the edge without accusing.** A query finds a pile-up at day 89 in seconds. Separating good renegotiation from postponement means looking at what happened **afterwards**, and that takes months.

## What would make this lesson change its advice
A study showing that teams with monthly photographs settle disputes as well as those that keep two dates, at a fraction of the cost. It seems possible in portfolios that change little. Or a supervisor's rule that fixes when and how to republish: it would come before our agreement.

## To take away
- Every published number has to say **which day** it speaks of and **on which day** it was known.
- Compare the lists, and not only the values. The 25% that came back was another person.
- Separate the rule from the portfolio before telling any story.
- Write down when to republish on a day when nobody needs it.
- A true date settles quarrels that courage alone does not.
