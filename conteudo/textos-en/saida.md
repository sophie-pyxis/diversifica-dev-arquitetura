# ideia
## An exit plan is a claim that can be false
The first pass showed a wall with five sheets of paper and a date that almost everyone read wrongly. Look now at what those sheets say together: "if we have to, we can be without this supplier in 48 weeks, without interrupting the fraud analysis". That is a sentence about the world. It can be true or false, and nobody finds out which by looking at the paper.

::: definicao Exit plan, in this lesson
A document that claims four things: **where** the service goes, **how long** it takes, **with which people and money**, and **which event** makes it start. The plan has been tested when at least one of the four has faced a result that could have proved it wrong.
:::

The definition belongs to this lesson. The last sentence is the one that makes the difference. A meeting in which everyone reads the plan and agrees could not prove anything wrong, except by accident. Exporting a sample and trying to use it somewhere else can. The test is worth the risk the plan runs in it.

Bank regulators reached a similar idea by another road. The European regulation on digital resilience, known as DORA, requires financial institutions to have exit strategies for technology services that support critical functions, and requires the plans to be complete, documented, reviewed from time to time and **sufficiently tested** [@dora2022, art. 28(8)]. The European Central Bank, explaining what it considers good practice, asks for the plan to be checked by someone who did not write it [@ecb2025, p. 15]. Whoever writes the plan has a reason to believe in it.

## Three similar words that ask for different work
A good share of bad plans are born from swapped words. Someone asks for an exit plan and receives a continuity plan, or a clause.

| Document | The question it answers | Typical horizon | At Girassol |
|---|---|---|---|
| Continuity plan | How do we carry on **during** a failure? | Hours or days | If the service falls today, three people check the largest purchases by hand |
| Exit clause | What **must** the other side do at the end? | Applies during the contract | Return the data and delete it afterwards |
| Exit plan | How do we **stop** depending? | Months or years | The five tasks on the wall |

The European Central Bank separates the two plans by their horizon: continuity measures look after the short term, and exit plans the long term [@ecb2025, p. 14]. The clause is the subject of [aula:clausulas], and measuring how tightly you are held is the subject of [aula:lockin]. This lesson looks after what comes next: turning the right to leave into a departure that happens.

One example shows why all three are needed. Imagine a contract with the best possible clause, which obliges the supplier to hand over everything in 30 days. On the thirty-first day Girassol receives a file with all its data. The 140 fraud rules are still written in a language that only the old service understands. The right has been honoured in full, and the credit union still cannot analyse a single purchase.

## There are two exits, and the plan usually describes only the comfortable one
The UK's prudential authority, which supervises banks and insurers, asks the plan to deal separately with two situations [@pra2026, p. 35].

The **planned exit** happens because of price, performance or strategy. You choose the date. The supplier keeps running, answers the phone and, with luck, cooperates. It is the one on Girassol's wall.

The **stressed exit** happens because the other side failed: it went bankrupt, was sold or was barred from operating. Somebody else chooses the date. The supplier may have no staff left. The same authority says this is the part that interests it most, and describes it as a last resort, for when continuity measures cannot cope [@pra2026, p. 36-37].

The difference between the two fits in one inequality. Call $T_s$ the time you need to leave and $T_c$ the time for which the service will still be available.

$$ T_s \le T_c $$

In a planned exit you control $T_c$: start earlier and it grows. In a stressed exit $T_c$ comes from outside. All that is left is to change $T_s$, and that can only be done beforehand.

```svg alt="Two pairs of bars. In the planned exit, 48 weeks of work fit in a contract that still lasts 60. In the stressed exit, the same 48 weeks meet only 6 weeks of service" legenda="Compare the bars in each pair. The work is the same in both situations. What changes is how long the old service stays on its feet. Invented numbers."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">planned exit</text><rect x="20.0" y="42" width="336.0" height="30" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="30" y="62" font-size="15" fill="#e6edf3" text-anchor="start">the service lasts 60 weeks</text><rect x="20.0" y="78" width="268.8" height="30" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="30" y="98" font-size="15" fill="#e6edf3" text-anchor="start">the work needs 48</text><text x="376" y="98" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">it fits</text><text x="20" y="146" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">stressed exit</text><rect x="20.0" y="158" width="33.6" height="30" rx="5" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2"/><text x="63.599999999999994" y="178" font-size="15" fill="#e6edf3" text-anchor="start">the service lasts 6</text><rect x="20.0" y="194" width="268.8" height="30" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="30" y="214" font-size="15" fill="#e6edf3" text-anchor="start">the work needs 48</text><text x="376" y="214" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">it does not</text></svg>
```

The consequence is uncomfortable. A 48-week plan is a good answer to the first situation and no answer at all to the second. For the second, Girassol needs a **minimum mode**: the piece of the service it can keep going with what it already has in-house, even if worse, while the 48 weeks run. I come back to it when we talk about a cloud company that closed.

## The idea of leaving is older than the technology
In 1970 the economist Albert Hirschman asked what people do when an organisation gets worse. They can **exit**, that is, change shop, job or party. Or they can use their **voice**: complain and try to mend it from the inside. **Loyalty** helps to explain why someone stays and speaks up instead of walking away. The framework became a reference in several fields, and the original book was not read for this lesson. Keith Dowding and colleagues reviewed thirty years of that literature and concluded that the scheme is more complicated than it looks: there are different kinds of exit, of voice and of loyalty, and they have to be separated before any hypothesis can be tested [@dowding2000].

For people who buy technology, the useful part is the link between the first two. Complaining to a supplier when you cannot leave is asking a favour. This reading is the lesson's own: **the exit plan serves the voice**. Most tested plans will never be carried out, and that does not make them a waste. They change the tone of the renewal conversation.

The case of the UK tax authority, told further on, shows the road in reverse. A huge body sold, in return for discounts, its own right to take services out of the contract. Years later it had to buy that right back.

## What research knows about those who leave
"Bringing back" an outsourced service has a name in the literature: *backsourcing*. Jefferson Molléri, Casper Lassenius and Magne Jørgensen reviewed the subject systematically and found little. There were 17 papers, with 26 cases, of which only six dealt with software development [@molleri2021, p. 1]. In a field that has discussed outsourcing for decades, the way back has hardly been studied.

They organised the work into five fronts: managing the change, looking after the relationship with the supplier, building competence, setting up the organisation and transferring responsibility [@lassenius2025, p. 4-5]. Notice what is odd about that list for anyone who thought of five technical tasks. Three of the five fronts are about people. On Girassol's wall, no sheet says "hire" or "teach".

The decision to leave has also been examined. Natalia Veltri studied six contracts at three companies in her doctoral thesis and concluded that loss of control and a change in the role of technology weighed on the decision to bring work back even when cost and quality pointed the other way; the power and beliefs of those in charge counted too [@veltri2005]. Dwayne Whitten, Subrata Chakrabarty and Robin Wakefield found, by survey, that companies with high switching costs preferred to stay and had bringing the work back as their last choice. The preference for moving to another supplier depended on the type of cost [@whitten2010].

The two results seem to quarrel, and they complete each other. The cost of leaving holds people in place. When they do leave, though, the main reason tends to be something other than price. An exit plan that contains only a sum about costs predicts badly the day on which someone will use it.

::: limite What these studies leave out
Veltri looked at three companies up close, which shows mechanisms and does not measure frequency. The study by Whitten and colleagues came from a survey, which records what people say they prefer. Both were consulted here through their abstracts. Before using them to support a decision, check in the original how they measured and who answered.
:::

## What goes out of the door, in eight lines
"Export the data" looks like one task. It is at least eight things, and each has its own way of being left behind. The list is the lesson's own, put together from the cases you are about to read.

| What has to leave | Sign that it was left behind |
|---|---|
| The records | The count does not match |
| The meaning | Rule 007 became 7 |
| The rules and settings | Nobody knows why this purchase is blocked |
| The history | Last year's decision cannot be reworked |
| The encryption keys and passwords | The file arrived and nobody can open it |
| The names and addresses | Every neighbouring system still calls the old one |
| What people know | The person who adjusted the rules no longer answers |
| The obligations | The supplier still holds a copy of what it should delete |

The fifth line deserves a warning. If the encryption keys live inside the supplier's service, exporting the encrypted data is exporting a safe without its combination. Ask where the key is kept **before** you need it.

The sixth is usually the slowest, and it is the one least often seen in a commercial proposal. The fraud service has an address, and eleven of the credit union's systems may know that address by heart. A layer of your own in the middle, with a name that belongs to Girassol, turns eleven changes into one. It has a price, discussed in [aula:lockin].

# imagine
## What moving house shows, and the three things it hides
**Where it works.** The date on the paper is the day the key is handed back. The work starts long before, and the calendar is ruled by the paint that has to dry, and not by the box that has to close.

**What it hides first: the landlord may vanish.** In the family's story, the building is still standing on the 30th. In a technology contract, the building may be sealed off on the Thursday.

**What it hides next: the new house may not be ready, and the date still stands.** The family sleeps at an aunt's for a week. One million seven hundred thousand pensioners and civil servants do not have that aunt. The case is in the "Break it on purpose" part.

**What it hides last: the furniture changes shape.** A sofa carried from one room to another is still a sofa. A fraud rule taken from one system to another has to be written again, and may become a similar rule. The family checks the move by counting boxes. Girassol has to open them.

# preveja
## People who plan in parallel tend to be optimistic, even without meaning to
The answer to the prediction was 48, because the export fits within the time for rebuilding. The sum is right **if each task lasts as long as it says**. If the durations can vary, the number 48 is too good, and that can be proved.

The method the wall uses has a name and a date. In 1961 James Kelley published the mathematical basis of the critical-path method, a model that brings together sequence, duration and cost for each part of a project [@kelley1961]. It works with one duration per task. Three years later Kenneth MacCrimmon and Charles Ryavec examined the assumptions of a sister method, PERT, which allows uncertain durations, and asked how large the errors of those sums were and in which direction they went [@maccrimmon1964].

The direction of the error, at a meeting point, comes out of a short proof.

::: teorema Where two tasks meet, the average misleads downwards
Let $X$ and $Y$ be the uncertain durations of two tasks that start together, and suppose the next one waits for both. Then the average wait is at least the larger of the averages:
$$ E[\max(X,Y)] \ge \max(E[X], E[Y]) $$
:::

::: demonstracao
In any possible situation, $\max(X,Y) \ge X$. Taking the average of both sides, $E[\max(X,Y)] \ge E[X]$. The same holds for $Y$. Since the average of the maximum is greater than or equal to both averages, it is greater than or equal to the larger of them. Equality only happens when the same task is always the slower one.
:::

In words: a delay in either of the two delays the meeting, and an early finish in only one of them brings nothing forward. There are more ways to lose than to win.

The effect grows with the number of tasks side by side. If each has an 80% chance of finishing on time and they do not influence one another, the chance of all finishing is 80% with one, 64% with two, 51% with three and 33% with five. A team that puts five fronts in parallel, each "quite likely", has built a plan that fails two times in three.

## Three predictions that usually go wrong
**"The notice is 13 weeks, so we have time."** This is the first pass's mistake. The legal date measures the letter. It has a variant: the contract that renews itself if nobody gives notice. In that case the date that matters comes even earlier, and missing it buys a whole year without anyone having decided anything.

**"The supplier will help, it is in the contract."** A contract can compel the delivery of a file. It can do less about goodwill. In one of the cases in the review by Molléri and colleagues, the relationship had already broken down and the contract had no exit conditions. The company spent two months negotiating the handback agreement alone before it could start work [@molleri2021, p. 12].

**"The hard part is moving the data."** Isomi Miake-Lye and colleagues reviewed what is known about system changes in a whole sector, health. They gathered 40 publications on hospitals and clinics that replaced one electronic patient record with another. Eight dealt with data migration. One of the works included noted that no two places used the same method to migrate [@miakelye2023]. The rest of the review talks about something else: slower people, too many alerts, appointments that did not return to their earlier number.

## The day of the switch is almost never the day things improve
The same review helps to correct the most expensive prediction of all, that the work ends when the new system is turned on. The four studies that measured time spent on consultations found a fall in productivity straight after the change. In one study with four hospitals and 39 clinics, compared with units of the same group that had not yet changed, waiting in the emergency department rose and took about a year to return to where it had been. New patient visits and orders for tests fell and **had not come back** when the study ended [@miakelye2023].

There is good news too, and it belongs on the same page. A study of 17 hospitals that changed their record system found no link between the change and 30-day mortality, nor with readmissions [@miakelye2023]. Changing was painful and, in that group, did not show up as dangerous.

Take one line from this to the wall. After "switch to the new system" a sheet is missing: "return to the earlier pace". Its duration is not known. In the studies that measured over time, it lay between three months and more than a year.

::: limite A hospital is not a credit union
Most of the publications describe a single place, usually large and with a research team, leaving a home-grown system for a commercial one [@miakelye2023]. Girassol's recovery time may be very different. What travels is the shape of the curve, a fall followed by a slow climb, and the question it forces you to ask.
:::

# rodar
## Girassol's wall, with the uncertainty in view
Hélio goes back to the wall with a red pen. Beside each task the team writes a second number: how long it would take if it gave trouble. And a chance for each. The numbers are invented, and the way of combining them is not.

The program below goes through every possible combination and adds up the chances. Nothing is drawn at random.

```python rodar
from itertools import product

# possible weeks for each task, and the chance of each one
cases = {
    "map": [(4, 0.6), (6, 0.4)],
    "export": [(6, 0.6), (10, 0.4)],
    "rules": [(16, 0.6), (22, 0.4)],
    "together": [(26, 1.0)],
    "switch": [(2, 0.8), (4, 0.2)],
}


def deadlines():
    chance = {}
    for m, e, r, t, s in product(*cases.values()):
        end = m[0] + max(e[0], r[0]) + t[0] + s[0]
        p = m[1] * e[1] * r[1] * t[1] * s[1]
        chance[end] = chance.get(end, 0) + p
    return sorted(chance.items())


so_far = 0
mean = 0
for weeks, p in deadlines():
    so_far += p
    mean += weeks * p
    print(f"{weeks} weeks: so far {so_far:.0%}")
print(f"mean: {mean:.1f} weeks")
```

Compare the first line with the first pass's answer. The number 48 is still there, and its chance is 29%. The average is almost 52 weeks. To have more than nine chances in ten, the team needs 56.

```svg alt="A staircase rising from left to right: 29% chance of finishing in 48 weeks, 55% in 50, 60% in 52, 79% in 54, 97% in 56 and 100% in 58" legenda="Read the height of each step as the chance of having finished by that week. The plan on the wall is on the first step. Yellow marks the deadline the team decided to promise."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M36 206H392" stroke="#a9b7c6" stroke-width="2"/><rect x="46.0" y="159.6" width="50.0" height="46.400000000000006" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="71" y="152.6" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">29%</text><text x="71" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">48</text><rect x="103.0" y="118.0" width="50.0" height="88.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="128" y="111.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">55%</text><text x="128" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">50</text><rect x="160.0" y="110.0" width="50.0" height="96.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="185" y="103.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">60%</text><text x="185" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">52</text><rect x="217.0" y="79.6" width="50.0" height="126.4" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="242" y="72.6" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">79%</text><text x="242" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">54</text><rect x="274.0" y="50.79999999999998" width="50.0" height="155.20000000000002" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="299" y="43.79999999999998" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">97%</text><text x="299" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">56</text><rect x="331.0" y="46.0" width="50.0" height="160.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="356" y="39.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">100%</text><text x="356" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">58</text><text x="214" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">weeks from the start</text></svg>
```

Which number goes to the board? All three are honest, and they answer different questions. "What is the deadline if everything goes as written?" is 48. "What is it on average?" is 52. "From when can I promise without fear?" is 56. The mistake is to say the first and let people hear the third.

::: experimento Change one number and watch the queue
Change the chance of "rules" to `[(16, 0.9), (22, 0.1)]`, as if the team had already rebuilt a part and learnt the pace. Run it again. Then undo it and do the same with "export". Only one of the two changes moves the result. It is the task with no slack, and that is where a test buys most.
:::

The program's hidden assumption is that delays do not influence one another. In life they tend to travel together: the person missing from the mapping is the same one missing from the rules. When that happens the extremes become more likely, the good one as well as the bad, and 56 stops being so safe.

## One point does not make a line
In the first pass's exercise, 5% of the data came out in 3 days, and the sum led to 60 days for the whole. The sum assumes that everything grows in the same proportion. Sometimes the time has two parts: a **fixed** one, for requesting access, configuring and opening the first connection, and one that **grows** with the volume.

$$ T(v) = a + b \, v $$

With a single test there are infinitely many possible lines. With two, one is left. Suppose the team repeats with 10% of the data and takes 4 days. The second slice of 5% cost one day, and not three. So $b = 0.2$ days per percentage point, $a = 2$ days, and the whole comes to $2 + 0.2 \times 100 = 22$ days.

```svg alt="A graph with two tests, at 5% and 10% of the data. The line that leaves zero and passes through the first reaches 60 days. The line through both reaches 22 days" legenda="The two points are tests. The dashed line uses only the first and assumes there is no preparation. The solid one uses both. The difference, at the end, is 38 days."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M50 24V210H372" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M50 210.0L350 42" stroke="#f472b6" stroke-width="3" stroke-dasharray="7 6" fill="none"/><path d="M50 204.4L350 148.4" stroke="#34d399" stroke-width="3.5" fill="none"/><circle cx="65" cy="201.6" r="6" fill="#facc15"/><circle cx="80" cy="198.8" r="6" fill="#facc15"/><text x="340" y="36.0" font-size="16" fill="#f472b6" text-anchor="end" font-weight="700">60 days</text><text x="366" y="136.4" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">22 days</text><text x="150" y="60" font-size="15" fill="#f472b6" text-anchor="middle">first test only</text><text x="250" y="192" font-size="15" fill="#34d399" text-anchor="middle">with both tests</text><text x="50" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="350" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="200" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">data exported</text></svg>
```

The error happens in the other direction too. Many services limit the speed of anyone who downloads a lot, and then the second slice takes **longer** than the first. If 10% took 8 days, the line would give 98 days, and it would no longer even be a line. This is the point that matters: a partial test needs two sizes. The second costs little, because the preparation has already been paid for.

## Zero errors in the sample does not mean zero errors
The check in the first pass compared two rules. How many have to be compared? The answer comes from medicine, which has the same problem: a treatment was used on $n$ people and nobody fell ill. What does that prove?

In 1995 Ernst Eypasch and colleagues, surgeons in Cologne, recalled a sum that fits on a napkin: if no bad event appeared in $n$ cases, with $n$ greater than 30, the upper limit of the 95% confidence interval for the rate is about $3/n$ [@eypasch1995].

::: demonstracao Where the three comes from
If the true error rate were $p$, the chance of seeing no error in $n$ records drawn at random would be $(1-p)^n$. Look for the largest $p$ for which seeing nothing would still be reasonably possible, say 5%:
$$ (1-p)^n = 0.05 \;\Rightarrow\; n \ln(1-p) = \ln 0.05 \approx -3 $$
For small $p$, $\ln(1-p) \approx -p$. So $p \approx 3/n$.
:::

| Records checked, all correct | What you can claim | In 2 million records |
|---|---|---|
| 100 | Error of up to 3% | Up to 60,000 wrong |
| 300 | Error of up to 1% | Up to 20,000 wrong |
| 3,000 | Error of up to 0.1% | Up to 2,000 wrong |

The table works both ways. It protects you from the person who checks twenty lines and declares victory. And it shows that nobody has to check two million by hand.

Two conditions hold the sum up. The sample has to be **drawn at random**: the first 300 lines of a file tend to be the oldest and the most alike. And migration errors come in blocks. If every rule created before 2019 lost its zeros, a general draw may catch none of them when they are rare. The way out is to draw **within each group**: by year, by type, by author, and to include the odd cases on purpose, such as the name with an accent, the negative value, the empty field and the date of 29 February.

## Checking at four heights
Sampling does not replace the sums that can be done on everything. A complete check climbs four steps, and each catches a defect the one before lets through.

1. **Count.** The same number of records, by table and by year. Catches a truncated file. It is what the team did the first time.
2. **Add up.** The total in money, the earliest and latest date, the number of empty values in each field. Catches a swapped column and a rounded value.
3. **Compare.** Record by record, by sample in each group, or in full if the machine can cope. Catches 007 that became 7.
4. **Use.** Run an old month's purchases through the new system and see whether the decisions match those made then. Catches what is right in the file and wrong in the rule.

The fourth step is the only one that tests the **meaning**. It is also the only one the old supplier cannot do for you. If the credit union stops at the third, it will have proved that it owns the data. It will not yet have proved that it owns the fraud analysis.

The Brazilian rule for financial institutions puts that check in an interesting position. The contract for a relevant service has to provide that the replaced company deletes the data only **after** the transfer and after confirmation that what was received is intact and available [@cmn4893, art. 17, IV, b]. The order matters: without your confirmation, nobody deletes. Whoever confirms too fast, after counting lines and nothing else, gives up the only good copy.

## Four rungs of testing, from the cheapest to the truest
To test an exit in full would be to leave. The US standards institute, NIST, separates three things that conversation mixes up. In a **tabletop exercise**, people meet and discuss what they would do. In a **functional exercise**, they carry out their own role in a simulated environment. In a **test**, a system or component is measured with numbers, as close as possible to real operation [@nist80084, p. ES-1, ES-2]. The text deals with contingency plans; the ladder for exits is this lesson's adaptation.

```svg alt="A staircase with four steps: talk about the plan, walk through each task with whoever will do it, move a sample and live a day without the supplier" legenda="Climb from left to right. Each step costs more and can prove more of the plan wrong. Underneath, what each one reveals."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="12.0" y="152" width="90.0" height="44" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="57" y="179" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">Talk</text><text x="57" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">role with</text><text x="57" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">no owner</text><rect x="107.0" y="116" width="90.0" height="80" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="152" y="143" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Walk it</text><text x="152" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">password</text><text x="152" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">no one has</text><rect x="202.0" y="80" width="90.0" height="116" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="247" y="107" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Move</text><text x="247" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">time and</text><text x="247" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">format</text><rect x="297.0" y="44" width="90.0" height="152" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="342" y="71" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Go without</text><text x="342" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">what was</text><text x="342" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">forgotten</text><text x="12" y="34" font-size="15" fill="#a9b7c6" text-anchor="start">costs more, proves more</text></svg>
```

- **Talk.** Two hours, a story and questions. "The supplier has told us it closes in six weeks. Who calls whom?" Reveals a role with no owner and a wrong phone number.
- **Walk through.** Whoever will do each task explains how, with the screen open. The European Central Bank recommends this walk to check whether the people available can do what the plan says [@ecb2025, p. 15]. Reveals the password nobody has.
- **Move a sample.** Export, load somewhere else, rebuild one rule. Reveals time and format.
- **Live a day without it.** Cut access in a rehearsal environment and work in minimum mode. Reveals what the plan forgot.

What is known about the effect of these exercises comes almost entirely from health. Elena Skryabina and colleagues reviewed 86 studies of emergency exercises. The gain most often reported for organisations was **finding gaps in the plans**, and people came out knowing more and feeling more confident. Whether that lasts and improves the response in a real emergency, the authors say, is not clear [@skryabina2017]. A newer review, with part of the same team, compared expensive exercises, with an ambulance in the street, and exercises on boards with pieces: the cheap ones taught similar things [@ratwatte2025].

Two pieces of advice follow, with the strength the evidence allows. Start with the cheap one, because it already finds gaps. And distrust the good feeling at the end of the session: confidence is a result that is often measured, and capability almost never is.

## The last sheet on the wall: returning to pace
The hospitals taught us that the switch opens a curve, and not a full stop. It can be followed with three numbers, measured **beforehand**, for at least two months, and every week afterwards.

- **How much gets done.** Fraud analyses completed per day.
- **How long it waits.** The age of the oldest case in the queue. The length of the queue misleads, because light cases come and go while the difficult one grows old.
- **How often it is wrong.** Good purchases blocked and frauds that got through.

Write on the wall what it means to have returned: "two weeks in a row with all three numbers equal to or better than before". Without that sentence, the return is decreed in a meeting, on the day the subject becomes tiresome.

Write the limit on the other side too: "if the age of the oldest case passes ten days, we stop bringing in new work". A group of four hospitals had appointments that did not return to their earlier number for as long as the study lasted [@miakelye2023]. Whoever measured beforehand could say so. Whoever does not measure beforehand argues over memories.

The earlier measurement has a second value. It defends the new system, which tends to be blamed for problems that already existed. A queue of 90,000 cases on the day of the switch is information; the same queue discovered three months later is an accusation.

# linhas
## Mapping: the list nobody has on the day of the rush
The first line on the wall is the least showy. A British case shows the price of not having it ready. In July 2017 Carillion, which built and looked after buildings for the government, announced an enormous loss. The Cabinet Office wanted to know which public contracts existed with it. There was no complete list: the main database did not include local councils, railways, schools or hospitals. It had to ask **Carillion itself**, and a working list was only ready at the end of August [@naocarillion2018, p. 30]. On the day of the liquidation, in January, information on schools and councils was still being sought [@naocarillion2018, p. 7].

Whoever depends on the supplier to find out how much they depend on it has started late. For Girassol, the small version of this problem is asking the fraud service which systems consult it.

A useful map answers five questions for each dependency: what passes through it, who owns it on our side, what stops if it stops, how long we can be without it, and when someone last checked the answer. The last one ages faster than the others.

## Exporting: the copy, the dictionary and the key
The right to take your data has improved a great deal on paper. The European data regulation deals with switching between cloud processing services and obliges the contract to provide, among other things: notice of no more than two months to start the switch; a transition of up to 30 calendar days, with help from the supplier and the service running; at least 30 days after that to fetch the data; and deletion at the end. If 30 days are technically unfeasible, the supplier has to justify it and propose another period, of up to seven months [@dataact2023, art. 25]. From 12 January 2027 it cannot charge for the switch either [@dataact2023, art. 29]. What "free" covers was discussed in [aula:egresscusto].

Put those periods beside the wall. Two months plus thirty days makes about 13 weeks, the number in Lúcia's letter. Girassol needs 48. European law has shortened the supplier's part. The home side's part is the same size as before, and now it is the one in charge. (The credit union is Brazilian, and the regulation appears here as a comparison.)

The same article asks for a complete list of the categories of data that can be taken and of those left out because they would reveal the inner workings of the service [@dataact2023, art. 25(2), points e, f]. It is a good question for any contract, in any country: **what will I not be able to take?** In a fraud service, the likely answer is the most valuable thing: the weights of the model that learnt from your purchases.

## Rebuilding: what is in someone's head does not come in the file
Sixteen weeks to rebuild the rules assumes that somebody knows why each one exists. Four studies looked closely at that passage.

**In Brazil.** Emilie de Morais and colleagues, from the University of Brasília, followed a ministry while it changed software supplier, between December 2016 and February 2017. The ministry's team in that coordination office had three people. In the contract that was ending, the transition plan was optional, and there was no period in which the old and the new supplier worked together. The new contract made the plan compulsory and provided for the overlap [@morais2017, p. 428-431]. In the first project, which completed all the planned training, the share of work ready per cycle went from 40% to 83% and then 100%. In the second, which completed half of it, the share went from 75% to 71% and also reached 100%. Two projects are not enough to say that the training made the difference. What got stuck was something else: checking the products took 30 days in one project and 18 in the other, because the new supplier did not know about the ministry's quality guides. Nobody had told it they existed [@morais2017, p. 431-432].

**In Europe.** Erik Beulen, Vinay Tiwari and Eric van Heck followed an energy company that handed the care of its systems to a distant team, with 25 interviews before, during and after. The sessions for passing on knowledge, planned in two stages of one month, were cut short because important people were leaving. Some of those who knew were going to be replaced by those who were learning, and there was resistance [@beulen2011, p. 211-216]. The person in charge of the transition asked both sides to sign a form for each subject passed on, one saying it had taught and the other that it had learnt. He recognised the limit himself: the basics get across, and what someone has gathered over years of work does not come out in four weeks [@beulen2011, p. 216].

**In Norway.** The labour and welfare administration, NAV, brought the development of more than a hundred systems in-house in about three years. The formal passing on of knowledge took from two to six months per area, and some people said it takes up to two years to become fully productive [@lassenius2025, p. 28]. The file helped less than sitting together: people from both sides worked in the same teams, solving problems in pairs.

**In Alagoas, in north-eastern Brazil.** Tárcio Bezerra, in a doctoral thesis, simulated the relation between the in-house capability of two public bodies and that of their suppliers, so that managers could see effects that take time to appear. The study starts from the idea that a great deal is outsourced without understanding how the two capabilities feed each other over time [@bezerra2015].

Together they suggest a change in the order of the wall. "Learning the rules" should not begin when the plan begins. It is work for while the contract is running. One person at the credit union who rewrites one rule a month, with its reason, reaches exit day with part of the critical path ready. The inference is this lesson's.

::: exemplo A card for one rule
**Rule 012.** Warn when there are three purchases in different cities within one hour. **Why:** the cloned-card fraud in March, 41 members. **Exception:** registered lorry drivers, at the request of the roadside branch. **Who knows more:** Davi. **How to test:** purchases from 14 March. **If it goes missing:** the fraud gets through, and nobody notices at the time.

It takes ten minutes to write and days to rediscover. The case is fictional.
:::

## Keeping both together: the task that does not fit in this lesson
Twenty-six weeks are more than half the path. What that costs, when to stop comparing and why the old one insists on staying are the subject of [aula:dualrun]. For the exit plan, one detail matters: this is the only task on the wall that needs the supplier **in a good mood and on its feet**. In a stressed exit it disappears. The plan loses its safety net exactly when it needs it most.

## Switching: one piece at a time
At NAV the handover was by system, and not all at once. No contract was broken before its end. The organisation started well before expiry, told the suppliers early and used the contract's optional years in three areas that needed more time. The penalties for serious faults were suspended during the handover, so that staff could work on the code before the formal end [@lassenius2025, p. 29-32].

That last point deserves a slow reading. While the contract punished the supplier for any failure, it had every reason to let nobody touch the system. The exit required **loosening** a clause that protected the customer. An exit plan that only hardens the contract may lock the door from the inside.

The European energy company reached the same choice after being hurt. In an earlier transition, with another supplier, it tried to hand over everything at once. In the next one it demanded stages, with entry and exit criteria for each [@beulen2011, p. 213-214].

## Giving notice: what it costs to arrive with no slack
In the first pass's situation, 8 weeks were missing and the supplier knew it. What is the highest price it can charge? Whoever negotiates with no time left will pay up to the cost of the least bad alternative that remains.

The fair extension comes to 0.55 million. The alternative within the credit union's reach was to renew for a year, at 3.6 million. Between 0.55 and 3.6 there is room for the supplier to ask for almost anything, and it needs no bad faith: it needs to know arithmetic. If the team had started at the right time, the gap to fill would be zero, and there would be nothing to charge for.

$$ \text{power of whoever stays} \approx \min(\text{cost of renewing},\ \text{cost of stopping}) - \text{fair price} $$

The formula is an aid to thinking, and not a law. It points to where the protection lies: in the alternatives, and not in the skill of the negotiator. Preparing the alternative is the lesson of [aula:batna].

There is an inexpensive measure that changes this sum and has to be requested **at signing**: an option for a short extension, three months at a time for instance, at the current price. When the contract is being won, the supplier gives this away for almost nothing. In week 35 it is worth gold.

## What the rule really asks for
It is worth reading the rules side by side, because the word "test" appears in them with different force. Read on 28 December 2026.

| Rule | What it says about leaving | What it does not say |
|---|---|---|
| CMN Resolution 4,893 (Brazil), arts. 17 and 19 to 21 | A contract with return and deletion of the data; scenarios that consider **replacing** the company; controls with tests | Does not use the phrase "exit plan" or set an exit test |
| DORA, art. 28(8) | An exit strategy for critical functions, with tested plans | Does not say how often or how deeply |
| European Central Bank guide | Milestones, tasks, skills, time and cost; a desktop review as the minimum; checking by someone else | It is good practice, and not a new obligation |
| UK supervision, SS2/21 | Separate planned and stressed exit; define success beforehand | Does not prescribe the form of exit |
| IN SGD 94 (Brazil), art. 35 | At the end: people and resources to carry on, final versions, knowledge transferred, access revoked | Applies to federal bodies, and not to companies |

[@cmn4893, art. 17, 19, 20 and 21; @dora2022, art. 28; @ecb2025, p. 13-15; @pra2026, p. 35-39; @in942022, art. 35]

The British version read here is the one of March 2026, which takes effect on 18 March 2027. The Brazilian resolution was amended in December 2025 in other articles; those dealing with the end of the contract remain as in the table.

One passage of the resolution goes unnoticed and deals with the reverse situation. If it is the **financial institution** that enters a resolution regime, the supplier has to give at least 30 days' notice before cutting the service and accept a request for 30 more [@cmn4893, art. 17, sole paragraph]. The regulator thought of the bank that fails. For the supplier that fails, it asks you to have scenarios.

For federal departments, the Brazilian contracting rule also says to think about the door before going in: the preliminary study must assess actions that allow the solution to be replaced in future, and the cloud contract has to ensure the portability of data and software [@in942022, annex, items 1.4.1 and 4.2.2]. The idea was already in the earlier rule, from 2010, which required a "continuity plan" with knowledge transfer and contract transition, as Graziela Guarda's dissertation shows [@guarda2011, p. 5]. The rule has existed for more than fifteen years. The ministry studied in 2017 still had a contract in which the plan was optional.

## What a test is worth before you run it
Girassol's test costs four weeks of one person's work a year. Say that comes to 40 thousand. Is it worth it?

Suppose the test can reveal, in time, that the rebuild takes 8 weeks longer. Discovered early, the delay costs little: you start sooner. Discovered late, it costs the extension, 0.55 million. Call $q$ the chance that this delay exists **and** that the exit happens. The test pays for itself when

$$ q \times 550 \ge 40 \quad\Rightarrow\quad q \ge 0.073 $$

About 7%. The sum has a fragile premise, that the test always finds the problem. If it finds it half the time, the requirement doubles, to nearly 15%.

Now notice what the sum says about other services. A survey tool that can be replaced in an afternoon does not justify any test. The regulator agrees with the spirit: the word that appears in the rules is proportionality [@ecb2025, p. 15]. A tested plan for everything is an expensive way of not testing what matters.

## The minimum mode is designed beforehand, with one question per function
In a stressed exit, what holds the house up is the piece you can do alone. It is not born on the spot. The UK supervisor asks firms to think of temporary measures that can keep the service going, even if they do not suit the long term [@pra2026, p. 38].

For each function of the service, ask: what happens if it is done **worse**, **more slowly**, **for fewer people**, or **not at all** for two months? Girassol filled it in like this:

| Function | In minimum mode | What we accept losing |
|---|---|---|
| Block a suspicious purchase | Ten of the 140 rules, in a spreadsheet the card system reads | Rare frauds get through |
| Warn the person | An ordinary message, with no automatic reply | More phone calls |
| Learn new frauds | A meeting of Davi and Marina on Mondays | Days of delay |
| Monthly report | Suspended | Nothing urgent |

The ten rules were not chosen by opinion. The team counted how many frauds each had caught in the last year, and ten of them accounted for most of the money. The numbers are invented; the practice of counting before choosing holds for any service.

The minimum mode has a hidden use. It is the first draft of the destination. If ten rules in a spreadsheet hold for two months, perhaps the credit union does not need all 140, and the 16-week task shrinks. Preparing for the worst day sometimes makes the ordinary day cheaper.

## What triggers the exit
The plan's fourth claim is missing: which event makes it start. Without it, a stressed exit becomes a debate about whether things are bad enough yet.

The UK supervisor suggests defining beforehand the indicators that, once breached, may trigger the exit [@pra2026, p. 38]. For Girassol, a first list: two quarters in a row below the agreed level; the sale of the company; public news of financial trouble; a price change above a limit; the end of a feature it depends on. Each asks for a small action, and not for the whole exit. "News of financial trouble" triggers: export everything today, check it, keep it elsewhere.

That small action is the cheapest of all and deserves to be taken with no trigger whatsoever. A complete, current copy, outside the supplier, with its dictionary and its key, shortens a stressed exit more than any clause.

# quebre
## The body that sold the door and later bought it back
The technology contract of the UK tax authority, HMRC, was called Aspire. Signed in 2004 with Capgemini, it was the government's largest. In 2014 the national auditor estimated that it would reach 10.4 billion pounds, against the 4.1 billion used when the bid was evaluated [@naoaspire2014, p. 7].

The systems worked. The problem was elsewhere. Between 2007 and 2009, under pressure from budget cuts, HMRC renegotiated the contract in search of immediate savings. In 2007 it lost the right to **withdraw services**. In 2009 it gave the supplier exclusivity, suspended price comparison with the market until 2011 and committed itself to a minimum spend [@naoaspire2016, p. 31]. The auditor summed up: to find savings, the body traded away some of its negotiating power [@naoaspire2014, p. 8].

In this lesson's terms, HMRC sold the exit to balance the year. The saving appeared in the report. What was sold appeared in no report at all.

```svg alt="A timeline: in 2007 the tax authority loses the right to withdraw services; in 2012 it starts negotiating the exit; in 2015 it takes over two subcontracts; in 2017 the contract was due to end; in 2020 the last phase is planned" legenda="Read from left to right. The yellow band runs from the first exit agreement to the last planned phase: eight years. The pink dot is the year the door was sold."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><path d="M34.0 120H367" stroke="#a9b7c6" stroke-width="3"/><path d="M200 120H367" stroke="#facc15" stroke-width="9" stroke-linecap="round"/><circle cx="34" cy="120" r="7" fill="#a9b7c6"/><text x="42" y="56" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2004</text><text x="42" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">contract</text><text x="42" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">signed</text><circle cx="96" cy="120" r="7" fill="#f472b6"/><text x="96.4" y="158" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">2007</text><text x="96.4" y="178" font-size="15" fill="#e6edf3" text-anchor="middle">right to</text><text x="96.4" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">leave sold</text><circle cx="200" cy="120" r="7" fill="#facc15"/><text x="200.4" y="56" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2012</text><text x="200.4" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">first exit</text><text x="200.4" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">agreement</text><circle cx="263" cy="120" r="7" fill="#facc15"/><text x="262.8" y="158" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2015</text><text x="262.8" y="178" font-size="15" fill="#e6edf3" text-anchor="middle">takes over</text><text x="262.8" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">subcontracts</text><circle cx="304" cy="120" r="7" fill="#a9b7c6"/><text x="304.40000000000003" y="56" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2017</text><text x="304.40000000000003" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">planned</text><text x="304.40000000000003" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">end</text><circle cx="367" cy="120" r="7" fill="#facc15"/><text x="362" y="158" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2020</text><text x="362" y="178" font-size="15" fill="#e6edf3" text-anchor="middle">last</text><text x="362" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">phase</text></svg>
```

The way back was long. The first agreement to take over the subcontracts dates from January 2012 and bound nobody. It only became a contract in January 2015, after a hearing in Parliament [@naoaspire2016, p. 13]. The initial plan was to leave everything by June 2017. In December 2014 there was an understanding along those lines, also non-binding. Two months later another department announced that it was going to **extend** its own technology contract, and Capgemini began to demand extensions. It argued that the government had changed its position [@naoaspire2016, p. 12].

Stop at that detail. HMRC's exit plan got worse because of a decision taken in another building. The supplier reads the newspapers. An organisation with several large contracts leaves all of them at once, even when it thinks it is leaving one.

The planned ending: five services would stay with the suppliers until 2020, and eight would come in-house before June 2017 [@naoaspire2016, p. 10]. The net present value of the chosen option was between 30% and 60% below the most recent estimate for the option preferred in May 2015. The body accepted this because it considered it less risky [@naoaspire2016, p. 24]. Giving up money to reduce risk may have been a good choice. The document does not judge, and says so: it is a snapshot for Parliament, with commercial material left out at HMRC's own request [@naoaspire2016, p. 6].

## The old one left on the date. The new one did not arrive
The most instructive case is still open. The UK civil servants' pension scheme has 1.7 million members. Its administration belonged to a company, MyCSP. In November 2023 the government awarded the contract to Capita, for 239 million pounds, and extended the old contract to December 2025, to allow **two years** of transition [@naopensao2025, p. 7]. There was an exit plan agreed with MyCSP, milestones with Capita and a meeting every fortnight with all three parties [@naopensao2025, p. 30]. By most checklists, everything was in place.

Six months before the switch, the national auditor published what it saw. Three of the six milestones due had been missed. MyCSP staff were leaving, not knowing whether they would have a job. The volume of data to hand over was a worry. The initial solution would be a reduced one, and the full functions would wait until March. The government said it was preparing a contingency plan, and in May nothing had been agreed [@naopensao2025, p. 30-31].

The change took place on the date, 1 December 2025. Capita received a queue of about 90,000 cases. On 30 June 2026 there were 111,700 pieces of work inside the scheme, when normal would be close to 55,000 [@csw2026]. People who had retired went unpaid. The government created support loans: 22.1 million pounds for more than 3,900 members by August [@naocapita2026].

```svg alt="Three horizontal bars: 55 thousand pieces of work is normal, 90 thousand were inherited at the switch, and 111.7 thousand were open seven months later" legenda="Open pieces of work in the pension scheme, in thousands. The queue was already long on the day of the switch and grew afterwards. Stalled work moves house too."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="32" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">normal</text><rect x="20.0" y="40" width="126.5" height="28" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="156.5" y="60" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">55k</text><text x="20" y="102" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">inherited at the switch, 1/12/2025</text><rect x="20.0" y="110" width="207.0" height="28" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="236.99999999999997" y="130" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">90k</text><text x="20" y="172" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">on 30/6/2026</text><rect x="20.0" y="180" width="256.9" height="28" rx="5" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2"/><text x="286.90999999999997" y="200" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">111.7k</text></svg>
```

::: limite The history has not been written yet
The national auditor has announced an investigation into the transfer, due in the winter of 2026 to 2027 [@naocapita2026]. By 28 December 2026 it had not come out. The causes above are those that appear in the report from before the switch and in evidence to Parliament, where each party defends its own side. Capita and the government dispute even which numbers to use for the penalties [@csw2026].
:::

Even with that caution, four lessons can already be taken to the wall. They are this lesson's inferences.

**The date of leaving and the date of arriving are two decisions.** The signs of delay were visible in June. What was missing was a rule, written beforehand, saying: "with three milestones missed, the switch does not happen". Without it, the date became a promise.

**Whoever stays to the end needs a reason.** The formal transfer of staff only began in May 2025, after a long period of uncertainty [@naopensao2025, p. 31]. A service that is ending depends on people who are looking for a job.

**The old queue travels too.** An exit plan has to say what happens to half-finished work. Clearing it first, splitting it or carrying it over are three possible answers. Silence is the fourth, and it is the one that usually wins.

**The harm falls on people who signed nothing.** The contract provides for penalties on the supplier and for withheld payments. The widow waiting for a pension is not a party to it.

## The cloud that closed on a Tuesday
UKCloud hosted systems for the British public sector. On 25 October 2022 the court ordered its liquidation and an official receiver became liquidator [@insolvency2022]. Customers soon received a letter: prices would rise by about 620%, with effect from 1 November. The liquidator could not run at a loss, and the bill passed to the customers. The government spoke of some support for about six weeks [@csw2022].

A small company that supplied software to the health service gave the press a precious fact. Months **before** the collapse, it had studied how to leave UKCloud. The conclusion: allow three months [@csw2022].

Go back to the inequality. $T_s$ was some three months. $T_c$ was some six weeks with some government money. The old price had lasted one week: from then on, staying cost seven times more. The plan existed, was realistic and did not fit. It was not useless: the company knew, on the first day, how big the problem was, and could try to shorten it. But a plan for a planned exit had been called up for a stressed one.

By February 2023 the company's services had ended and its former customers had migrated [@insolvency2022]. The government counted 17.5 million pounds of cost up to May 2024 [@csw2024].

What would have changed the sum? A current copy of the data somewhere else. A minimum mode. And a piece of information that was available: the company had published a loss of 16.5 million pounds on revenue of 38.2 million in the year to March 2020 [@csw2022]. Reading the supplier's accounts once a year is part of the exit plan, and how to read them is taught in [aula:duedil].

## Talking about leaving can bring down someone who is already falling
Carillion brings a problem the other cases do not have. After yet another profit warning, in November 2017, the government proposed placing it in the highest risk category. The company replied that the rating could bring about its collapse. The government accepted the argument [@naocarillion2018, p. 7]. Planning went on in confidence, so as not to influence lenders and the market [@naocarillion2018, p. 30].

A stressed exit plan is dangerous information. If it leaks, it can cause what it foresees. That gives a real reason for secrecy, and also a perfect excuse for not planning. The way out is to plan **always**, for every important supplier, on ordinary days. When everyone has a plan, having a plan is not news.

Of the 26 bodies that sent contingency plans, 16 did not give the cost of their preferred option, although it had been asked for. The hospitals' plans, on the other hand, gave day-by-day instructions [@naocarillion2018, p. 7, 32]. Carillion itself said it had been unable to plan for its own failure, because it was too complex and had no money [@naocarillion2018, p. 32]. Do not count on the supplier to write the plan for its own death.

The company went into liquidation on 15 January 2018 and service continued almost everywhere, because the government put in 150 million pounds for it to continue. Some customers paid 20% more [@naocarillion2018, p. 8-9]. Continuity was bought. Ask who would buy it in your case.

## Two regions, one company and an order from outside
In June 2026 Brazil's federal audit court, the TCU, gave the state-owned companies Serpro and Dataprev up to 180 days to present a plan for geographic redundancy in the Government Cloud: each supplier used must offer at least two data centres far from each other. In the same ruling, number 1380/2026, it recommended that Serpro change a clause in its contract with AWS, to exclude disclosure of data by order of a foreign authority or limit it to Brazilian authorities. The account here is that of the specialist press; the text of the ruling was not read [@tcu2026].

The case is a good one because it brings together, on one page, two risks that plans confuse. Two data centres of the **same** supplier protect against flood, fire and power failure. Against an order that reaches the company, they do not protect: the order applies to both. The second measure tries to deal with this by contract, and a contract may well not stop a company from obeying the law of its own country. That final sentence is this lesson's inference, and the reach of foreign laws is a matter for lawyers.

For your plan, one question remains that belongs in the list of triggers: what decision, taken by someone we do not know, would make this service stop for us?

## The success that saved no money
NAV, in Norway, is the best described success. The main reason for bringing the work back was to cut costs. Three years later, more than a hundred systems were in-house, deliveries had gone from quarterly to continuous and people reported more motivation. And total spending on technology **did not fall** significantly [@lassenius2025, p. 38-40].

The money bought more work: from 1,400 to about 1,750 person-years of effort between 2014 and 2021, with similar spending [@lassenius2025, p. 40]. That may be an excellent deal. It is not the deal that was promised. Anyone who defends an exit with the sentence "we will save money" should say what they will do if the answer is "we will do more with the same".

The case also had losses. People whose role ceased to exist became frustrated, and several left with knowledge that is hard to replace [@lassenius2025, p. 27, 35-36]. The technology department was hiring while the business departments shrank, and that created resentment [@lassenius2025, p. 37].

::: limite How to read a success story
There were 57 interviews with 61 people, from both sides, plus documents and production records. One of the authors worked at the organisation, which opened doors and may have left the portrait kinder. The idea of success used is that responsibility came back and the house coped with the work [@lassenius2025, p. 6, 12-13]. In the earlier review only one case of failure appeared in the whole literature. The authors themselves suspect that failures are not published [@lassenius2025, p. 4].
:::

## Six ways to have an exit plan and be unable to leave
This list is the lesson's own, drawn from the cases and rules above.

1. **The inherited plan.** It was written when the contract was signed, and the service gained nine uses afterwards.
2. **The plan that changes rooms.** "If it falls, we go to another region of the same supplier." A good answer to a different question.
3. **The plan with an imaginary destination.** It names a competitor that nobody has called to ask whether it accepts, how soon and for how much.
4. **The plan without people.** It has servers, deadlines and arrows, and not one name.
5. **The plan only the supplier can carry out.** Every task begins with "the contractor shall".
6. **The audit plan.** It exists to be shown. The sign is an updated review date on an identical text.

The sixth deserves understanding before criticism. When what is demanded is a document, a document is what gets produced. If the audit asks "what was the last test, and what changed in the plan because of it?", the plan changes in nature. The second half of the question is the one that bites. A test that has never changed anything has tested nothing.

## Who loses when the exit becomes a weapon
An exit plan gives power, and power is used against someone. A large company can keep a small supplier in permanent fear, asking for a discount every quarter with the door open. The small supplier responds by cutting where it can, which is usually people. The customer ends up with a worse service and a more likely exit.

On the other side, the small buyer has almost no voice. A clinic that uses an appointments system does not negotiate any clause. For it, the whole exit plan may be: export the diary every Friday to a spreadsheet and know how to open it. It is modest and it works. The European data rule was made partly for this, so that the possibility of switching does not depend on the size of the buyer.

And there are the people who work on the service that is going to end. They read the notice of closure as a notice of dismissal, often before anyone has spoken to them. Telling them early, saying what is known and what is not, and paying for the work of teaching is decent. It is also what best protects the deadline.

## When not to make a plan
A plan costs attention, and attention is what a team has least of. Three situations do not need the full plan: the service can stop for a month without hurting anyone; the change fits in a week with what is already in-house; or the service will end by a decision already taken, and what is needed is a project, and not a hypothesis.

There is also the case in which nobody can leave, and it is honest to say so. If there is only one supplier in the world, or if leaving would take five years, the exit plan becomes well-formatted fiction. The useful document is then a different one: an acceptance of risk with an owner and a date, a copy of the data in-house and a rehearsed minimum mode. [aula:alcada] shows who can sign that.

# agora
## Girassol's plan on one page
The template below fits on one sheet and is filled in with the fictional case. The right-hand column is the one usually missing: where each number came from.

| Field | What is written | How we know |
|---|---|---|
| Service and owner | Fraud analysis. Marina | |
| Where it goes | Ipê's service, or our own rules in minimum mode | A conversation with Ipê in October, with a price |
| How long | 48 weeks written, 56 promised | Export measured; rebuild **estimated** |
| With whom | Davi, Hélio, two people to be hired | Davi confirmed; the other two do not exist yet |
| How much | 3.0 million and half a year of both systems | October budget |
| What triggers it | Two bad quarters; sale; accounts in the red; notice of closure | Reviewed by the lawyers |
| If it is sudden | Three people look at purchases above a value; the rest goes through with a lower limit | Rehearsed in one afternoon |
| Copy elsewhere | Weekly, with dictionary and key | Last opened on 3 December |
| What does not leave | The model the supplier trained | Written answer from the supplier |
| Last test and what changed | Export went from 6 to 9 weeks | November test |
| Next test | Rebuild five rules | March, with Davi |

Three cells confess a weakness: the rebuild is estimated, two people do not exist, and the model stays behind. A plan that confesses nothing was written to please.

## A ninety-minute tabletop rehearsal
It suits one important service and a group of five to eight people. Invite those who do the work, and not only those who manage it. One person leads and another takes notes. The leader answers nothing.

1. **Read the story (5 min).** "It is Tuesday, 9 a.m. The fraud supplier has gone into liquidation. The liquidator writes that the service continues for six weeks, at seven times the price."
2. **Ask about the first two hours (20 min).** Who finds out first? Who decides to pay? Who speaks to the members?
3. **Ask for the data (15 min).** Where is the last copy? Who can open it, now, from this room? Ask them to open it.
4. **Ask about week two (20 min).** Minimum mode has started. What does it let through? Who is working at night?
5. **Turn the story (15 min).** "The newspaper has reported that you are leaving. A second supplier says it wants to review its price too."
6. **Write down the gaps (15 min).** For each: what we found out, who looks after it, by when. Five at most.

Item 3 is the best of them all. A whole room can agree that a copy exists, and the silence that follows "open it, please" teaches more than the meeting.

A week later, check whether the five gaps have an owner. A rehearsal with no consequence trains people to ignore rehearsals.

## A conversation with someone who sees no reason
A fictional scene. Marina looks after fraud; Renato is the account manager at the supplier and has been in the relationship for years.

**Renato:** "You have asked for a full export. Is something going on?"

**Marina:** "What is going on is what goes on every year. We test the exit from each important service. Payments was in August."

**Renato:** "My director will think you are negotiating with someone."

**Marina:** "You can show him the clause. And I have a request: in the last test, the rule number arrived without its zeros. Can you send the type of each field?"

**Renato:** "That would help other customers too. I can do that."

**Marina:** "Thank you. If we ever leave, it will be for a reason you already know, because I will have told you first."

The yearly test took the drama out of the request. Marina also gave Renato a sentence to take to his director. And she promised the only thing she could: that the exit will not be a surprise.

## Five questions for Monday morning
Choose the supplier whose disappearance would hurt most. Only one.

1. If it closed today, what would still work tomorrow?
2. When did someone last **open** a copy of our data outside it?
3. Which exit task has no slack, and who knows how to do it?
4. Does the contract renew itself? On what date?
5. What changed in the plan after the last test?

If the answer to the second is "never", start there. It is a few days' work, it helps with both exits and, in most cases, it asks nobody outside for permission.

## Exercises

::: exercicio 1. The date and the slack
A fictional language school is going to replace its enrolment system. Mapping takes 2 weeks. After that, exporting (3 weeks) and training the office staff (5 weeks) go side by side. After both, 8 weeks with the two systems and 1 to switch. The contract asks for 6 weeks' notice and ends on 31 December.

(a) How many weeks before does the work start? (b) How much slack does the export have? (c) If the export takes 6 weeks, what changes?
:::
::: solucao
(a) $2 + 5 + 8 + 1 = 16$ weeks. (b) $5 - 3 = 2$ weeks. (c) The export is now in charge: $2 + 6 + 8 + 1 = 17$. The delay was 3 weeks, and the end moved by 1, because 2 were absorbed by the slack. The critical path has moved: now it is the office training that has slack, of 1 week.
:::

::: exercicio 2. How many lines to check
The team migrated 800,000 customer records and drew 600 at random. All were correct. (a) What error rate is still plausible, with 95% confidence? (b) How many wrong records does that allow? (c) The old records, from before 2015, are 1% of the total. How many would you expect to have fallen in the sample, and what does that teach?
:::
::: solucao
(a) $3/600 = 0.5\%$. (b) $0.005 \times 800\,000 = 4\,000$. (c) About 6. With 6 records, even if all are correct, almost nothing can be said about that group: an error affecting a third of them would still have a chance of $(2/3)^6 \approx 9\%$ of not appearing. Draw the old ones separately, for instance 300 from that group alone.
:::

::: exercicio 3. Two tests disagree
In one service, 5% of the data came out in 4 days and 20% came out in 7 days. (a) Find the fixed part and the part that grows. (b) Estimate the whole. (c) Name two things that would make the estimate too low.
:::
::: solucao
(a) $b = (7-4)/(20-5) = 0.2$ days per point; $a = 4 - 0.2 \times 5 = 3$ days. (b) $3 + 0.2 \times 100 = 23$ days. (c) A speed limit after a certain volume; larger or older data in the rest of the collection, such as images; the supplier accepting the test and putting the full export at the back of the queue. Any well-explained pair is valid.
:::

::: exercicio 4. The plan that changes rooms
An insurer wrote: "If the cloud provider goes bankrupt, we will activate the second region, already tested twice a year". Reply to the author in up to five sentences, without humiliating anyone.
:::
::: solucao One possible reply
"The second-region test is a good one, and I want it to continue. It protects us when a place fails. If the **company** fails, both regions stop together, because the contract and the account are the same. For that case, we need to know how long it would take to run the essentials outside it. Could we start by opening last week's copy somewhere else?"

A good reply recognises what the test proves, says which hypothesis it does not touch and proposes a small step.
:::

::: exercicio 5. Prove it
Show that, if $k$ independent tasks start together and each finishes on time with chance $p$, the chance of all finishing is $p^k$. Then say what happens to that chance if all depend on the **same** person, in the extreme case in which either all finish or none does. What does this teach about "diversifying" tasks?
:::
::: solucao
For independent events, the chance of all occurring is the product of the chances: $p \cdot p \cdots p = p^k$. In the extreme case the $k$ events are the same event, and the chance is $p$, which is larger than $p^k$ when $k > 1$ and $p < 1$.

The result is surprising: total dependence **raises** the chance of everything going well. It also raises the chance of everything going wrong together, from $(1-p)^k$ to $1-p$. For a meeting of tasks, in which one late task already holds up the rest, what hurts is having many separate fronts. For the survival of a service, in which one living front already helps, it is the other way round. Before talking about diversifying, say whether the system needs **all** of them or **any** of them.
:::

::: exercicio 6. Qualifying case: the hospital and the patient record
A fictional charitable hospital, with 180 beds, uses a rented electronic patient record. The contract ends in 14 months. The facts:

- The supplier was bought by a foreign group and announced that the product will have "support guaranteed for 24 months".
- The price rose 18% at the last renewal.
- The technology team estimates 11 months to change. Last year's test exported 10% of the records in 9 days; the plan said 4.
- The director of nursing recalls that, in the previous change, the emergency department was slow for months.
- Winter, the busiest period, begins 9 months from now.
- The finance director proposes signing now for three more years, with a 12% discount. The new contract removes the option of a short extension.
- A group of five hospitals in the region uses the same system.

Write a recommendation of up to one page for the board.
:::
::: solucao One defensible answer, with comments
**Recommendation.** Do not sign for three years now. Ask for a 12-month extension, with an option of two further three-month periods, at the current price. Start the map and the full export at once. Decide on the change within 90 days, with three pieces of information missing today: the pace of the export measured at two sizes, a firm offer from another supplier and a written answer on the end of the product.

**Why.** Eleven estimated months, with a test that took more than twice what was forecast, do not fit safely in 14. The switch would naturally fall in the middle of winter or soon after. The extension buys the choice of season, and not only time. The 12% discount costs the only lever left: without a short extension, the next conversation begins with the hospital having no way out. "Support guaranteed for 24 months" ends before the three years on offer, and that alone calls for an explanation.

**What we accept losing.** The discount, and a year with a product that may not evolve.

**What would change our mind.** A contractual guarantee of the product for 36 months, with return of the data and the short extension kept. Or the full export within a few weeks, which would make a change before winter possible.

**Another defensible answer.** Sign the three years **if** the short extension, the yearly export and a penalty-free exit in the event of the product's end go into the text. It spares the emergency department a hurried change and uses the discount to pay for the tests. It loses strength if the new owner refuses any of the three.

**A third.** Approach the other four hospitals and negotiate together, including a common contingency plan. The UK insurance supervisor saw this kind of cooperation between customers of the same supplier and recorded it as good practice [@pra2026, p. 39]. It takes time, and so it runs alongside one of the previous answers.

**Marking criteria.** More marks for those who: notice the contradiction between 24 and 36 months; use the result of the test, and not the estimate; treat winter as a constraint; separate the date of leaving from the date of arriving; say what is lost; and include the people who work in the emergency department among those who decide the date. Fewer marks for choosing by the discount, promising the 11 months or recommending to "assess further" without saying what, with whom and by when.
:::

## A piece of research that fits in one semester
**Question.** Do exit plans that have been through a partial test have different durations from those that were only written?

**Method.** Ask ten or fifteen organisations for the plan of one important service and the date of the last test. For each plan, record the duration of each task and where the number came from: measured, estimated or not stated. Compare the duration of the same task before and after the test, within each organisation.

**Data.** The documents, and a short interview about what changed. Brazilian federal bodies publish part of their preliminary contracting studies, and that allows a sample without depending on favours.

**Threats.** Those who agree to take part tend to be those who have a plan. Those who test may be more careful in everything, and the difference would come from the care and not from the test. Comparing within the same organisation reduces that problem and does not remove it. With fifteen cases, publish the changes one by one and avoid averages.

# lembrar
## What is firm, what is a clue and what is opinion
**Proved.** At a meeting of uncertain tasks, the average duration is greater than or equal to what the sum with averages indicates. Zero errors in $n$ records drawn at random still allows an error of about $3/n$.

**Well documented, in cases.** Large exits take years and end in phases. The legal date arrives before the new system is ready. Knowledge passes better through joint work than through a file. The cases are few, almost all from rich public bodies, and whoever writes about their own success chooses what to tell.

**A clue.** Exercises find gaps in plans. Whether they improve the real response, in health, is not yet clear [@skryabina2017]. For technology exit plans, we did not find in this search any study that had measured it.

**Expert opinion.** Almost everything the supervisory guides recommend about how often and how deeply to test. They are experienced people, with access to the inside of many banks, and the recommendation does not come with a measurement.

## Is it worth having two suppliers always switched on?
It is the liveliest debate in the subject, and the first pass has already turned the option down for Girassol, because of its price. There is a serious argument on each side.

**For.** Only redundancy solves a stressed exit in hours. The UK supervisor includes "multiple or back-up vendors" among the possible options for resilience in the cloud [@pra2026, p. 36]. The plan is tested every day, because the second one is in use.

**Against.** Two suppliers cost two contracts, two teams and a layer to join them, which becomes the single point of failure. To fit both, you use only what both have. The same supervisor warns that there is no hierarchy and no combination that suits everyone [@pra2026, p. 36].

The condition that decides is how long you can be without it. If the answer is minutes, redundancy. If it is weeks, a minimum mode and a recently opened copy do the job for a fraction of the price. Most services in an ordinary company are in the second group, and many people answer as if they were in the first. Measure first: the question costs one conversation with those who use it.

## Does the law solve it?
Europe is betting that it does: a maximum period, compulsory help, an end to switching charges. The data regulation removes a real obstacle. The wall's sum suggests its limit. Of Girassol's 48 weeks, the export takes 6 and has 10 of slack. Shortening the supplier's part does not move the end.

The law helps most those whose critical path lies **outside**: services in which the data is almost everything and the rules are few, such as file storage. It helps least those who left the logic of the business inside someone else's service. This is a prediction of this lesson, and it can be tested from 2027, by comparing the switching time of infrastructure services and of packaged software before and after the rule.

## Open problems, and how to investigate them
**How long does an exit really take?** The published cases give planned durations and few actual ones. Molléri and colleagues note the lack of detailed studies, and Lassenius and colleagues say that the duration is not clearly reported in the literature [@molleri2021, p. 1; @lassenius2025, p. 6]. *Method:* a prospective record, with the duration written down on day zero and checked at the end. *Threat:* cancelled projects vanish from the count, and they are the ones that teach most.

**Why do the failures not appear?** Only one case of a failed return was found in the review. *Method:* start from public contracts that have ended, and not from papers, and follow what happened to each service. *Data:* procurement portals. *Threat:* the contract records what was signed, and failure tends to be renamed as a new phase.

**What happens to the people?** Almost all the studies listen to those in charge. Whoever taught their own replacement appears in one sentence. *Method:* interviews one year later, with those who stayed and those who left. *Threat:* those who left hurt are hard to find, and those who stayed have a reason to be kind.

## What would change this lesson's mind
If a study with many services showed that plans never tested get the duration right as often as tested ones, the yearly test would lose its reason. If the British auditor's investigation concludes that the pension scheme failed for a reason no milestone could have shown, the lesson about the stopping rule will be weaker. And if suppliers start to hand over, along with the data, the rules in a format another system can run, the critical path will move, and half of this wall will have to be redone.

## For those who are starting out
If you have recently joined a team, nobody is likely to ask you for an exit plan. You can do something better. Choose a service you use every day and find out how to download what is yours. Open the file. Try to answer a real question with that alone.

You will find a field with no explanation, a code nobody remembers or a date in a strange format. Write it down and tell someone. That is how, with a rule 007 that became 7, the Girassol team found out that its plan was only paper.
