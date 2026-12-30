# ideia
## The grade measures a promise, and not the quality of the program
Two extensions do the same freight sum. One was written with care, has tests and has never failed. It reads an internal table, and gets a C. The other is muddled, slow, and reads a released view. It gets an A. Anyone who reads the grade as a school report finds this unfair, and they are right: **the grade does not speak about the program. It speaks about who promised what concerning the thing it leans on.**

::: definicao Grade of an extension
Let $E$ be an extension and $P(E)$ the set of points at which it touches the product: interfaces called, tables read or written, places where the code enters. Each point $p$ has a class $c(p)$ in the order $A > B > C > D$. The grade of $E$ is the worst class among its points:
$$ \text{grade}(E) = \min_{p \in P(E)} c(p). $$
:::

The wording is this lesson's. The rule is SAP's: an extension is assessed by the lowest-ranked technology used in it [@sapcurso]. The four classes, according to the same material:

| Class | The point of contact | What SAP says about it |
|---|---|---|
| A | a **released** interface or point | stable, with a formal contract |
| B | a **classic** interface, nominated by SAP's experts | stable in practice, with no formal contract |
| C | an **internal** object | may change without notice; there will be a changelog to consult |
| D | a **not recommended** object or technique | modification, writing to an SAP table, implicit enhancement |

Notice what varies from one row to the next: the strength of the supplier's word. The contract has a technical name, **release contract**, and comes in numbered types, according to the use the object promises to bear [@sapnuvem]. An object released for one use may not be released for another. "It is released" is half a sentence. The whole one is "it is released for this".

## Hiding the decision that may change is an idea from 1972
The distinction between what is promised and what stays inside was not born with SAP. David Parnas proposed that each module should hide a decision that is hard or likely to change; the lessons [aula:ocultar] and [aula:interfacepequena] tell that story. What matters here is what happens when someone outside breaks into the hiding place.

Whoever reads an internal table comes to depend on a decision that the supplier kept the right to change. The defect does not appear on the day the read is written. It appears when the supplier uses a right it always had. That is why conversations about C tend to turn sour: one side says "it has worked for twelve years", the other says "it was never allowed", and both sentences are true.

There is a complication that no table of classes solves. An engineer at Google gave it a name, Hyrum's law: with enough users, every observable behaviour of an interface ends up as somebody's dependency, whatever the contract says [@winters2020]. A released interface promises the fields and their meaning. It does not promise the order of the rows, the response time or the wording of a message. An A extension that depends on the order of the rows is A in the check and fragile in life.

## Who decides about what the contract does not say
There is an economic theory for the internal table, and it was born far from software. In 1983, Sanford Grossman and Oliver Hart asked why one company buys another instead of signing a contract with it. The answer starts from a fact that lawyers know: every real contract is incomplete. It forgets things. The question that matters becomes who has the right to decide about what was left out. The two of them called this the **residual right of control**, and assigned it to whoever owns the asset [@hart2016, p. 372-373].

Hart's example is a power plant that settles next to a coal mine. The contract speaks of quantity and price, and forgets the ash content. Years later, the mine prefers to deliver coal with more ash. It is within its rights. The plant has nowhere to go, and the mine can charge dearly for a change [@hart2016, p. 373-374].

Swap the mine for the ERP supplier and the ash for a column. The reading below is this lesson's.

| Class | What is written | Who decides about the rest |
|---|---|---|
| A | the promised use, by type of contract | the supplier, within what it promised |
| B | documentation, and no formal promise | the supplier, held back by its own reputation |
| C | nothing | the supplier, owing you nothing |
| D | a warning not to use it | you, at your own risk, on an asset that is not yours |

The theory helps to see three things. **Level A is incomplete too.** The contract covers fields and meaning, and is silent on speed, on the price of the service and on the pace of change. **The distance between A and B is smaller than it looks**, because reputation holds as well: breaking a function used all over the world would cost customers. **And whoever settles next to the mine should know this beforehand.** A company can accept a C with its eyes open. What the theory condemns is the surprise.

It has a limit too. Hart models two parties who bargain. A furniture maker does not renegotiate with SAP: it chooses between using, going round and leaving. Its power shows up in a group, in the suggestion channels and the customer associations.

## From three tiers to four grades, and the stated reason
Until 2025, SAP taught a three-tier model: the first with released interfaces only, the second for bridges, the third for classic code. The current material says that it was retired, and tells why. The clean core message had become all or nothing, "either you are clean or you are not". That did not fit old interfaces which, with no contract, were quite stable, nor companies that are not going to throw their own code away [@sapcurso]. The announcement is dated 12 August 2025 [@sapniveis].

The change deserves two readings. In the generous one, the supplier listened to its users and swapped a yes or no for a scale. In the suspicious one, the scale draws customers with old code into the conversation about the new platform, which is a product for sale. Both fit in the same text. The announcement itself recommends a strategy that starts with SAP's platform [@sapniveis].

Outside the supplier, grading is much older. In 2001, Brehm, Heinzl and Markus were already describing a range of options between configuring and modifying, with consequences for risk and for upgrades [@brehm2001]. A review from 2024 gathered 137 definitions from 26 papers and saw the shift: for the ERP installed on site, people spoke of changing the code; for the ERP in the cloud, they speak of interfaces and integration [@abendroth2024, p. 17]. Choosing between configuring, extending and modifying belongs to [aula:nucleo]. This lesson begins afterwards: the extension exists, and you need to know what it leans on.

## Four confusions that cost meetings
**Clean does not mean "no extensions".** A company with 60 A extensions has a cleaner core than one with three Ds.

**"Side by side" is not a grade.** One SAP training page says that an extension on another platform "is always stable" and is not affected by new versions [@sapestrategia]. The page on grades says something else: the worst technology used is what counts, inside or outside [@sapcurso]. Both are official, and the second is the one that describes the risk. A program at the side that calls an internal function over a remote connection breaks on the same Monday as the one inside.

**A grade is not a priority.** It tells the size of the exposure. You still have to multiply by what the extension does and by who depends on it.

**A grade is not for ever.** SAP warns that an internal object can be reclassified to B or to D [@sapcurso]. The extension changes grade with nobody touching it. How often that happens, in practice, is what the part "Line by line" measures.

# imagine
## The market gets the wiring right and hides the landlord
The four fridges cool equally well, and only the connection tells the future. That is the whole idea. Three things were left out of the picture.

**Whoever makes the promise also decides when to change.** In the market, the management installed the socket and set the date for the works. It can say that the new socket is the only safe one, and it can also charge for it. The stallholder is not wrong to ask who gains from the change.

**Splicing into the cable was sometimes the only way.** If the market took three years to install the socket, and the fish arrived every morning, the stallholder who drilled the wall saved her stall. Calling it slovenly wipes out the useful question: why did the socket take so long?

**The bill for the works does not go to whoever drilled.** When the wall is opened, the person who spends the night there is the market's electrician. The one who gained from the hole and the one who pays for it are different people. Almost every quarrel about extensions has that shape.

# preveja
## The average looks fair, and measures something else
The question in the first pass had a lure: nine good parts out of ten. The average seems to reward the effort. It fails for two different reasons.

The first is about meaning. An extension stops when **any** of its points stops. It is a chain, and not a bag of marks.

The second is about measurement. The letters have an order and no distance. Nobody said that A to B is as far as C to D.

::: teorema The worst grade survives a change of numbers; the average does not
Let $f$ be any way of swapping letters for numbers that respects the order $D < C < B < A$. Comparing two extensions by the **minimum** gives the same result for every $f$. Comparing them by the **average** can be reversed from one $f$ to another.
:::
::: demonstracao
Minimum: since $f$ rises with the grade, $\min f(c) = f(\min c)$. Comparing $f(\min c)$ for two extensions is comparing the two worst letters, whatever $f$ may be.

Average: one example settles it. Extension $X$ has one A point and one D. Extension $Y$ has two C points. With $A = 4$, $B = 3$, $C = 2$, $D = 1$, the average of $X$ is 2.5 and that of $Y$ is 2: $X$ wins. With $A = 4$, $B = 3.9$, $C = 3.8$, $D = 1$, the order of the letters is the same, the average of $X$ is 2.5 and that of $Y$ is 3.8: $Y$ wins.
:::

A spreadsheet that averages letters is measuring the choice of whoever set the numbers. That holds for grades of risk, of satisfaction and of maturity.

## Three predictions to test before you open the list
**"The Ds are the most used, because they were born of urgency."** Perhaps. There are also Ds that nobody has run for years. Sebastian Eder and colleagues measured two years of use of a reinsurer's system: 25% of the methods were never executed [@eder2012, p. 1107]. It is one system, written in C# for the company itself, by a small team, and not an ERP. It is a reason to measure yours, and not an estimate of yours.

**"Whoever asked for it knows what is used."** The same group reports, from an earlier study of theirs, that for over 70% of the features with no use at all the people responsible were surprised to learn it [@eder2012, p. 1102].

**"The automatic check finds everything that matters."** It finds what is written in the code. It does not see the outside report that connects straight to the database, nor the spreadsheet that writes through an old connection. Ask first who comes in by the side door.

# rodar
## The worst grade does not count how many parts can fail
The minimum is a good rule for triage and a poor measure of risk. The program below gives each class a chance of breaking in a new version. **The chances are invented.** The extension stops if at least one part breaks, and the parts are treated as independent.

```python rodar
chance = {"A": 0.01, "B": 0.04, "C": 0.25, "D": 0.60}


def stops(parts):
    survives = 1.0
    for grade, how_many in parts.items():
        survives *= (1 - chance[grade]) ** how_many
    return 1 - survives


extensions = {
    "label": {"A": 9, "D": 1},
    "freight": {"C": 1},
    "purchase": {"B": 40},
    "notice": {"A": 10},
}
for name, parts in extensions.items():
    grade = max(parts)
    total = sum(parts.values())
    risk = f"{stops(parts):.0%}"
    print(f"{name:9} grade {grade} parts {total:2} stops {risk:>4}")
```

The rule puts purchasing (B) above freight (C). The sum says that purchasing stops far more often: 80% against 25%. It has forty small parts, and one failure stops everything. Change the numbers, and the order changes. What does not change is the lesson.

::: teorema How many good parts equal one bad one
If a part of a good class breaks with chance $b$ and one of a bad class with chance $r > b$, and the breaks are independent, an extension made only of good parts is more likely to stop than one with a single bad part when the number of parts $n$ satisfies
$$ n > \frac{\ln(1 - r)}{\ln(1 - b)}. $$
:::
::: demonstracao
The first stays alive with chance $(1-b)^n$, and the second with chance $1 - r$. The first runs more risk when $(1-b)^n < 1 - r$. Take logarithms and divide by $\ln(1-b)$, which is negative: the inequality turns round.
:::

With $b = 0.04$ and $r = 0.25$, the limit is 7.05: from eight B parts onwards, the chance of stopping passes that of one C. Independence is a strong assumption. A new version usually touches one piece of the product, and breaks several neighbouring parts together. That lowers the chance of "at least one" and raises the damage when it happens.

So is SAP's rule wrong? No: it answers another question. The grade says **what kind** of thing the worst dependency is, and that is enough to decide what to mend first **inside** the extension. To compare extensions, take the count along too. The honest record has three columns: worst grade, how many parts at that grade, how many parts in all.

## Jatobá's 36 days, worked out again with what nobody uses
The decision in the first pass spent 36 days taking six Ds to B and saved 42 days per version. It was never compared with a route that was not on the table. Suppose that measuring use shows 15 of the 60 extensions with no run at all: three A, six B, four C and two D. Retiring each one costs a day, with a stored copy and a notice.

```python rodar
counts = {"A": 12, "B": 22, "C": 18, "D": 8}
days = {"A": 0.5, "B": 1, "C": 3, "D": 8}


def testing(portfolio):
    return sum(portfolio[g] * days[g] for g in portfolio)


def row(name, portfolio, spend):
    saved = testing(counts) - testing(portfolio)
    versions = f"{spend / saved:.1f}" if saved else "-"
    days_now = testing(portfolio)
    print(f"{name:22} {days_now:6.1f} {spend:6} {versions:>5}")


print(f"{'plan':22} {'tests':>6} {'spend':>6} {'pays':>5}")
row("as it is", counts, 0)
row("six D to B", {"A": 12, "B": 28, "C": 18, "D": 2}, 36)
row("everything to A", {"A": 60, "B": 0, "C": 0, "D": 0}, 720)
used = {"A": 9, "B": 16, "C": 14, "D": 6}
row("retire 15 unused", used, 15)
better = used | {"B": 20, "D": 2}
row("retire 15, 4 D to B", better, 15 + 24)
```

```svg alt="Three bars: as it is, 146 days of testing; six D to B, 104 days with 36 spent; retire 15 and take four D to B, 82.5 days with 39 spent" legenda="The length of the bar is the testing paid for in every version. The figure in yellow is paid once. The two plans below cost almost the same."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">days of testing in each version</text><text x="20" y="52" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">as it is</text><rect x="20" y="60" width="248" height="20" rx="4" fill="#fb8b8b" opacity=".85"/><text x="276.2" y="76" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">146</text><text x="384" y="52" font-size="15" text-anchor="end" fill="#facc15">spend: 0</text><text x="20" y="110" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">six D to B</text><rect x="20" y="118" width="177" height="20" rx="4" fill="#6aaeff" opacity=".85"/><text x="204.79999999999998" y="134" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">104</text><text x="384" y="110" font-size="15" text-anchor="end" fill="#facc15">spend: 36 days</text><text x="20" y="168" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">retire 15, four D to B</text><rect x="20" y="176" width="140" height="20" rx="4" fill="#34d399" opacity=".85"/><text x="168.25" y="192" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">82.5</text><text x="384" y="168" font-size="15" text-anchor="end" fill="#facc15">spend: 39 days</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">the shorter bar is the better one</text></svg>
```

Read the two rows that spend almost the same. "Six D to B" uses 36 days and brings testing down from 146 to 104. "Retire 15, and take the four most urgent Ds to B" uses 39 and brings it down to 82.5. Three more days buy 21.5 fewer days **in every version**. And the row "everything to A" needs more than six versions to pay for itself, if nothing changes along the way.

The figures are invented, and the proportion of a quarter unused came from a system that is not an ERP. What the example shows is the order of the questions: **does anyone use it?** comes before **what grade is it?** Rebuilding a dead extension to perfection is the cleanest and most useless spending on the list.

The care needed is with what looks dead. The year-end report runs once in twelve months. The emergency routine never runs, and exists for the bad day. In the reinsurer's study, part of the unused code was exception handling [@eder2012, p. 1109]. Three months of silence do not authorise you to delete: they authorise you to ask.

## Waiting for the released interface has a price per version
"We will not touch it now, because SAP is bound to release an interface." The sentence can be wisdom or delay. A short sum separates the two.

Suppose the final destination is level A, and that it becomes possible only when the interface comes out. Call $q$ the chance that it comes out by the next version. There is an intermediate step, the classic function, which costs $K$ days now and saves $s$ days of testing per version. Whoever waits is hoping not to pay $K$.

::: teorema When waiting is worth it
If $q$, $K$ and $s$ do not change from one version to the next, waiting pays only when
$$ q \cdot K > s. $$
:::
::: demonstracao
Compare taking the step today with waiting one version and then deciding in the same way. Whoever waits pays $s$ more days of testing. With chance $q$, the interface came out, and the $K$ days of the intermediate step are not spent. With chance $1 - q$, they are spent all the same, only later. The expected balance of waiting is $qK - s$. If it is negative, waiting once is not worth it. Since the situation at the next version is identical, waiting twice is not worth it either, nor three times.
:::

Put in Jatobá's days. The costs for C and B are new and invented.

| Step | Costs $K$ | Saves $s$ per version | Wait only if the chance is above |
|---|---|---|---|
| D to B | 6 | 7 | never: $7/6$ is more than 100% |
| C to B | 5 | 2 | 40% |
| B to A | 15 | 0.5 | 3% |

The table turns a matter of taste into three rules. **D does not wait.** Testing for a single version already costs more than the repair. **C depends on information**, and the information exists: is there an open request with the supplier? Does the successor appear on the list? **B almost always waits**, and that is why taking every B to A is the most expensive and least urgent piece of the plan "everything to A".

The sum leaves two things out. A D that writes where it should not can spoil data today, and that only strengthens the first row. And $q$ is a guess. If the board cannot say where it came from, use zero.

## Buying tests instead of buying a grade
There is a third lever that the debate about grades hides. The D's 8 days are not a law of nature. They are the cost of testing **by hand**. An automatic test with three deliveries, one of them printed twice, runs in minutes at every version.

Suppose that building this test costs 5 days and brings testing down from 8 to 3. It pays for itself in one version, like the move from D to B. And it works for any grade: a B with forty parts gains more from an automatic test than from a better letter.

What it does not do is remove the risk. The test tells you that something broke. The extension still leans on something the supplier may change and, if it writes to a table that is not its own, it still skips checks every night. So the suggested order is: first remove what **spoils data**, automate the testing of what has **many parts**, and raise the grade of the rest when there is another reason to touch it. This is the lesson's opinion, resting on the sum, and not on a study.

## The work of testing is a stock as well
Exceptions come in and go out. If 2 come in each month and each stays 15 months on average, the company lives with 30, even if nobody ever decided to have 30. That is Little's law, which [aula:littleproc] proves: the stock is the inflow times the stay. To lower the stock there are only two levers, accept fewer or shorten their life. A board that discusses every request and never discusses the **exit** is pulling only one of them.

# linhas
## Did level A keep its promise? A count across three versions
SAP publishes the list of released objects in one file per version, in an open repository [@saplista]. The files can be compared, and you can ask: of what was released in version 2022, how much is still released in 2025? We downloaded the files on 30 December 2026 and matched the objects by type and name. **The count is this lesson's, and not SAP's.**

::: experimento From version 2022 to 2025, second feature pack
Files `objectReleaseInfo_PCE2022.json` and `objectReleaseInfo_PCE2025_2.json`. Objects with the state "released" in the first: 12,594.

| Situation in the 2025 file | Objects | Share |
|---|---|---|
| still released | 12,272 | 97.4% |
| marked as deprecated | 38 | 0.3% |
| no longer listed | 283 | 2.2% |
| another state | 1 | under 0.1% |

Among the types a program usually calls, the share no longer listed was 1.0% for data views, 2.4% for class interfaces, 2.8% for classes and 4.4% for attachment points.
:::

```svg alt="A hundred squares: ninety-seven solid green, two dashed red and one yellow" legenda="Each square is worth 1% of the 12,594 objects released in version 2022. The yellow one is rounded up: it stands for 0.3%. No longer listed is not the same as broken."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">out of every 100 released in 2022</text><rect x="30.0" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="339.6" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="356.8" y="38" width="12" height="12" rx="2" fill="#34d399"/><rect x="30.0" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="339.6" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="356.8" y="56" width="12" height="12" rx="2" fill="#34d399"/><rect x="30.0" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="339.6" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="356.8" y="74" width="12" height="12" rx="2" fill="#34d399"/><rect x="30.0" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="339.6" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="356.8" y="92" width="12" height="12" rx="2" fill="#34d399"/><rect x="30.0" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="47.2" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="64.4" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="81.6" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="98.8" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="116.0" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="133.2" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="150.4" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="167.6" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="184.8" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="202.0" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="219.2" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="236.4" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="253.6" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="270.8" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="288.0" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="305.2" y="110" width="12" height="12" rx="2" fill="#34d399"/><rect x="322.4" y="110" width="12" height="12" rx="2" fill="#3a3214" stroke="#facc15" stroke-width="2"/><rect x="339.6" y="110" width="12" height="12" rx="2" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 2"/><rect x="356.8" y="110" width="12" height="12" rx="2" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 2"/><rect x="30" y="142" width="12" height="12" rx="2" fill="#34d399"/><text x="50" y="153" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">97 are still released</text><rect x="30" y="166" width="12" height="12" rx="2" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 2"/><text x="50" y="177" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">2 are no longer listed</text><rect x="30" y="190" width="12" height="12" rx="2" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="50" y="201" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">fewer than 1 became obsolete</text></svg>
```

Some cautions about these figures. **Leaving the list is not breaking.** Of the 283, 110 are of a single type that is not a programming interface, and 28 reappear with the same name under another type. Several may have been listed by mistake in 2022. **Staying on the list is not working the same way**: the file gives the state, and not the behaviour. **It is the supplier's word about itself**, published by the supplier. The 2022 file may have been corrected after it was published. And three versions are a short window.

That said, the result is informative. The promise of level A is strong and **is not absolute**. Whoever has 100 released points of contact can expect, over that interval, two or three cases to look at, on average. That is little work, and it is not zero. Plan the check before each version even for A extensions.

## Level B, with no contract, did not lose a single one
If the formal contract is what separates A from B, classic interfaces ought to be less reliable. SAP's repository keeps the old versions of the file that lists the classic ones. We compared the one from 31 July 2025, two weeks before the levels were announced, with the one from 22 December 2026.

::: experimento Seventeen months of classification
| State in July 2025 | Objects | In December 2026 |
|---|---|---|
| classic | 7,676 | all 7,676 are still classic |
| do not use | 479 | 458 remain, 20 left the list, 1 became classic |

In that period 1,093 new classic ones came in, and 15 "do not use" marks.
:::

No classic interface on that list lost its place. The two results cannot be compared directly: here it is 17 months, and for level A it is three versions of the product; one list is curated by hand by specialists, and the other comes out of the system. And a stable classification may mean only that nobody reviewed it.

Even with these cautions, the figure weakens an argument common in proposals: that B is "almost C" and has to go soon. So far, on the supplier's own word, B has been a stable place to stay. It also shows the direction of travel. The list grows by **promotion**: objects that were C yesterday, because they were not listed, are B today. It is worth running the check again before spending a day on a C extension.

## The list grew, and almost everything that grew is a data type
Released objects went from 12,594 to 43,611. A presentation would say "three and a half times more interfaces". Set one type apart: data elements, which describe fields, went from 1,070 to 24,994. Without them, the growth is from 11,524 to 18,617, or **62%**. That is real growth, and much smaller than the headline suggests.

For whoever decides, the question is never how many objects there are. It is whether there is one **for your case**. The list helps with what will not be released: 619 objects are in that state, and 602 carry a successor or the name of a concept that replaces them. With deprecated objects the file is less generous: of the 310, only 99 carry that path.

The other file, the one for classic interfaces, lists 8,770 objects at level B and 473 marked as "do not use", which lead to D. More than half of the classic ones are functions, 4,790. Level B is large because the product's history is large.

## What other platforms learned from the same door
SAP is not the first to live with customers who use what they should not. Three ecosystems were studied or documented in more detail.

**Eclipse.** John Businge, Alexander Serebrenik and Mark van den Brand analysed 467 third-party extensions, with 1,447 versions. Those that depended only on public interfaces had a very high rate of compatibility with new versions, compared with those that used at least one internal interface. Then came the surprise: **recent** extensions that used internal interfaces also did well, because they leaned on **old** internal parts, and not on newly created ones [@businge2012a]. In another paper, with 288 extensions, the same group found a high chance of compatibility when only old internal parts were used [@businge2012b].

That suggests a refinement that SAP's scale does not have: **within C, the age of the object matters**. An internal table that has not changed for twenty years and one created in the last version get the same letter. The suggestion is this lesson's. The changelog that SAP promises for internal objects [@sapcurso] would allow it to be tested with the product's own data.

**Android.** Li Li and colleagues examined 17 versions of the Android code. At each version some of the inaccessible interfaces disappear, from almost none to 62.9% of the internal ones [@li2016, p. 415]. We added up the figures in their chart for the hidden interfaces: over the 16 version steps, 1,786 were removed and 382 became public [@li2016, p. 417]. For each one promoted, almost five vanished. "I will use it now, and one day it will be official" is a poor bet, in that ecosystem.

**Java.** The language's project divided internal interfaces in two: those used for convenience, closed soon, and the critical ones, which had no replacement and stayed open until there was one [@jep260]. The closing came in stages: a warning in version 9, in 2017, blocking by default in 16, in March 2021, and in 17 the end of the general option that relaxed the rule [@jep403].

| | What happens to those who use the internal part | Who sets the pace |
|---|---|---|
| Android | since version 9 there are lists: blocked, blocked depending on the target version, tolerated with no support [@androidlistas] | the platform, at run time |
| Java | a warning, then a block, years apart | the platform, at run time |
| SAP, private edition | a grade and a finding; the customer chooses whether to block [@sapatc] | each company |

The last row explains why the matter reaches the board. In Android and Java, the platform closed the door. In SAP's private edition the door is still open, and **the decision to close it was handed to you**. That is freedom, and it is also political work that the supplier did not want to do.

## A warning with no date becomes wallpaper
The automatic check reports B as information, C as a warning and D as an error [@sapcurso]. It can also block a program with an error or a warning from being transported, if the company switches that on [@sapatc].

Google's engineering book separates two ways of retiring a part. A notice with no deadline serves to advertise the alternative, and hardly moves those who already use the old one. Retirement with a date does move them, provided somebody helps with the change [@wright2020]. It is a company's account of itself. What the studies say about those who ignore warnings is in [aula:paralela].

Brittany Johnson and colleagues interviewed 20 people who program about checking tools. All found them useful. False alarms and the way warnings are presented were among the reasons for not using them [@johnson2013]. Add that to the first run of a check on a twenty-year-old system, with thousands of findings, and the reaction is predictable: nobody opens the list in the second week.

The known way out is to freeze the past and protect the future. SAP recommends recording exemptions or a baseline for old code and applying the rule to what is new [@sapatc]. Add two columns to the exemption, owner and date, and it stops being a pardon and becomes a plan.

## What the check does not reach, and how much to read by hand
SAP's own guide of examples contains an instructive case. A read command with the table's name written as **text**, put together on the spot, gets through compilation with no finding, even when the table is not released. The error appears only when the program runs, in the restricted version of the language [@sapnuvem]. A check that reads the code at rest has the same limit: it does not know what value a text will have at three in the afternoon.

This is not laziness on the part of the tool's makers. Deciding what any given program will do, without running it, is impossible in the general case. Every check of this kind chooses between warning too much and warning too little.

A sample read by people gives the measure of what escapes. Draw 30 extensions that the check approved and read each one for half an hour. If none has a problem, what can be said?

$$ (1 - p)^{30} = 0.05 \;\Rightarrow\; p = 1 - 0.05^{1/30} \approx 9.5\% $$

If the share of wrong approvals were larger than 9.5%, the chance of finding none in 30 would be under 5%. It is the rule of thumb of "three divided by the sample size". Fifteen hours of reading, and the honest sentence for the board is ready: "the check may be wrong in up to one case in ten, and we found none". Finding nothing in 30 is not the same as there being nothing in 200.

## Write the exception for whoever will remove it
SAP suggests a board that records the reason for each deviation, so that somebody can take it out when the product gains the function [@sapestrategia]. The record is usually born for the audit. Write it for another reader: the person who, three years from now, will want to delete the extension and will be afraid to.

She needs six lines, which "Your turn" fills in with a case: what decides the grade; what the company loses if the extension stops; who notices first; which condition allows its removal; how to test that it worked; and who signed for the risk until then.

Do noted exceptions leave? Bavota and Russo looked at comments in which people themselves admit a temporary solution, in 159 projects. The number grows over time, because more come in than go out [@bavota2016]. Jiakun Liu and colleagues, in seven machine learning projects, measured the half-life: from 36 to 463 days depending on the project. The most common types were removed, for the most part, by whoever wrote them [@liu2021, p. 4, 21]. These are comments in open source code, and not ERP extensions. The second finding deserves attention all the same: if whoever writes the note is the one who cleans up, **a person's departure turns their exceptions into permanent ones**. That is the subject of the next scene.

# quebre
## The board with the names
Celeste coordinates the upgrade project at Móveis Jatobá. The directors want to see progress, and she puts on the wall a table that anyone understands in two seconds:

| Who wrote the program | D extensions |
|---|---|
| Olavo | 6 |
| consultancy, from 2019 | 2 |
| Bia | 0 |

The intention is good: without a name, nobody acts. The following week, Olavo hands in the classification of two new reports. He marked both as B. Dandara opens the code and finds, in each of them, a read of an internal table. They should be C.

In twelve years, he had never got one of those wrong. **The board did not mend a single extension. It spoiled the spreadsheet.**

### The sum that was missing from the wall
Dandara does not argue about whether Olavo is good. She asks Celeste for ten minutes and brings the 60 extensions split by another column: the deadline the area gave when it asked.

| | Asked for with under a week | Asked for with a normal deadline |
|---|---|---|
| Olavo | 12, of which 5 D | 33, of which 1 D |
| consultancy | 3, of which 1 D | 2, of which 1 D |
| Bia | none | 10, no D |
| **Total** | **15, of which 6 D (40%)** | **45, of which 2 D (4%)** |

```svg alt="Two groups of squares: fifteen urgent requests, six with a cross; forty-five requests with a normal deadline, two with a cross" legenda="Each square is one extension. The cross marks the Ds. The groups separate the deadline given, and not who wrote the program."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="92" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">under 1 week</text><text x="282" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">normal deadline</text><path d="M180 14V190" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><rect x="34" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M38 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="58" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M62 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="82" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M86 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="106" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M110 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="130" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M134 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="34" y="66" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M38 70l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="58" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="82" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="106" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="34" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="58" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="82" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="106" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M200 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="217" y="42" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M221 46l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><rect x="238" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="42" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="217" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="238" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="66" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="217" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="238" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="90" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="217" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="238" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="114" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="217" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="238" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="259" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="301" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="322" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="343" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="364" y="138" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="92" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">6 in 15: 40%</text><text x="286" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2 in 45: 4%</text><rect x="40" y="204" width="16" height="16" rx="3" fill="#fb8b8b"/><path d="M44 208l8 8m0-8l-8 8" stroke="#0f1419" stroke-width="2.5"/><text x="64" y="217" font-size="15" text-anchor="start" fill="#a9b7c6">grade D</text><rect x="210" y="204" width="16" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="234" y="217" font-size="15" text-anchor="start" fill="#a9b7c6">other grades</text></svg>
```

Olavo wrote 45 of the 60. In proportion, 13% of his are Ds, against 40% of the consultancy's. And with a normal deadline he got one wrong in 33. What goes along with the D is the short week. The board was blaming whoever answered the phone.

The sum has limits, and Dandara states them before somebody finds them. There are few cases. An urgent request may also be a hard one. And Bia arrived a year ago, when the rule already existed. The table suggests where to look. It does not prove that haste caused the D. The figures are invented.

### What each person is defending
**Celeste** is defending progress. She has seen a list with no owner grow old for two years. She does not want to humiliate anyone, and it startles her to hear that the wall did.

**Olavo** is defending twelve years. All that time, the praise in the company was "Olavo sorts it out", and sorting it out meant getting in wherever he could. The new rule calls D what the end-of-year party used to call heroism. He says none of this. He says that the check "has a lot of false alarms", and that is partly true.

**Murilo**, the commercial director, asked for 11 of the 15 urgent ones. He is not on the wall and does not know that it exists.

### Three possible walls
Dandara proposes changing the table, and the two of them talk over what each option charges.

**By who asked.** It is fairer to whoever wrote the programs, and it moves the target of the shame. Murilo would react as Olavo did, with more power: he would ask for exceptions for his own.

**With no owner at all, the total only.** Nobody gets hurt. And Celeste's problem returns: 8 is a number that wakes nobody up.

**By process, with the cost and the next action.** "Label: 8 days per version; move the mark to a table of our own; Rosa and Olavo; 14 March." Each line has people in it, tied to the repair and not to the sin. The price is that it takes more work to keep up to date, and the directors have to read eight lines instead of a podium.

The third one stays. Celeste adds a column that is hers: "deadline given with the request". It is not there to accuse. It is the only one that changes next year.

That leaves Olavo. Dandara makes no speech. She brings him the two reports, in private: "these two read an internal table. By the rule they are C. What am I not seeing?". He looks, takes his time and corrects the letters. Then she asks what he would do about the six. He knows by heart which one brings invoicing down if somebody touches it the wrong way. That was in no record at all.

### What research helps to understand, and where it stops
Jennifer Marr and Stefan Thau studied what happens to the performance of people who lose status. In professional baseball, the drop hit those who had been at the top, and not those lower down. In an experiment, affirming the person's worth restored their performance [@marr2014]. We read the abstract, and a baseball player is not a programmer. The hypothesis to take to Jatobá is modest: the same wall weighs differently on the person who was the reference in the house, and asking Olavo for what only he knows may be worth more than consoling him.

Hal Varian helps with the rule. He models systems that depend on the effort of several people. In the weakest-link case, he shows that charging the damage to whoever failed does not, as a rule, produce the right effort: you have to define beforehand what care is due, and hold responsible those who fell below it [@varian2006, p. 4 of the PDF]. In the language of a board: **"whoever broke it pays" does not work; "this was what we agreed, and here is what was not done" works better.** It is a model, with people who calculate. It serves as an argument against the board of names and in favour of a rule written before the urgent request arrives.

What happens to a number once it becomes a demand is the subject of [aula:goodhart]. The scene above is a case of it.

::: exercicio Two minutes with Murilo
You are going to speak to the commercial director, who asked for 11 of the 15 urgent extensions. He does not know what a clean core is. Write what you would say, in no more than six sentences, ending with a request he can accept or refuse. Do not use "D", "C" or "technical debt".
:::
::: solucao
One way: "Murilo, in October the system changes version, and we spend 8 days testing each program that writes where it should not. There are eight of them, and six were born of requests with under a week's notice, many from your area. At the time the sale was worth the rush, and nobody told you the cost. I would like to agree on something from now on: when it is truly urgent, we do it, and you sign at the same time for the date on which it will be done properly. If the date passes, the matter goes on your agenda, and not ours. Shall we try that until June?"

**Marking, from 0 to 5.** Speaks in days or in a consequence he recognises (1). Recognises that the request made sense (1). Admits that the technical area gave no warning (1). Makes a concrete request, with a deadline, that can take a no (1). The solution makes whoever asks share in the cost (1). Take off two points from anyone who brings the list of 11 as evidence against him.
:::

**One step up.** A principal distrusts any ranking with people's names from which the column of who asked is missing. A director asks the uncomfortable question: for twelve years, who in this room thanked Olavo for stepping over the rule that now condemns him? The D on the wall is also a grade for the board, which paid for the haste with praise and sent the bill to the upgrade team. Mending the eight extensions takes weeks. To stop manufacturing the ninth depends on whoever says "it is for Friday".

## When heavy adaptation meets a large programme
Quebec's road insurance and licensing agency replaced old systems with an ERP from SAP and a digital counter. The trade press summed up the report of the inquiry commission, chaired by a judge, like this: the first phase went reasonably well, and the second, with licences and vehicles, at the heart of the agency's mission, called for a high degree of adaptation of the ERP. The commission placed the start of the money problems there [@register2026].

The figures were set out by researchers at HEC Montréal. The first delivery was budgeted at 122 million Canadian dollars and came out at 117. The second, at 97 million, was re-estimated at 416: more than four times [@hec2026, p. 9]. The system went live in February 2023 with 6% of the final tests unfinished [@hec2026, p. 9].

It is tempting to write "they adapted too much, and it broke". That cannot be isolated. In the same phase the scope grew, the business rules were poorly documented, and people were in short supply [@register2026]. The researchers read the case through governance: controls that existed on paper and stopped nothing [@hec2026]. For this lesson, something more useful than a moral is left: **the part that is most the company's own is the one the standard product covers worst, and the last that anyone agrees to standardise.** There, "clean core" gives no answer. The honest question is whether that part should be inside the ERP at all.

The commission's site refused automated reading of the report. What is here comes from the news story and the academic note, and not from the report.

## A figure that has been walking about on its own for decades
"When 5% of the package's code is modified, the cost of implementation goes up fivefold." The sentence appears in a Brazilian dissertation from 2003, which quotes it from a textbook on information systems [@souza2003, p. 58]. The rule is round and memorable. We did not find, in the dissertation or in this search, the study that measured it: how many companies, which package, the cost of what.

Do not use it in a proposal. What has been measured is humbler. In a survey of 30 of the largest manufacturers operating in Brazil, 80% put parameter setting and customisation in the two highest levels of difficulty, and 57% did so for adapting to the country's economy and legislation [@oliveira2012, p. 602]. It is the opinion of technology managers, in 2006. It is a reminder that part of what gets called a whim is, in Brazil, the law.

And not every misfit is real. Van Beijsterveld and Van Groenendaal followed four small and medium-sized companies and separated the **actual** misfit from the **perceived** one. Often the companies changed the system to solve the second kind, with no need [@beijsterveld2016]. Four cases, read in the abstract. The question that remains works for any request: does the system not do it, or does it do it another way?

## Who gains when the grade goes up
Taking everything to A would cost Jatobá 720 days. Somebody would sell those days. The consultancy gains from the project, the supplier gains from the subscription to the extension platform, and the internal team gains a new technology on its CV. None of these interests is ugly. They all push in the same direction, and that is why they need to be said aloud.

Moving an extension to the supplier's platform swaps one rope for another. It lowers the dependence on the **version** of the ERP and raises the dependence on the **platform**, with a price, limits and a calendar of its own. How to measure that rope is in [aula:lockin].

The route at the side also brings defects that did not exist inside. What was a single write becomes a conversation between two systems. The call may be answered and the reply lost: [aula:falhaparcial]. The message may arrive twice: [aula:outbox]. The connection may drop at 10 pm: a service that is up 99.5% of the time, called by another at 99.9%, leaves the pair at 99.4%, if the outages are independent. That is about 52 hours a year, against 9 for the ERP alone. For the notice to the customer, it makes no difference. For the credit check in the middle of an order, it does.

## Medicine has studied why nobody removes what is no longer of use
Anyone who has tried to delete an old extension knows the scene: everybody agrees that it should not exist, and nobody presses the button. Another profession has the same difficulty, with far more serious consequences, and has researched it. Kristen Anderson and colleagues brought together 21 studies on what helps and what hinders prescribers in stopping medicines that are no longer suitable. They found four themes [@anderson2014].

| Theme in the study | In the prescription | In the extension (this lesson's analogy) |
|---|---|---|
| awareness of the problem | not noticing that the medicine no longer fits | nobody measures use |
| inertia | knowing, and not acting, because stopping seems worth less than carrying on | "it works, leave it" |
| confidence in one's own ability | not feeling sure enough to change what somebody else prescribed | "Olavo built it, only he knows" |
| feasibility | lack of time, of support and of routine | there is no working day set aside for removal |

Inertia is the most instructive. Fear of unknown consequences appeared in 15 of the 22 papers in the review. And one way of not deciding is to **hand the decision back to whoever prescribed**, even when that person no longer follows the case [@anderson2014]. In a board, this is called "we need to hear whoever asked for it", and whoever asked left in 2021.

The analogy has a clear limit. A medicine acts on a body, and an extension can be recreated from its copy. The mistake of removing a program can almost always be undone, and that is good news: **what makes removal possible is a cheap way back**. Switch off before you delete. Leave the extension switched off for a whole business cycle, with the copy stored and a phone that somebody answers. Whoever rings teaches you more about use than any meeting.

The second lesson is about where to start. If each theme calls for a different remedy, a general notice by message solves none of them. Lack of awareness calls for measurement. Inertia calls for a date. Lack of confidence calls for Olavo beside whoever is going to touch it. Lack of time calls for days in the plan, with a name.

## Why the extension exists changes what to do with it
The grade says what the extension leans on. The other half is missing: why it exists. Three reasons cover almost everything, and each one ages in its own way.

**The law requires it.** In Brazil this group is large. The difficulty of adapting the ERP to the economy and the legislation appears in the survey of manufacturers cited above [@oliveira2012, p. 602]. A tax extension has a date of birth and, at times, of death. The product usually absorbs the rule later. Keep the rule that justified it and the period in which it holds, as in [aula:ibscbs]. If the rule was repealed, the extension is a candidate to leave, whatever its grade.

**The company does it differently, and that brings customers.** Jatobá accepts orders with wood chosen by the customer, plank by plank. No product will cover that. This is the extension that deserves the expensive days: take it to A, with an automatic test, and keep somebody who understands it.

**It has always been like this.** A report with the columns in another order, a screen with the department's old name. The conversation here is not technical. Ask what would go wrong if it vanished on Monday. Often the answer is a person who would lose a habit, and that has weight: she deserves notice, help and time, and not an extension for ever.

| | A or B | C or D |
|---|---|---|
| **Law** | keep it, with the date of the rule | mend it now: an error here becomes a fine |
| **Difference** | look after it well | invest: this is where the days pay most |
| **Habit** | let it go at the next version | remove it first |

The bottom right-hand corner is where Jatobá ought to begin. Those are high-risk extensions that serve neither a law nor a customer. Whoever classifies them as "difference" has to show the customer. The matrix is this lesson's, and the predictable error is that every request turns into a difference: ask another area to check.

## When an assistant writes the extension
The announcement of the levels already sells an assistant that generates clean ABAP code [@sapniveis], and the repository offers the list of interfaces in a shorter format, made for language models [@saplista]. It is good news, with a hidden bill.

If writing an extension goes from ten days to two, the area will ask for more. The bottleneck moves from writing to what the assistant does not do: deciding whether the extension should exist, testing it with Rosa and removing it one day. Go back to Little's law. With the same length of stay, doubling the inflow doubles the stock, **even if every one of them is born an A**. And an A extension also gets tested, also confuses newcomers and also outlives whoever asked for it.

That is why the entry rule needs a question that is not technical: who will miss this two years from now? We did not find a measurement of the effect of these assistants on the number of ERP extensions. The reasoning is this lesson's, and the count is possible in any company that keeps the creation date.

## Five defects that get past the board
**The bridge that launders the grade.** Somebody wraps an internal table in a house function and uses the function in the new extension. The new extension's check comes out clean. The dependency changed address. Give the bridge its own grade, and count who crosses it.

**The frozen grade.** The spreadsheet is from March. SAP's list is from September. Keep, next to the grade, the version of the list that produced it.

**The exception with no exit.** "Until there is a released interface." Who checks whether there is one yet? Without a person and a date, the condition is never tested.

**The extension split to lower the bill.** A D with ten parts becomes nine As and one D. The dashboard improves, and the risk is the same. Count the processes affected as well.

**The rule that pushes people out.** With the inside route forbidden, the area builds a spreadsheet that reads from the ERP and writes somewhere else. The core's grade improves, and the process becomes more fragile. Research on workarounds sees in them, at times, the rehearsal of a planned change [@alter2014]. Read the spreadsheet as a request, and not only as disobedience.

# agora
## The exception record, filled in
The extension is Jatobá's discount, which writes to the order table every night.

| Field | Filled in |
|---|---|
| What decides the grade | one point out of four: the direct write to the order table |
| What is lost if it stops | 120 orders a night go out without the agreed discount; the customer complains at the invoice |
| Who notices first | Lena, in customer service, at about 9 am |
| What allows its removal | the classic function accepting all four kinds of discount; today it accepts three |
| How to prove that it worked | run both versions for five nights and compare order by order |
| Owner, date and signature | Dandara; review on 30 June; risk accepted by the commercial director until then |

The most neglected field is the third. Whoever notices first is rarely on the board, and is the one who can say whether the extension is still of use.

## One afternoon to know where you stand
1. Ask for the list of extensions with the date of the last run. If nobody measures it, start measuring today, and the afternoon ends here.
2. Set apart the ones that have not run in a whole year. Ask the areas, one by one.
3. For those left, note the worst grade, how many parts at that grade and how many in all.
4. Mark the ones that write to a table of the product. They are the ones that can spoil data today.
5. Choose three, and only three, for the next version.

## A board that decides little decides better
If every extension goes through the board, it becomes a queue, and the queue becomes the reason to go round it. Share out the decision by risk. The model below is this lesson's, for you to adapt.

| Grade requested | Who decides | How quickly | What is written down |
|---|---|---|---|
| A | the person who writes it, with the check switched on | on the spot | nothing beyond the request |
| B | that person and one colleague | two days | the interface used and its successor, if any |
| C | architecture and the area that asked | one week | the exception record, with a date |
| D | the board, with whoever signs for the risk in the room | at the next meeting, or as urgent with a 30-day limit | the record, the signature and the exit date |

Do the sum of people's time. With 90 requests a year, 20 minutes each and 7 people in the room, that is 210 hours. If only the 8 Ds go to the board, for an hour each, it is 56. And 25 C requests, seen by two people for 15 minutes, add up to 12.5. The other 140 hours go back to work.

Two safeguards. **Urgency has a door of its own**, with an expiry date: approved today, it comes back in 30 days or is switched off. Without that door, the area will open another. **And the board looks at the exit before the entrance**: the meeting starts with the exceptions that have expired. Whoever removed nothing in the quarter explains that before approving the next one. How far each person's authority goes is the subject of [aula:alcada].

## Exercises, from the counter to the qualifying exam
::: exercicio Give the grade and say what is missing
Three extensions. (1) An application on the platform at the side calls, over a remote connection, an internal function of the ERP. (2) A report inside the ERP uses a released view and a house bridge; the bridge reads an internal table. (3) A new field created with the tool for people who do not program. Give the grade of each and point out one piece of information the grade does not show.
:::
::: solucao
(1) C, because of the internal function. Being at the side changes nothing. The grade does not show that, on top of that, the connection may drop.

(2) The report, seen alone, looks like an A. With the bridge, the whole is a C. Note both, and how many extensions use the same bridge: mending it improves them all.

(3) A. The grade does not show whether anyone fills in the field.
:::

::: exercicio When the D can wait
A D writes to an SAP table once a month, 5 records, checked by hand by two people. A C reads an internal table to work out the freight for 900 orders a day, with no check. There are six days of work available for one of the two. Which comes first?
:::
::: solucao
Both can be defended, and the letter alone does not decide. For the C: 900 orders a day, a silent error, nobody checking. For the D: it skips the product's checks already today, and not only in the new version.

A good answer compares the **likely damage** and the **chance that somebody notices**. Here the C wins for most companies. The D is left with a written exception, and with the question: do five records a month need a program?
:::

::: exercicio How many B parts equal one C
The team estimates a 2% chance that a B part breaks in a version, and 15% for a C. From how many B parts does the extension run more risk than one with a single C? What changes if the breaks come in groups?
:::
::: solucao
$$ n > \frac{\ln 0.85}{\ln 0.98} = \frac{-0.1625}{-0.0202} \approx 8.04. $$
From nine parts onwards.

If the breaks come in groups, the chance of at least one falls, because the damage is concentrated in the same versions. At the limit in which they all break together, twenty B parts have a 2% chance, like a single one. The figure of nine is the independent case, the worst for "at least one".
:::

::: exercicio The stock of exceptions
A board approves 3 exceptions a month. Each lives, on average, 20 months. (a) How many will there be in the steady state? (b) The directors want 30. Write two targets that get there. (c) Why is "no exceptions by December" a poor target?
:::
::: solucao
(a) $3 \times 20 = 60$.

(b) Approve 1.5 a month with the same life, or keep 3 a month and bring the life down to 10 months. A mixture works too: 2 a month with 15 months.

(c) Because it is met by renaming. An exception becomes a "provisional rule", or the extension is reclassified. A target for **duration**, with the exit date in sight, is harder to fool and shows the work done.
:::

::: exercicio Reading the supplier's announcement
A slide says: "Released interfaces grew 3.5 times in three years. 97% of what was released is still released. Move everything to level A." Using the figures in the part "Line by line", say what is right, what misleads and what is missing.
:::
::: solucao
**Right:** from 12,594 to 43,611 is 3.5 times, and 97.4% remain.

**Misleading:** most of the growth is in data elements; without them, 62%. And the 97.4% measures presence on the list, and not equal behaviour.

**Missing:** whether there is an interface for **your** case; how much the move costs; and the conclusion does not follow from the data. The stability of A is a reason to build **new** extensions in A. For the old ones, it depends on how much is saved per version: at Jatobá, "everything to A" pays for itself after six.
:::

::: exercicio Qualifying level: three proposals for the same cooperative
Cooperativa Pitanga, which is invented, has 200 extensions and an upgrade in nine months. Data: 140 have a grade; 60 have been classified by nobody. Among the 140 there are 30 Ds. Use was measured for four months: 70 extensions did not run. The cooperative closes the harvest in October, outside the window measured.

**Proposal 1**, from the consultancy: rebuild the 30 Ds at the side, for 600 days. **Proposal 2**, from IT: delete the 70 unused ones and test the rest. **Proposal 3**, from the board: forbid new extensions for a year.

Recommend a route for the nine months. Say what each proposal gets right, what the data does not allow you to state, who loses by your recommendation and what evidence would change your mind.
:::
::: solucao
**What the data does not allow.** Saying that there are 30 Ds: there are 30 **known** ones. If the 60 with no grade had the same proportion, there would be some 13 more, and there is no reason to think they have, because those are exactly the ones nobody classified. Saying that 70 are unused: the harvest was left out of the measurement.

**What each one gets right.** 1 aims at the greatest risk. 2 asks about use before spending. 3 sees that the inflow matters as much as the stock.

**What each one gets wrong.** 1 spends 600 days without knowing which of the 30 are still of use. 2 may delete the harvest routine. 3 pushes the need into spreadsheets, and punishes the area that did not cause the problem.

**A route that can be defended.** First month: classify the 60 with the automatic check and send the areas the list of 70, with the question "do you use this at harvest?". Second to fourth: retire, with a copy and a way back, only what the area confirms in writing, and nothing tied to the harvest. Fourth to eighth: of the Ds in use, take to B the ones that write to a table of the product, starting with those of greatest volume. What does not fit becomes an exception with an owner and a date. New extensions: accepted if born A or B; a D only with the signature of whoever asked. Last month: testing and slack.

**Who loses.** The areas with requests in the queue wait. Whoever wrote the Ds sees their own work turned into a list, and has to come into the conversation as the one who knows, and not as the accused. The consultancy loses a large contract.

**What would change the recommendation.** A classification that shows many Ds among the 60. A released interface that covers the heaviest case. A version date that cannot move and one month less.

**Marking, from 0 to 10.** Notices that 30 is a floor (2). Notices the harvest outside the window (2). Uses something from each proposal (1). Puts use before grade (1). Limits the inflow without forbidding it (1). Says who loses and how to speak to them (2). Gives evidence that would reverse the choice (1). Whoever picks one of the three without amending it gets at most 5.
:::

## Who pays for the eight days
::: exercicio Design the charge without creating a hiding place
Today the bill for testing falls on Ítalo's team. The directors are thinking of charging each area for the days of its own extensions. The commercial area has 6 D and 10 C; dispatch has 2 D and 8 C. Work out each one's bill per version, with those grades only. Name one good effect, one bad effect and one rule that reduces the bad one.
:::
::: solucao
Commercial: $6 \times 8 + 10 \times 3 = 78$ days. Dispatch: $2 \times 8 + 8 \times 3 = 40$.

**Good:** whoever asks starts to see the price, and the question "do I still use this?" gains an owner. **Bad:** the area now has a reason to hide the extension, to take it out of the ERP without telling anyone or to fight over the grade. And the commercial area pays for decisions made by an earlier management.

**One rule:** in the first year, show the bill without charging it. Forgive whatever is declared by a given date. After that, charge only for what newly comes in and for what passes the agreed deadline. The idea comes from Varian's argument about due care: you hold responsible whoever fell below what was agreed, and not whoever was unlucky. The difference between showing and charging is in [aula:showback].

**Marking, from 0 to 5.** Both sums right (1). The bad effect is a behaviour, and not a feeling (2). The rule treats the past differently from the future (1). Says who loses (1).
:::

## A research plan that fits in six weeks
**Question.** Within level C, does the age of the internal object predict whether the extension will need to change in the next version?

**Method.** In a company that upgraded recently, list the C extensions and the internal objects each one uses. Note the version in which each object first appeared and whether the extension had to change. Compare those that use only old objects with those that use at least one new one, as Businge and colleagues did for Eclipse [@businge2012b].

**Threats.** An old extension uses an old object and has already been through several sieves: the ones that broke were replaced. That makes the old object look safer than it is. One company is one case.

**What the result changes.** If age predicts, the scale gains one more letter inside C, and the days of testing can go where they pay.

# lembrar
## What is firm, and with what support
| Statement | Kind of support |
|---|---|
| The grade is that of the worst part | the supplier's rule |
| An average of letters depends on the numbers chosen | proof |
| Many B parts can risk more than one C | proof, under independence; the chances are the user's estimate |
| 97.4% of those released in 2022 are still listed in 2025 | this lesson's count on the supplier's files |
| None of the 7,676 classic interfaces of 2025 lost its place by the end of 2026 | this lesson's count; a window of 17 months |
| Those who use only what is public suffer less from a new version | measured in Eclipse; we did not find the same study for SAP |
| Retiring what nobody uses pays better than rebuilding | an example with invented figures; it depends on your measurement |
| A clean core lowers the total cost | a promise from the supplier; we found no independent measurement |

**How far we read.** Of the 32 works in this lesson, 10 were read in abstract only: the two papers on Eclipse, the one on promoting interfaces, the one on breaking changes, the one on tailoring options, the one on misfits, the one on loss of status, the one on checking tools, the one on temporary solutions in 159 projects and the one on workarounds. The lesson says no more about them than the abstract does. The SAP documentation was opened on 30 December 2026, and it changes.

## Where the debate is alive
::: debate Is the way out of C to promote or to forbid?
André Hora and colleagues studied five systems in Java. Of 2,722 internal interfaces, 195 were promoted to public, about 7%, and those promoted had more clients [@hora2016]. That is the hopeful reading: if many people use it, the owner opens it. In Android, hidden interfaces were removed far more often than opened [@li2016, p. 417].

Both may be right, because they measure different owners. An open source system can see who uses it. An ERP supplier sees what the customer tells it, through suggestion channels or through the check. SAP keeps a channel for requesting new interfaces [@saplista]. **Asking for the promotion is part of the work of whoever owns a C**, and hardly any board puts it on the task list.
:::

::: debate Can a tool mend what breaks?
Danny Dig and Ralph Johnson looked at five components and saw that over 80% of the changes that broke applications were reorganisations: moving, renaming, changing the form without changing the function [@dig2006]. If the same is true of the ERP, a list of successors solves most of it, with hardly any thought. SAP's list gives a successor for almost every object that will not be released. The rest, where the **function** changed, is what eats up the meeting. How large each part is, in SAP, we do not know.
:::

## Open problems
::: aberto How much does a grade cost, in days?
Jatobá's sum uses days per grade that Ítalo noted, in an invented case. We did not find a public measurement of upgrade effort by level. **How to investigate:** record hours per extension over three upgrades, with the grade from before. **Threat:** whoever knows that the D is hard spends longer looking at it. **What would change practice:** if C and B cost the same, the effort of going up from C to B loses its argument.
:::
::: aberto Does side by side cost less, in the end?
An extension at the side saves version testing and creates operation, integration and a subscription. **How to investigate:** compare, over three years, pairs of similar extensions, one of each kind, counting incidents and invoices. **Threat:** the less demanding ones are moved first. **What would change practice:** knowing from what size the move pays for itself.
:::
::: aberto Does the grade change how programmers behave?
Giving a letter to the work may improve what is new and worsen the record of what is old, as on Jatobá's wall. **How to investigate:** compare the classification made by hand with the check's, before and after publishing the board. **Threat:** the check makes mistakes too. **What would change practice:** publishing by process, and not by person, would stop being an opinion.
:::

## Seven questions for Monday
1. How many of our extensions ran in the last year?
2. Which ones write to a table of the product, and who notices first if they go wrong?
3. With which version of the list were our grades given?
4. Which exception is past its date, and who is afraid to remove it?
5. Which interface should we be asking the supplier for?
6. Who is the only person who knows why an extension exists?
7. Who asked for Friday, and learned afterwards how much it cost?
