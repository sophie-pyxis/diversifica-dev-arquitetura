# ideia
## Reconciling is a word with a definition, and almost nobody uses the whole of it
Many people call it reconciling when two totals coincide. The Basel Committee, which brings bank supervisors together, defines something else: reconciling means comparing items or outcomes **and explaining the differences** [@bcbs2013, note 17]. The second half of the sentence changes the work. A pair of equal totals, with no comparison of items, has not been reconciled. A pair of different totals, with every difference explained, has.

The definition also separates this lesson from its neighbours. Giving each measure a name and saying where it is calculated belongs to [aula:glossario]. Reading a single number with care, with its noise, season and mixture, belongs to [aula:lermetrica]. Here both numbers are already on the table, with people waiting. There are three questions: where the difference comes from, which number serves this decision, and how to tell people without hiding what is missing.

::: definicao Complete reconciliation
Take two lists of items, $A$ and $B$. A reconciliation is complete when each item that appears in only one of the lists, and each shared item with different values, has a **cause with a name, a quantity, a sign and evidence**. Whatever has no cause goes on a line of its own, the **open balance**, with a size, an owner and a date.
:::

The sign is the forgotten part. "Cancelled: 70" explains why Sales has more. A cause can also push the other way, and in that case it *increases* the difference left for the others. The section "Watch it unfold" shows what happens to Samira's 10 orders when someone remembers this.

## Two similar questions call for opposite kinds of work
When two numbers disagree, there are two possible situations behind them, and good advice for one is bad advice for the other.

**Two measures of different things.** Orders placed and orders paid. Neither is wrong. The work is to name them and connect each to its question. Averaging the two produces a number that answers no question at all.

**Two measures of the same thing.** The value a country produces in a year can be added up from the side of those who spend or from the side of those who earn. On paper the two sums have to match. In practice they diverge, because each uses imperfect sources. Aruoba and colleagues start from there: true output cannot be seen, the two accounts are noisy measures of it, and combining them can beat either one [@aruoba2014, p. 1]. Here a weighted average makes sense, and picking one side "because we have always used that one" throws information away.

| | Different things | The same thing |
|---|---|---|
| What the difference measures | the distance between two definitions | the error in the measures |
| What to expect of it | that it always exists, with a size you can explain | that it stays close to zero |
| What to do | two names, and a bridge between them | find the error, or combine with weights |
| The classic mistake | forcing a single number | publishing both and letting the room choose |

Many long quarrels in companies belong to the first situation and are treated as if they were the second. The opposite also happens and is more dangerous: calling a loading error "a difference in methodology". That is why the investigation starts with the rules and ends only at the items.

## Four trades had already solved parts of the problem
The history helps because each trade saw one part.

**Accounting** compares the bank statement with the cash book and asks item by item: a cheque not yet cashed, a fee not yet entered. It teaches that time is a legitimate cause, and that open items need a list.

**Auditing** asks how much error matters. The international standard tells auditors to accumulate the misstatements they find, except the clearly trivial ones, and warns that "clearly trivial" is not another name for "not material" [@isa450, item A2]. It also restricts offsetting: a material overstatement of revenue is still material even if an equal error in expenses leaves profit untouched [@isa450, item A19].

**Official statistics** publish the differences. The UN has a procedure for two countries that disagree about the trade between them, with a table of adjustments that ends in a line called remaining asymmetry [@onu2019, p. 5-6, 13].

**Chemical engineering** created a field with this very name. In a refinery, the sum of what goes in has to equal the sum of what comes out, and the meters never agree. Tamhane and Mah describe the solution: adjust all the readings together, moving the less reliable ones more, until the balance closes, and use the size of the adjustments to find the broken meter [@tamhane1985, p. 409]. The section "Line by line" proves why that rule is the right one.

The four trades agree on two things: the difference is information, and what remains unexplained stays in writing.

## Two sources that agree may have copied from each other
If two reports show 1,082, the room relaxes. It ought to ask first whether both read the same table. Agreement is evidence only when the errors could have been different.

People tend to skip that question. In four experiments, Yousif, Aboody and Keil compared conclusions supported by several independent sources with conclusions repeated from a single source. Participants trusted both equally, even immediately after saying that the first situation deserved more belief [@yousif2019]. I read the abstract of the paper, not the full text, which has a corrigendum published in 2020.

The exact version fits in a few lines. Let $x$ and $y$ be two measures of the same value, with errors of variance $\sigma^2$ and correlation $\rho$. Then:

$$ \mathrm{Var}(x-y) = 2\sigma^2(1-\rho) \qquad \mathrm{Var}\!\left(\frac{x+y}{2}\right) = \frac{\sigma^2(1+\rho)}{2} $$

The first expression says how much the two measures disagree. The second says how far off their average is. As $\rho$ grows, the disagreement disappears and the error of the average **increases**. At the limit, with $\rho = 1$, the two numbers are always identical and the average is as wrong as either of them.

```svg alt="On the left, two reports showing 1,082 both read one table. On the right, 1,082 and 1,079 come from the bank and from the counter" legenda="Follow the dots from the origin to the report. On the left, agreement is guaranteed even if the table is wrong. On the right, the small difference of 3 is worth more as evidence than the perfect match."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="100" y="28" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">one source</text><text x="300" y="28" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">two sources</text><path d="M200 14V262" stroke="#334155" stroke-width="2" stroke-dasharray="5 5"/><rect x="16" y="46" width="76" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="54.0" y="72.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">1,082</text><rect x="108" y="46" width="76" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="146.0" y="72.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">1,082</text><rect x="50" y="168" width="100" height="44" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="100.0" y="196.0" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">one table</text><path d="M82 168L56 90" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="56" cy="90" r="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M82 168L56 90"/></circle><path d="M118 168L144 90" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="144" cy="90" r="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M118 168L144 90"/></circle><rect x="216" y="46" width="76" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="254.0" y="72.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">1,082</text><rect x="308" y="46" width="76" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="346.0" y="72.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">1,079</text><rect x="212" y="168" width="82" height="44" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="253.0" y="196.0" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">bank</text><rect x="306" y="168" width="82" height="44" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="347.0" y="196.0" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">counter</text><path d="M253 168L254 90" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="254" cy="90" r="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M253 168L254 90"/></circle><path d="M347 168L346 90" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="346" cy="90" r="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M347 168L346 90"/></circle><text x="100" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">always agree</text><text x="300" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">could disagree</text></svg>
```

The case of national output shows that this is more than theory. In the United States, about 25% of what enters one of the accounts also enters the other, and both use the same price index to remove inflation [@aruoba2014, p. 3]. Part of the agreement between them is a source agreeing with itself.

::: limite What this formula does not solve
It assumes that the errors average zero and have the same variance. If both sources always err in the same direction, the difference between them reveals nothing about the size of the error. No calculation made with the two numbers alone can uncover a shared bias. For that you need a third reference: count a sample again, at the origin.
:::

## Who decides which number counts
Choosing a number is an act of authority, and people often pretend it is a technical act. Samira can say that 1,082 measures payments. She cannot say, on her own, that the monthly target is measured in payments. That second sentence changes who met the target, and so the person who signs it is Noêmia.

It is wise to separate three roles in the announcement: who **worked out** the numbers, who **decided** which one counts for each use, and who **answers** for the open balance. When all three are the same person, and that person gains from the result, the reconciliation has lost its value as evidence. The division of roles itself is covered in [aula:donosdados3] and [aula:quemdecide].

Samir Passi and Steven Jackson spent six months inside the data science team of a company in the United States and show the less tidy side of this. The same accuracy score, around 30%, meant failure to a business analyst who expected 80% or 90%, and a good start to those who knew how hard the problem was [@passi2018, p. 9-10]. The number did not arrive in the room with its meaning attached. Someone had to negotiate it. It is a study of one company, about predictive models, and the bridge to sales dashboards is mine.

# imagine
## The clock is right about the notice and hides three difficulties
The image is right about the essential point. Nobody needs to repair both clocks before ten. They need a sign that connects the question ("what time does the train leave?") to the right clock.

It hides three things.

**There is an official time.** With clocks, there is a reference outside the square, kept by people who gain nothing from the result. For November's orders, no third number is waiting for you. Often the reference has to be made: count a sample at the origin, order by order.

**Both clocks want to measure the same thing.** Sales and Finance do not. If the square showed when the market opens and the station when it closes, comparing them with the official time would be no help.

**The difference between the clocks has a single sign.** Seven minutes are seven minutes. Between two lists, a difference of 7 may be 7 extra on one side, or 40 on one side and 33 on the other. The clock has no way of showing that, and it is the point at which most reconciliations fail.

Keep the sign from the image. It is short, it stands where the person decides, and it says what it is for. Forget the official time.

# preveja
## The right answer is 10, and 10 is a floor
The sum in the first pass gave 10. Before writing 10 in the announcement, ask what that number guarantees. It is a **balance**: what is left once the differences on one side have been netted against those on the other.

::: teorema The balance hides whatever cancels out
Let $a$ be the number of items that only Sales has, with no known cause, and $b$ the number that only Finance has, also with no cause. The remainder of the sum is $r = a - b$. The total of items nobody has explained is $g = a + b$. Then $g = |r| + 2\min(a,b)$. So $g \ge |r|$, with equality only when the whole open balance is on one side.
:::

::: demonstracao
Suppose $a \ge b$. Then $|r| = a - b$ and $\min(a,b) = b$. Adding, $|r| + 2b = a - b + 2b = a + b = g$. If $b > a$, swap the names. Since $\min(a,b) \ge 0$, it follows that $g \ge |r|$, and equality requires $\min(a,b) = 0$.
:::

A remainder of 10 is compatible with 10 orders lacking a reason, with 60 or with 600. Subtraction cannot tell them apart. The list of items tells them apart at once.

```svg alt="Three pairs of bars: 10 and 0, 35 and 25, 60 and 50. The balance is 10 in all of them" legenda="Compare the length of the bars with the figure in yellow. The balance says 10 in the three rows. What needs investigating is the sum of the two sides: 10, 60 and 110 orders."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="180" y="52" width="34" height="30" fill="#6aaeff"/><text x="14" y="73" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">10 and 0</text><text x="218.2" y="73" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">balance 10</text><rect x="180" y="118" width="120" height="30" fill="#6aaeff"/><rect x="112" y="118" width="68" height="30" fill="#c084fc"/><text x="14" y="139" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">35 and 25</text><text x="303.7" y="139" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">balance 10</text><rect x="180" y="184" width="205" height="30" fill="#6aaeff"/><rect x="45" y="184" width="135" height="30" fill="#c084fc"/><text x="14" y="178" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">60 and 50</text><text x="389.2" y="205" font-size="15" text-anchor="start" fill="#facc15" font-weight="700"></text><text x="384" y="176" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">balance 10</text><path d="M180 40V226" stroke="#e6edf3" stroke-width="2"/><text x="172" y="30" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">only in Finance</text><text x="190" y="30" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">only in Sales</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">same balance, three different problems</text></svg>
```

Those who work with stock live with this problem on a large scale. DeHoratius and Raman examined nearly 370,000 inventory records from 37 shops of one retailer and found 65% of them wrong [@dehoratius2008]. A shop with too much on half its shelves and too little on the other half can match the total and be wrong about almost everything. In 2025, Glock, Syntetos and Rekik reviewed the literature, interviewed 25 retail executives and found many different measures of this error, with little agreement on which is acceptable [@glock2025]. In other words, even for saying *how much* two counts disagree there are conflicting numbers. I read the abstracts of both studies.

## The two portions may have members in common
The second silent prediction is that 70 and 38 can be added. They can only be added when no order is on both lists. An order placed on 29 November, paid on 2 December and cancelled on the 5th fits both.

If $x$ orders appear under both reasons, those reasons explain $70 + 38 - x$, and the remainder becomes $10 + x$. In the worst case, all 38 are inside the 70, and the remainder is 48. The sum "118 − 108" holds because Samira separated the cancelled orders first and looked for the December ones in what was left. The order of her work guaranteed the sum, and someone who reads only the four lines has no way of knowing.

The rule that avoids the mistake: **each item receives one main cause, in a written order**. If cancelled comes before date, everybody counts in the same way.

## We look harder for errors in the number we dislike
The third prediction is about people. Igor celebrated 1,200, and nobody checked. The 1,082 spoiled the party, and then came the investigation.

Peter Ditto and David Lopez studied this imbalance in three experiments. People given an unfavourable medical test result took longer to accept it, repeated the test more often, recalled more irregularities that might have affected the measurement and rated its accuracy lower than people given better news [@ditto1992]. I read the abstract. Participants were judging their own health or another person, not reports. The bridge to the meeting is mine.

The consequence holds even for people who love the truth. If every bad number is investigated until a reason to raise it appears, and every good number goes straight through, the errors that survive are the pleasing ones. The whole becomes lopsided although nobody lied.

The remedy is a rule decided before seeing the result: **every difference above a limit is investigated, whatever its sign**. And a sample of the numbers nobody disputed joins the queue.

## Two sources in conflict are more uncomfortable than one source in doubt
There is a reason why Igor prefers "write that it matched". Conflict between sources is unpleasant in a way of its own. Smithson and colleagues summarise a line of studies in which people generally prefer information that is vague and agreeing to information that is precise and conflicting. In their two experiments, this aversion to conflict also appeared when the doubt lay in the observed results themselves, and part of it came from gloomier forecasts [@smithson2019]. The scenarios were hypothetical, with no reward for the decision.

This helps you predict the meeting. Someone will propose an average, or "around eleven hundred", so that the room stops suffering. The vague number soothes and serves nobody: neither the target nor the campaign. Expect the discomfort, set aside the three minutes, and open with the bridge between the two values instead of the two values on their own.

# rodar
## A second look at the November case
Samira's sequence in the first pass has a property that recurs in the real cases in this section: rules before items, the largest cause before the smallest, and a name for the rest. What she has not yet done is look at Finance's list. She started from the larger number and kept subtracting until she came close to the smaller one. It is the natural path, and it has a blind spot: it only finds reasons that reduce.

## The missing reason makes the open balance grow
Go back to Samira's list with one question: which orders does Finance count in November and Sales does not? There is an obvious group, and it is the mirror of Reason 2. They are the orders **placed in October and paid in November**. If the shop has people who click on the 30th and pay on the 3rd, this happens at every month end.

Suppose there are 25, an invented number like the others. The program builds both lists and compares them item by item.

```python rodar
def compare(a, b, explained):
    only_a, only_b = a - b, b - a
    print("totals          ", len(a), len(b))
    print("balance         ", len(a) - len(b))
    print("only in Sales   ", len(only_a))
    print("only in Finance ", len(only_b))
    rest = only_a - explained
    print("no reason yet   ", len(rest), "and", len(only_b))
    print("balance of rest ", len(rest) - len(only_b))


november = set(range(1, 1201))
cancelled = set(range(1, 71))
paid_in_december = set(range(71, 109))
not_recorded = set(range(109, 144))
from_october = set(range(5001, 5026))
missing = cancelled | paid_in_december | not_recorded
finance = (november - missing) | from_october
compare(november, finance, cancelled | paid_in_december)
```

The balance is still 118, and the remainder is still 10. What changed is the size of what is not known. There are 35 Sales orders without a reason, not 10. Finance's 25 get a name as soon as someone looks at the date: they are from October. The 35 stay open, and they may be serious, such as a payment received and never recorded.

Notice the order of events. Finding a **true** cause made the open balance grow from 10 to 35. Anyone who measures the progress of an investigation by a shrinking remainder will treat that discovery as bad news, and may leave it out.

::: exemplo It happened with video games
The UN guide has a case like this. Canada recorded 500 million dollars of console imports from China in 2016. China recorded 804 million of exports to Canada. The difference: 304 million. The correct adjustment, which separates what reached Canada through other countries, took 286 million off the Canadian side. The difference went to 590 million [@onu2019, p. 17]. The adjustment was not wrong. It revealed that the problem was larger.
:::

## A whole reconciliation, from 21.3 billion to 0.5
The same guide shows the case that worked, and it makes a good template. In 2016, Canada said it had imported 48.6 billion dollars' worth of goods from China. China said it had exported 27.3 billion to Canada [@onu2019, p. 7]. Two governments, the same goods, 21.3 billion apart.

The investigation followed an order. First, the **rules**: both countries use the same recording system and, for this direction of trade, the same valuation, without freight and insurance. Two famous causes were eliminated without opening a file [@onu2019, p. 8, 14]. Then, the **route**: many Chinese goods reach Canada by way of another country, chiefly the United States. Canada asks where the thing was made and answers "China". China asks where it sold it and answers "United States".

| Step | Canada | China | Missing |
|---|---|---|---|
| Published | 48.6 | 27.3 | 21.3 |
| Came through other countries | −20.7 | | 0.6 |
| Chinese re-exports | | −0.2 | 0.8 |
| Time at sea | −0.2 | | 0.6 |
| As the guide closes it | 27.7 | 27.2 | 0.5 |

```svg alt="Four columns: Canada 48.6, minus 20.7 that came through another country, the small remainder, and China 27.3" legenda="Walk from the blue column to the green one. One cause accounts for almost the whole distance. The red strip brings together time at sea and re-exports, 0.2 each, and there is still a small remainder. Figures from the UN guide."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M20 210H384" stroke="#334155" stroke-width="2"/><rect x="24" y="45" width="70" height="165" fill="#6aaeff"/><text x="59" y="36.75999999999999" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">48.6</text><text x="59" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Canada</text><rect x="116" y="45" width="70" height="70" fill="#facc15"/><text x="151" y="36.75999999999999" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">−20.7</text><text x="151" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">other route</text><rect x="208" y="115" width="70" height="4" fill="#fb8b8b"/><text x="243" y="105.14" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">−0.4</text><text x="243" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">the rest</text><rect x="300" y="117" width="70" height="93" fill="#34d399"/><text x="335" y="107.18" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">27.3</text><text x="335" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">China</text><path d="M94 45H116M186 115H208" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="200" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">billions of dollars, 2016</text></svg>
```

The lines with a minus sign are the guide's [@onu2019, p. 14]. The "Missing" column is mine, and it ends at 0.6. The guide writes 0.5, because it rounds portions it does not show. The gap between 0.5 and 0.6 is small and carries a lesson: even a reconciliation table has to say that it was rounded.

Three choices are worth copying. The guide starts with the rules, which cost a conversation. It leaves the open balance on a line with a name. And it warns that, when the adjustments are not enough, the next step is to ask for the original declaration, company by company [@onu2019, p. 17].

## One Sunday with two totals
Brazil lived through a public version of this lesson on 7 June 2020. The Ministry of Health announced 1,382 Covid-19 deaths in 24 hours. On the same day, the number became 525. The explanation came on the Monday, in a statement: duplicates had been corrected, and the case it mentioned was the state of Roraima, published with 762 deaths and consolidated at 142 [@agazetanota2020].

Do to the statement what Samira does. The difference is $1{,}382 - 525 = 857$. Roraima explains $762 - 142 = 620$. That leaves **237**. The statement says Roraima was an example "in particular", and so it does not promise to close the sum. Its readers, though, are never told that more than a quarter of the difference, 28%, has no reason written there. One line would have solved it: "the other 237 come from these states".

::: experimento A match that calls for suspicion
The statement gives the corrected total: 36,455 deaths [@agazetanota2020]. Add the 857 that were removed, and the previous total would be 37,312. The next day, the consortium of news organisations, which was adding up the figures from the state health departments, published its first total: 37,312 [@agazetaconsorcio2020].

Equal to the last unit. It is tempting to conclude that one confirms the other. But they are from different days: in between, the consortium counted 849 new deaths. Starting from the corrected number, $36{,}455 + 849 = 37{,}304$, which is not 37,312. The match may be chance, or a sign that both added up the same list of states with the same fault. Totals cannot tell us. The sums are this lesson's, not the news reports'.
:::

The episode has a context that the sum does not show. The consortium was born because the government had restricted the release of the data [@agazetaconsorcio2020]. When a source loses people's trust, society creates a second one. Two numbers in the square may be a flaw of method, and they may be a sign that someone stopped answering.

## Two months later, the same total and the opposite trend
In August, the disagreement came back in another form. The consortium showed the state of Rio Grande do Norte in red, with deaths rising. The state health department protested. Angelo Roncalli and Juciano Lacerda, of the federal university there, investigated [@roncalli2020, p. 2, 12-14].

The cumulative totals **coincided**. The difference was in the calendar. The consortium placed each death on the day it was notified. The department placed it on the day it occurred. On 1 August, 30 deaths were notified, and 14 had occurred that day. By notification, daily deaths rose from 21 to 29 between 24 July and 6 August. By occurrence, they fell from 20 to 7 [@roncalli2020, p. 13].

::: debate Who was right?
**The authors** conclude that the consortium was mistaken: to see a trend, the date of death is what counts. The argument is a good one, and it explains why a batch of late notifications painted the state red.

**One caution is missing, and it is this lesson's.** The series by date of occurrence has the opposite flaw in its final days. A death on 5 August that will be notified only on the 20th is not yet in the count for the 6th. The fall from 20 to 7 mixes real improvement with news that has yet to arrive. The subject is covered in [aula:lermetrica], in the part about the last point on the chart.

**For each question, a date.** How many deaths were confirmed today? Notification. Is the epidemic growing? Occurrence, without the last few days or with a correction for the delay. The text is a preprint, written in the heat of the case by researchers from the state itself.
:::

The paper also says that the rise was 45%. From 21 to 29 is 38%; from 20 to 29 would be 45%. One of the numbers slipped, and the authors' conclusion does not depend on it. It is a reminder that those who reconcile also need checking, this lesson included.

### What the first three cases already show
Notice where each cause was. In trade, in the question "whom did I buy it from?". On that Sunday in June, in a repeated batch from one state. In Rio Grande do Norte, in the date chosen for the axis of the chart. None of them shows in the total. And in no case did anyone need advanced mathematics: they needed access to the items and permission to ask.

## Employment: the cause that shows only on the last day of the year
The last case is Brazilian too, and quieter. The country has two measures of registered employment. The PNAD Contínua interviews residents. The Caged receives records of hirings and dismissals from companies. Between 2012 and 2019 the trends were similar, and in certain quarters the numbers disagreed a great deal.

Four researchers from Ipea, a government research institute, noticed that the disagreement kept an appointment: the first and fourth quarters. Their hypothesis was 31 December. In 2016, 686,287 people were dismissed on that single day. The Caged records the departure in December. The PNAD, which interviews throughout the month, only notices in the next quarter. With that day's dismissals moved to January, the correlation between the two series rose from 0.42 to 0.68 over the whole period [@corseuil2019, p. 74-76].

It is Samira's Reason 2 on a national scale: the same fact, in different months. The method is also worth copying. They did not look at the size of the difference, but at **when** it appeared. A difference with a calendar has a calendar cause.

# linhas
## Lines 1 and 2: the question that separates a rule from an error
The first two lines of the case are rules, and rules can be compared without opening any data. Samira's question, "when does an order enter your count?", is the first of a short series. With eight questions, almost every difference acquires a suspect.

| Family of cause | Question | Test that confirms or eliminates it | Sign |
|---|---|---|---|
| Event | What fact brings the item in? | Take 5 items and follow each from start to finish | one side only |
| Date | Which date decides the month? | Compare the difference day by day: does it gather at the month end? | swaps the next month |
| Coverage | Who or what is left out? | List the shops, products or states on each side | one side only |
| Unit | Does it count orders, items, people or money? | Divide one total by the other: is the ratio round? | proportional |
| Identity | Does the same item have the same key in both? | Look for repeats and for unpaired keys on both sides | both sides |
| Version | When was each list extracted? | Extract both again in the same minute | varies |
| Calculation | Does it round, convert, apply tax? | Redo one item by hand | small and scattered |
| Fault | Was something lost or loaded twice? | Count by batch and by loading time | in blocks |

The table is this lesson's, put together from the cases I read. The one by the Ministry of Economy on Caged and PNAD follows the same idea with fewer lines: unit, nature of the collection, who reports, coverage, geographical reference and period [@economia2020, p. 4]. Look at the first: one source counts **contracts**, the other counts **people**. Someone with two jobs is worth 2 in one and 1 in the other.

The last column is the shortcut. A difference that changes sign the next month is about dates. One that comes in blocks is about loading. An exact ratio between the totals, such as 1.00 to 1.10, smells of tax. Look at the **shape** of the difference before opening the items.

::: debate Compare, or refuse to compare?
The Ministry of Economy's note ends with a piece of advice: given the differences of method and purpose, comparing the results of the two sources is not recommended [@economia2020, p. 5]. A year earlier, the Ipea researchers had compared them, with an adjustment, and had found the 31 December cause [@corseuil2019].

Both are right under different conditions. Comparing the **raw** numbers misleads, and the warning protects people who read headlines. Forbidding the **adjusted** comparison would throw away the best tool for finding errors in either source. The rule this lesson draws from it: publish both numbers with the warning, and publish the bridge between them too.
:::

### The four counts in one query
If the lists are in a database, the separation that matters fits in one statement. The `full join` keeps the orders that exist on one side only, which the ordinary join throws away in silence. Joins are covered in [aula:join].

```sql rodar
create table sales(order_no int, amount int);
create table finance(order_no int, amount int);
insert into sales values (1,50),(2,80),(3,30),(4,90),(5,40);
insert into finance values (2,80),(3,35),(4,90),(5,40),(9,60);

select case when f.order_no is null then '1 only in Sales'
            when s.order_no is null then '2 only in Finance'
            when s.amount <> f.amount then '3 different amount'
            else '4 the same' end as situation,
       count(*) as orders,
       sum(coalesce(s.amount,0) - coalesce(f.amount,0)) as balance
from sales s full join finance f on s.order_no = f.order_no
group by 1 order by 1;
```

The balance in money is $50 - 60 - 5 = -15$. Anyone looking at that alone would see 15 less in Sales. The query shows three problems of 50, 60 and 5, and each has its own route of investigation. Keep this query: it is the same for orders, pupils or doses of vaccine.

## Line 3: 70 numbered orders, not a percentage
"Around 6% cancel" looks like an explanation and is an estimate of how much the cause *usually* weighs. Line 3 says 70, and behind it there are 70 identifiers.

The difference shows when estimates are added up. Five estimated causes, each with 10 orders of slack, will close any sum. The remainder is zero, and the zero proves nothing: it was built. With items, the remainder is a set of orders that someone can open.

There are not always items. The UN guide works with estimates for freight and time at sea, and says so on each line. When a cause is estimated, write "estimated" beside it, with the method. The reader needs to tell 70 counted from 70 supposed.

::: definicao Evidence for a cause
A cause is proven when another person, with the same list and the same rule, arrives at the same quantity. It is estimated when the quantity comes from a rate, a sample or a calculation. It is supposed when only the story makes sense. All three may appear in an announcement, each with its own label.
:::

## When two causes multiply, the order changes the size of each
Counts are settled with one cause per item. Money is more stubborn. Suppose Sales adds up 100 orders at £50, the list price, and arrives at £5,000. Finance adds up 90 orders at £45, after a discount, and arrives at £4,050. There is £950 missing. How much of it is the 10 orders and how much is the discount?

- Removing the orders first: 10 × 50 = **500** for the orders, and 90 × 5 = **450** for the discount.
- Removing the discount first: 100 × 5 = **500** for the discount, and 10 × 45 = **450** for the orders.

Both sums close at 950, and they disagree about the blame. The 50 that change hands are the 10 orders times the £5 discount, where the two causes act together. The waterfall, that chart made of steps, hides the choice: it always shows one order, as if it were the only one.

Anthony Shorrocks proposed, for decomposing income inequality, a general treatment that coincides with the Shapley value from game theory [@shorrocks2013]. The idea is to calculate the contribution of each cause in every possible order and take the average. A note from the New York Fed explains why this is attractive: the sum is exact, the order stops mattering, a cause with no effect receives zero, and only this division has the four properties that the note lists [@audoly2025, p. 2-3]. Here, each cause gets 475.

Use it in moderation. For two causes, a sentence works better: "500 from orders, 450 from the discount, with the orders counted first". Declare the order and keep the same one every month, so that a change between months is a real change.

## Line 4: a date cause has to appear twice
The 38 orders paid in December have a rare property: they make a prediction. If the cause is about dates, in December Finance will have those 38 extra. If they do not appear there, the cause was something else.

```svg alt="Three orders placed in November; one is paid in November and two are paid in December" legenda="Each line is an order. The square is the click and the circle is the payment. Those that cross the dashed line belong to November for Sales and to December for Finance."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M200 30V170" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="192" y="24" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="700">November</text><text x="208" y="24" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">December</text><path d="M60 62L150 62" stroke="#34d399" stroke-width="2.5" fill="none"/><circle cx="150" cy="62" r="4" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M60 62L150 62"/></circle><rect x="53" y="55" width="14" height="14" fill="#6aaeff"/><text x="96" y="86" font-size="15" text-anchor="middle" fill="#34d399">paid in time</text><path d="M140 104L262 104" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><circle cx="262" cy="104" r="4" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M140 104L262 104"/></circle><rect x="133" y="97" width="14" height="14" fill="#6aaeff"/><text x="274" y="109" font-size="15" text-anchor="start" fill="#fb8b8b">paid later</text><path d="M176 146L330 146" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><circle cx="330" cy="146" r="4" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M176 146L330 146"/></circle><rect x="169" y="139" width="14" height="14" fill="#6aaeff"/><text x="330" y="170" font-size="15" text-anchor="middle" fill="#fb8b8b">paid later</text><rect x="60" y="196" width="14" height="14" fill="#6aaeff"/><text x="82" y="209" font-size="15" text-anchor="start" fill="#6aaeff">order placed</text><circle cx="226" cy="203" r="6" fill="#34d399"/><text x="240" y="209" font-size="15" text-anchor="start" fill="#34d399">money in</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">two of the three change month</text></svg>
```

It is the best test in this lesson, and it is free. Write in the announcement: "we expect to see these 38 in Finance at the December close". A date cause that never comes back is a lost order with a good nickname.

It also works as a test of honesty. A "calendar" difference that only grows, month after month, is not about the calendar. Keep the cumulative open balance as well as the month's. It ought to hover around a fixed value.

## When both measures are of the same thing: the engineers' calculation
So far, the work has been finding causes. In some cases there is no cause to find: every instrument errs a little, and the sum does not close. Think of a building with a water meter at the entrance and one in each block. The entrance shows 100. The blocks show 61 and 36. There are 3 missing.

Engineering uses a piece of information that the meeting usually ignores: **how much each meter tends to err**. Say that the entrance has a typical deviation of 2, block A of 1 and block B of 2. The rule is to find the values that close the balance while moving as little as possible, counting each move in units of that meter's error.

::: teorema The smallest adjustment shares the gap by variance
Let $y_i$ be the readings, $\sigma_i$ the typical deviations and $s_i = \pm 1$ the sign of each in the balance, which requires $\sum s_i x_i = 0$. Let $f = \sum s_i y_i$ be the gap. Among all values $x_i$ that close the balance, those that minimise $\sum (y_i - x_i)^2/\sigma_i^2$ are
$$ x_i = y_i - s_i\,\sigma_i^2\,\frac{f}{\sum_j \sigma_j^2} $$
:::

::: demonstracao
Take any $x$ that closes the balance. Then $f = \sum s_i y_i - \sum s_i x_i = \sum s_i (y_i - x_i)$. Write each term as $(s_i\sigma_i)\cdot\frac{y_i-x_i}{\sigma_i}$. The Cauchy and Schwarz inequality gives
$$ f^2 \le \Big(\sum \sigma_i^2\Big)\Big(\sum \frac{(y_i-x_i)^2}{\sigma_i^2}\Big) $$
So the cost of any adjustment is at least $f^2/\sum\sigma_j^2$. Equality occurs when the two lists are proportional, $\frac{y_i-x_i}{\sigma_i} = c\,s_i\sigma_i$. Substituting into $f$ gives $c = f/\sum\sigma_j^2$, which is the formula in the statement. It closes the balance, because $\sum s_i x_i = f - f = 0$.
:::

The method is the one used in industry, weighted least squares under a balance constraint [@tamhane1985, p. 409]; the proof for a single balance is mine. The program does the sum for two days.

```python rodar
from math import sqrt


def close(readings, deviations, signs):
    gap = sum(s * m for s, m in zip(signs, readings))
    total = sum(d * d for d in deviations)
    adjusted = [m - s * d * d * gap / total for m, d, s in zip(readings, deviations, signs)]
    print("gap:", gap, "| in deviations:", round(gap / sqrt(total), 1))
    print("adjusted:", [round(x, 2) for x in adjusted])


close([100, 61, 36], [2, 1, 2], [1, -1, -1])
close([100, 61, 24], [2, 1, 2], [1, -1, -1])
```

On the first day, the gap of 3 is worth **one** typical deviation of the balance. It is the size of error these meters always produce. Adjust and carry on: 98.67, 61.33 and 37.33 close the sum. On the second, block B showed 24. The gap of 15 is worth **five** deviations. A meter in good order almost never errs like that. The program adjusts all the same, and the result is worthless: it spread a large fault over three meters, two of them innocent.

That is the difference between small error and gross error, and the order is compulsory. First ask whether the gap fits within normal error. Share it out only if it does.

Bring it to the office: before discussing a 2% difference between two systems, find out how much they differed in the last twelve months. If it was always between 1% and 3%, the news would be no difference at all.

::: exemplo The loss that was a measurement
Idney Cordão studied, in a master's dissertation at the Federal University of Bahia, the introduction of one of these systems at a refinery in Rio Grande do Sul. Before it, the refinery calculated a loss of 1.09% of its oil. Afterwards, 0.34%, a difference equivalent to 1.6 million reais a month [@cordao2005, p. 6, 66]. It looks like a saving. The author's own conclusion corrects that reading: the fall was in **measurement error** and brought no direct financial gain [@cordao2005, p. 67].

The real story lay in the causes found along the way. The water that came in with the oil and the coke produced were not entered in the balance [@cordao2005, p. 66]. The months of "negative loss", in which more came out than went in, disappeared.

Two details to keep. The system pointed to suspect meters, and nobody went to look, because the rate was already good [@cordao2005, p. 67]. And confidence in the data, said to have gone from 40% to 90%, comes from a few interviewees answering a direct question [@cordao2005, p. 64].
:::

## How far to investigate: the calculation that uses the gross figure
"Ten orders do not change the decision" is a good argument, and it has to be made with the right number. The decision changes when the true value could be on the other side of the limit.

Call $v$ the number you are going to use and $c$ the limit of the decision. If the doubtful items could take up to $b$ away from $v$ or add up to $a$, the true value lies between $v - b$ and $v + a$. **If $c$ is outside that range, stop investigating for this decision.** If it is inside, carry on.

With the earlier numbers, Finance has 1,082. The 25 in Finance that still have no name could be duplicates: the value would fall to 1,057. The 35 in Sales could be payments never recorded: it would rise to 1,117.

| Target for orders paid | With the balance of 10 | With the true range | Decision |
|---|---|---|---|
| 1,050 | 1,072 to 1,092, met | 1,057 to 1,117, met | stop |
| 1,060 | 1,072 to 1,092, met | 1,057 to 1,117, perhaps not | investigate the 25 |
| 1,100 | 1,072 to 1,092, missed | 1,057 to 1,117, perhaps met | investigate the 35 |

```svg alt="A number line with 1,082 in the middle, a narrow band of plus or minus 10 and a wide band from 1,057 to 1,117. Targets at 1,050, 1,060 and 1,100" legenda="Look at which targets fall inside the blue band. The one at 1,050 stays outside, so the decision is safe. The ones at 1,060 and 1,100 fall inside, and the yellow band hid that."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M20 150H384" stroke="#a9b7c6" stroke-width="2.5"/><rect x="100" y="88" width="246" height="26" rx="6" fill="#6aaeff"/><text x="222.7" y="106" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">gross: 1,057 to 1,117</text><rect x="161" y="44" width="82" height="26" rx="6" fill="#facc15"/><text x="251.2" y="62" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">balance: ±10</text><circle cx="202" cy="150" r="7" fill="#e6edf3"/><text x="202.2" y="176" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1,082</text><path d="M71 124V196" stroke="#34d399" stroke-width="3" stroke-dasharray="0"/><path d="M112 124V196" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M276 124V196" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><text x="65.0" y="216" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1,050</text><text x="128.0" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1,060</text><text x="276.0" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1,100</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">targets: solid, safe; dashed, in doubt</text></svg>
```

Anyone using the balance declares victory in the second row and defeat in the third, without being able to assert either. The table also says *which* items to open first: those on the side that threatens the decision. Twenty-five orders can be checked in an afternoon.

The 1% rule from the first pass is useful as a habit and does not replace this. A remainder of 0.2% can decide a bonus. One of 5% may decide nothing at all.

## The order that is on neither list
Comparing two lists finds what is missing from one of them. What is missing from both stays invisible, and no amount of care in the comparison changes that. An order taken by telephone and written on a piece of paper that was lost shows up in no difference.

There is a statistical way out and a practical one. The **statistical** one uses the leftovers. If the two lists fail independently, those that are on only one of them give a clue about how many escaped both. With 4,900 shared items, 100 only on the first and 80 only on the second, the estimate is $100 \times 80 / 4{,}900 \approx 1.6$ items lost. The derivation of this formula is in [aula:mamensageiro], in the part about two lists. It requires independence, and connected systems almost never have it: whatever is lost before reaching the first does not reach the second either. Read the result as a floor.

The **practical** one is to walk in the opposite direction. Instead of going from the list to the fact, go from the fact to the list. Draw 30 people who received a parcel in November and look for each one's order in both systems. The two directions test different things:

| Direction | What it uncovers |
|---|---|
| From the list to the origin | items that should not be there: repeated, invented, cancelled |
| From the origin to the list | items that should be there and are missing |

Samira has walked only in the first direction. It helps with the revenue question. To find out whether someone paid and never got their purchase, only the second will answer.

## Correct the past, or only from now on?
Once the number is decided, a question appears that announcements usually skip. The reports for October, September and August were wrong too. Is everything redone?

Accounting has an answer thought out over decades, and it distinguishes three situations that companies mix under the word "adjustment". The Brazilian standard CPC 23, the counterpart of the international IAS 8, which listed Brazilian companies follow, separates a change of policy, a change of estimate and an error [@cpc23, items 5, 19, 36, 42].

| What changed | Example in the shop | What to do about the past |
|---|---|---|
| The rule, by choice | "Order" now means order paid | Redo the earlier months, as if the rule had always applied |
| The estimate, through new information | The expected rate of returns goes from 3% to 4% | Do not redo: it applies from now on |
| An error | Two loads from the 14th went in twice | Redo and say that there was an error, with the value in each month |

The table is my translation into management figures. The standard deals with financial statements, has exceptions for when redoing is impracticable, and is applied by the company's accountants.

Two points in it hold for any dashboard. When there is an error, the standard asks for disclosure of the **nature** of the error and the **amount** of the correction in each period [@cpc23, item 49]. "We have updated the data" does neither. And it does not accept even small errors when they are made on purpose to reach a certain presentation [@cpc23, item 41]. "Write that it matched" belongs to that family: ten orders are few, and hiding them is another matter.

Who may change the rule, and how to measure the jump on the day of the change, is covered in [aula:glossario]. The worst case is changing it without redoing the past. The chart gains a step in November, someone explains it by the campaign, and the explanation enters the company's history.

## A bridge that is repeated has a price
The same difference, explained by hand every month, takes time that nobody adds up. Say the reconciliation takes 3 hours of Samira's time and 1 hour on each side: 5 hours a month, 60 a year. Fixing it at the source, recording on each order the date of the click and the date of the payment and publishing both measures, would take 40 hours. The fix pays for itself in 8 months.

The numbers are invented, and the sum is incomplete on purpose. It leaves out the value of discovering a lost payment early, which may be greater than the hours. It also leaves out the opposite risk: automating the bridge before understanding it turns a monthly doubt into a permanent error. An order that works is to do it by hand three times, write the rule at the third and automate at the fourth, keeping an alarm for the day the open balance leaves its usual range.

## The announcement as a piece of design
The four-sentence announcement in "Your turn" answers four questions in the order in which they hurt. It is worth knowing what research says about each.

**State the open balance as a number.** In five experiments with 5,780 people, one of them on the BBC website, van der Bles and colleagues saw that communicating uncertainty made people perceive more uncertainty and caused only a small fall in trust. In the first experiment, the vague phrase made the number seem much more uncertain than the numerical range did [@vanderbles2020, p. 7672]. "Ten out of 118 still being checked" is better than "there are small discrepancies".

**Repeat the wrong number, or not?** A 2017 meta-analysis of 52 effects found persistence: even after the debunking, part of the initial belief remains [@chan2017]. This lesson's recommendation is conservative. Start with the number that counts. Mention the old one once, so that people recognise what they have in their hands ("if your report says 1,200, it counts orders placed").

**Correct it where the number lives.** An email does not reach last Tuesday's slide. Along with the announcement goes the list of places changed: two dashboards, one spreadsheet, the campaign presentation.

::: exemplo A correction notice that is a model
In 2025, Man-pui Sally Chan and Dolores Albarracín published the correction of a study of theirs. The subject of the study is a happy coincidence: how far corrections work. The notice does everything this lesson asks [@chancorr2025].

It gives both values: the average effect went from 0.19, with 205 measures from 74 reports, to 0.11, with 245 measures from 75. It lists the causes, paper by paper: a standard error used in place of the deviation, a wrong equation, data left out. It says what did **not** change: the average effect still cannot be told apart from zero. And it says what **did** change: the conclusion that detailed corrections help more no longer stands.

The last part is the one most often missing from company notices. A new number without the sentence "so decision such-and-such stands" or "so please review such-and-such" leaves the work to the reader. And the subject is still alive: other authors have disputed, in the same journal, the way the effects were combined.
:::

# quebre
## Matching the items also goes wrong
The first pass showed two equal totals with different items, and the repair was to compare names: P1, P2, P3. The repair assumes that the same order has the same name on both sides. It is the assumption that fails most.

There are two errors, and they pull in opposite directions. **Missed match**: order 4471 became 04471 in Finance, and the comparison reports one extra item on each side. The balance does not change, and the gross open balance grows by 2. **False match**: two different people bought the same amount on the same day, and the rule that matches by date and amount joins them. The gross open balance shrinks, and a real problem vanishes.

The false match is the worse one, because it improves the score. Every rule that matches by similarity needs a check: draw 60 matched pairs and look at each one. If all 60 are right, the rate of false matches may still be as high as 4.9%, with 95% confidence, because $0.951^{60} \approx 0.05$. In a thousand pairs, that is up to 49 errors. Write the rule and the rate in the announcement.

When the classifications of the two systems do not correspond, the work is one of interpretation. Christophe Pinheiro studied, in a master's dissertation at the University of Brasília, the check between the trial balance and the property and supplies reports of a regional administration in the Federal District, and tried artificial intelligence as support. The conclusion is modest: it helps to sort, prioritise and organise evidence, and does not replace technical judgement [@pinheiro2026, abstract]. It is a case study, and I read the abstract and passages of the introduction.

## Post Office: the difference became a debt for people who could not check it
The most serious case in this lesson is British. From 2000 onwards, post office branches closed their accounts on a system called Horizon. At the end of each period, the money counted in the till was compared with what the system said should be there. Two numbers for the same question, every month, at thousands of counters.

When the system said money was missing, the company treated the shortfall as real. The person running the branch had to cover the difference with their own money or prove that it was not their fault. The system had no means of disputing the figure: people rang a helpline [@hamilton2021, par. 13-14, 20-21]. Many were prosecuted for theft or false accounting.

The courts examined the system and concluded that 25 defects could affect branch accounts, with lasting effect proven in 22 [@hamilton2021, par. 48]. The supplier was able to alter a branch's records without the branch knowing, and the entry looked as if the person themselves had made it [@hamilton2021, par. 49]. In April 2021, the Court of Appeal quashed the convictions of 39 people out of that group of 42.

Read it for what this lesson teaches:

- **The rule decided whose error it was before the investigation.** "The system is right" was the standard answer. No difference could reveal a defect, because every difference already had a culprit.
- **Those who lost could not see the items.** There was a complete record of every key pressed, kept by the supplier [@hamilton2021, par. 15]. The people accused did not receive it.
- **The signal was in the whole.** A single shortfall looks like carelessness. Hundreds of people, in different places, telling the same story from the same year onwards is something else. Nobody added up the open balances by system. They added them up by person.

::: limite What should not be concluded
The case does not show that systems err more than people. It shows what happens when one of the two numbers is declared correct because of its position. The rule that prevents a repetition is symmetrical: **those who present the number and those who will be charged for it have access to the same items**. It applies to Samira's shop on the day the difference lands on someone's bonus.
:::

The public inquiry that followed devoted its first volume to the human harm and the redress, with seventeen personal stories [@horizon2025]. An unexplained cash difference can be, for the person who carries it, the most serious thing in their life.

## JPMorgan: two values for the same position, and one signature
In 2012, a unit of JPMorgan built up enormous losses on credit derivatives. According to the United States Senate subcommittee that investigated the case, until January the unit valued its positions at the midpoint of the day's prices. When the losses grew, it began to use the end of the range that favoured it most. An internal spreadsheet recorded the difference between the two criteria: more than 400 million dollars in five days of March, and later above 600 million [@senado2013].

The conflicting numbers appeared from outside. The other parties to the contracts calculated different values and disputed the bank's. Those disputes reached 690 million. The bank ended up paying close to 400 million on the basis of the other parties' values and went on asserting that its own were not wrong. The regulator's examiner wrote that he could not understand how a dispute is resolved by accepting the other side's number without admitting that one's own was incorrect [@senado2013].

And there was an internal check. On 10 May, the control function concluded that the valuations were consistent with industry practice. In July, the bank restated the quarter's result [@senado2013].

The lesson is about the question. "Does this value fit the acceptable range?" had the answer yes. The question that would have caught the problem was another: **did the criterion change, when, and what happened to the result on the same day?** A reconciliation that only checks whether each side followed some rule lets a change of rule go through. Compare the numbers with each other, and compare each one with its own previous month.

The source is the version of those making the accusation, at a public hearing. The bank disputed part of it. The documents in the case are those cited there.

## When quality falls, good news appears by itself
Brazil counts homicides by two routes. The police record incidents. The Ministry of Health reads death certificates. For years, comparing the two was almost impossible, because each state added up different crimes. Creating a category that joins homicide, robbery followed by death, bodily harm followed by death and killings by police made the comparison possible, and from 2013 the two curves drew closer [@bueno2020].

It looks like a happy ending. The 2024 Atlas of Violence shows the other half. Between 2012 and 2022, 131,562 people died violently without the state saying why: accident, suicide or homicide. The study estimates that 51,726 of them were homicides, which would take the total for the period from 609,697 to 661,423 [@atlas2024, p. 14-15]. And the gap between the estimated rate and the recorded one **widened** from 2018, from 1.8 to 2.8 deaths per 100,000 inhabitants on average. Part of the fall in those years came from worse recording [@atlas2024, p. 16].

Put the two texts together, and the joining is mine. Two sources may draw closer while part of the facts drops out of one of them, or of both. Agreement between numbers does not prove that the fact was counted. Here the third number had to be built, with a statistical model, and it has an uncertainty of its own.

Bring the question to the company: **where does the item nobody can classify go?** If there is a category called "other", "undefined" or "to be checked", it is the first line to follow in any reconciliation. When it grows, all the other numbers improve without having earned it.

## Some differences are never explained, and that can be said
The United States measures employment by household and by employer. Between 1994 and 2000, with the definitions already adjusted, the employers' measure grew 4.5 million more than the households' one. The institute in charge investigated for years. The 2000 census revealed that the population used in the calculations was too low, which explained about a third. For the rest, wrote Mary Bowler and Teresa Morisi in 2006, no complete explanation was found, either inside the institute or among outside researchers [@bowler2006, p. 30].

Two things are impressive. The teams had method, people and decades of experience: the first official attempt to reconcile the two surveys dates from 1962, and it also ended with a remainder [@bowler2006, p. 28]. And the remainder was **published**, with its size.

Compare that with what companies do: the open balance that is not explained in a week becomes an "adjustment", a line with the exact amount that is missing. The adjustment closes the sum and destroys the information. If the cause ever turns up, nobody will know that it had already been looked for.

## "A single version of the truth" solves less than it promises
The design response to all this is usually a central system with an official number. The history of the idea and of those who disputed it is in [aula:glossario]. What matters here is what it does to the investigation. The principle has serious defenders. The Basel Committee asks for a dictionary of concepts, a high degree of automation and data treated with the rigour of accounting [@bcbs2013, par. 36-39].

Notice that the same text tells banks to **reconcile**, not to abolish the sources. Anyone who depends on a single number loses the alarm. The second independent measure is what lets you discover that the first has broken, and its price is living with a difference that needs an owner.

The design rule this lesson defends: **one number per question, two measures for the numbers that hurt when wrong, and a published bridge between them**. A single calculation for everything is good for the presentation and bad for finding errors. Three loose calculations are the problem Igor and Noêmia have. The choice of design, central or shared out, is the subject of [aula:federar].

## Who loses when the number is chosen
**Those with the less prestigious number.** If Finance always wins, Sales learns not to bring its own. The company gains peace and loses its measure of demand.

**Those inside the difference.** The 35 orders without a reason are 35 people. If some of them paid and were not recorded, they are waiting for a delivery that will never leave. Checking the open balance first from the side of those who may be suffering harm is an ethical choice, and also the cheapest one: the complaint arrives before the close.

**Those who reconcile.** It is month-end work, done in silence, noticed only when it is missing. In many companies, the same person rebuilds the same bridge by hand every month, and nobody asks why it exists. A cause that recurs for three months is no longer an investigation: it is a fault in the process, and it calls for a repair at the source.

# agora
## An afternoon of investigation, hour by hour
This plan is for the first time. It assumes that you have access to both lists and to one person on each side.

1. **1 pm. Write down the decision.** Which choice depends on the number, by when, and what its limit is. Without that, you will not know when to stop.
2. **1.20 pm. Listen to both rules.** Ask each side what fact, what date and who is left out. One person at a time, so that neither corrects the other.
3. **2 pm. Extract both lists again, in the same minute.** Some of the differences vanish here. Keep the files with the time in their names.
4. **2.20 pm. Match by identifier.** Count four numbers: shared, shared with a different value, only on one, only on the other.
5. **3 pm. Look at the shape.** Count the leftovers by day, by shop and by amount. Look for a month end, a block and a round proportion.
6. **3.30 pm. Give each item a cause**, following the written order. Open five items for each cause at the origin, as evidence.
7. **4.30 pm. Do the stopping sum** with what is left on both sides, not with the balance.
8. **5 pm. Write the announcement** and show it to one person from each side before sending it.

If a step gets stuck, send the announcement with what there is. An incomplete one at 5 pm is worth more than a complete one the following week, provided it says what is missing.

## The conversation before the sum
Half of the investigation is talking to people who feel accused. "Is your number wrong?" produces defence. A few swaps help, and they are this lesson's practice, with no study comparing them.

- Instead of "why is yours bigger?", ask "**can you show me an order entering your count?**". The person explains their work, and the rule turns up along the way.
- Instead of "who is right?", ask "**what decision do you take with this number?**". Often both decisions are legitimate, and the quarrel loses its subject.
- Instead of revealing the discovery at the meeting on your own, **warn in advance** the person whose number will change. Finding out in public that you celebrated cancelled orders is costly, and the next difference will be hidden.

Sometimes the difficulty is one of interest, not of method. If someone's bonus depends on the larger number, no reconciliation will settle it, because the open question is political. Say so calmly: "both sums are done; what is missing is the decision on which of them measures the target". The decision goes up to whoever set the target. How to take the matter up without a rupture is covered in [aula:conflitoareas] and [aula:escalar2].

And there is the situation in which you are the interested party. Whoever produces the dashboard tends to defend it. Ask someone else to open the five items of evidence. The precaution applies to your own number more than to other people's.

## The reconciliation sheet, filled in
This is Samira's sheet after looking at both sides. The numbers are invented.

| Cause | Only Sales | Only Finance | Label | Owner and date |
|---|---|---|---|---|
| Cancelled | 70 | 0 | proven, list attached | closed |
| Placed in Nov., paid in Dec. | 38 | 0 | proven; back in December | Samira, 4 Jan. |
| Placed in Oct., paid in Nov. | 0 | 25 | proven by the date | closed |
| No reason yet | 35 | 0 | open, 5 opened at the origin | Samira, 4 Dec. |
| **Sum** | **143** | **25** | | |
| **Balance** | **118** | | agrees with 1,200 − 1,082 | |

Three details make the sheet work. The two columns prevent the balance from hiding the gross figure. The last line checks the sheet itself: if 143 minus 25 does not give the original difference, there is an error in the reconciliation. And each open line has a person and a day.

The announcement changes with it. "Of the 118 difference, 108 are explained" becomes "between the two lists there are 168 orders that do not coincide; 133 have a cause, and 35 are still being checked". The first sentence was true and looked better than the situation.

## One home per question
Samira's sheet explains November. In January another quarrel appears, and this time there are **three** numbers. "How many orders were late in December?" Igor has 64 on the Sales dashboard. Benta, from delivery, has 41. Customer service counts 90. Samira could reconcile again. She realises that she will be doing it every month.

The author's practice is a short list: **each question has a home, where the number is calculated, and the other screens read the published result**. Before creating a report, you look for the question on the list.

| Question | Home | Who reads from it | Why there |
|---|---|---|---|
| How many orders were paid? | Finance | the board, Sales | the money is recorded there |
| How many orders were placed? | Sales | stock, the board | the click is recorded there |
| How many orders were late? | Delivery | Sales, customer service | the time of delivery is recorded there |
| How many people complained of a delay? | Customer service | Delivery, Sales | the complaint is recorded there |
| How many collections in store were late? | **not yet measured** | nobody | the time at which the parcel is ready is not recorded |

Notice the fourth row. The 90 from customer service was not an error: it answered another question, which has now gained a name. And the last one stays on the list on purpose. Zero would look like a good result, and deleting the row would look like forgetting. What to write in a cell with no measurement is in [aula:null].

The test for the home is the place where the **fact is recorded**, and not the area that suffers most from it. The Basel Committee asks banks for something close: to strive for a single authoritative source for each type of risk [@bcbs2013, par. 36]. Its word is *strive*, and the table by question is our adaptation.

### A home is also a territory
Igor loses a screen. He built it over two Sundays, and on it "late" starts counting a day before the promised date, because that is when the big customer rings. He says: "delivery's number is the number of someone who does not want to look bad".

It is an accusation, and it is also an argument. Benta calculates her own team's delay. On her side, the sentence is: "Sales promises without asking, and then measures my delay". Each protects something legitimate. Igor protects the customer who warns in advance. Benta protects a team held to deadlines it did not choose.

| Way out | For | Against |
|---|---|---|
| switch off Igor's screen | a single number, tomorrow | he loses a useful warning and rebuilds the spreadsheet in secret |
| leave all three screens | nobody quarrels today | the February meeting starts the same way |
| home in Delivery, with the rule in view, Igor's view under another name, and a check from outside | the question has one answer, and the warning goes on | two months of work, and Benta is now checked |

Noêmia decides on the third. "Late orders" lives in Delivery. Igor's sum becomes "**orders at risk of delay**", comes out of the same record and is still his. And Samira draws twenty orders a month at random to check at the origin, because whoever calculates the number about their own work should not be the only one to look at it. Benta did not like the last part. She accepted it on learning that the check would also show how many deadlines Sales had promised without asking.

The price is written down. For two months the two screens live side by side, with an end date. And a single home carries a risk: if it is wrong, everyone is wrong in the same way and with conviction. That is why this lesson's design rule keeps a second measure for the numbers that hurt.

::: exercicio Choose the home
"How many people took part in the training?" is answered by three areas: the people team counts enrolments, the course platform counts who opened the lesson, and each manager counts who says they finished. Write the list of homes, with at least two questions, and the sentence you would say to the manager who is going to lose the spreadsheet.
:::
::: solucao
One version. "How many people enrolled?" lives with the people team. "How many opened the lesson?" lives on the platform. "How many completed it?": not yet measured, because the platform does not record the end; the record has to be switched on, with a date. To the manager: "your spreadsheet showed that nobody was measuring completion. Once the record exists, you read from there and stop counting by hand. Until then your number stays, under the name *completion reported by the team*".

**Marking, from 0 to 5.** Separates questions in place of electing one number (2). Gives the home by where the record is made (1). Keeps what is not measured, with what is missing (1). Acknowledges the spreadsheet and says what happens to it (1).
:::

**One step up.** A principal reads the list looking for the home whose owner is also the person held to the number. On those rows, they ask for a check from outside from the very beginning, the same for every area, so that it does not look like suspicion of one person. A director looks at the hidden spreadsheet and asks what need it met. The answer is usually a question that nobody put on the list.

## When not to reconcile
Some differences do not deserve an afternoon. Leave them alone, in writing, in three situations.

**No decision uses both.** A report nobody opens can disagree in peace. The better question is why it still exists, the subject of [aula:vaidade].

**The gross range does not reach the limit.** The stopping sum has already answered. Record the open balance and move on.

**One of the numbers is about to end.** If the old system will be switched off in two months, reconcile what needs to migrate, not the whole history.

The opposite also holds. Other people's money, medicines, rights and punishment call for reconciliation even when the total is small. There, the limit is one item.

## Exercises, from recognition to proof
::: exercicio 1. What kind of difference is this?
Name the most likely family of cause and the test you would run. (a) The difference is 40 in January, −40 in February and 3 in March. (b) One system's total is always 1.12 times the other's. (c) The whole difference is in orders loaded between 2 and 3 am on the 14th.
:::
::: solucao
(a) Date: the sign changes the next month. Test: do January's items reappear in February? (b) Unit or calculation, such as tax or delivery included. Test: redo one item by hand with and without the 12%. (c) A loading fault. Test: count that batch's records at the origin and at the destination. In (a), the quarter's balance is almost zero, and anyone looking only at the quarter would see nothing.
:::

::: exercicio 2. The size of what is hidden
Two systems have 5,000 and 4,980 records. Matched by identifier, 4,900 are shared. Work out the balance, the gross figure and how many records each side has alone. Which sentence would you avoid in the report?
:::
::: solucao
Only in the first: 100. Only in the second: 80. Balance: 20. Gross: 180, nine times the balance. The sentence to avoid is "a discrepancy of 0.4%". It divides 20 by 5,000. The records that do not coincide are 180 out of 5,080 distinct records, 3.5%.
:::

::: exercicio 3. Two agreements
The board's dashboard and the manager's report show 7,412 customers. Both read the same table. The billing department, with a separate system, shows 7,390. Which comparison teaches more about the quality of the number, and why?
:::
::: solucao
The second. The dashboard and the report have an error correlation close to 1: they would coincide even if the table were wrong. The coincidence proves that both read correctly, and nothing beyond that. Billing errs by other routes. The difference of 22 is small and is informative, because it could have been large. The customers still have to be matched: 22 is a balance.
:::

::: exercicio 4. Three meters
A balance requires $x_1 = x_2 + x_3$. The readings are 200, 120 and 74, with typical deviations 3, 2 and 1. Say whether the gap looks like a gross error, and adjust if appropriate.
:::
::: solucao
Gap: $200 - 120 - 74 = 6$. Sum of the variances: $9 + 4 + 1 = 14$, whose root is 3.74. The gap is worth 1.6 deviations: large, but common enough to adjust with a note. Adjustments: $x_1 = 200 - 9 \times 6/14 = 196.14$; $x_2 = 120 + 4 \times 6/14 = 121.71$; $x_3 = 74 + 6/14 = 74.43$. Check: $121.71 + 74.43 = 196.14$. The most reliable meter moved least.
:::

::: exercicio 5. When the average makes things worse
Two numbers measure the same thing. The first has an error of variance 1. The second, of variance $k$. The errors are independent and unbiased. For which values of $k$ is the plain average worse than using the first alone? And which combination is always the best?
:::
::: solucao
The plain average has variance $(1+k)/4$. It exceeds 1 when $k > 3$. With a very poor second number, "meeting in the middle" spoils the good one. The best combination $w x + (1-w) y$ minimises $w^2 + (1-w)^2 k$. Differentiating: $2w - 2(1-w)k = 0$, so $w = k/(1+k)$. The variance becomes $k/(1+k)$, which is less than 1 for every finite positive $k$. A poor source still helps, provided it gets the weight it deserves. If the errors are correlated, this sum changes.
:::

## A qualifying case: the vaccination campaign
::: exercicio Two counts and one payment
A fictional municipality has closed its October campaign. Its health centres add up to **9,150** doses given. The state system shows **8,400**. The state pays an incentive if coverage reaches 90% of the target population, which is 10,000 people. The data team found that:

- 410 October doses were typed in during November. The health centres count them in October, and the system in November.
- 260 doses were given to residents of other municipalities. The health centres count where the dose was given, and the system where the person lives.
- 120 records are repeated in the health centres' forms.

The health secretary wants to send 9,150. The accountant wants to send 8,400. The meeting is tomorrow. Say whether the sum closes, which number answers the incentive rule, what still needs to be seen and what you write today.
:::
::: solucao
**The sum overshoots.** The difference is 750, and the causes add up to $410 + 260 + 120 = 790$. There are 40 left over *below zero*: the causes explain more than there is. That is not "almost matched". It is a sign that some items sit under two causes. If 40 of the repeated records are of outsiders, they were deducted twice, and $790 - 40 = 750$ closes.

**Check from the other side.** Taking the repeats and the outsiders away from the health centres, with 40 in common: $9{,}150 - 260 - 120 + 40 = 8{,}810$. Adding the late doses to the system: $8{,}400 + 410 = 8{,}810$. The two routes reach the same place. The hypothesis of the 40 still has to be seen in the forms.

**The decision depends on the rule, not on the sum.** If the incentive measures residents vaccinated, the number is 8,810. Even without knowing the overlap, it lies between 8,770, with no item in common, and 8,890, with all 120 repeats among the outsiders. In either case, below 9,000. It misses. If the rule measures doses given in the municipality, they are $9{,}150 - 120 = 9{,}030$. It makes it by 30. The question that settles the meeting is in the text of the regulation, not in the spreadsheets.

**What gets written today.** "We gave 9,030 doses in October, of which 8,810 to residents, according to the work done so far. Neither 9,150 nor 8,400 should be sent: the first has 120 repeats, and the second does not yet include 410 doses typed in during November. We are confirming 40 records that appear to be on two lists. The incentive rule defines which of the two counts; we have asked the state today."

**Marking criteria.** A high mark for noticing that overshooting is a problem, checking from both sides, showing that the decision does not depend on the 40 under one of the readings, and asking for the regulation. A middling mark for choosing 8,810 without looking at the rule. A low mark for proposing the average, 8,775, or sending 9,150 because it favours the municipality. There is a second defensible answer: sending 8,400 with a note on the 410, if the deadline prevents correction and the system accepts amendments.
:::

## A research project that fits in one semester
**Question.** Does reporting the gross figure, instead of the balance, change what people do about a discrepancy?

**Method.** A questionnaire experiment. Each participant reads the case of a shop and decides whether to investigate, publish or wait. Half receive "unexplained difference: 10 orders". The other half, "35 on one side and 25 on the other, a balance of 10". The situation is the same. Draw at random who reads which version, and register the analysis plan beforehand.

**Data.** Two hundred people per group make it possible to see a difference of about 14 percentage points in a decision that splits the room in half, with an 80% chance.

**Threats.** It is a case on paper, with no boss and no deadline. People who work in accounting may already know the answer: record their occupation. The long version has more text, and part of the effect may come from that: include a third group with a neutral sentence of the same length.

# lembrar
## What is firm and what is choice
**Proven.** The balance is never larger than the gross figure, and equals it only when the whole open balance is on one side. Two sources with correlated errors agree more and, once combined, are less accurate. The gap in a balance is shared out by variance, when the errors are small and unbiased.

**Documented.** Large differences between public statistics shrink a great deal when the right rule is applied: trade between Canada and China, registered employment in Brazil. Some withstand decades of competent people. And a rule that assigns blame before investigating has already destroyed lives.

**Measured in experiments, in another context.** Stating uncertainty in numbers costs little trust. Repeated sources convince as much as independent ones. We investigate harder what displeases us. None of this was measured in company meetings, as far as this search reached.

**This lesson's choice.** One cause per item, in a written order. The two-column sheet. Stopping by the gross range. Publishing both numbers with the bridge. They are defensible rules, and another team may prefer others.

## Debates that continue
::: debate One official number, or two in view?
**For one.** Conflict is tiring, takes up meetings and erodes the authority of whoever publishes. A dashboard with two values will be quoted by halves, from the side that suits.

**For two.** The second number is the alarm. Hiding it does not end the disagreement, and when an outsider finds it the damage is greater.

**Where the evidence helps.** The studies on conflict aversion explain the discomfort. Those on uncertainty suggest that stating a doubt with its size costs little. None tested the exact situation: a company that publishes two measures with a bridge. This lesson's position is to publish one prominent number for each question, with the bridge one click away.
:::

::: debate Adjust the data, or only record the difference?
Engineering adjusts: it returns values that close the balance. Accounting distrusts an adjustment without a document. Both have reasons. The engineers' adjustment is valid when there is a model of each meter's error and the gap fits within it. Sales and payments have no such thing, and adjusting there would mean inventing orders. Diego Menezes, in a doctoral thesis at the Federal University of Rio de Janeiro, reviewed 50 estimators for making the adjustment without letting a gross error contaminate the rest [@menezes2021, abstract]. The problem of telling small error from gross error still occupies the field forty years on.
:::

## Open questions
::: aberto How much error lies behind a total that matches?
The inventory studies suggest a lot, and disagree on how to measure it. **How to investigate:** in one company, draw closes in which the totals coincided and match the items. Measure the ratio between gross and balance. **Threat:** those who agree to the study are usually those who already look after their data well. **It would change this lesson's conclusion** to find the gross figure almost equal to the balance in most cases: comparing totals would once again be a good first screen.
:::

::: aberto Does the correction reach those who used the wrong number?
The effects measured in the laboratory depend on how they are combined, and the authors and their critics are still arguing about it in the journal [@chanreply2025]. **How to investigate:** after a real correction, count the presentations and spreadsheets in which the old number still appears, a week and a month later. **Data:** the internal document search, with permission. **Threat:** personal copies are out of sight.
:::

::: aberto Do automatic tools find the cause, or only the symptom?
A program matches millions of items and points to the leftovers. Giving the cause requires knowing the rule on both sides. The case study from Brasília used artificial intelligence for sorting [@pinheiro2026]. **How to investigate:** give a tool a hundred discrepancies already resolved by people, with the cause hidden, and compare. Count separately the cases in which it invented a plausible cause. **Threat:** if the causes are described in some document it has read, the test measures memory.
:::

## Take this to Monday
Choose a number that appears in two places in your company. There is no need for a quarrel.

- Ask for the two lists, not the two totals.
- Count how many items are only on one side and only on the other. Write both values.
- Choose the largest cause and prove it with five items opened at the origin.
- Ask who would be charged if the difference were treated as an error. Can that person see the items?
- Write four sentences: which number counts for what, who decided, what is missing and when there will be news.

If the two totals already match, do it all the same. It is the only way to find out whether they agree or coincide.
