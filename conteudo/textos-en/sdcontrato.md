# ideia
## The contract is the part that talks about the bad day
Describing a data product on a good day is quick: these columns, in this format, at six in the morning. What separates a contract from a description is the rest. What happens if the numbers do not match? Who decides? How long is yesterday's data good for? And what if someone needs to change a column?

::: definicao Data contract
A data contract between those who produce and those who consume is a written agreement with six parts:

1. **form:** fields, types and what identifies each row;
2. **meaning:** what each field stands for, with unit, time zone and calculation rule;
3. **proofs:** tests that each version has to pass before anyone sees it;
4. **deadlines:** when it comes out, how old it may get and how long it is kept;
5. **response:** what consumers receive if a proof fails, and who is told;
6. **change:** who may alter what, with what notice and how long the old lives beside the new.
:::

The definition belongs to this lesson. The first four parts appear in almost every contract template. The last two are the ones usually missing, and they decide what happens at 7.40 on a bad day. If the panel hears only one thing from you, let it be the fifth.

## Four fields lent the word
"Contract" reached data by different roads, and each brought an idea worth knowing.

**From programming came obligation on both sides.** In 1992, Bertrand Meyer proposed treating the call to a routine as a contract: the caller guarantees an entry condition, and the routine called guarantees an exit one. He starts from an observation about contracts between people: each side expects a gain and, because of it, accepts a duty [@meyer1992, p. 41]. Keep the first half, because almost every data contract forgets it. The consequence for data is that the consumer has duties too. If collections uses the balance for a purpose nobody declared, the breach may be theirs.

**From data markets came the list of what to declare.** In 2012, Hong-Linh Truong and colleagues argued that whoever offers data as a service needs to write, in a contract, the restrictions that come with the data, so that they can be checked when choosing it and when using it [@truong2012].

**From company practice came the interface.** Abel Goedegebuure and colleagues read 114 texts by practitioners about data mesh. There the contract appears as the face of the data product: how to reach it, its form, meaning, quality and terms of use [@goedegebuure2024, p. 7]. These are texts by people who sell and people who practise, and not measurements. An open standard, ODCS, now gathers similar blocks: schema, quality, price, team, roles, service level and support [@bitol2026].

**From economics came the bad news.** Oliver Hart recalls that, in the 1980s, he and Sanford Grossman started from something lawyers already knew: real contracts are badly written, ambiguous and leave out important things. The question that changed the theory was who has the right to decide about what is missing [@hart2017, p. 1732]. If that is so between companies with lawyers, it is so between two teams with a text file. The useful question is no longer "does the contract foresee everything?" and becomes "**who decides when something it did not foresee happens?**".

## An experiment that shows where the contract ends
In 2026, Oleksii Akhmadov and Vladyslav Tkachenko, of the Kyiv-Mohyla Academy, set up a small data pipeline on one computer and put it through eleven situations, with and without a contract [@akhmadov2026, p. 167]. The experiment is modest and very clear.

| Situation | Without a contract | With a contract |
|---|---|---|
| a defect that someone foresaw and wrote down | passes | is stopped, always |
| a defect that nobody foresaw | passes | passes, always |
| good data that the out-of-date contract did not know | passes | is stopped, by mistake |

The numbers are round because the setting is controlled: 900 events with foreseen defects, all stopped; 300 with unforeseen defects, none stopped; 150 correct ones, with a new status value, stopped for nothing [@akhmadov2026, p. 168]. The authors warn that this confirms that the rules work, and not a general ability to find errors.

The third row is the one people least expect. The business created a new status, "pending", nobody updated the contract, and it began to stop good data. **A contract frozen in time is a source of defects.** That is why the sixth part of the definition is not red tape.

## The same balance, three clocks
Collections, risk and finance read the same row and need different things. In 1996, Richard Wang and Diane Strong asked people who use data what quality is, and organised the answers into four groups. One of them is context: quality can be judged only against the task [@wang1996].

In credit, the task has a number written into regulation. In Brazil, arrears above 30 days are a sign that the risk of a stage-one agreement has risen significantly, with the possibility for the institution to prove that this period can go up to 60. Above 90 days, the asset is treated as a problem asset [@cmn4966, art. 3 and 38]. What each stage does to provisions is in [aula:perdaesperada].

Now read the lesson's `overdue` field again. Agreement C2 was at 35 days, and the table began to say 5. Collections stopped ringing. And, with nobody noticing, risk stopped seeing an agreement that had recently gone past 30. **A field with its unit swapped touches two obligations at once, and only one of them complains.**

## What belongs to the neighbouring lessons
This lesson defends the whole case in front of someone who asks questions. The parts have places of their own.

- Writing and testing a contract, with a small example, is in [aula:contrato]. The reaction to a failure is in [aula:gate] and [aula:disjuntordados].
- Reading the database log is in [aula:cdc]. Joining the first load and the changes without losing anything, with a proof, is in [aula:migrarbanco].
- Why equal sums hide errors, and what to do, is in [aula:reconciliar]. Here we use the results from there.
- Owner, use and end of life of a data product are in [aula:dataproduct]. The Basel principles, one by one, are in [aula:bcbs].
- The forty-five-minute script is in [aula:metodosd], and the opening in [aula:abrircaso]. The neighbouring case, on permission in an assistant, is [aula:sdrag].

# imagine
## Bread does not change after delivery, and a balance does
The bakery gets three things right. The agreement exists before the problem, counting is not weighing, and there is a plan for the day when the bread comes wrong. The "yesterday's" label is the most important part of the scene: whoever eats knows what they are eating.

The image misleads in one place. Tuesday's bread is still Tuesday's bread. Tuesday's balance may change on Thursday, when someone finds that a Tuesday payment was posted wrongly. A data product has to say whether it corrects the past and how it tells those who have already used it. No bakery has that problem.

And it hides how many cafés there are. With one café, the baker picks up the phone. With thirty, nobody knows by heart who uses what, and changing the recipe becomes a project. The contract exists because of the thirty.

# preveja
## "When in doubt, blocking is the safe side"
It sounds like prudence. In 2023, Shreya Shankar and a team at Meta described why it is not. Their case is that of models retrained on each day's data. Blocking too much leaves an old model in use. Blocking too little puts a spoiled model in use. Both sides cost [@shankar2023, p. 1].

The same goes for the balance. Holding back today's version is a decision to *publish yesterday's*. Whoever holds it back needs to know what a day of delay costs each area, and the section "Watch it unfold" does that sum.

## "The more tests, the better"
Suppose forty tests a morning. Each is good and rings for nothing on one morning in two hundred. The chance that at least one rings for nothing today is $1 - 0.995^{40} = 18\%$, if they are independent. That is almost one morning per working week.

What do people do with an alarm that rings for nothing every week? Meta tells us. The first version warned when the share of filled values in a field fell by more than 30%. There were so many false warnings that people silenced them and, in the end, abandoned the method [@shankar2023, p. 3]. An earlier study, with 18 machine learning practitioners, found the same tiredness, and one person said that people were being bombarded with alerts [@shankar2022, p. 10].

Each new test has a cost, and what pays for it is the attention of whoever is on call. A contract with forty rules may protect less than one with six.

## "Late data is bad data"
Donald Ballou and Harold Pazer treated this in 1995 as a trade. Information about a moment improves with time, because corrections arrive. And it is worth less with time, because the world moves on. In many cases, they say, a general knowledge of the weight and shape of the two curves is enough to choose well [@ballou1995].

Otília's closed day is a choice on that curve. She waits for the night because a mid-afternoon balance would be wrong in a way that nobody could measure. "Line by line" shows how to find the point.

## "If it is in the contract, it is guaranteed"
Writing is not checking. The dearest case in this lesson is that of a space probe whose contract between two systems said, in so many words, what the unit was. One side delivered another. Nobody checked, and the probe was lost. It is in "Break it on purpose".

## "If everyone signed, everyone understood the same thing"
A signature proves that the document passed that way. Each party read it with its own question in mind. Collections read *what time does it come out*. Finance read *does it match the accounts*. The source team read *how much work will this give me*. All three can sign the same page and discover, on the first bad morning, that they had agreed different things.

There is a cheap test, which works in an interview and in life. Tell a case and ask each person, separately, to say what happens: "it is 7 am, the sum has failed, the last good version is from the day before yesterday. What do you see on the screen, and what do you do?". Three equal answers are worth more than three signatures. If they differ, you have found a missing line, on a quiet Tuesday.

# rodar
## Another whole case, with what each person said
Otília defended one part. Here is a complete conversation, with sums, a design and hard questions. The case, the people and the figures are invented. Ravena is the candidate, for a principal-level post. Olavo leads and, halfway through, plays Marli, who heads collections.

**The brief, read by Olavo:** "The credit union Ipê-Roxo wants to take its reports off the core system and create a data product with the credit position. Design it."

### Minutes 0 to 8: who uses it, for what, until when
**Ravena:** "Who reads this data today, and what do they do with it in the first hour?"

**Olavo:** "Three areas. Collections rings people from eight. Risk works out provisions, at ten. Finance closes the day at noon."

**Ravena:** "What does each of them suffer with a wrong number, and what with yesterday's number?"

**Olavo:** "Collections suffers with both. If the number is yesterday's, it rings people who have already paid. If it is wrong, it asks for the wrong amount. Finance can stand delay. It cannot stand wrong."

**Ravena:** "So the same failure may call for different responses. I will hold on to that. Size?"

**Olavo:** "Two million four hundred thousand agreements. Six million changes a day. At the end of the month, eight times as many."

**Ravena:** "And the core system: can its transaction log be read? Who owns it?"

**Olavo:** "It can. The log keeps seventy-two hours. The owner is the core system team, which did not ask for this project."

**Ravena:** "Thank you for saying so. I will need them to sign something small: to give notice before changing a field. Last question: what is out of scope? I assume that deciding new credit on the spot does not use this product."

**Olavo:** "It does not. That queries the core system."

*What was left on the table:* the price of both errors for each area, the team that did not ask for the project, and an exclusion that takes the hurry out of the design.

### Minutes 8 to 13: three sums
**Ravena:** "Six million a day is sixty-nine a second. At the end of the month, eight times: five hundred and fifty-six. I assume our copy processes eight hundred. It passes."

**Ravena:** "Now the bad day. If the copy stops for twenty-four hours on an ordinary day, it catches up in a little over two hours. If it stops for twenty-four hours at the end of the month, the queue grows at five hundred and fifty-six and empties at the difference, two hundred and forty-four. That is **fifty-five hours**."

**Olavo:** "The log keeps seventy-two."

**Ravena:** "So nothing is lost. But that is more than three days, between the stop and the return, with the position behind, exactly at the month-end close. To be back in eight hours, the copy has to stand four times the peak: two thousand two hundred a second. I would measure before promising. **You choose capacity for the recovery, and not for the ordinary day.**"

**Ravena:** "Third sum: comparing the two sides. Two million four hundred thousand rows, at a hundred thousand a second, take twenty-four seconds. Checking everything is cheap. I do not need a sample."

*What was left on the table:* the ordinary sum found no problem, and the sum for the return did.

### Minutes 13 to 23: the overall design, told as a night
**Ravena:** "Instead of boxes, I will draw the night. Midnight: the core system writes a special row, which I call the mark. It goes down the same path as the other changes. Four minutes past midnight: the mark reaches the copy. Everything written before it has arrived. Five past: I freeze the candidate version and compare it with the photo the core system took at the instant of the mark. Quantity, identity, sum and row by row. Quarter past: I run the proofs of meaning. Half past midnight: the version is approved or rejected."

**Olavo:** "And nobody has seen it yet."

**Ravena:** "Nobody. It exists next to yesterday's. Publishing means moving a pointer. If it passed, I move it at six. If it did not, I have five and a half hours to repair it before anyone wakes up."

| Time | What happens | Who looks if it fails |
|---|---|---|
| 00:00 | mark and photo at the source | core system team |
| 00:04 | the mark reaches the copy | data on call |
| 00:05 | comparison of the two sides | data on call |
| 00:15 | proofs of meaning | data on call |
| 06:00 | change of version | automatic |
| 07:00 | notice to the three areas, if yesterday's stayed | data on call |
| 08:00 | first call from collections | Marli |

**Olavo:** "And if the mark does not arrive?"

**Ravena:** "Then I do not know whether the day is complete, and that is a failure like the others. No mark, no comparison. Silence cannot count as approval."

*What was left on the table:* the night has slack where the repair happens, and the absence of a signal was treated as a failure.

### Minutes 23 to 37: two points in depth
**Olavo:** "I am Marli. It is seven o'clock, it was rejected, and your contract gives me yesterday's data. Two thousand people paid yesterday. Am I going to ring them?"

**Ravena:** "I do not want you to. I propose something that goes into the contract today, and not at seven in the morning on a bad day. When yesterday's version stays, you also receive the list of those who had *any* payment recorded since then. It comes from the same copy, has no amount, only the agreement number. You take those people off the day's list."

**Olavo (Marli):** "And if the list is wrong too?"

**Ravena:** "If someone is missing, you ring a person who has paid, as would happen without the list. If someone is extra, you do not ring them for a day. The possible error is now smaller than it is today. It has not vanished."

**Olavo (Marli):** "Why not give me today's straight away, with only the agreements that matched?"

**Ravena:** "We can. But then you work with one version, and finance with another. In the afternoon meeting the totals do not match, and someone spends two hours finding out why. If you prefer it that way, the version gets a different name and it is written on the screen. What I will not do is deliver two things with the same name."

**Olavo:** "I am myself again. Second point. The core system team changed `overdue` from days to weeks. How do you catch it?"

**Ravena:** "In three ways, and only the third is good. A type test does not catch it. A range test does not catch it: five is a possible figure. What catches it is a relation that has to be true: overdue has to equal today minus the oldest unpaid due date. If the unit changes, the relation breaks on every row in arrears, on the first day."

**Olavo:** "And if they change both fields?"

**Ravena:** "Then the comparison with last week tells: the number of people above thirty days fell to zero. It is a hint, and not a proof. I do not block on a hint; I wake someone up. And the real way is another: their team not changing without notice. For that, I offer a trade. Our tests run in their pipeline, before they publish. They find out on Tuesday afternoon what they would have found out in the small hours of Saturday, with the phone ringing."

*What was left on the table:* an agreement written beforehand, a proof separated from a hint, and a reason for the other team to want to take part.

### Minutes 37 to 45: risks and close
**Ravena:** "Three risks. The largest is the core system team treating the contract as our problem; that is why they need to gain something from it. The second is the false alarm, which tires whoever is on call; I start with six proofs, and each new one has to say what error it would have caught. The third is data corrected later: a Tuesday payment posted wrongly and repaired on Thursday. The product keeps both versions, with a date, and says which one applied to each report."

**Olavo:** "You have half the time."

**Ravena:** "I deliver to finance first. It can stand delay and is the most demanding about the total; if the number is good for them, it is good for the others. Collections stays on the old report. I do not cut the comparison or the mark. I cut the payment list, the past versions and the dashboard."

**Ravena:** "In one sentence: *a day is published only when the source says it has ended, the two sides match and the meaning holds; if not, the last good day applies, with its date on the screen*."

## The team that did not ask for the project
Olavo had kept one piece of information since minute five: the owner of the core system asked for none of this. A panel at principal level comes back to it. The people are still invented.

**Olavo:** "Your design depends on Jurema, who heads the core system. She answered your message with one line: *we do not have the hands for this*. What do you do?"

**Ravena:** "First, I believe her. It may be true. I ask for half an hour and go to her office, without taking my design."

**Olavo:** "Without the design?"

**Ravena:** "With a question: *what happens to your team when a report comes out wrong?* I bet that someone rings them, and that the call comes at the worst time. If so, we have the same problem, seen from two sides. If not, I have found out that they gain nothing from my contract, and I need to know that before I ask for a signature."

**Olavo (Jurema):** "You data people always turn up with one more form. I change a column a week. If I have to tell thirty people, I will not deliver what the president asks of me."

**Ravena:** "Thirty notices make no sense. I propose one: my tests run in your pipeline. I write them, I maintain them, and they take a minute. If one fails, you decide whether to publish. What I ask is not to find out on Saturday."

**Olavo (Jurema):** "And if your test is wrong and blocks my release?"

**Ravena:** "For the first two months it warns and does not block. If it is wrong more than twice, you switch it off and ring me. I will write that into the agreement."

**Olavo (Jurema):** "And at Friday's meeting, who gets the credit? You?"

**Ravena:** "You. On Friday I say that wrong collections fell because your team gives notice. With the team's name. It is what happened."

*What was left on the table:* Jurema's interest, stated by her; a cost that changed sides; a right to switch off; and credit for those who did the invisible work.

### The alternative that looked faster
**Olavo:** "The head of risk likes you. Why not ask him to order it?"

**Ravena:** "It may be needed one day. If I start there, I get the signature and lose the notices. A team that is forced obeys the letter: it sends the notice five minutes before. And I spend on this a favour that I will need for something else. I would escalate in two cases: if there is a regulator's deadline, or if I have tried twice and the risk is still there. And I would tell Jurema before escalating, with the text I am going to send."

**Olavo:** "And what do you lose by waiting?"

**Ravena:** "A month, perhaps two. In that time the night's comparison protects me from the wrong number, and does not protect me from a change of meaning. I write that risk down, with a date, and show it to the head of risk. He may disagree with my patience. What he cannot be is surprised."

### The same scene, in the director's chair
**Olavo:** "Change places. You are the director of both areas. Both are right. What do you do that Ravena could not?"

**Ravena** takes her time. "Three things. I put *changes announced* into Jurema's targets and take some other one out, because a new target with nothing removed is a lie. I pay for the test hours from a common budget, and not from her team's. And I say out loud who decides what the contract did not foresee. If I do not say it, both will decide, each in her own way, and the blame will land on whoever is on call."

**Olavo:** "And if there is no money?"

**Ravena:** "Then I accept the risk in writing, with my name. I cannot ask them to guarantee something that I decided not to pay for."

The first chair measures whether a person can reach an agreement without giving orders. The second measures whether they **change the conditions** that made the agreement hard, and whether they sign what they decided not to do. Influence without a title is in [aula:influencia]; when and how to escalate a conflict, in [aula:escalar2].

## The sum for publishing or holding
At 7.40, someone decides with an alarm in their hand. How much is that alarm worth?

First separate a **proof** from a **hint**. If the sum of the two sides differs, there is a difference. That is certain, and not probable. If the number of agreements in arrears fell by 40% from last week, there *may* be an error. It could also be a renegotiation campaign that worked.

For a proof, follow the contract. For a hint, there is a sum. Call $p$ the chance that the data is bad, knowing that the alarm rang. Publishing costs, on average, $p$ times the price of using wrong data. Holding costs the price of a day of delay, for certain. Holding pays when

$$ p > \frac{\text{cost of a day of delay}}{\text{cost of using wrong data}} $$

The $p$ depends on how often the alarm rings for nothing. The program uses invented figures: three bad mornings in every hundred and an alarm that catches 95% of them.

```python rodar
BAD = 0.03  # mornings when the data really is wrong
CATCHES = 0.95  # chance that the alarm rings when it is

# (cost of using wrong data, cost of a day of delay), thousands
AREAS = {
    "collections": (80, 20),
    "risk": (30, 2),
    "finance": (200, 5),
}


def chance_of_being_bad(false_alarm):
    rings_rightly = BAD * CATCHES
    rings_for_nothing = (1 - BAD) * false_alarm
    return rings_rightly / (rings_rightly + rings_for_nothing)


for false in (0.18, 0.02):
    p = chance_of_being_bad(false)
    print(f"false alarm on {false:.0%} of good mornings:")
    print(f"  when it rings, {p:.0%} chance of being bad")
    for area, (error, delay) in AREAS.items():
        hold = p * error > delay
        print(
            f"  {area}: publishing costs {p * error:.0f},"
            f" holding costs {delay}:"
            f" {'hold' if hold else 'publish'}"
        )
```

Two lessons come out of the numbers.

**The same alarm calls for different answers.** With the noisy set, at 18%, collections should work with today's data, and the other two with yesterday's. That is uncomfortable, because it creates two versions. It is one more reason not to have a noisy set.

**Improving the test is worth more than arguing about the rule.** Bringing the false alarm down from 18% to 2% takes the chance from 14% to 59%, and all three areas now want the same thing. The 7.40 argument disappears because someone deleted bad tests on a Wednesday.

The sum has an obvious weak point: the costs. Nobody knows that using wrong data costs 80. What people can usually give is the *order*: "wrong is about four times worse than late". For the inequality above, that ratio is all you need.

## Eight questions that tend to come next, with short answers
These are likely questions about the Ipê-Roxo case. The answers belong to this lesson, and several have more than one good version.

**"Why not read straight from the core system?"** Because three areas reading two million agreements at eight in the morning compete for the machine with whoever is at the counter. And because a direct read does not keep the data as it was yesterday.

**"Why not a full extract every night?"** For this size, it would be an honest option, and I would use it in the first month. It does not see what appeared and vanished on the same day, and it weighs on the night window. I would keep it once a month, as an independent check.

**"What if two errors cancel out in the sum?"** The row-by-row comparison catches them. It takes twenty-four seconds; there is no reason to stop at the sum. The proof of the blind spot is in [aula:reconciliar].

**"What if the source is wrong?"** Then the copy matches an error. Reconciling proves fidelity, and not truth. The test of meaning catches part of it. The rest appears when someone complains, and that is why the contract has an address for complaints.

**"Who owns the contract?"** One person, with a name, in the area that understands credit. The data team looks after the machine. If the owner is "the data team", nobody decides what overdue means.

**"How do you announce that a field will change?"** The new field comes in alongside. The old one gets a leaving date and a counter of reads. It leaves when the counter reaches zero or when the date arrives, and the owner of the contract decides what to do about whoever is left. It is in [aula:depreciar].

**"And when can we switch off the old report?"** After thirty days in a row with no difference, including a month end. Thirty days without a month end do not test what breaks.

**"What would you measure in the first quarter?"** On how many mornings that day's version came out, how often the alarm rang and how often it was right, and how long it took from failure to repair. The second measure says whether the people on call will still believe me in June.

# linhas
## What "closed day" means, precisely
"Compare only the closed day" sounds like a calendar rule. It hides a choice: closed by the clock, or closed by the order of the log?

Look at the problem. At 23:59, someone pays twenty pounds. The system writes the time on the row, checks the card and finishes storing at one minute past midnight. The row says "23:59". The transaction log keeps it after midnight. If the source takes its photo at midnight, that payment is not in the photo. If the copy picks rows by the written time, it is.

```python rodar
# (position in the log, time written on the row, agreement, value)
LOG = [
    (1, "23:50", "C1", -100),
    (2, "23:58", "C2", -50),
    (3, "00:00", "MARK", 0),
    (4, "00:01", "C3", -30),
    (5, "23:59", "C1", -20),  # started before, ended after
]
START = {"C1": 1_200, "C2": 800, "C3": 500}


def photo_of_the_source():
    """The source writes in order, with a photo at the mark."""
    balance = dict(START)
    for _, _, agreement, value in LOG:
        if agreement == "MARK":
            return balance
        balance[agreement] += value


def copy(accepts):
    """The copy reads the whole log and picks what is yesterday's."""
    balance = dict(START)
    for position, time, agreement, value in LOG:
        if agreement != "MARK" and accepts(position, time):
            balance[agreement] += value
    return balance


mark = next(p for p, _, c, _ in LOG if c == "MARK")
print("source at the mark:    ", photo_of_the_source())
print("copy, by position:     ", copy(lambda p, h: p < mark))
print("copy, by time:         ", copy(lambda p, h: h > "12:00"))
```

A difference of twenty pounds, with no error anywhere. Each side gave the right answer to a different question.

In 1985, K. Mani Chandy and Leslie Lamport dealt with the general problem: recording the state of a system in which several parts are moving, without stopping everything [@chandy1985]. The idea that serves us is that of a **cut**: a set of events that, if it contains one, also contains everything that came before it. A cut is an "up to here" with no missing past.

::: teorema Same position, same balance
Suppose that the source writes the changes in a single sequence $m_1, m_2, \dots$, that the state after $k$ changes is $S_k = m_k(S_{k-1})$, and that the copy starts from the same $S_0$ and applies the same changes, in the same order, once each. Then the state of the copy after $k$ changes is $S_k$. In particular, comparing the two sides at position $k$ shows no difference if nothing was lost or altered.
:::
::: demonstracao
By induction. For $k = 0$, it holds by assumption. If the state of the copy after $k-1$ changes is $S_{k-1}$, the next one it applies is $m_k$, and the result is $m_k(S_{k-1}) = S_k$. $\blacksquare$
:::

It is the same idea that Martin Kleppmann uses to introduce change capture: applied in the same order, the changes take the copy to the same content as the source database [@kleppmann2017, p. 454-455].

It is useful the other way round. If the two sides *differ* at the same position, one of the assumptions has fallen: a change is missing, one is extra, the order changed, the starting point was another, or the content was altered on the way. That makes five suspects, and the investigation of C3 starts with them. Cutting by time would add a sixth, "the clock", present every day and guilty of almost everything. That is how a team learns to ignore differences.

**And the business, which of the two does it want?** Perhaps the rule says that a payment at 23:59 belongs to yesterday. Fine: the column with the time is still there, and the report uses it. The cut by position is for *checking*. The accounting rule is for *counting*. Mixing the two is the mistake.

## The mark that travels down its own pipe
How does the copy know that it has received everything up to midnight? Looking at the average delay does not answer: that says how things usually go. Ravena's answer is to write a row at the source and wait for it to appear on the other side.

The argument is that of the theorem. If the log is a sequence and the copy reads it in order, then, when the mark at position $k$ arrives, changes $1$ to $k-1$ have already arrived. The mark does not measure the delay; it **proves that nothing is missing before it**.

```svg alt="A row of five boxes in the log, numbered 1 to 5. The third is the mark. Boxes 1 and 2 come before it, boxes 4 and 5 after. Box 5 says 23:59, although it comes after the mark." legenda="The cut runs at the mark. Box 5 carries yesterday's time and today's position: by time, it would go in; by position, it stays out on both sides."
<svg viewBox="0 0 400 184" font-family="system-ui"><rect width="400" height="184" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">order in the log</text><rect x="14" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="49.0" y="78" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">1</text><text x="49.0" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">23:50</text><rect x="90" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="124.5" y="78" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">2</text><text x="124.5" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">23:58</text><rect x="165" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="78" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">3</text><text x="200.0" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">MARK</text><rect x="240" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="275.5" y="78" font-size="17" text-anchor="middle" fill="#94a3b8" font-weight="700">4</text><text x="275.5" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">00:01</text><rect x="316" y="54" width="70" height="62" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="351.0" y="78" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">5</text><text x="351.0" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">23:59</text><path d="M237 40V170" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><path d="M18 134H228" stroke="#34d399" stroke-width="4"/><path d="M246 134H384" stroke="#94a3b8" stroke-width="4"/><text x="122" y="160" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">goes into the day</text><text x="316" y="160" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">left for tomorrow</text></svg>
```

The conditions matter. If the log is split into parts read in parallel, each part needs its own mark, and the day closes only when the last one arrives. If the reader can skip a faulty stretch and carry on, the mark arrives and the proof does not hold. That is why it comes *before* the comparison of the two sides, and not in its place.

## How long a stop the log forgives
The lesson's exercise uses a stop of 20 hours and a log of 48. What is missing is to show why that is the comparison. While the copy recovers, time goes on passing. Could a change expire *during* the recovery?

::: lema The oldest change in the queue gets younger
The copy is stopped for a time $D$. Changes arrive at $\lambda$ per second, and it processes $\mu > \lambda$. Counting $\tau$ from the return, the age of the oldest change not yet processed is $D - \tau\left(\frac{\mu}{\lambda} - 1\right)$, which falls to zero.
:::
::: demonstracao
At instant $\tau$, the copy has processed $\mu\tau$ changes from the queue. The next is number $\mu\tau$, counting from the stop, which arrived at instant $-D + \mu\tau/\lambda$. Its age is $\tau - (-D + \mu\tau/\lambda) = D - \tau(\mu/\lambda - 1)$. As $\mu > \lambda$, this falls. It reaches zero at $\tau = \lambda D/(\mu - \lambda)$, the recovery time in the lesson. $\blacksquare$
:::

So the worst moment is the first. If $D$ is shorter than the retention time, nothing is lost, for any $\mu > \lambda$. With the figures in the lesson, $46 \times 20 / 154 \approx 6$ hours.

The other half of the lemma is the warning. If $\mu < \lambda$, the sign flips, the age grows, and a copy *that is working* ends up losing changes. That happens at the end of the month, with the copy up and the dashboard green. The right alarm is not "the copy has stopped". It is **the age of the oldest change in the queue**, compared with the retention time.

## How long to wait before closing
Late changes exist: a branch with no network sends its entries at one in the morning. Waiting longer reduces what is missing and delays everyone. The point can be found, if the two curves have a known shape.

Suppose that what is still to arrive falls as $e^{-h/\theta}$, where $h$ is the wait and $\theta$ the typical delay. Closing with something missing costs $A\,e^{-h/\theta}$. Each hour of waiting costs $k$. The total is $A\,e^{-h/\theta} + k\,h$. Taking the derivative and setting it to zero,

$$ h^{*} = \theta \ln \frac{A}{k\,\theta} $$

With $\theta = 0.5$ hours, $A = 40$ and $k = 3$, the wait is $0.5\ln(26.7) \approx 1.6$ hours. Close at half past one, and not at five past midnight.

The exact number matters little, because $A$ and $k$ are guesses. The logarithm is the good news: if you were wrong about $A$ by a factor of two, the wait changes by $0.5\ln 2$, some twenty minutes. What rules is $\theta$, and $\theta$ can be measured. It is the same conclusion that Ballou and Pazer drew for a large family of cases: a general knowledge of the curves is often enough to choose [@ballou1995]. If $A \le k\theta$, the formula gives a wait of zero or less: close at once.

## Which change breaks and which does not
"Compatible change" is usually decided by whoever shouts loudest. It can be decided with a rule.

Think of each value as a **pair**: what is written and what it means. Yesterday's 5 is the pair (5, "five days"). Today's 5 is the pair (5, "five weeks"). The contract defines the set $V$ of pairs that may appear. A consumer is *correct* if it does the right thing for every pair in $V$.

::: teorema Shrinking is allowed, growing is not
A producer replaces the set $V$ with $V'$.

**(a)** If $V' \subseteq V$, every correct consumer stays correct.
**(b)** If there is a pair in $V'$ that is not in $V$, there is a consumer correct for $V$ that fails with $V'$.
:::
::: demonstracao
**(a)** The consumer does the right thing for every pair in $V$, hence for every pair in $V'$. **(b)** Let $x$ be the new pair. Consider the consumer that does the right thing in $V$ and, faced with any other pair, the wrong thing. It meets the contract, which promises nothing outside $V$, and fails at $x$. $\blacksquare$
:::

Part (b) does not say that *every* consumer breaks. It says that the producer has no way of knowing, looking only at their own side. That is why the question "does anyone use this?" needs a record of reads, and not memory.

| Change | The possible pairs | Does it break? |
|---|---|---|
| adding a field that nobody reads | the same in the old fields | no |
| swapping days for weeks | all new, except zero | **yes** |
| allowing empty where there was none | grew | **yes** |
| creating the status "pending" | grew | **yes** |
| no longer sending an old status | shrank | no, for whoever reads row by row |
| publishing at 7 instead of 6 | the deadline grew | **yes** |
| keeping 12 months instead of 24 | the past shrank | **yes**: the promise was to have it |

The second row explains a detail of the case. Agreement C1, with zero overdue, stayed right: zero days and zero weeks are the same. In a portfolio in which 80% are up to date, 80% of the rows show nothing odd. **Errors of unit hide in the zero.**

The fourth row is the "pending" situation from the experiment by Akhmadov and Tkachenko. There the contract stopped the new value, and the authors counted that as a mistake [@akhmadov2026, p. 168]. The rule above gives another reading: the contract did what it promised. Whoever created the status without notice is the one who grew the set. Both readings are useful. The alarm was right as a notice of change and wrong as a notice of a defect.

The last two rows are a reminder that form is not everything. Deadline and retention are promises too, and shrinking a promise breaks it.

## The proof that catches a change of meaning
Testing the form is testing what is written. To test the pair, you have to tie the field to something else that says what it means. The technical name is redundancy, and here it is a virtue: store the oldest unpaid due date *and* the days overdue, even though one can be computed from the other.

```python rodar
from datetime import date, timedelta
from random import Random

TODAY = date(2026, 12, 30)


def portfolio(in_weeks):
    draw = Random(8)
    rows = []
    for _ in range(1_000):
        up_to_date = draw.random() < 0.8
        days = 0 if up_to_date else draw.randint(1, 120)
        due = TODAY - timedelta(days=days)
        overdue = days // 7 if in_weeks else days
        rows.append((due, overdue))
    return rows


def test(rows):
    relation = sum((TODAY - d).days == a for d, a in rows)
    return {
        "is a whole number": all(isinstance(a, int) for _, a in rows),
        "is between 0 and 999": all(0 <= a <= 999 for _, a in rows),
        "same quantity": len(rows) == 1_000,
        "matches the due date": relation == len(rows),
    }


for name, weeks in (("yesterday", False), ("today", True)):
    rows = portfolio(weeks)
    above = sum(a > 30 for _, a in rows)
    print(f"{name}: {above} agreements above 30")
    for check, passed in test(rows).items():
        print(f"  {check}: {'passed' if passed else 'FAILED'}")
```

Three proofs passed, and none of them is badly written. The fourth failed on the first day. And the number of agreements above 30 days fell from 154 to zero, which is the hint that collections would take as good news.

Good relations for a credit product, to begin with six proofs:

1. days overdue equal today minus the oldest unpaid due date;
2. today's balance equals yesterday's, plus interest and new lending, minus payments and write-offs;
3. a settled agreement has a zero balance;
4. the unpaid instalments add up to the balance, within a written rounding rule;
5. every agreement has a person or company that exists in the register;
6. the number above 30 days stays between half and double the median of the last four weeks.

The first five are proofs: if they fail, something is wrong. The sixth is a hint: it wakes someone up and does not block. Write next to each which group it belongs to. The second relation is the most valuable and the most work, because it forces you to understand credit.

## Why the response needs an owner
Hart's question closes the argument. If no contract foresees everything, someone decides in the cases left over. If nobody was named, whoever has their hands on the keyboard decides.

With C3 at 7.40, the written rule said: yesterday's version stays. A good rule, for the failure it imagined. And if yesterday's had failed *too*, and the last good one was from three days ago? And if the error were in a single agreement, out of a million? The contract does not say, and will not. It needs one more line: "**on whatever is not written, so-and-so decides; in her absence, such-and-such; and the decision is recorded**".

Whoever fills that line should be the person who knows the cost of both errors. That is why Ravena puts someone from the credit area there, and not the person on call. The one on call acts at three in the morning; they should not have to choose who goes without a number.

## Three boundaries, three conversations
The theorem about changes says what breaks. It does not say why two competent people read the same contract and come away with different ideas.

Paul Carlile studied this in the early stages of developing a vehicle. He describes three boundaries between specialisms, each one harder: the **syntactic**, the **semantic** and the **pragmatic**. And three processes, one for each: transferring, translating, transforming. At the last, practical *and political* mismatches appear [@carlile2004]. We read the abstract of the paper, and the translation to data, below, belongs to the lesson.

| Boundary | In the credit case | What settles it | What it does not settle |
|---|---|---|---|
| syntactic | is `overdue` a whole number? | schema and type test | knowing whether it is days |
| semantic | five of what, counted from when? | glossary, testable relation, example | persuading someone to give notice |
| pragmatic | giving notice costs Jurema and helps Marli | a trade, a target, a budget, a decision from above | no file settles it |

The table explains a common failure. A team lives with a problem from the third row, *nobody tells us*, and answers with a tool from the first, a schema validator. The validator works. The changes go on arriving without notice, now with the right type.

In an interview, use the three words as a diagnosis. "Is this form, meaning or interest?" The answer changes who needs to be in the room.

## Why refusing can be sensible
"Lack of data culture" is the favourite explanation when the source team does not cooperate. Before using it, do the sum from their side.

A team makes changes, and a share $q$ of them breaks someone. Running the consumer's tests costs $c$ hours per change. If the break shows up early, repairing it costs $e$. If it shows up late, it costs $P$ to the producer and $C$ to the consumer, with $P > e$.

::: teorema The zone of sensible refusal
Testing pays for the company when $q\,(P + C - e) > c$. It pays for the producer when $q\,(P - e) > c$. So, if
$$ \frac{c}{P + C - e} \;<\; q \;<\; \frac{c}{P - e} $$
the company gains from the test, and the team that would run it loses.
:::
::: demonstracao
Without the test, each change costs on average $qP$ to the producer and $qC$ to the consumer. With the test, the producer pays $c + qe$, and the consumer, nothing. The company's gain is $q(P + C) - c - qe$, positive if and only if the first inequality holds. The producer's gain is $qP - c - qe$, positive if and only if the second holds. As $C > 0$, the first limit is smaller than the second, and the interval between them is not empty. $\blacksquare$
:::

With invented figures: testing costs one hour; repairing early, two; repairing late, six for Jurema's team and forty for the three areas. The company wants the test if more than 2.3% of the changes break something. For Jurema, it pays only above 25%. If one in eight breaks, **she is right to refuse, and the company loses four and a half hours per change because she is right**.

```svg alt="A ruler of the share of changes that break someone. Up to 2.3%, nobody gains from the test. From 2.3% to 25%, the company gains and the source team loses. Above 25%, both gain. A dot marks 12.5%, in the middle of the conflict band." legenda="The middle band is the one of sensible refusal. Bringing the cost of the test down pushes the right-hand limit to the left, until the dot leaves the conflict."
<svg viewBox="0 0 400 172" font-family="system-ui"><rect width="400" height="172" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">changes that break someone</text><rect x="14" y="74" width="71" height="60" fill="#22303f"/><rect x="85" y="74" width="180" height="60" fill="#4a2a2e"/><rect x="265" y="74" width="121" height="60" fill="#173a30"/><text x="49.35" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">nobody</text><text x="49.35" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">gains</text><text x="174.85" y="100" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">company gains,</text><text x="174.85" y="120" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">source loses</text><text x="325.5" y="100" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">both</text><text x="325.5" y="120" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">gain</text><text x="84.7" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">2.3%</text><text x="265" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><circle class="move" cx="164" cy="66" r="7" fill="#facc15"/><text x="164.5" y="52" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">one in eight</text></svg>
```

The formula shows the ways out, and each is a different conversation.

- **Bring $c$ down.** The consumer writes and maintains the tests. That was Ravena's proposal. At fifteen minutes per change, Jurema's limit falls to 6.3%, and one in eight passes.
- **Move part of $C$ to whoever decides.** The source team shares the consumer's on-call duty, or its targets include announced changes. It works, and can turn into a punishment if it comes without the previous item.
- **Pay $c$ from above.** This is the way out for whoever directs both areas.

The model forgets reputation, friendship and tiredness, which decide a great deal. It serves one purpose: replacing the question "why don't they want to?" with "what would make sense for them?".

# quebre
## The probe whose contract said newton
On 23 September 1999, a NASA probe reached Mars about 170 kilometres lower than planned and was lost [@nasa1999, p. 7]. The investigation board found the cause in a file passed from one system to another. One side wrote the impulse of the thrusters in pound-force seconds. The other read newton seconds. A factor of 4.45.

Three details in the report make it the best possible case for a lesson on contracts.

**The contract existed.** An interface document defined the format and the unit of the file. The board records that it was not followed, and that the readers assumed it had been [@nasa1999, p. 6, 16].

**The defect of form hid the defect of meaning.** In the first four months, the file came with format errors and was not even used. The team spent those months repairing the format. When the file began to be read, in April 1999, within a week people noticed that something did not add up [@nasa1999, p. 18]. The file had come to *look* right.

**There was a hint, and it had nowhere to go.** The differences were noticed and handled by email, outside the formal system for recording problems [@nasa1999, p. 18, 22]. The contract stated the unit. It did not say what to do with a suspicion.

The board listed eight contributing causes, among them failures of communication, training and staffing [@nasa1999, p. 7]. Reducing the story to "they got the unit wrong" repeats the mistake of those who look only at the form.

```svg alt="Timeline in three bands. From December 1998 to April 1999, format errors, and the file is not used. From April to September, right format and wrong unit: suspicions by email. On 23 September 1999, the loss" legenda="Read from left to right. The middle band is the dangerous one: the file passes the test of form and stays wrong for five months."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M20 150H372" stroke="#a9bdd3" stroke-width="3"/><rect x="20" y="62" width="146" height="66" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="172" y="62" width="180" height="66" rx="8" fill="#3a2226" stroke="#fb8b8b" stroke-width="2"/><text x="93" y="90" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">wrong form</text><text x="93" y="112" font-size="15" text-anchor="middle" fill="#a9b7c6">file not used</text><text x="262" y="90" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">right form</text><text x="262" y="112" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">wrong unit</text><text x="20" y="176" font-size="15" text-anchor="start" fill="#a9b7c6">Dec 1998</text><text x="169" y="176" font-size="15" text-anchor="middle" fill="#a9b7c6">Apr 1999</text><text x="384" y="176" font-size="15" text-anchor="end" fill="#a9b7c6">23 Sep</text><circle cx="20" cy="150" r="6" fill="#94a3b8"/><circle cx="169" cy="150" r="6" fill="#facc15"/><circle cx="356" cy="150" r="9" fill="#fb8b8b"/><text x="384" y="44" font-size="17" text-anchor="end" fill="#fb8b8b" font-weight="700">loss</text><path d="M360 52V138" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="200" y="212" font-size="15" text-anchor="middle" fill="#facc15">suspicions by email, no formal record</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M20 150H352"/></circle></svg>
```

The bridge to credit is direct. The `overdue` field with weeks in place of days is the same defect, with a factor of seven. The difference is that, at Mars, a physical relation did not add up, and someone saw it. In collections, nobody looked at the relation.

## The suspicion that did not go up
Go back to the third detail of the probe. Someone saw it. What was missing was a place for the suspicion to become a decision. The report says that conflicts in the data were handled by email, instead of the formal record, and that this helped the problem to slip through [@nasa1999, p. 22].

Why does a person see and not speak up? Frances Milliken, Elizabeth Morrison and Patricia Hewlin interviewed 40 employees. Most had at some time kept a concern to themselves instead of taking it to their boss. The reason most often given was the fear of being seen in a bad light and damaging relationships [@milliken2003]. That is forty interviews, with accounts of the past. Nobody there kept quiet because they did not care.

Put this at 7.40. The person on call thinks C3 looks odd and is not sure. If they speak up and are wrong, they woke a boss for nothing. If they keep quiet and are right, nobody will know that they saw it. **Silence is the safe choice for them and the dear one for everybody.**

A contract can change that sum with two lines. The first creates a step between keeping quiet and stopping everything: "whoever suspects something opens a note, with no need to prove it, and someone answers within two hours". The second protects: "a warning that turns out unfounded counts as work done". The boss shows that this was meant the first time someone errs on the side of care. What makes it possible to speak is in [aula:segpsico]; how bad news travels up, in [aula:mamensageiro].

## The alarm that everyone silenced
Back to the team at Meta. After the abandoned method, it built another, which groups similar fields so as not to ring twenty times for the same reason. In a study with Instagram data, precision improved by 2.1 times on average over the comparison method [@shankar2023, p. 1]. This is the company assessing its own system. What generalises is the diagnosis: **the precision of the alarm decides whether it will be heard.**

In 2019, Google published a similar portrait. Across more than 700 data pipelines in production, over thirty days, it counted which warnings rang and which were resolved [@breck2019, p. 8-9].

| The warning | Rang in | Resolved, of those that rang |
|---|---|---|
| new field, outside the schema | 10% of the pipelines | 65% |
| field that vanished | 6% | 53% |
| field filled in on too few examples | 3% | 82% |

The last column is the most instructive. Between a third and a half of the warnings about form went unrepaired in the period. The authors recall that there is a person on the other side, who may not see it or may let it pass. The field that began to arrive too empty was the one most often repaired, 82%. It is also the one that looks most like a defect, and not like a change made by someone.

The same paper shows that most of the pipelines had to change their schema a few times, up to five in most cases [@breck2019, p. 8]. A contract that never changes has been abandoned, or the business has.

## Two banks in thirty-one
In 2013, the Basel Committee wrote principles for the risk data of large banks. One of them asks for that data to be reconciled with its sources, including the accounts. A note says what reconciling is: comparing **and explaining the differences** [@bcbs239, paragraph 36 and footnote 17]. The lesson answers the question of the 37 differences in exactly that way.

Ten years later, only two of the 31 banks assessed met all the principles. The average mark for the principle of timeliness *worsened* between 2019 and 2022 [@bcbs2023, p. 1-4]. The committee admits that part of the fall may come from more intensive supervision in some countries. Even so, the figure takes apart an illusion common in interviews: that a large bank has this solved.

The report also says why, and the first reason is not technical. The delay comes, in large part, from lack of priority and from the board and senior management not taking the matter on as their own, besides the difficulty with architecture [@bcbs2023, p. 6]. If a panel asks why banks with so much money do not solve this, that is the answer, with a source. Anyone competing for a director's post should notice that the sentence is about them.

The other side of the delay is the fine. In July 2024, the regulator of national banks in the United States fined one of them 75 million dollars for insufficient progress on a 2020 order, which dealt with data governance among other things. The text points out that there were no processes to follow the effect of data problems on the reports sent to the regulator. The bank neither admitted nor denied the findings [@occ2024, p. 2-3]. On the same day, the regulator added requirements to the old order; in December 2025, it ended that addition, as no longer necessary [@occ2025]. The fine and the ending tell the same story on two dates: the demand exists, and it can come to an end.

Notice what was demanded. It was not "having errors". It was **not knowing what the error did**. A contract with a list of consumers and a record of versions answers that question in minutes.

## The person who gets the call
So far, those who suffered from the error were areas of the company. C2 is a person.

Brazil's Consumer Protection Code deals with both sides of the error. Someone asked for an undue amount who pays it has the right to receive double what they overpaid, with indexation and interest, unless the mistake is justifiable. And someone who finds wrong data about themselves may demand immediate correction; whoever holds the data has five working days to tell those who received the wrong information [@cdc1990, art. 42 and 43]. The LGPD, the data protection law, adds the right to accurate and up-to-date data [@lgpd2018, art. 6]. Applying this to a case is work for the legal team.

For the design, the second rule is a hidden requirement. Telling the recipients in five days supposes that you know **who received the wrong version**. If the platform does not record who read what, the clock runs while someone asks from desk to desk. The contract's list of consumers is also the list of whom to tell.

And there is an error that neither rule reaches well: silence. C2 was not overcharged. They were not told, and the debt grew. Nobody complains about a call they did not receive. **Errors on the side of peace and quiet are the last to appear**, and that is why an empty list deserves an alert.

## A data contract that a whole country uses
If the panel asks for a real Brazilian example, there is a public one. Financial institutions send their credit operations to the Central Bank, for the Credit Information System, the SCR. With the person's authorisation, another institution can look up there how much they owe [@cmn5037, art. 2 and 12]. It is a data product with many producers, and the resolution that governs it answers questions that internal contracts leave blank.

**Who answers for the data?** Whoever sent it, and nobody else. The Central Bank stores and distributes; responsibility for the information belongs to the sending institution [@cmn5037, art. 15].

**What does that responsibility include?** Adding, correcting, deleting, marking the operations under dispute in court and **recording the person's disagreement** [@cmn5037, art. 15, sole paragraph].

**Does the person described know how to complain?** The institution has to publish, in clear language, how to ask for a correction and how to record a disagreement [@cmn5037, art. 16].

Compare it with Sabiá's contract. Ours foresaw the failure of a sum. The SCR's foresees something more awkward: that the data and the person disagree, and that both versions need to appear together. A "disputed" field in the credit product costs one column. Almost nobody has it.

The example also shows the limit of a contract. It leans on a regulator with the power to punish. Between Jurema and Marli there is no Central Bank, and so their agreement has to be worth it for both.

## The work that nobody applauds
Nithya Sambasivan and colleagues interviewed 53 artificial intelligence practitioners in African countries, India and the United States. Ninety-two per cent had lived through what the study calls a cascade: a data problem that grows in silence and appears late. The explanation has to do with prestige. The model is the admired part; the data is the part that someone has to do [@sambasivan2021].

That explains why contracts are born strong and die quietly. The core system team is assessed on the core system. Giving notice about a field is their work for the benefit of others. A contract that brings duties to one side only becomes a file that nobody updates. The "pending" experiment shows what an out-of-date contract does.

What changes the game is a trade. The consumer's tests run in the producer's pipeline, and the producer finds their own error first. The team at Amazon that created a data-checking library reports this advantage: producers and consumers use the same rules, and the producer can adopt the consumer's earlier [@schelter2018, p. 11 of the PDF]. The second element is recognition: the core system team's targets include "changes announced", or they do not, and then the result is already known.

## When the contract becomes a wall
A contract also gives power. The producer can use it to refuse any request: "it is not in the contract". The consumer can use it to freeze the producer: "you may not change anything". In both cases, the paper that was there for talking is now there for not talking.

One sign appears in the number of copies. When asking for a change is painful, each area makes its own table. In Pernambuco, Cayo de Oliveira devoted his master's to detecting near-identical tables created in different domains, a risk that grows when each domain governs its own products [@oliveira2025]. The tool finds the duplicates. The question it leaves to whoever governs is why someone preferred copying to asking.

Measure the time between the request for a change and the answer. If it is more than two weeks, there are copies you have not seen yet.

## When not to design it this way
- **There is a single consumer, in the next room.** Talk. Write half a page. The whole contract costs more than the problem.
- **The data supports no decision.** Find out who would use it before you create three parts to run.
- **The decision is made on the spot.** Approving credit now needs the balance now. A closed-day product will not do, however good the contract is.
- **Old data is dangerous.** Yesterday's list of blocked cards protects nobody. There the response to a failure is to stop, and not to serve the previous version.
- **The source will die in three months.** A nightly extract, checked, is enough. Keep change capture for the system that stays.

# agora
## The contract on one page
The figures are Ipê-Roxo's, invented. Change the middle column. The last one says where each row came from, so that nobody deletes it without knowing what they lose.

| Part | Agreed | Why |
|---|---|---|
| One row is | one agreement, on one closed day | it avoids counting twice |
| `balance` | principal and interest up to the mark, in pounds, whole pence | C3 lost a zero in a conversion |
| `days_overdue` | today minus the oldest unpaid due date, in calendar days | the unit is in the name |
| Proofs that hold the version back | quantity, identity, row by row and the five relations | it failed, it is wrong |
| Hints that wake someone up | variation in the number above 30 days | it may be true |
| Comes out at | 6 am; notice at 7 if it is yesterday's | the first call is at 8 |
| May age up to | two days for finance; one for collections | after that, the screen shows "unavailable" |
| If it fails | the last good version, with its date on the screen, and the list of who has paid since then | agreed with collections |
| Not written down? | the head of credit decides; in her absence, the head of risk; the decision is recorded | no contract foresees everything |
| Changing a field | the new one alongside; 60 days together; a counter of reads | producers do not see who uses it |
| Correcting the past | a new version of the day, with a reason; the three areas are told | the old report can still be explained |
| Complaints | one address, an answer in one working day | matching the source is not being right |

A file in a standard format, such as ODCS, stores a good part of these rows in a way the machine can read [@bitol2026]. The "why" column usually stays out of it. Keep it somewhere.

## Six questions for Monday
1. If the copy stops now, in how many hours do I begin to lose changes? And at the end of the month?
2. When the comparison differs, were the source and the copy cut at the same point?
3. Of last month's alarms, how many were right?
4. Which field of mine has a unit that exists only in someone's head?
5. Who read the wrong version last time? How quickly can I answer?
6. Who decides what the contract did not foresee? Does that person know?

## Exercises, from recognition to qualifying level
::: exercicio Does it break or not
Classify and justify with the set of pairs: (a) the field `city` now always comes in capitals; (b) the `balance`, which could be negative, is now always positive or zero, because credits went to another field; (c) the file comes out at 5 am instead of 6; (d) the agreement identifier gains a digit.
:::
::: solucao
**(a)** It breaks. "Leeds" leaves the set and "LEEDS" enters. Whoever compares text fails. **(b)** It looks like shrinking, and it breaks. The pair changed meaning: before, 0 could mean "owes nothing"; now it may be "is in credit, see the other field". It is the trap in the exercise. **(c)** It does not break, if the promise was "by 6 am". It breaks for whoever assumed "at 6 sharp" and reads the previous version at 5.30. The contract should say *by*. **(d)** It breaks: new values, and whoever stored the field with a fixed size cuts off the last digit. It is the most dangerous, because it may cut in silence.
:::

::: exercicio How much false alarm fits
The people on call accept at most one alarm for nothing per month of 22 mornings. Each proof rings for nothing on one morning in 500, independently. How many proofs fit? And with 60 proofs, what does the rate of each need to be?
:::
::: solucao
The chance of a morning with a false alarm is $1 - 0.998^{n}$. We want $22\,(1 - 0.998^n) \le 1$, or $0.998^n \ge 0.9545$, and $n \le \ln 0.9545/\ln 0.998 = 23.2$. So 23 fit.

With 60 proofs, each needs a rate of $1 - 0.9545^{1/60} = 0.00078$, one morning in 1,290. More than five years of working days without ringing for nothing. Whoever asks for sixty proofs is asking for each to be almost perfect.

Exact relations, such as "the balance of a settled agreement is zero", get there, because they have no threshold. It is the hints, with a threshold chosen by eye, that spend the budget. Keep many proofs and few hints.
:::

::: exercicio Capacity for the worst day
The average is 46 changes a second. At the end of the month, it rises to 300. The copy processes 350. The log keeps 48 hours. The copy stops for 10 hours at the end of the month. (a) Is anything lost? (b) How long does it take to catch up? (c) What capacity would bring it back in 6 hours?
:::
::: solucao
**(a)** No. By the lemma, the maximum age in the queue is 10 hours, less than 48. **(b)** $300 \times 10/(350 - 300) = 60$ hours. Nothing was lost, and the position is behind for two and a half days, at the close. **(c)** $300 \times 10/(\mu - 300) = 6$ gives $\mu = 800$.

It is worth noting what the dashboard would show in (b): copy up, processing 350 a second, all green. Only the age of the queue tells the truth.
:::

::: exercicio Show that the mark is not enough
Give an example in which the midnight mark arrives and the copy is wrong, for each assumption of the theorem "Same position, same balance" that may fall.
:::
::: solucao
**Same starting point.** The first load lost an agreement. All the changes arrive, and the lost agreement is still missing. **Same changes.** A converter turns 500.00 into 50.00, as with C3. The change arrived, altered. **Same order.** Two changes to the same agreement are read by two processes, and the older one is applied last. **Once each.** After a crash, the copy repeats the last batch, and the operation is "add 100" instead of "the balance is 600". The remedy is in [aula:cdc].

The mark proves that everything *arrived*. The comparison proves that everything was *applied correctly*. The two fail in different ways, and that is why the design has both.
:::

::: exercicio Write the clause
Sabiá had a day when the last good version was four days old. Write, in up to five lines, the clause that was missing.
:::
::: solucao
One version: "The last good version is valid for up to 24 hours for collections and 48 hours for risk and finance. After that, the query returns *unavailable*, and not the old data. Collections suspends its calls and serves only those who ring in. The person on call announces it, at 7 am. The head of credit may extend the period, by 24 more hours and in writing."

What to look for in yours: there is a number, a behaviour of the *system* after it, a behaviour of the *people* and a name. Most clauses stop at the number.
:::

::: exercicio The answer to a refusal
A customer-records team makes 40 changes a month, and two break someone. Testing costs half an hour per change. Repairing early costs one hour; late, four for them and twenty for the others. (a) Are they right to refuse? (b) Propose a number that changes the answer. (c) Write the first sentence of the conversation.
:::
::: solucao
**(a)** $q = 5\%$. For them, the gain is $0.05 \times (4 - 1) = 0.15$ hours per change, against half an hour of cost. They are right. For the company, $0.05 \times (4 + 20 - 1) = 1.15$ hours: it pays. This is the zone of sensible refusal.

**(b)** The cost has to fall below 0.15 hours, nine minutes. Tests written and maintained by the consumer, running on their own, get there. Another way out is to test only the changes to fields that someone reads: if they are ten of the forty and contain both breaks, $q$ rises to 20%, their gain goes to 0.6 hours, and the test pays even at half an hour.

**(c)** One version: "I did the sum from your side, and with what I asked for you come out losing. May I show you another proposal?". A bad one: "We need to raise the area's data maturity". The first admits a mistake of yours. The second gives an ugly name to a reasonable decision.
:::

::: exercicio Qualifying level: the first month
Ipê-Roxo put the product live 30 days ago. The president of the credit union wants to switch off the old report on Friday, to save 90 thousand a month. You receive these facts and make a recommendation.

1. In 30 days, that day's version came out on 26. On the other four, the previous one applied.
2. Of the four, two were false alarms from the hint "number above 30 days".
3. The row-by-row comparison found no difference on the 26 days published.
4. The period ran from 2 to 31 October. The end of September was left out, and the end of October itself had a heavy load, but the copy fell 11 hours behind and caught up only on the 1st.
5. Finance found, by hand, a renegotiated agreement with zero days overdue that should be at 45. The source also says zero.
6. The core system team changed a field without notice. The proofs caught it.
7. Collections made its own spreadsheet "to be safe".
:::
::: solucao
More than one recommendation can be defended. This is one.

**What the facts say.** Fact 3 is strong, and answers one question only: the copy is faithful. Fact 5 shows that faithful is not right: the source treats renegotiation as zero overdue. That was so in the old report too, and nobody had seen it. It is a gain of the project, and a credit problem, with a possible effect on the risk classification. It goes to the owner of the contract today, and not to the queue of defects.

Fact 4 is what holds the decision. The only month end observed finished 11 hours behind. The copy lost nothing and did not prove that it can cope. Fact 2 says that half the failures were the test's fault: the hint was blocking, and should only warn. Corrected, it would be 28 out of 30.

Fact 6 has two faces. The proofs worked. The agreement with the core system team did not. Fact 7 is the cheapest to ignore and the most serious: those who use the data most do not trust it.

**Recommendation.** Do not switch off on Friday. Switch off in two steps. *Finance* uses only the product from now on, because it can stand delay and already checks it. *Collections* and *risk* wait for one more month end, with the copy's capacity raised and measured, the hint demoted to a warning and a conversation with collections about what the spreadsheet has that the product lacks. The wait costs close to 90 thousand. Undue collection on a large scale costs more, and the figure should be estimated with the legal team, and not invented in the meeting.

**What would change it.** Switch everything off if, at the end of November, the position comes out by 6 am under peak load, with no difference, and the spreadsheet has been abandoned by choice. Go back if a difference appears without an explanation.

**How to mark this question.** From zero to two points per item: separated fidelity from truth in fact 5; saw that fact 4 did not test what it seems to; reclassified the hint; treated the unannounced change as a failure of the agreement, and not only as a success of the proofs; read the spreadsheet as information; put a price on the wait; gave a trigger with a date. Anyone who recommends switching off on Friday can score high if they show how they would go back within a day and who accepts the risk in writing. Anyone who writes "26 out of 30 is 87%, below target" and stops there loses the first three items.
:::

## A small piece of research that fits in one semester
**Question.** Of every ten real data problems in a company, how many would a contract have caught, and what kind of clause would have caught them?

**Why it is worth doing.** The experiment by Akhmadov and Tkachenko uses defects created by the people who wrote the contract. What is missing is how the defects that nobody wrote are distributed. In this search we did not find a study with real incidents classified this way.

**Method.** Gather 60 to 100 data incident records from one year. Two people, without talking, classify each: form, meaning, deadline, content with no broken relation, error at the source. For each, they write the shortest clause that would have caught it and judge whether anyone would have written it *beforehand*. Measure the agreement and discuss the differences.

**Data.** Internal records, with no names of people or customers, with authorisation.

**Threats to validity.** Only the incidents that someone noticed are recorded, and the silent ones are missing. Knowing the answer makes the clause obvious; so the judgement of "beforehand" should be made by someone who did not live through the incident. One company is one case.

# lembrar
## What is firm and what is a choice
**Proved, under assumptions:** cut at the same position in the log, a source and a faithful copy coincide. The mark proves that nothing is missing before it. If the stop is shorter than the retention time and the copy is faster than the arrivals, nothing is lost. A producer cannot know alone whether a change that adds values breaks someone.

**Measured, elsewhere:** contracts catch what someone wrote and nothing beyond. Alarms with low precision get silenced. Almost no large bank assessed meets all the principles on risk data.

**A choice, with an owner:** how long to wait before closing, how old data may get for each use, what holds the version back and what only warns, and who decides what is not written.

## Open questions
**How do you find the pair that nobody connected?** The proof of meaning depends on someone knowing a relation. Akhmadov and Tkachenko had zero detection of what was not modelled [@akhmadov2026, p. 168]. *How to investigate:* generate candidate relations from a year of data, ask specialists to mark the true ones and measure how many would have caught past incidents. *Threat:* relations that held by chance in the period become false alarms.

**What threshold do you use when there are no examples of failure?** Shankar and colleagues record that it is not well known how much corruption a use can stand before it gets worse, and that this changes from pipeline to pipeline [@shankar2023, p. 1]. *How to investigate:* introduce defects of a known size into a copy and measure the effect on the final decision, and not on the data. *Threat:* manufactured defects are more regular than real ones.

**What keeps a contract alive?** The review by Goedegebuure and colleagues puts among its research topics the organisational change that data mesh requires, with new responsibilities for the teams [@goedegebuure2024, p. 26]. *How to investigate:* follow thirty contracts for a year and see which were updated after a real change. *Threat:* only companies proud of their contracts agree to take part.

## What would make this lesson change its advice
- If the three areas could work with a range ("between 1,180 and 1,210") instead of a number, holding back the version would stop being all or nothing.
- If the core system itself published the closed day, with the photo and the mark, half the design would go.
- If a study with real incidents showed that most are of form, and not of meaning, the effort spent on relation proofs would have to be reviewed.

## To say in two minutes
Practise with the figures of your case: "Three areas use the credit position, and each suffers differently from error and from delay. I copy from the transaction log. At midnight, the source writes a mark; when it arrives, I know that nothing is missing. I compare the two sides at the same point, row by row, in under half a minute. Then I test the meaning, with relations that have to be true. If it passed, I publish at six. If not, the last good day applies, with its date on the screen, and the contract says until when. What is tight is the return after a stop at the end of the month, and that is what sets the capacity. And the largest risk is human: the source team needs to gain something from giving notice."

To practise with another person and receive a mark, use [aula:treino]. The mistakes that cost the most points are in [aula:erros].

## Four sentences to take away
1. The contract is the part that talks about the bad day.
2. Compare at the same point in the log, and not at the same time on the clock.
3. Form is what the test sees; meaning needs a relation.
4. An empty list is news too.
