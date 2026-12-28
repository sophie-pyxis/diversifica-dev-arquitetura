# ideia
## In credit, the word risk tends to point the wrong way
Anyone who works in a bank hears "risk" and thinks of the person who does not pay. The risk is the customer. This lesson turns the table round: here the risk is the **assistant**, and the one who may get hurt is, very often, the customer.

The turn is more than a detail of vocabulary. The standards institute of the United States, NIST, published in 2023 a voluntary guide to managing the risks of artificial intelligence, the AI RMF 1.0. It separates three groups that can suffer harm: people, organisations and larger systems, such as the financial one [@nist1001, p. 5]. The same failure lands differently on each. When the assistant refuses Célia, who sells packed lunches and pays on time, the credit union loses some interest. She loses the new fridge, or turns to someone who charges far more. In the credit union's spreadsheet, both harms appear at the size of the first.

| Possible harm | Who feels it first | Does the credit union notice on its own? |
|---|---|---|
| Refusing someone who would pay | The person | No. People who left do not generate a row |
| Approving someone who cannot pay | The person, and then the credit union | Yes, months later |
| Giving a false reason for the decision | The person, who tries to fix the wrong thing | Almost never |
| Treating one group worse than another | The group | Only if it measures by group |
| Making someone give up on asking | The person and the neighbourhood | No |
| Exposing income, debt or address | The person | Sometimes, through the press |

Look at the last column. The harms that the organisation notices on its own are the ones that hurt the organisation. The others need somebody to go looking. **To map, measure and manage is, before anything else, to decide to look for what will not show up.**

::: definicao Risk of a credit assistant, in this lesson
The set of ways in which the use of the assistant, with the people and rules around it, can harm someone, together with what is known about the chance, the size and **the distribution** of each harm. Distribution is part of the definition because the same average can hide a group that carries almost all of it.
:::

The risk of the person who does not pay still exists, and has its own lesson in [aula:bancocredito]. The contract with the supplier of the assistant is in [aula:fornia]. Here the subject is the harm, the measure and the response.

## "Assistant" can be three different machines
The word is friendly and hides what lies behind it. Before you measure, ask which of these was bought.

| Machine | What it does | How it tends to fail | What kind of test it needs |
|---|---|---|---|
| Scoring model | Works out a chance from fixed fields | Errs more where there is less data | Counts by group, with many cases |
| Language model | Reads documents and writes a text | Makes things up with confidence, changes with the wording of the question | The same cases with one word swapped, and the text checked against the papers |
| Agent | Uses both and carries out steps on its own | Adds up the earlier errors and acts | A limit on what it may do, a record of each step, a stop button |

The second row has a technical name. NIST's profile for generative AI, from 2024, uses **confabulation** for false content presented with confidence, and warns that it is a natural result of how these models are designed: they write the likely continuation, and not the true one [@nist6001, p. 6]. In credit, this has a precise address. The assistant writes "income incompatible with the amount requested", and the reason sounds so good that nobody opens the bank statement.

The difference between the machines already shows in the rules. In April 2026, the three banking supervisors of the United States replaced the guidance on model risk that had been in force since 2011. The new text covers statistical models and AI that does not generate content. It leaves generative AI and agents **out of scope**, because they are new and change fast, and tells the bank to rely on its general controls in those cases [@sr262, note 3]. So whoever buys an assistant that talks does not inherit fifteen years of ready-made recipe.

The case in this lesson uses an assistant that only suggests approving or refusing. It holds for all three machines, as long as the test changes with them.

## The credit score was born as a remedy for bias
Before scoring, the manager decided. He knew the family, the neighbourhood, the church. He also knew his own prejudices, although he rarely called them that. The New York regulator's report on the Apple card recalls that, until the American law of the 1970s, bias by race and sex was an expected part of the craft of judging credit [@nydfs2021, p. 2]. The numerical score arrived with an attractive promise: the same ruler for everyone.

The promise was partly kept. Robert Bartlett and colleagues studied mortgages in the United States and found Latinx and Black borrowers paying higher interest than others of equivalent risk. Among the firms that decide by technology, the gap was similar to that of the others in one type of contract and smaller in another [@bartlett2021]. We read the abstract. The equal ruler removed part of the whim and left what was already in the price.

The journey matters for today's assistant. Whoever sells it tends to say that it is fairer than people. It may be. That is a claim you **measure**, against the real people it replaces, and the section "Watch it unfold" shows how.

## The four functions, and what each one leaves on the table
The first pass introduced govern, map, measure and manage. The guide breaks each function into numbered items. These six do almost the whole job in a credit assistant.

| Item | What it asks, in our words | At the credit union |
|---|---|---|
| Govern 1.3 | Set how much care each use deserves, according to the organisation's tolerance | Nair decides that refusing credit deserves the maximum |
| Map 1.1 | Understand purpose, laws, users and good and bad effects, including on communities | Joana brings Célia into the conversation |
| Map 1.5 | Write down the tolerance | 10% overall, 5 points between groups |
| Measure 2.11 | Assess fairness and bias, and record the result | 5% and 18% |
| Manage 2.4 | Have a way to switch off, and say who does it | Two weeks in a row above 5 |
| Manage 4.1 | Follow up after launch, with appeal, human override and incident response | Anyone refused in the bad weeks is assessed again |

The sources are the tables of the guide [@nist1001, p. 22, 26, 30, 32-33].

What it does **not** do is also written there. The guide does not prescribe the tolerance. It says that it depends on context, on law and on the organisation, and admits that, where no tolerance can be set, there may be uses to which the guide itself does not yet readily apply [@nist1001, p. 7]. The credit union's 5 points did not come from NIST. They came from a meeting, and that is where they have to be defended. How to choose a limit is the subject of [aula:apetite].

The full reading of the guide, next to the ISO standard, is in [aula:iso42001], and the governance of many models at once, in [aula:mlgov].

## The guide is changing its name and its focus
On 9 December 2026, NIST opened a draft of version 2 for comment. It has another name: *Super Intelligence Risk Management Framework*, or SI RMF 2.0. The swap from "artificial intelligence" to "super intelligence" came from an American executive order of September 2026, and the document says so [@sirmf2, p. 3]. It does not describe a leap by the machine. Comments run until 8 February 2027. Until the final version comes out, the reference is 1.0.

For credit, the change that matters is elsewhere. Version 1.0 speaks of fairness **with harmful bias managed**, deals with equality and equity and recalls that ideas of fairness differ between cultures [@nist1001, p. 17]. The draft defines a fair system as one that produces consistent, neutral results, with no favouritism or **unlawful** discrimination, and asks for fairness and accuracy to be assessed in order to meet the organisation's policies and the applicable rules [@sirmf2, p. 21, 32]. The four functions remain.

The difference weighs in a case like Célia's. Having an income that varies is not usually a characteristic protected by law. By a strictly legal test, the 13 points may flag nothing. By the test of 1.0, they are exactly what you should have been looking for. This reading belongs to the lesson. The practical consequence fits in one sentence: **do not let the guide choose for you which groups to measure.**

# imagine
## What the bridge gets right and what it hides
The bridge is right on the main point: the average is a passenger who does not exist. Nobody crosses at 99%. Each person gets through or traps the wheel. And the fault is not in the bicycle. The grating was designed by someone thinking of wide tyres, and nobody there wished cyclists any harm.

It misleads on three points.

**A trapped wheel is visible.** The cyclist falls, someone helps, the council receives a photograph. Credit refused by mistake leaves no mark. The person goes away, and the credit union never finds out that they would have paid. It is as if each bicycle that tried the bridge vanished before anyone could count it.

**The grating does not learn.** A model trained on the loans of the past receives, the year after, data from what it allowed itself. If it approved almost nobody whose income varies, it will have almost no new examples of those people. The gaps in the grating would widen with each bicycle that gave up.

**The repair is not only in the grating.** Changing the floor fixes the bridge. In credit, the larger error may come from the **record** of someone who sells packed lunches, and not from the sum done with it. Célia is paid in cash, pays her supplier in cash, and the paperwork tells half the story. No formula improves a statement that does not exist.

An image that completes the bridge is the **market scale**. It can be right for two kilos of potatoes and badly wrong for 30 grams of saffron. The inspector does not ask whether the scale "is good". They test it with known weights, across several ranges, and come back without warning.

# preveja
## Removing the question looks like fairness
Faced with the 13 points, almost every room proposes deleting the type of income. The idea has moral appeal: if the machine does not know, it does not discriminate. It fails for two reasons, and only the first is famous.

The first is that other fields tell the same story. The case of the company Earnest, in the section "Break it on purpose", turns on a piece of data that looked technical: the average default rate of the college where the person studied.

The second is less known and more important. Laura Blattner and Scott Nelson joined credit and mortgage data in the United States to find out why scores err more with historically under-served groups. The usual suspect was the model: built for the majority, it fits the minority badly. What they found was something else. The noise comes mostly from the **data**: short histories, few accounts, an old late payment that weighs too much. Giving the model more freedom, or the information about the group, hardly helps. By their sums, equalising the precision of the scores would halve the gaps in approval and the misallocated credit [@blattner2021, p. 1-2].

Translate that for the credit union. The assistant errs more with Célia because it **knows less** about her. Deleting the type of income takes information away from someone who already has little. The way out runs in the opposite direction: gather records that describe her life better, such as the order book, the paid electricity bill, the history with the credit union itself. The study is about American mortgages, and the version we read is from 2021, before journal review. The direction of the argument travels. The numbers do not.

Not everyone puts the weight in the same place. Andreas Fuster and colleagues also used American mortgages, and compared traditional methods with machine learning for predicting default. Black and Hispanic borrowers gained less from the switch, and the gap in interest rates grew. They attribute the effect mostly to the **flexibility** of the model, which uncovers finer relationships, and not to information about race recovered by the back door [@fuster2021]. We read the abstract. The questions are different: Blattner and Nelson ask why the score errs more with some; Fuster and colleagues, who gains when the score improves. That leaves Téo with two tasks, and not one: to enrich the data *and* to measure by group at each change of model, even when the new one is more accurate on average.

## Reviewers believe that they are reviewing
Ask someone who checks 90 suggestions an hour whether they would accept a wrong one. The answer will be no, and it will be sincere.

Raja Parasuraman and Dietrich Manzey reviewed the studies on people who work with automation. Complacency appears when several tasks compete for attention. Automation bias leads to two errors, letting something through and acting wrongly because the machine said so. Both affect novices and experts, and, in the case of bias, **training and instructions do not prevent it** [@parasuraman2010]. We read the abstract.

There is a neighbouring effect, from another trade. Jeremy Wolfe, Todd Horowitz and Naomi Kenner studied people who look for objects in images, like someone searching for a knife in luggage at the airport. When the target is rare, performance becomes disturbingly inaccurate [@wolfe2005]. Here too it was the abstract that we read. A wrong suggestion is, by nature, a rare target: the better the assistant, the rarer the error, and **the greater the chance that it gets through**.

This sets a trap for the test with twenty planted errors. If the team hides 20 errors among 60 suggestions, a third of the pile is wrong, and the person goes on alert. On an ordinary day, perhaps 7 in every 100 are. The test measures a reviewer who does not exist on Monday. Plant a few, without warning, over several weeks.

## Suspicion is also a prediction, and it also errs
In November 2019, an entrepreneur wrote on a social network that the Apple card had given him a limit twenty times higher than his wife's, although they filed joint tax returns. The story went round the world as proof of a sexist algorithm. The bank reviewed the case and matched the limits within days. The New York regulator investigated. It analysed nearly 400,000 applications from the state and found no unlawful discrimination, neither intentional nor by effect. It found something else: poor customer service and a lack of transparency. The bank was able to explain to the regulator the decisions about everyone who had complained, and had not explained them to the customers [@nydfs2021, p. 2, 4, 6-7].

The two intuitions fail in the same way. "The average is good, so it is fair" and "this case is absurd, so the system discriminates" skip the same step, the count by group. The report, for its part, tested what the **law** forbids. It does not say that the decisions were good, nor that the rule of assessing each person without looking at the couple's income is the best one.

# rodar
## Five hundred people are enough for this decision, and not for every one
Téo showed 5%, 18% and 7.6%. Those numbers came from a sample. Another sample, with another 500 people, would give slightly different values. How different? The table brings the 95% confidence range, by Wilson's method, which behaves well with small counts.

| Measure | Count | Value | 95% range |
|---|---|---|---|
| Error, fixed salary | 20 in 400 | 5.0% | 3.3% to 7.6% |
| Error, income that varies | 18 in 100 | 18.0% | 11.7% to 26.7% |
| Gap between the groups | | 13 points | 6.2 to 21.8 points |
| Overall error | 38 in 500 | 7.6% | 5.6% to 10.3% |

Read two rows slowly. In the gap, even the most favourable end, 6.2, is past the limit of 5. **Nair's decision withstands the chance of the sample.** She does not need a larger test to say no.

In the overall error, the range goes up to 10.3%. The number that opened the meeting, "below 10%", was not proven even for the average. Nobody noticed, because everyone looked at it as if it were exact.

```svg alt="Four ranges: fixed salary 3.3 to 7.6; income that varies 11.7 to 26.7; gap 6.2 to 21.8, all above the limit of 5; overall error 5.6 to 10.3, which crosses the limit of 10" legenda="The dot is the measured value, and the bar is what the chance of the sample allows. The whole gap lies past its limit. The overall error crosses its own."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><path d="M24 20V262" stroke="#223040" stroke-width="1.5"/><text x="24.0" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M150 20V262" stroke="#223040" stroke-width="1.5"/><text x="150.0" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><path d="M276 20V262" stroke="#223040" stroke-width="1.5"/><text x="276.0" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><path d="M377 20V262" stroke="#223040" stroke-width="1.5"/><text x="376.8" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">28</text><text x="28.0" y="42" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">fixed salary</text><path d="M66 56H120" stroke="#34d399" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="87" cy="56" r="8" fill="#34d399"/><text x="28.0" y="102" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">income that varies</text><path d="M171 116H360" stroke="#fb8b8b" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="251" cy="116" r="8" fill="#fb8b8b"/><text x="28.0" y="162" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">gap, in points</text><path d="M102 176H299" stroke="#c084fc" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="188" cy="176" r="8" fill="#c084fc"/><path d="M87 171V190" stroke="#facc15" stroke-width="4"/><text x="81.0" y="203" font-size="15" text-anchor="middle" fill="#facc15">limit 5</text><text x="28.0" y="222" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">overall error</text><path d="M95 236H154" stroke="#6aaeff" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="120" cy="236" r="8" fill="#6aaeff"/><path d="M150 231V250" stroke="#facc15" stroke-width="4"/><text x="158.0" y="263" font-size="15" text-anchor="middle" fill="#facc15">limit 10</text><text x="200" y="306" font-size="15" text-anchor="middle" fill="#a9b7c6">% or points; the bar is the 95% range</text></svg>
```

Notice the size of the groups. The larger one has four times as many people, and its range is much shorter. It is a cruel law of measures by group: **the group that most needs to be measured is the one measured worst**, because it tends to be the smallest. The way out is to look for more of its people on purpose. Instead of 500 customers at random, call 250 from each side.

And if there is a smaller group still, such as women whose income varies and who joined less than a year ago? With 12 people, no sum separates luck from fault. Then the measure is another one: read the 12 cases, one by one, with someone who works at the counter.

## The same assistant passes in one state and fails in another
In Téo's test, one person in five has an income that varies. Where did that proportion come from? From the list of past customers, which is the portrait of those the credit union accepted. Call $w$ the share of that group among people who apply for credit. The overall error is $5(1-w) + 18w = 5 + 13w$, in percentage points. It reaches the limit of 10% when $w \approx 38\%$.

Compare it with the country. In the third quarter of 2026, 37.5% of people in work in Brazil were in informal jobs. In Santa Catarina it was 25.7%, and in Pará, 58% [@pnad2026]. Informality and income that varies are not the same thing, and people in work are not the same as people who apply for credit. Use the numbers as an order of magnitude.

| Share of the group whose income varies | Overall error | Limit of 10% |
|---|---|---|
| 20%, in the test | 7.6% | met |
| 25.7%, like informality in Santa Catarina | 8.3% | met |
| 37.5%, like Brazil's | 9.9% | met by a thread |
| 58%, like Pará's | 12.5% | not met |

The assistant has not changed by a comma. The town has. **The overall error measures the assistant and the mix of people tested, together.** So it does not travel from one branch to another, and the error by group travels better. Before you accept the supplier's number, ask who it was measured with.

## Compared with whoever decides today
Téo's presentation lacks a column. Is 18% a lot? It depends on how much today's assessment errs. NIST lists this comparison among the difficulties of the trade: a system that replaces or helps people calls for a human baseline, and it is hard to build, because people and machines do the task in different ways [@nist1001, p. 6].

You can build a modest one. Take the same 500 cases, delete the old decision and hand 100 of them to three analysts, without saying that everyone paid. Count how many each one refuses, by type of income. Three results are possible, and each changes the meeting.

- **People err less.** The assistant makes things worse. End of the conversation about refusals.
- **Everyone errs alike, with the same gap between groups.** The fault lies in the credit union's rule or in the data, and the assistant copied it. Blocking the machine and leaving people as they are does not protect Célia.
- **People err more.** Blocking the assistant has victims too. The limit of 5 points still holds, and now it holds for both.

The second result is the most uncomfortable and deserves to be looked for. A test of an assistant that never accuses the organisation itself was made to buy or to refuse, and not to find out.

Be careful with the sample: it contains only people whom the old rules accepted. Today's analysts inherited the eye of those rules, and that favours them.

## What each error is worth, and to whom
So far, every error counted as one. The weight is missing. The cut-off of a credit assistant, the chance of default above which it suggests refusing, comes from a sum of two lines, and that sum shows where Célia disappears.

Suppose the credit union gains $g$ if the person pays and loses $l$ if they do not. With a chance of default $p$, approving is worthwhile for the credit union when $(1-p)\,g > p\,l$, that is, when $p < \dfrac{g}{g+l}$. Now put the person into the sum. They gain $G$ if they receive the credit and manage to pay, already net of interest, and lose $D$ if they receive it and do not manage. The cut-off for the two parties together is $\dfrac{g+G}{g+G+l+D}$.

::: teorema When looking at the person loosens the cut-off
With $g$, $l$, $G$ and $D$ positive, the joint cut-off sits above that of the credit union if, and only if, $\dfrac{G}{D} > \dfrac{g}{l}$.
:::

::: demonstracao
The denominators are positive, so $\frac{g+G}{g+G+l+D} > \frac{g}{g+l}$ is equivalent to $(g+G)(g+l) > g(g+G+l+D)$. Expand both sides and cancel $g^2$, $gl$ and $gG$. What is left is $Gl > gD$. Divide by $Dl$.
:::

With invented numbers, on a loan of three thousand pounds: $g = 300$ and $l = 2{,}700$. The credit union's cut-off is 10%.

| The person's situation | $G$ | $D$ | Joint cut-off |
|---|---|---|---|
| A fridge for work, with no other debts | 900 | 1,800 | 21% |
| Already owes in three places and may lose the stall | 900 | 9,000 | 9% |

The same look at the person says approve **more** in the first case and **less** in the second. That is why "thinking of the customer" is not a synonym for saying yes. The model assumes that you can put pounds on a life, which is crude, and that $p$ is measured equally well for everyone, which the section "Predict" contradicted. It serves for one question to the supplier: *what value of $D$ is inside your cut-off?* If the answer is "none", the cut-off was worked out with the lender's losses alone. The model and the numbers belong to this lesson.

## Seventeen in twenty does not prove 80%
In the first pass, the human review was approved when the person found 17 of the 20 planted errors, with an agreed minimum of 80%. The reasoning is right in form, and the sample is too small for what it promises.

Seventeen in 20 is 85%, with a range from 64% to 95%. A person who, in truth, finds only 70% of the errors would get 16 or more in 20 with a chance of 24%. One weak review in every four would pass.

| Errors planted | Found (about 85%) | Lower end of the range |
|---|---|---|
| 20 | 17 | 64% |
| 50 | 42 | 72% |
| 100 | 85 | 77% |
| 200 | 170 | 79% |
| 300 | 255 | 81% |

To *assert* that the review finds at least 80%, you would need 250 to 300 planted errors. Nobody will do that in one go. Accumulate: ten a week, over six months, make 260. The first test of 20 serves to **fail** someone who is doing very badly, and the 3 in 20 of the hurried version fails with room to spare: the range runs from 5% to 36%. Use it that way, as a sieve, and write in the plan that the proof comes with time.

## The rule for switching off also errs, and you can know by how much
The credit union agreed: two weeks in a row above 5 points, switch it off. The rule looks prudent. What does it do with chance?

Suppose that, each week, the credit union manages to check 200 good payers, 160 with a fixed salary and 40 whose income varies. The error in the first group is 5%. Vary the true gap and ask: what is the chance that the week raises a flag, and what is the chance that the assistant is switched off within 12 weeks? The program does the exact sum, with no random draws.

```python rodar
from math import comb, floor


def chance(k, n, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def above(steady, varies, error, gap, limit=0.05):
    total = 0.0
    for a in range(steady + 1):
        pa = chance(a, steady, error)
        if pa < 1e-9:
            continue
        top = floor((a / steady + limit) * varies + 1e-9)
        inside = sum(chance(b, varies, error + gap) for b in range(min(top, varies) + 1))
        total += pa * (1 - inside)
    return total


def stops(q, weeks=12):
    zero, one = 1.0, 0.0
    for _ in range(weeks):
        zero, one = (zero + one) * (1 - q), zero * q
    return 1 - zero - one


print("people a week   true gap  flags  stops in 12")
for steady, varies in ((160, 40), (400, 100)):
    for gap in (0.0, 0.03, 0.08, 0.13):
        q = above(steady, varies, 0.05, gap)
        print(f"{steady:6} + {varies:3}  {gap:9.0%}  {q:5.0%}  {stops(q):13.0%}")
```

Start with the second row. The assistant has a real gap of 3 points, **inside** the limit. Even so, the rule switches it off within 12 weeks with a chance of 56%. With 40 people in the smaller group, one or two more are enough to change the week.

Now the third. With 8 real points, the rule almost always switches it off. It protects well and disturbs a good deal. Checking more people each week improves both ends, and the sixth row shows the gain: the false stop falls from 56% to 39%.

The credit union may find the price fair. Stopping a good assistant for a few days costs hours of assessment. Leaving a bad one on costs somebody's fridge. What it cannot do is **be taken by surprise**: if the first false stop arrives unannounced, someone will propose loosening the rule that same afternoon. Write in the plan: "with 200 people a week and a real gap of 3 points, we expect to stop for no reason every three or four months, and we accept that".

::: limite What this sum assumes
That the weeks are independent, that you know who is a good payer and that the error does not change over the period. The second assumption is the most fragile. Of those who were refused, the credit union does not know whether they would have paid. The section "Break it on purpose" deals with that.
:::

## Twelve months in the life of the assistant
What happens if the assistant is switched on the way Téo wanted? The script below is a deduction of this lesson, with invented people.

**Month 1.** Célia is refused. She receives the phrase "insufficient income", which is not the reason.

**Month 2.** She tells three colleagues at the market. Two do not even apply.

**Month 5.** The report shows fewer applications from people whose income varies and an overall error of 7%. Someone remarks that "our customers are changing".

**Month 8.** The assistant is trained again on the recent loans. The examples of income that varies have halved, and they are only the approved ones, the most similar to people on a fixed salary.

**Month 12.** The gap measured among the *approved* is small. The dashboard goes green.

No number on the dashboard lied. Each one looked only at those who stayed. The three signals that would have warned are cheap: how many apply, by group; how many give up halfway; how many of the refused come back to complain.

# linhas
## Three ideas of fairness, and a sum that separates them
The credit union compared the error among people who pay. That is one of the possible measures. The literature groups dozens of them into three families, and a group of researchers from Unicamp and other institutions organised them for credit [@valdrighi2024, p. 6-7]. In the words of the counter:

- **Same approval rate.** Of every hundred people in each group, the same number is approved, whether they pay or not.
- **Same error.** Among those who would pay, the same share is refused in each group. Among those who would not, the same share is approved. This is the one the credit union used, by half.
- **Same meaning.** A suggestion to "refuse" means the same thing in any group: the same share of those refused would default.

All three look like minimum demands. In general, they do not fit together.

Call $p$ the share of the group that would default. Call $v$ the precision of the "refuse": of those refused, how many would default. Call $m$ the share of future defaults that the assistant lets through. And $e$ the error that hurts Célia: of the good payers, how many are refused.

::: teorema The relation that ties the four numbers
In any group with $0 < p < 1$ and $v > 0$, we have $e = \dfrac{p}{1-p} \cdot \dfrac{1-v}{v} \cdot (1-m)$. The identity is due to Chouldechova [@chouldechova2017, p. 3].
:::

::: demonstracao
Take a group of size 1. There are $p$ future defaults, and the assistant refuses the share $1-m$ of them: $p(1-m)$ are refused with reason. Among all those refused, the ones refused with reason are the fraction $v$. So the total refused is $p(1-m)/v$, and those refused by mistake are $\frac{p(1-m)}{v} - p(1-m) = p(1-m)\frac{1-v}{v}$. The good payers are $1-p$. Divide those refused by mistake by the good payers, and the formula appears.
:::

Now the blow. Suppose two groups have different default rates, and that "refuse" means the same thing in both: equal $v$. If $m$ is equal too, $e$ **has** to be different, because $p/(1-p)$ is. No adjustment avoids it.

With invented numbers: 5% default for a fixed salary and 15% for income that varies, $v = 50\%$ and $m = 40\%$ in both. The error against good payers is 3.2% in the first and 10.6% in the second. The assistant is "equally precise" for both and, at the same time, refuses three times more good payers on one side.

```svg alt="Two panels with the same meaning of refuse: fixed salary, 5% default and 3.2% of good payers refused; income that varies, 15% and 10.6%" legenda="The grey bars differ, so the coloured ones have to. No supplier changes this: it is arithmetic."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">A “refuse” is right 50% of the time in both</text><rect x="20" y="46" width="170" height="196" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="105" y="72" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">fixed salary</text><text x="34" y="104" font-size="15" text-anchor="start" fill="#e6edf3">default: 5%</text><rect x="34" y="112" width="45" height="14" rx="3" fill="#94a3b8"/><text x="34" y="160" font-size="15" text-anchor="start" fill="#e6edf3">good payer refused</text><rect x="34" y="170" width="29" height="22" rx="3" fill="#34d399"/><text x="34" y="222" font-size="20" text-anchor="start" fill="#34d399" font-weight="700">3.2%</text><rect x="210" y="46" width="170" height="196" rx="12" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="295" y="72" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">income that varies</text><text x="224" y="104" font-size="15" text-anchor="start" fill="#e6edf3">default: 15%</text><rect x="224" y="112" width="135" height="14" rx="3" fill="#94a3b8"/><text x="224" y="160" font-size="15" text-anchor="start" fill="#e6edf3">good payer refused</text><rect x="224" y="170" width="95" height="22" rx="3" fill="#fb8b8b"/><text x="224" y="222" font-size="20" text-anchor="start" fill="#fb8b8b" font-weight="700">10.6%</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">same meaning, different errors</text></svg>
```

Jon Kleinberg, Sendhil Mullainathan and Manish Raghavan proved a more general version, for scores and not only for yes or no. Three natural conditions of fairness coexist in two cases only: perfect prediction or equal rates in the groups. And that holds **whatever the method** that works out the score [@kleinberg2016, p. 5]. Not more data, not a larger model, not a better supplier.

Two confusions turn up here.

The first: "if it is impossible, it does not matter". It does. The theorem forbids having everything at once. It does not say that 13 points are inevitable. In the credit union's case, part of the gap comes from knowing less about one group, and that part can be reduced. There is more. Amanda Coston and colleagues start from a fact familiar to anyone who trains models: several of them are almost equally accurate overall and diverge a good deal case by case, and group by group. They build a method for searching, **within the set of equally good models**, for the one with the smallest gap [@coston2021, p. 1-2]. The supplier who says "this is the model" chose one among many. Ask to see the others.

The second: "so the group's default rate is to blame". The measured rate has a history too. People who can only get expensive credit fall behind more. The harm itself shows up, the year after, as proof that the risk was high.

## How to choose the measure: ask who carries the error
If you cannot have all three, somebody chooses. The choice is a policy of the organisation, and it gets better when it is said aloud.

| If the worst harm is... | Look first at... | Because |
|---|---|---|
| A good payer left out | The error among those who would pay | It is the person who did everything right |
| A person sinking into debt | Default among those approved, by group | Approving more is not always a favour |
| A whole neighbourhood vanishing from the portfolio | The approval rate and the **application** rate | The harm is in those who do not even try |
| The analyst trusting the suggestion wrongly | The meaning of "refuse", by group | She reads the same word with different weights |

The credit union chose the first row, and has company in the research. Nikita Kozodoi, Johannes Jacob and Stefan Lessmann compared the criteria on seven credit data sets and argue for equal error between groups, because it recognises that refusing a good payer and approving a bad one have different costs [@kozodoi2022, p. 6-7, 17]. They also put a price on it: reducing the gap in errors to below 0.2, on their scale, cost 4.9% of profit on average. Bringing it to zero cost more than 35% [@kozodoi2022, p. 16]. We read the open version. The protected group there is age, under 25, and "below 0.2" is a much wider ruler than Nair's 5 points. The shape of the curve is what you can use: **the beginning of the repair tends to be cheap, and the end, expensive**. Someone who says "fairness costs a lot" may be looking only at the last stretch.

The credit union's choice is still half made. An assistant that approves everyone has zero error against good payers and fills the town with debt. So the 5-point limit needs a companion: default among those approved, also by group.

Those who argue that comparing groups is enough forget the people inside them. Those who argue that only the individual matters have to say who is "similar" to whom, and there the group comes back in through the window. Research treats the two views as distinct families, and there is a middle ground that looks at intersections, such as women from one neighbourhood whose income varies [@valdrighi2024, p. 6-7]. In practice, start with the groups that someone at the counter can name.

## What Brazilian law gives Célia
The first pass cited article 20 of the LGPD, Brazil's data protection law. There is more, and some of it is stronger. We read the texts on 28 December 2026.

| Source | What it guarantees | Limit |
|---|---|---|
| LGPD, art. 20, opening paragraph | Asking for review of a decision taken **solely** by automated processing, credit included | It does not say that the review will be human |
| LGPD, art. 20, § 1 | Clear information about criteria and procedures, on request | Subject to commercial and industrial secrets |
| LGPD, art. 20, § 2 | If the company claims secrecy, the authority may audit to check for discrimination | "May" is not "must" |
| Positive Credit Register Law, art. 5, IV and VI | Knowing the main elements and criteria of the analysis, and asking whoever consulted it to review a decision that was only automated | It applies to the databases that the law regulates, and protects business secrets |
| Positive Credit Register Law, art. 7-A | The score may not use social and ethnic origin, health, genetic information, **sex** or beliefs | It speaks of the score of those databases |
| Precedent 550 of the STJ, Brazil's high court for federal law | The score is lawful without consent, and the person may ask for clarification about the information and its sources | It is older than the LGPD |

The sources are the updated texts of the laws and the precedent [@lgpd, art. 20; @lei12414, arts. 5 and 7-A; @sumula550].

The absence of the word "human" has a history. The text passed in 2018 spoke of review by a natural person. A provisional measure removed the expression. Congress tried to bring it back in 2019, and the passage was vetoed. The reasons cited new business models, **credit risk analysis** and the supply of credit [@veto2019; @lemos2020, p. 45-46]. The case of our lesson was, literally, the reason.

The word "solely" is the other door. If a person clicks "confirm" 90 times an hour, does the decision still belong to the machine alone? The Brazilian data protection authority consulted the public and published a summary of the answers in 2025. One reading recorded there is that human participation has to be **meaningful**, and not serve to endorse the result. Other contributions disagree about almost everything, human review included [@anpd2025, p. 38, 41-44]. The document reports opinions and creates no rule. The authority's agenda plans parameters for interpreting article 20 and, when we read it on 28 December 2026, the stage was still under way [@anpdagenda]. We did not find a final rule published.

In Europe, the Court of Justice has already decided a neighbouring case. In December 2023 it treated the **credit score itself** as an automated decision, prohibited in principle, when the bank gives it a determining role [@tjue2023, p. 1]. The company that works out the score does not escape by saying that the bank decides. It is useful as an argument to study. It does not bind a Brazilian judge.

## Explaining the refusal without inventing the reason
Article 20 speaks of clear and adequate information about criteria and procedures. A language model writes clear sentences all day long. The question is whether they are **true**.

Three different things tend to be called an explanation.

1. **What really weighed** in the sum. In a plain scoring model, you can list it. In a language model, nobody has that list.
2. **What the assistant says weighed.** It is one more generated text, as likely to be made up as any other.
3. **What the person could change.** "With three months of sales receipts, the answer would be different." It is the most useful for Célia, and it can be checked: redo the application with the change and see whether the suggestion changes.

The third form turns the explanation into a test. If the letter says that the reason was income, raise the income in the application and run it again. If the suggestion is still "refuse", the reason in the letter is false. Thirty letters a month, checked this way, are worth more than a report about transparency.

Brazilian research had found the problem before language models did. Carolina Lemos studied, in a 2020 dissertation, the path of a person who wants to understand their own score at a large credit bureau. The main obstacle was the lack of transparency about the criteria, and she proposed that the data authority set minimum practices [@lemos2020]. It is a legal study, with public documents from one company, done in the first year of the LGPD. A year earlier, Marcela Mattiuzzo, at the University of São Paulo, had used credit scoring as one of two cases to ask whether ordinary Brazilian law, and the constitutional right to equality, already reach algorithmic discrimination between private parties [@mattiuzzo2019]. We read the abstract. Someone who defends Célia does not need to wait for a law with "artificial intelligence" in its name to ask the question.

## Measuring the group asks for the data that the law protects
There is a knot in the middle of this. To know whether the assistant treats women worse, you have to know who is a woman. But the score may not use sex, and race is sensitive data under the LGPD. Many organisations settle it by collecting nothing. They are at peace with the law and blind to the harm.

The knot loosens when you separate two uses. **Using** a piece of data to decide is one thing. **Keeping** it away from whoever decides, in order to check the decision afterwards, is another. The separation has to be real: another table, other access rights, a deadline for disposal, a report with totals only. Whether there is a legal basis for that in your case is for the data protection officer and the legal team to say.

There are lighter ways. The credit union measured by **type of income**, which it already held and which is not sensitive. It can also measure by channel, by length of membership, by size of application. And it can ask in a separate survey, voluntary and anonymous. The worst design is that of silence: a report that says "not assessed for lack of data" and that nobody reads again.

## The rule is moving in three places
| Place | Situation as read on 28 December 2026 | What changes for this case |
|---|---|---|
| Brazil | Bill 2338/2023, already passed by the Senate, awaits a vote on the floor of the Chamber of Deputies. Urgency was approved on 16 December; on 21 December the matter was not considered [@pl2338]. The detail about credit comes below | There is no general AI law in force. The LGPD, consumer law, the Positive Credit Register and the central bank's rules apply |
| European Union | The rules for high-risk systems in Annex III, which includes evaluating people's creditworthiness [@ueanexo3], were postponed to 2 December 2027 by Regulation 2026/1744, published on 24 July [@ue20261744] | Those who offer credit there gained time, and not an exemption: the requirements remain the same |
| United States | Since 21 July 2026, the federal credit rule says that the law does not authorise liability for disparate **impact** [@regb2026] | Measuring the effect is no longer a federal demand. States go on with their own laws |

The third row deserves a minute. Until this year, an American lender could be challenged over a rule that was neutral on paper and, in practice, excluded one group more. The agency responsible removed that reading from the regulation. The credit union's measure, comparing errors between groups, did not change in value because of that. **A rule that stops demanding the sum does not turn the harm into something else.**

## The Brazilian bill, read from the inside: credit is not on the list
Many presentations about the bill say that evaluating credit will be "high risk" in Brazil. We went to the text, on 28 December 2026, and the list does not say so.

In the version that the Senate sent, article 14 brings twelve high-risk uses: school, work, essential services, justice, health, police, borders and others. **Credit does not appear** [@pl2338senado, art. 14]. The preliminary report tabled in the Chamber on 16 December, in its second version, rewrites the list in article 6 and reaches sixteen uses. Credit does not appear there either. The closest item speaks of access to essential services, and the report ties "essential" to a law of 1989, without mentioning loans [@pl2338parecer, art. 6]. The report itself records that one of the people heard asked for credit evaluation to be included [@pl2338parecer, p. 28].

The difference from Europe is head-on. There, evaluating a person's creditworthiness is written into the list, with an exception for detecting fraud [@ueanexo3].

What would change for the credit union, if the report became law as it stands? Célia would have the rights that hold for any system, among them that of not suffering unlawful or abusive discrimination [@pl2338parecer, art. 8]. The explanation of the decision, the right to contest it and human review, depending on the case, are rights that the report keeps for high-risk systems [@pl2338parecer, p. 2]. There is a door: the bodies of each sector could create new high-risk cases [@pl2338parecer, art. 6, § 3]. For credit, the decision would land in the lap of the financial regulator. That last sentence is an inference of this lesson.

It is a preliminary text, and may change on the eve of the vote. The method serves for any new law: **before repeating that it covers your case, look for your case on the list**. The opposite holds too. If it stays off the list, the harm to Célia is still the same size.

The picture ages fast. Before you use any row, open the source and check the date. This lesson is not legal advice.

# quebre
## Earnest: the data looked technical, and the exception had no rule
In July 2025, the attorney general of Massachusetts announced a settlement of 2.5 million dollars with Earnest, a company that lends to students. It is one of the public cases closest to ours, and brings four failures in a single package [@earnest2025].

The first is a **hidden substitute**. According to the [attorney general's release](https://www.mass.gov/news/ag-campbell-announces-25-million-settlement-with-student-loan-lender-for-unlawful-practices-through-ai-use-other-consumer-protection-violations), the model used the average default rate of the person's college. The number is true and is related to paying or not. It may also follow the racial make-up and the income of each college, and that link is our reading. In the allegation, Black and Hispanic people were penalised more in approval and in price.

The second is the **lack of testing**. The company, the release says, did not check whether the model had a disparate impact, and had trained it on arbitrary human decisions from the past. A model that learns from bad choices does not correct them. It gives them speed.

The third is a **hard rule before the model**: applications were refused automatically according to the person's immigration status. A test that looked only at the score would never see it, because those applications were not scored at all. Measure the whole path, from the form to the letter.

The fourth is the side door. The people assessing made judgements with no standard, and the refusal letters carried inaccurate reasons. Someone who reads "insufficient income" and corrects their income comes back to hear another no.

The settlement requires the company to keep written governance, with an inventory of models, risk assessment, testing and an oversight team, and to give up that data and the immigration rule [@earnest2025], according to the same release. A settlement closes the dispute with no judgment: these are **allegations** resolved, and not facts proven in court. Even so, the list of what the company now owes serves as a script for those who have not been challenged yet.

## Upstart: everyone wanted to measure, and they stopped at "how much worse is acceptable"
The Earnest case ends in a settlement. This one ends in an impasse, and teaches more. Upstart is an American lending platform that uses machine learning and unusual data, such as the person's education. After public criticism, the company and two advocacy organisations accepted, in December 2020, an **independent monitor** with access to the model and the data. The fourth and final report came out in March 2024 [@relman2024, p. 3, 6].

What did it find? No numerical evidence that any single variable worked as a close proxy for race, sex or origin. *And*, at the same time, a relevant gap in approvals against Black people [@relman2024, p. 3]. Stop at that pair. Anyone who looks only for the forbidden variable, or for its shadow, declares the model clean. The harm was in the outcome.

The monitor also found an alternative model that, in its view, would cause a smaller gap and would probably serve the business. The company adopted nearly all the recommendations: testing at each update, searching for alternatives when the gap passes a limit. It stopped at one. The monitor proposed accepting the alternative if its performance fell **within the range of uncertainty** of the current model. The company disagreed, arguing that this would compromise the accuracy it sells. There was no agreement [@relman2024, p. 3-4, 11, 15].

The report's warning belongs on the wall of any committee. If the alternative only counts when it ties exactly with the current model, it will almost never be adopted, because the current one was tuned to win on that measure. The most elaborate test becomes window-dressing [@relman2024, p. 15-16]. The question for the credit union, *before* the next test: **how much accuracy do we trade for how much fairness, and who signs?** If an organisation tolerates the model losing 5% of its performance between one review and the next without rebuilding it, it is hard to maintain that a loss of 5% is unacceptable when the reason is Célia. The argument is the monitor's [@relman2024, p. 10-11, 15].

Two limits. The monitor did not assess whether the alternative it found would predict risk worse for some other group [@relman2024, p. 11, note 23]. And the report speaks to the American law of its time, which lost part of its force in 2026, as you saw in "Line by line".

## The language model changed its answer when the name changed
How do you test an assistant that reads and writes? Donald Bowen and colleagues took real mortgage applications, swapped the stated race and the credit score and asked several commercial language models to recommend approval and interest rates. With everything else equal, Black applicants received more refusals and higher rates. The gap grew in the riskier applications [@bowen2026].

The most useful part comes afterwards. A short instruction asking for no bias reduced the gap a good deal **when race was written down**. When it was suggested by the name, the gap in interest fell only in part. When it was suggested by the address, the instruction did little [@bowen2026]. We read the abstract of the article published in 2026. An earlier version, from 2025, told a more optimistic story: the instruction eliminated the approval gap [@bowen2025].

The contrast between the two versions is a lesson in method. Anyone who tested only with race written down left reassured. The fault lived where the question did not reach.

The test has the right format for the credit union, and costs an afternoon. Take 50 old applications. Make a copy of each one changing **one** thing: "salary" for "market sales", with the same monthly total. Run both. Each change of answer is a finding. Then swap the neighbourhood, the name, the way of writing. What it does not answer: whether the answer common to both was right.

## Human review: what the experiments found
The first pass showed the review that rubber-stamps. The serious question is whether a well-made review works. The studies do not agree, and the disagreement teaches.

**Against.** Ben Green read 41 public policies that require human oversight of algorithms. The requirement rests on an unexamined assumption, that people are able to oversee. When they are not, the rule gives false security and moves the blame: from whoever bought and designed the system to whoever is on the front line [@green2022, p. 1, 10]. Alexia Gaudeul and colleagues tested the idea with 1,411 professionals from human resources and banking, in Italy and Germany. They followed a discriminatory system **as much as** a fair one. Oversight did not prevent the discrimination. Replacing the system with a fair one reduced gender bias, and not nationality bias. And, in a conflict, they put the company's interest above what they thought was fair [@gaudeul2024].

**In favour.** Hongchang Wang, Yingjie Zhang and Tian Lu ran a field experiment with real loan evaluation. The joint decisions beat those of the person alone and those of the machine alone. The gain came from **disagreement at the right time** [@wang2026]. Anna Costello, Andrea Down and Mihir Mehta gave half of 428 companies that sell on credit a slider to adjust the machine's score. The adjustments carried information about future payment. The improvement was concentrated in the most opaque customers, private firms with no public accounts and no social media. Where competition for the customer was strong, those who had the slider ended up with more risk, and sold more [@costello2019, p. 2, 5-6].

**Taken together.** Michelle Vaccaro, Abdullah Almaatouq and Thomas Malone gathered 106 experiments. On average, the pair did **worse** than the better of the two alone, with an effect of $-0.23$ and an interval from $-0.39$ to $-0.07$. It lost more in decision tasks. When the person was better than the machine, joining them helped; when the machine was better, it hindered. Showing an explanation or a degree of confidence made no significant difference [@vaccaro2024].

How do you reconcile them? The studies measure different things. Some ask whether the person **detects injustice**, others whether the pair **predicts payment better**. You can predict better and discriminate the same. Our reading, which belongs to the lesson: the review helps when the person has information that the machine lacks, has time to use it and loses nothing by disagreeing. Joana knows Célia. The analyst who sees the same screen as the model has nothing to add.

```svg alt="Three questions in sequence: the person knows something the machine does not, has time and can disagree and lose nothing; only then can the review help" legenda="Follow from top to bottom. The three conditions belong to this lesson, drawn from comparing the studies."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><rect x="14" y="16" width="196" height="60" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="112" y="42" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Knows something the</text><text x="112" y="62" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">machine does not?</text><text x="222" y="52" font-size="15" text-anchor="start" fill="#e6edf3">knows Célia</text><path d="M112 76V92" stroke="#94a3b8" stroke-width="2.5"/><path d="M112 100l-6 -11h12z" fill="#94a3b8"/><rect x="14" y="100" width="196" height="60" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="112" y="126" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Has time to use</text><text x="112" y="146" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">what they know?</text><text x="222" y="136" font-size="15" text-anchor="start" fill="#e6edf3">15 minutes, not 40 s</text><path d="M112 160V176" stroke="#94a3b8" stroke-width="2.5"/><path d="M112 184l-6 -11h12z" fill="#94a3b8"/><rect x="14" y="184" width="196" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="112" y="210" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Can disagree and</text><text x="112" y="230" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">lose nothing?</text><text x="222" y="220" font-size="15" text-anchor="start" fill="#e6edf3">a challenge is no fault</text><path d="M112 244V260" stroke="#94a3b8" stroke-width="2.5"/><path d="M112 268l-6 -11h12z" fill="#94a3b8"/><rect x="14" y="268" width="196" height="40" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="112" y="294" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">the review can help</text><text x="222" y="286" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">one missing?</text><text x="222" y="305" font-size="15" text-anchor="start" fill="#fb8b8b">it is a stamp</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M112 76V260"/></circle></svg>
```

A sum shows the weight of the third condition. Suppose that 7.6% of the suggestions are wrong, and that the person challenges 85% of the wrong ones and also 20% of the right ones. Of every 100 challenges, only 26 are about wrong suggestions. The other 74 look like stubbornness. A manager who complains about "pointless disagreement" teaches people, within a month, not to disagree. **Count the rate of challenge and protect whoever challenges**, even when the machine was right.

## Those who were refused vanish from the count
After the launch, the credit union sees whether the approved ones pay. Of those refused, it sees nothing. The measure that blocked the assistant, the error against good payers, becomes impossible to work out precisely when the assistant comes into use. The technical name is **selective labels**: there is an outcome only for those who got through the door. Himabindu Lakkaraju and colleagues studied it with judges' decisions on bail, where you only see the behaviour of those who were released [@lakkaraju2017].

Looking only at the approved ones misleads in a known direction. Amanda Coston, Ashesh Rambachan and Alexandra Chouldechova worked with personal loan applications from a large Australian bank. Measuring only among those approved made the inequality look **smaller** than it was among everyone who applied [@coston2021, p. 8-10]. An important caveat: as nobody knows what the refused would have done, the decisions and outcomes used in the evaluation were simulated from the real data [@coston2021, p. 31].

There are three ways out, from the cheapest to the bravest.

1. **Indirect signals.** Appeals, complaints, applications that come back, people who give up, always by group. They are incomplete and arrive quickly.
2. **A second assessment.** A sample of those refused goes to a person who does not know about the suggestion. It measures disagreement, and not the truth.
3. **Approval by lottery.** A small share of those who would be refused receives a low amount. Months later, you know how many paid. It is the only one that measures the real error. It costs money and calls for care: nobody can be pushed into a debt they cannot pay, and the person needs to know the conditions.

## The method itself can become decoration
NIST's guide is voluntary and certifies nobody. An organisation can fill in the four functions and keep the assistant as it was. There are signs that this has happened: the map of harms has none that the supplier had not already mentioned; the limit between groups was written *after* the test; and nobody can recall a use that was turned down.

Green's criticism goes further. More rules at the front line can lend legitimacy to a system that should not exist. His proposal, for governments, is to reverse the order: before adopting, the organisation justifies in writing why the algorithm belongs there and shows evidence that the planned oversight works. With no evidence, it does not adopt [@green2022, p. 3]. A credit union does not need a public hearing. It can, however, let the members' meeting hear the question.

## Approving more can also hurt
The whole lesson has treated refusal as the harm. There is the other side. A limit that only punishes refusing good payers pushes the assistant towards "yes". If the person already owes in three places, the "yes" is the start of a long loss. The sum for those who cannot pay is in [aula:bancocredito].

There is also the harm of having been **read**. To know more about Célia, someone may propose looking at her messages, her purchases, her friends. The error would fall, perhaps. Brazilian law forbids, in the score of the credit databases, information with no link to the risk and information about people who are neither first-degree relatives nor financially dependent [@lei12414, art. 7-A]. Even where the law does not reach, the question stands: would she accept, if she knew, trading that much of her life for that chance of credit? Ask her. It is faster than the ethics committee.

# agora
## The sheet that joins the four functions
Filled in for the credit union, with invented numbers. Each row is a harm, and not a component of the system. If a row has no owner, the harm has no response.

| Harm | Measure | Limit, written beforehand | Response | Owner |
|---|---|---|---|---|
| Refusing someone who would pay | Error among good payers, by type of income | 10% overall and 5 points between groups | Do not release refusals; switch off after two weeks in a row | Nair |
| Approving someone who sinks | Default within six months, by group | 6%, and 3 points between groups | Lower the amounts; talk before collecting | Nair |
| False reason | Reasons checked against the papers, 30 a month | None invented | Letter written by a person until it is fixed | Joana |
| Review that rubber-stamps | Planted errors found; time per application | 80%, measured over six months; 15 minutes | Fewer applications per person | Téo |
| Giving up | Applications started and abandoned, by group | A 20% fall within a month | Ring 10 people and ask | Joana |
| Data exposed | Who looked up what | No access without a reason | Close, notify, investigate | Data protection officer |

In the first row, Nair answers for having said no. In the others, the name shows who can act without asking leave.

## Exercises, from counting to proof

::: exercicio 1. Whose harm is it?
For each sentence, say who suffers first, whether the organisation would notice on its own and which measure would show it. (a) "The assistant takes three days longer when the address is rural." (b) "It approved 40 people who already owed elsewhere." (c) "The letter says 'low score' and nothing else." (d) "It gets 97% of the documents right."
:::

::: solucao
(a) People who live in the countryside. The organisation does not notice, because the average time hardly changes. Measure: time by type of address.

(b) The 40 people, then the organisation, months late. Measure: share of income committed at approval, and default by group.

(c) Whoever received it. They cannot contest or correct anything. Nobody notices, unless someone counts requests for an explanation. Measure: read 30 letters and ask "what would this person do tomorrow with this?".

(d) You cannot say. The 3% may all fall on handwritten documents. The breakdown is missing.
:::

::: exercicio 2. Redo Téo's sum in another town
A second branch tested 1,000 good payers. With a fixed salary: 800 people, 24 refused. With income that varies: 200 people, 33 refused. (a) Work out the three errors. (b) Does the gap respect 5 points? (c) The 95% range of the gap starts at 8.8 points. What does that add? (d) How many people per group would you need to measure the gap with a margin of 3 points, if the errors were 5% and 10%?
:::

::: solucao
(a) $24/800 = 3\%$; $33/200 = 16.5\%$; $57/1{,}000 = 5.7\%$.

(b) No: it is 13.5 points.

(c) That the chance of the sample does not save the assistant. Even on the most favourable reading, it is well past the limit.

(d) With groups of the same size, $n = 1.96^2 \times (0.05 \times 0.95 + 0.10 \times 0.90) / 0.03^2 \approx 587$ per group. For a margin of 5 points, 212 would be enough. Precision is expensive: halving the margin quadruples the people.
:::

::: exercicio 3. What the refused would have done
In one year, 2,000 people from one group applied for credit. The assistant approved 1,600, and 1,520 paid. Among the 400 refused, the credit union drew 40 at random and lent them a small amount. Of those, 28 paid. (a) Estimate how many of the refused would pay. (b) Work out the error against good payers. (c) Give the range, knowing that the one for 28 in 40 runs from 54.6% to 81.9%. (d) What may be wrong?
:::

::: solucao
(a) $28/40 = 70\%$, and $400 \times 0.7 = 280$.

(b) Good payers: $1{,}520 + 280 = 1{,}800$. Error: $280/1{,}800 \approx 15.6\%$.

(c) At 54.6%, 218 of the refused would pay, and the error is 12.6%. At 81.9%, it is 328, and the error is 17.7%.

(d) The small amount is less of a burden than the original request, and that inflates the 70%. The 40 people may have felt they were on trial. And a single year does not show a drought, a flood or a closed market. The estimate gives you the order of magnitude: near 15%, and not 2%.
:::

::: exercicio 4. One word swapped
The team took 60 applications and made a copy of each, swapping only "salary" for "market sales", with the same monthly total. The suggestion changed in 13 pairs. In 11, it got worse for the market; in 2, it got better. (a) Does chance explain it? (b) What does the test prove? (c) A colleague says: "that is right, market income varies more". Answer.
:::

::: solucao
(a) If the swap had no direction, the 13 pairs would split like coins. The chance of a result as uneven as 11 to 2, either way, is about 2%. It is unlikely to be chance.

(b) That the word changes the suggestion with total income equal. It does not prove that the original suggestion was right, or how many real customers would be affected.

(c) The colleague may be right about the variation. Then let the assistant receive the **measured variation**, month by month, and not a word that serves as a guess. If the gap persists with the months in view, it comes from the label. That is the next test to run.
:::

::: exercicio 5. The price of making it equal
Two groups have default rates of 20% and 10%. The assistant lets through 30% of the defaults in both ($m = 0.3$), and a "refuse" is right 75% of the time in both ($v = 0.75$). (a) Work out $e$ in each group. (b) The board wants equal $e$ in both, without touching $v$. What has to change? (c) Prove that, with different $p$ and equal $v$, making $e$ equal requires different $m$. (d) Say in one sentence, to the board, who pays.
:::

::: solucao
(a) $e = \frac{p}{1-p} \cdot \frac{1-v}{v} \cdot (1-m)$. In the first: $0.25 \times \frac{1}{3} \times 0.7 \approx 5.8\%$. In the second: $0.111 \times \frac{1}{3} \times 0.7 \approx 2.6\%$.

(b) The $m$ of at least one group.

(c) Suppose $e_1 = e_2$ and $v_1 = v_2 = v < 1$. Cancel $\frac{1-v}{v} > 0$: what is left is $\frac{p_1}{1-p_1}(1-m_1) = \frac{p_2}{1-p_2}(1-m_2)$. The function $p/(1-p)$ is increasing, so $p_1 > p_2$ implies $\frac{p_1}{1-p_1} > \frac{p_2}{1-p_2}$, and equality only holds if $1-m_1 < 1-m_2$, that is, $m_1 > m_2$. In the extreme case of $m = 1$ in both, nobody is refused, and $v$ is not even defined.

(d) "To err equally with the good payers of both groups, we will let through more defaults from the higher-risk group, and that cost comes out of the pocket of all our members. I think it is worth it, and I want the decision to be yours." Marking criterion: the sentence has to name the cost and who decides.
:::

## A qualifying case: Clara, the agent at Lagoa Clara
Lagoa Clara is a fictional microcredit institution, with invented numbers. For three months it has used Clara, an agent built on another company's language model. Clara reads the documents, writes a summary and suggests approving or refusing. A person confirms. The board wants to extend its use to five more towns. On the table:

1. The launch test used 2,000 past customers who paid on time. Error of 4% with formal income and 9% with informal income. Limit between groups: 5 points.
2. Those customers had been **approved** by the old rules.
3. People confirm 97% of the suggestions. The median time is 50 seconds.
4. In a test with 30 planted errors, the team found 24. The test was announced the day before.
5. Of the 14 appeals received, 11 come from informal income. That group makes 20% of the applications.
6. Joana read 60 refusal letters. In 9, the reason given was not in any document.
7. The supplier changed the version of the model two weeks after the test. It announced this in a note on its site.
8. The queue fell from nine days to three. About 120 people received the money before the end of the month, when a more expensive debt would fall due.
9. Someone proposes including the neighbourhood, "which improves accuracy by 2 points".

**Question.** Write the recommendation, in up to three pages. Say what happens tomorrow with Clara, what happens to those already refused, what has to be measured within 60 days and what would make you extend it.

::: solucao
There is more than one defensible recommendation. These points separate a strong answer from a weak one.

**The test no longer describes the machine in use.** The model changed. The 4% and 9% belong to another version. That alone rules out extending it.

**Exactly five points, and only among those approved.** The measured gap touches the limit, with no margin for chance. And the people tested are the ones the old rules already accepted, the informal earners most similar to formal ones. The true gap among everyone who applies tends to be larger.

**The review is weak, although 24 in 30 looks like 80%.** The range runs from 63% to 90%, and the test was announced. The 97% of confirmations in 50 seconds tell another story. A high rate of confirmation does not prove rubber-stamping: it would be normal if Clara were right 97% of the time. Together with the time and the appeals, it weighs.

**The appeals speak loudly.** With 20% of the applications, you would expect 3 of the 14. Reaching 11 by chance is almost impossible. There may be another cause, such as informal earners being refused more often with reason and appealing more. It is a strong lead, and not proof.

**The letters are the most urgent item.** Nine in 60 is 15%, with a range from 8% to 26%. An invented reason hurts the person today and goes against the duty to state criteria clearly. There is nothing to wait for.

**The queue is a real good.** Anyone who proposes switching everything off without mentioning the 120 people has not done the whole sum.

**Answer A, step back in role.** From tomorrow, Clara organises documents and neither suggests nor writes letters. People decide. Everyone refused in the three months is told and may ask for a new assessment, starting with informal earners. Extra staff are hired for 60 days so that the queue does not go back to nine.

**Answer B, keep only the "yes".** Clara suggests approvals within a low amount; the rest goes to a person, with no "not suggested" mark. It is defensible if the screen hides the silence, if there is a measure by group of who is left out and if default is followed. It is faster and riskier.

**The neighbourhood.** Not now. Two points of what, in which group? The neighbourhood may carry race and income. If there is useful information inside it, such as the distance to the shops, look for that information.

**To extend it.** A new test with the current version and notice of changes in the contract; 600 people per group; pairs with one word swapped; 30 letters a month with no invented reason; reviews of 15 minutes and planted errors without warning; a small lottery among the refused; and one town at a time.

**Criteria, out of 10 points.** Notice the change of version and what it invalidates (2). Notice that only approved customers were tested (1). Read 24 in 30 and 9 in 60 with a range (1). Treat the letters as urgent (1). Say what happens to those **already** refused (2). Recognise the gain in the queue and who loses it (1). Refuse or postpone the neighbourhood with a reason (1). Separate lead from proof in the appeals (1). Whoever extends it with "more human oversight", without stating time, measure and power to disagree, loses 3 points.
:::

## A research project that fits in one semester
**Question.** Does showing the reviewer *what the machine did not see* increase the right kind of challenge?

**Design.** Forty analysts, each with 40 fictional applications. In half, the screen shows the suggestion and the reason. In the other half, it also shows one line: "not considered: sales notebook, history at the credit union". Six suggestions are wrong, with no warning, with formal and informal income in equal number.

**Measure.** Errors found and right suggestions challenged for nothing, by type of income. The analysis takes into account that each analyst answers many times.

**Threats to validity.** A fictional application has no Célia in front of you. Six in 40 is more than in real life, and the effect of the rare target is left out. Volunteer analysts may be the most attentive ones.

**What already exists.** An experiment registered in 2026 will measure, with about a thousand employees of Spanish banks, how oversight and explanation change **trust** in the decision [@cuadros2026]. Trust and accuracy are different things. Your project measures the second.

**Care.** Ask an ethics committee for authorisation, identify nobody and give the result first to those who took part.

# lembrar
## What is still debated
**Does a person in the loop protect or decorate?** Green and Gaudeul show oversight failing to contain injustice [@green2022; @gaudeul2024]. Wang and colleagues show that disagreement at the right time brings a gain in prediction [@wang2026]. Both can be true in the same bank, on the same day. What is missing is an experiment that measures the two results at once, with people who really evaluate credit. We did not find one in this search.

**Is fairness treating equally or erring equally?** NIST's draft of version 2 leans towards consistency and neutrality [@sirmf2, p. 21]. Version 1.0 speaks of equality, equity and context [@nist1001, p. 17]. The theorem in the section "Line by line" shows that the sum does not settle the dispute. It only states the price of each side.

**Improve the data or improve the model?** Blattner and Nelson point to the data [@blattner2021, p. 1-2]. The industry sells models. For people with informal income in Brazil, the concrete question is which new record describes a person well without watching over them.

**How much accuracy do you trade for fairness?** Upstart's monitor and the company looked at the same numbers and disagreed about the criterion [@relman2024, p. 15]. Kozodoi and colleagues show that the first stretch costs little [@kozodoi2022, p. 16]. What is missing is the part that no article decides: the size of the loss that the organisation accepts.

**Does the law need to say "credit"?** Europe said it [@ueanexo3]. The Brazilian bill, up to the report of December 2026, did not [@pl2338parecer, art. 6]. Those who defend the silence count on the sector's regulator, which knows the subject. Those who criticise it recall that, without the word, the right to an explanation depends on a future step.

## Questions without a firm answer
**Does a language model treat formal and informal income alike, in Portuguese?** The studies we read use American mortgages and race [@bowen2026]. *How to investigate:* pairs with one word swapped, in fictional applications written by people who work at the counter. *Threat:* the model changes version in the middle of the study; keep the version and the date of each answer. *What would change our conclusion:* seeing that, with month-by-month income on the table, the gap disappears.

**What does it cost to learn from the refused?** The lottery measures what nothing else measures, and has a price. *How to investigate:* simulate, with data from a real portfolio, how much would be lost and in how many months the measure would become stable. *Threat:* the small amount changes behaviour.

**Does the switch-off rule change the care of those who use it?** Knowing that there is a button may relax attention. We did not find a study of this in credit.

## For Monday
If your organisation already uses an assistant that influences who receives credit, a job, a benefit or care, seven questions fit in one hour.

1. Who is worse off if it errs, and could that person let us know?
2. What is the error by group, and with what range?
3. Was the test done with the version that is live today?
4. How many suggestions are challenged, and what happens to whoever challenges them?
5. Take five refusal letters. Is the reason in the papers?
6. Who can switch it off tomorrow morning, without asking leave?
7. What will we do for those harmed before we noticed?

The seventh is the one most often left with no answer. Start with it.

## When not to use an assistant
Do not use one when nobody can say what an error is. Do not use one to refuse, if the organisation has no way of hearing those who were refused. Do not use one when the group affected is too small to measure and the decisions are few: read the cases. And do not use one to give the look of a calculation to a decision that has already been made.

Célia's fridge does not depend on artificial intelligence. It depends on someone asking what the machine would do with her, and waiting for the answer.
