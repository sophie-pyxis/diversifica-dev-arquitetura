# ideia
## The old name was an insult, and changing it became part of the idea
In Toyota's factories, the first devices of this kind were called *baka-yoke*, "fool-proof". Later it was recognised that the word insulted the people who did the work, and it became *poka-yoke*, mistake-proof. Gabriel Vidor and Tarcísio Saurin, at the Federal University of Rio Grande do Sul, tell this story at the start of their review of the subject [@vidor2011, p. 345].

The change of name is also a change of theory. "Fool-proof" assumes two kinds of people, those who make mistakes and those who do not. "Mistake-proof" assumes only one kind. When Fábio asked who had typed the 48 boxes, he was in the first theory. Ione moved to the second when she asked at what point it was already possible to know.

The idea is older than the name. John Grout, who wrote the United States government's handbook on the subject for healthcare, points to a case from 1853: Elisha Otis went up in a lift in front of an audience, had the cable cut, and an automatic brake held him [@grout2007, p. 3]. What the Japanese did in the 1960s was give a method to scattered common sense.

## Error, defect and harm are three moments
Half the confusion disappears once you separate three words that ordinary talk uses as synonyms.

::: definicao Error, defect and harm, in this lesson
An **error** is the action or decision that turns out different from what it should have been. A **defect** is the wrong result it leaves behind. **Harm** is what somebody suffers because of the defect. A control can act before the error, between the error and the defect, or between the defect and the harm.
:::

In the case of South School, the error was writing 48 while thinking of cartons. The defect was an order for 48 boxes. The harm was the full fridge and the wasted milk. The new form does not stop Teresinha from typing 48. It stops the error from becoming a defect.

The distinction carries weight. Vidor and Saurin examined 19 published definitions of poka-yoke and noticed that most speak of preventing defects or detecting errors without separating one from the other. They propose the split: a device that detects the **error** is preventive, because the defect does not exist yet; one that detects the **defect** is reactive [@vidor2011, p. 351]. When somebody sells you a "poka-yoke", the first question is which of the two.

## Why looking for somebody to blame seems to work
Fábio's first question did not come from malice. Nelson Repenning and John Sterman remind us that psychology has a name for this reflex, the fundamental attribution error: seeing the cause of a problem in the character of whoever was there, and not in the system that person was in [@repenning2001, p. 76]. The most visible cause of a wrong order is the hand that typed it. The form was not in the room to be questioned.

The reflex feeds itself. After the telling-off, the rare mistake takes a while to return, because it is rare. Whoever did the telling-off sees the silence and concludes that it worked. Six months later another person orders 48 boxes, and the conclusion becomes that this one is careless too. At no point does the information "the form does not say that it means boxes" reach whoever could change it.

There is a further cost, which appears in no report. People who can be punished for reporting a mistake report fewer. The organisation loses its warnings exactly where the process is worst, and the subject continues in [aula:segpsico].

Changing the question does not excuse anyone from answering for what they do. Somebody who switches off a protection to earn a bonus took a decision, and decisions are discussed with the person. The practical criterion is to imagine another competent worker in the same place, with the same screen and the same hurry. If she too could have ordered 48 boxes, the problem belongs to the place.

## Three inspections, three distances from the source
Shigeo Shingo, the engineer who organised the method, classified inspections by what they manage to avoid. The version below follows Vidor and Saurin's summary [@vidor2011, p. 348-351]; the examples are the lesson's own.

| Inspection | What it looks at | What it avoids | At the town hall |
|---|---|---|---|
| By judgement | The finished product | The defect reaching the user | The kitchen checks the lorry |
| Informative | The defect, with notice to whoever made it | Its repeating many times | Monthly report of returned orders |
| At source | The condition that produces the error | The defect existing | The form refuses at once |

Notice what changes from one row to the next: the length of the cycle between getting it wrong and knowing. A month, in the report. Two days, at the lorry. Two seconds, in the form. The shorter the cycle, the better the person still remembers what they wanted. The chart in [aula:controle] is an informative inspection, and Shingo put it in that category: excellent for showing **where** to place a barrier, and too late to be the barrier.

```svg alt="Three points on a line: the form gives notice in 2 seconds, the lorry in 2 days and the report in 1 month; each has a longer bar than the one before" legenda="Go down the timeline. The bar is the time between the error and the notice, not to scale. The further from the source, the more people have already paid for the error and the less is known about it."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><path d="M44 34V268" stroke="#64748b" stroke-width="4"/><circle cx="44" cy="44" r="11" fill="#12302a" stroke="#34d399" stroke-width="3"/><text x="68" y="42" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">At source: the form</text><text x="68" y="63" font-size="15" fill="#a9b7c6" text-anchor="start">people still remember what they meant</text><rect x="68" y="72" width="20" height="10" rx="5" fill="#34d399"/><text x="96" y="82" font-size="15" fill="#e6edf3" text-anchor="start">2 seconds</text><circle cx="44" cy="128" r="11" fill="#332c12" stroke="#facc15" stroke-width="3"/><text x="68" y="126" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">On arrival: the lorry</text><text x="68" y="147" font-size="15" fill="#a9b7c6" text-anchor="start">the milk has already been bought</text><rect x="68" y="156" width="110" height="10" rx="5" fill="#facc15"/><text x="186" y="166" font-size="15" fill="#e6edf3" text-anchor="start">2 days</text><circle cx="44" cy="212" r="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="68" y="210" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">In the monthly report</text><text x="68" y="231" font-size="15" fill="#a9b7c6" text-anchor="start">nobody knows why any more</text><rect x="68" y="240" width="250" height="10" rx="5" fill="#fb8b8b"/><text x="326" y="250" font-size="15" fill="#e6edf3" text-anchor="start">1 month</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M44 44V212"/></circle><text x="200" y="300" font-size="15" fill="#e6edf3" text-anchor="middle">The bar is the time from error to notice.</text></svg>
```

## Device, procedure or system
The 19 definitions Vidor and Saurin compared disagree on a point that looks small. For 63% of them, the poka-yoke is a **device**. For 21%, it is a procedure, method or technique. For 16%, it is a **system** [@vidor2011, p. 353].

The choice of word changes what you buy. People who think of a device ask for a quotation, install it and cross the item off the list. People who think of a procedure write an instruction and train. People who think of a system also ask who feeds it, who tests it, who handles the exception and when to switch it off. The two authors take the third view, and their reason is practical: sensors fail, processes change, and none of that fits in the word "device".

There is a fourth position, which they do not discuss and which the part on what goes wrong presents: that what matters is not the type of barrier but how well it fits the error. The two ideas complete each other. The system says how to maintain it. The fit says whether that one is worth maintaining.

## Four strengths, two moments
Grout organises devices with two questions. When does it act: before the error or after? And what does it do: force the right path, stop the process, warn or give the senses a cue? His order of preference runs from what depends least on attention to what depends on it most [@grout2007, p. 9-10].

| Strength | Before the error | After the error, before the harm |
|---|---|---|
| Force the right thing | The list only shows "box" for milk | The system turns 48 units into 4 boxes and asks for confirmation |
| Stop | The send button stays greyed out | The order is held in Purchasing |
| Warn | "Milk is ordered by the box" on opening the item | "You ordered 48 boxes: about 576 litres" |
| Give a cue | A drawing of a box beside the field | The total appears in large type |

The table uses an invented figure, 12 litres to the box. It also serves as a list of ideas. When a team can only think of "putting up a notice", go through the eight squares: a stronger option at the same price almost always turns up.

The notice "about 576 litres" looks weak, and sometimes it is the best buy. It prevents nothing. It translates the unit into a quantity Teresinha knows in her own body, and the mistake leaps out at her.

## Not every error fits behind a barrier
Donald Norman separated two kinds of error that call for different remedies. In a **slip**, the intention was right and the execution went wrong: the person knew what they wanted and pressed something else [@norman1983]. In a **mistake**, the intention itself was wrong: they did exactly what they wanted, and what they wanted was no good.

A device can only bar what contradicts a right answer known in advance. That is why Grout concludes that poka-yoke works better against slips than against mistakes [@grout2007, p. 3]. The catalogue knows that milk comes in boxes. It does not know whether South School should have ordered milk.

| | Slip | Mistake |
|---|---|---|
| Example | Typed 48 in the wrong field | Ordered milk for a week of holidays |
| Does the person notice? | Usually, if they see the result | No, because they agree with what they did |
| What helps | A barrier, a pre-filled value, undo | Information at the moment of deciding, conversation, another person who disagrees |
| What does not help | Training | Locking the form |

The real case is more stubborn than the table. The error behind the 48 boxes was a little of both: the intention was right ("48 milks") and the reading of the form was wrong. Whoever investigates should ask what the person **thought they were doing**, and only then choose the remedy.

## Whoever looks after it is part of the device
The lesson insists on an owner, and research gives a strong reason. Vidor and Saurin compared five well-known guides to creating poka-yokes. All of them stop at installation. None says how to maintain the device, how to know whether it still works or when to withdraw it [@vidor2011, p. 358-360]. What a process did not foresee, nobody does.

So this lesson defines the control by the whole, and the definition is ours: **a rule, a point in the process where it acts, an answer for what it does not know, a test that shows it is alive and a person who answers for all of this**. Take away any one of the five parts and what is left is an object that used to be a control.

## Neighbours the idea is confused with
- **Data validation.** It is the form poka-yoke takes in a system. The choice between blocking, warning and setting aside for analysis is in [aula:gate].
- **Database constraint.** The same rule written where no program can get round it, in [aula:restricao0].
- **Doing it twice with a single effect.** Instead of preventing the repeated click, it makes the click harmless. That is another family of defence, in [aula:idem].
- **Audit control.** It also has to leave proof for people outside. See [aula:controleevidencia].
- **Checklist.** It helps memory and prevents nothing. It is the "give a cue" row, with discipline around it.

# imagine
## What the washing machine teaches and what it keeps quiet
**Where it works.** The door lock does not give a lecture on safety. It acts at the only moment that matters, costs little and tires nobody. And it does not accuse: nobody feels watched by a door.

**Where it misleads.** The machine knows every possible situation. Door open or closed, and nothing else. The town hall's form lives in a world that changes: beans come in, the supplier changes, the box goes from 12 to 10 litres. A washing machine lock is fitted and forgotten. A forgotten catalogue becomes the cause of the next error.

**What it hides.** One day the lock breaks, and the machine will not start with the door closed. Somebody discovers that a piece of tape over the sensor does the trick. The clothes get washed again, and the protection has gone without anything in the kitchen looking different. This lesson spends a good part of its time on that piece of tape.

# preveja
## "I will pay more attention" is the prediction that fails most
Ask in a meeting what to do after a mistake, and the first answers will be to train, warn and reinforce the rule. This has been counted. Kathryn Kellogg and colleagues read 302 accident investigations carried out over eight years in a large university hospital in the United States. The teams proposed 731 solutions. The most common were training, with 20%, process change, with 19.6%, and policy reinforcement, with 15.2%. Several types of accident came back despite repeated investigations [@kellogg2016].

The study shows that repetition and weak solutions went together in one hospital. It does not prove that one caused the other. But the preference for them has an explanation you can test in yourself: training and warning do not touch the work of whoever decides. Changing the form touches somebody's budget, system and diary.

## Attention has a time limit, and it is short
Lisanne Bainbridge summed up in 1983 what vigilance studies already showed: not even a highly motivated person can keep up effective visual attention to something in which almost nothing happens for more than about half an hour [@bainbridge1983, p. 776]. Anyone who checks orders that are nearly always right is in exactly that situation. The rare error is the hardest to see, because the hundred before it taught that there is nothing to see.

On-screen warnings suffer from the same trouble. Heleen van der Sijs and colleagues gathered 17 papers on safety alerts in prescribing systems. Doctors passed over between 49% and 96% of them. The review does not conclude that they were careless. The alert was often wrong or did not apply to that patient, and overriding it was the right decision [@vandersijs2006]. The fault for an ignored warning usually lies with the warning.

::: exemplo Three predictions the sums contradict
**"The control is right 95% of the time, so I can trust the refusal."** It depends on how many errors there are. The next part does the sum: when errors are rare, most refusals fall on people who were right.

**"Two people checking is twice as safe."** Only if one does not know what the other saw.

**"If it has never given trouble, the control works."** A broken control that lets everything through never gives trouble either, until the day the error appears.
:::

## Is fixing early always cheaper?
"At source" sounds like an economic law. Many people repeat that a defect costs ten times more at each stage it advances. Tim Menzies and colleagues went looking for the effect in 171 software projects carried out between 2006 and 2014 and found no evidence of it: resolving a problem late did not consistently take more effort than resolving it early [@menzies2016].

The result has a context. All the projects used the same disciplined method, created by the institute where two of the authors worked, and the measure was the effort of whoever does the fixing. The harm to whoever suffered the defect was left out.

The difference helps you to choose your words well. This lesson's argument for acting at source is **not** that fixing is always cheaper. There are two others. Close to the source, whoever made the error still remembers what they wanted. And between the source and the end there are people who made no error and pay all the same: the driver, the kitchen, whoever went without a snack. If somebody presents the factor of ten to you as a fact, ask for the study.

::: experimento The sheet of a hundred lines
Prepare a list of a hundred made-up orders, with item, quantity and unit. Plant five errors: three glaring and two discreet. Ask four people to check the list, without saying how many errors there are. Note who found what and on which line.

Then give the same sheet to a fifth person, with a colleague's ticks in plain view. Compare.

Three things tend to appear and deserve a conversation. Errors near the end of the list escape more often than those near the start. Other people's ticks shorten the reading. And hardly anyone asks what the rule is before starting. With five people, this is a demonstration for thinking together, and not a measurement.

Finish with Ione's question: which of the five errors could the form already have known about?
:::

# rodar
## The fair refusal and the unfair refusal
A control takes a decision about each order, and it goes wrong in two ways, like every classifier. It lets the wrong one through, or it blocks the right one. The person who is blocked has only one question: "when it refuses me, what is the chance that I really am wrong?".

Call $e$ the fraction of orders with an error, $d$ the chance that the control catches an error and $f$ the chance that it blocks a correct order. The fraction of fair refusals is

$$ P(\text{error} \mid \text{refusal}) = \frac{e\,d}{e\,d + (1-e)\,f} $$

::: exemplo The same control, two towns
A form catches 95% of errors and blocks 1% of correct orders. The numbers are invented. There are a thousand orders a month.

**Town A, with 2% errors.** Twenty wrong orders, 19 refused. Of the 980 right ones, 9.8 refused. Two in every three refusals are fair (66%).

**Town B, with 0.2% errors.** Two wrong, 1.9 refused. Of the 998 right ones, 10 refused. Only 16% of refusals are fair.
:::

The control is identical, and the user's experience is the opposite. In town B, five out of every six people blocked were right. They will complain, with reason, and then they will find a shortcut. A consequence follows that looks like a paradox: **the better the team works, the more unfair the control becomes**. A device that was good at the start can get worse without having changed, because the errors it used to catch have run out.

That is why Ione's monthly report needs two columns, and not one: how many it refused and how many it refused **with good reason**. Only the second says whether it still deserves to exist.

## Stop, warn or let it through: the sum
Now you can choose the control's answer with a criterion. Suppose the control suspects an order, with probability $p$ of its being wrong. Stopping costs $C_p$ if the order was right. Letting it through costs $C_e$ if it was wrong.

::: teorema The stopping threshold
Stopping costs less, on average, when $p > \dfrac{C_p}{C_p + C_e}$.
:::

::: demonstracao
Stopping only brings a loss when the order was right: expected cost $(1-p)\,C_p$. Letting it through only brings a loss when it was wrong: $p\,C_e$. Stopping is better if $(1-p)C_p < p\,C_e$, that is, $C_p < p\,(C_p + C_e)$. Dividing by $C_p + C_e$ gives the threshold.
:::

Two cases show how far the formula reaches.

- **Milk at the school.** Stopping costs a phone call, say 10 pounds. The error costs 600. The threshold is $10/610 = 1.6\%$. A small suspicion is enough to make stopping worthwhile.
- **Emergency medicine.** Stopping a correct order may cost a life. The threshold rises a great deal, and faced with a small suspicion the control should warn loudly and let the person decide.

The first pass said that in an emergency department the answer changes. Now you know what, in the sum, makes it change. The value of $C_p$ is rarely asked about, because the one who pays it, the person who waits, is not in the meeting where the control is designed.

::: limite What the sum does not see
It treats the costs as numbers that add up and belong to the same owner. When the cost of stopping falls on one person and the gain goes to another, the threshold that is right on average may be unfair to those who are always blocked. The part on what goes wrong has a case in which this was measured.
:::

## Checking in pairs: the sum that changes everything is the copying
The challenge in the first pass showed that copying half the time takes the count from 4 to 12 errors. The result is one case of a general formula.

::: teorema Copying is the same as being correlated
Each person lets an error through with probability $q$. The second copies the first one's tick with probability $c$; otherwise, she checks independently. The chance that the error gets past both is
$$ P = q^2 + c\,q(1-q), $$
and $c$ is exactly the correlation between the two people's misses.
:::

::: demonstracao
The error gets past the first with probability $q$. Given that, it gets past the second with certainty if she copies, and with probability $q$ if she does not. So $P = q\,[c + (1-c)q] = q^2 + c\,q - c\,q^2 = q^2 + c\,q(1-q)$.

The second also misses with total probability $q$: copying, she repeats the first; checking, she misses with $q$. So the covariance of the misses is $P - q^2 = c\,q(1-q)$. The variance of each is $q(1-q)$. The correlation is the quotient, $c$.
:::

With $q = 0.2$ and $c = 0.5$: $0.04 + 0.5 \times 0.16 = 0.12$. It matches the 12 in the first pass.

The formula teaches where to put the effort. Training both people to miss less, from 20% to 15%, with copying half the time, takes the count from 12 to 8.6 errors. Removing the copying, with no training for anyone, takes it from 12 to 4. Independence is worth more than attention, and it costs a change of form: the second person writes down what she read before seeing what the first one wrote.

## When the third person gets in the way
If two help only a little, why not three? Scott Sagan, at Stanford, studied the question in a place where it is serious, the guarding of nuclear facilities, and showed three ways in which adding protection makes safety worse [@sagan2004, p. 937].

1. **Common cause.** The reinforcement brings a new way to knock everyone down at once. One more engine on the aeroplane keeps it flying when another stops, and is one more that can catch fire.
2. **Each relies on the other.** Redundant machines do not know they have company. People do, and they relax.
3. **Compensation.** People who feel protected speed up.

The program recalculates the first two curves in the article. A single protection works 75% of the time. In the common cause column, 4 in every 10 failures bring the others down. In the last one, each extra person cuts everybody's reliability by 15 points. These are Sagan's assumptions to illustrate the shape, and not measurements.

```python rodar
def independent(n, fail=0.25):
    return 1 - fail**n


def common_cause(n, fail=0.25, shared=0.4):
    none_severe = (1 - fail * shared) ** n
    all_mild = (fail * (1 - shared)) ** n
    return none_severe - all_mild


def slacking(n, fail=0.25, drop=0.15):
    each = max(0.0, 1 - fail - drop * (n - 1))
    return 1 - (1 - each) ** n


print("people  machines  common cause  relying on others")
for n in range(1, 6):
    a, b, c = independent(n), common_cause(n), slacking(n)
    print(f"{n:6}  {a:8.1%}  {b:12.1%}  {c:17.1%}")
```

```svg alt="Three curves for one to five protections. The first climbs from 75% to nearly 100%. The second climbs to 79% and falls to 59%. The third climbs to 84% and falls to 56%" legenda="Solid line: independent protections. Dashed: one failure can bring them all down. Dotted: each person relaxes because they have company. The second protection helps in all three; from the third on, only in the solid line. Sagan's assumptions, recalculated here."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M46 34V230H276" fill="none" stroke="#64748b" stroke-width="2"/><path d="M46 230H276" stroke="#263241" stroke-width="1"/><text x="40" y="235.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><path d="M46 135H276" stroke="#263241" stroke-width="1"/><text x="40" y="140.0" font-size="15" fill="#a9b7c6" text-anchor="end">75%</text><path d="M46 40H276" stroke="#263241" stroke-width="1"/><text x="40" y="45.0" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M60 135.0L110 63.8L160 45.9L210 41.5L260 40.4" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="60" cy="135.0" r="4.5" fill="#34d399"/><circle cx="110" cy="63.8" r="4.5" fill="#34d399"/><circle cx="160" cy="45.9" r="4.5" fill="#34d399"/><circle cx="210" cy="41.5" r="4.5" fill="#34d399"/><circle cx="260" cy="40.4" r="4.5" fill="#34d399"/><path d="M60 135.0L110 120.7L160 144.3L210 170.9L260 195.6" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="9 5"/><circle cx="60" cy="135.0" r="4.5" fill="#fb8b8b"/><circle cx="110" cy="120.7" r="4.5" fill="#fb8b8b"/><circle cx="160" cy="144.3" r="4.5" fill="#fb8b8b"/><circle cx="210" cy="170.9" r="4.5" fill="#fb8b8b"/><circle cx="260" cy="195.6" r="4.5" fill="#fb8b8b"/><path d="M60 135.0L110 100.8L160 103.2L210 131.2L260 208.6" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="3 5"/><circle cx="60" cy="135.0" r="4.5" fill="#facc15"/><circle cx="110" cy="100.8" r="4.5" fill="#facc15"/><circle cx="160" cy="103.2" r="4.5" fill="#facc15"/><circle cx="210" cy="131.2" r="4.5" fill="#facc15"/><circle cx="260" cy="208.6" r="4.5" fill="#facc15"/><text x="60" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="110" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="160" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="210" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="260" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="284" y="45.37109375" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">like machines</text><text x="284" y="189.64265625" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">common cause</text><text x="284" y="223.60801874999996" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">they relax</text><text x="161" y="276" font-size="15" fill="#e6edf3" text-anchor="middle">number of protections</text></svg>
```

The second person helps in all three scenarios. The third no longer helps in two of them. With five, in the last scenario, the group is worse than one person alone. The case Sagan tells is from 1994, in Iraq: two American fighters shot down two helicopters from their own side. The second pilot said that he could see the helicopters, without saying that he had identified them. The first took it as confirmation [@sagan2004, p. 940-941]. It is the copied tick, at another price.

## What the emergency door costs
Every control needs a way out, and every way out has a price that almost nobody works out. Go back to the thousand orders with 20 errors. The form catches 95% of them, and 1 gets through.

Now suppose that 100 orders a month come in through the emergency route, unchecked. It looks small, 10%. But those orders are not any old sample. They are the ones made in a hurry, for odd items, on the eve of a holiday. Suppose 8 of them have an error. The other 900 have the remaining 12 errors, and the form lets 0.6 through.

$$ 8 + 0.05 \times 12 = 8.6 $$

Ten per cent of emergencies multiply by almost nine the errors that reach the lorry. The control still catches 95% **of what goes through it**, and the report still looks good. The number Ione needs to watch is the other one: the fraction of orders that never went through.

The sum does not ask you to close the door. It asks you to treat it as part of the control. The section on the exception, in the next part, shows how.

## Three controls on the same budget
The earlier sums come together when you have to choose. The town has a thousand orders a month, 20 with the wrong unit. Each error that reaches the lorry costs 600 pounds. Blocking a correct order costs 10. The numbers are invented.

| Option | Errors that get through | Correct orders blocked | Running cost | Total cost per month |
|---|---|---|---|---|
| Nothing | 20 | 0 | 0 | 12,000 |
| On-screen warning, which changes 30% of cases | 14 | 0 | 0 | 8,400 |
| Two people, copying half the time | 2.4 | 0 | 2,500 | 3,940 |
| Form that refuses, catches 95% and blocks 1% of the right ones | 1 | 9.8 | 400 | 1,098 |

The row with two people assumes that each lets 20% through and uses the 12% from the formula: $20 \times 0.12 = 2.4$. The form wins comfortably, and even so the table calls for three questions before the purchase.

**Who pays for each column?** The 12,000 comes out of school meals. The 2,500 comes out of the time of two members of staff. The 9.8 blocked orders come out of the morning of whoever is at the school. The total hides the change of pocket.

**Which number does the decision depend on?** If the warning changed 90% of cases, it would cost 1,200, almost the same as the form, and would be ready today. It is worth a two-week trial before commissioning the system.

**What happens when the error becomes rare?** With 2 errors a month instead of 20, doing nothing costs 1,200, and the form costs about 560. The advantage shrinks from elevenfold to twofold. That is the time to review, and not to celebrate.

## The dead control that nobody buried
One failure mode is left, the most treacherous. The control stops working and nothing says so, because the sign that it works and the sign that it has died are the same: silence.

Suppose that a control stops, on average, once every 200 days, on any given day, and that somebody tests it every $T$ days. How much of the time, on average, is it dead without anyone knowing?

$$ \text{fraction of time unprotected} = 1 - \frac{1 - e^{-T/200}}{T/200} \approx \frac{T}{400} \quad (T \text{ small}) $$

The formula is the average, over the interval between two tests, of the chance that it has already stopped.

| Test | Time unprotected |
|---|---|
| Every day | 0.25% |
| Every month (20 days) | 4.8% |
| Every quarter (60 days) | 13.6% |
| Never | 71% chance of being dead already after 250 days |

A factory in southern Brazil that makes car dashboards has a splendid name for the daily test: the **rabbit part**. It is a part with a known defect, which the team passes through the device at the start of each shift to see whether it is rejected. Magno Malheiro described the practice in his master's dissertation at the Federal University of Rio Grande [@malheiro2020, p. 47-49]. The details are in the part on what goes wrong.

The town hall's rabbit order would be "milk, 1 unit", sent every Monday at seven in the morning as a test. If it comes back refused, the control is alive. If it is accepted, the week begins with a phone call, and not with a lorry.

## The same failure in the database
The defect Fábio created, accepting the unknown item in silence, exists ready-made in any database. Look at a rule that seems safe: the unit in the order has to equal the right unit, looked up in the catalogue.

```sql rodar
create table catalogue (item text primary key, unit text not null);
insert into catalogue values ('milk', 'box'), ('rice', 'sack');

create table orders (
  item text,
  unit text,
  right_unit text,
  check (unit = right_unit)
);

insert into orders
select 'milk', 'box', (select unit from catalogue where item = 'milk')
union all
select 'beans', 'kilo', (select unit from catalogue where item = 'beans');

select item, unit, coalesce(right_unit, '(nobody knows)') as catalogue
from orders
order by item;
```

The beans got in. As the catalogue has no beans, the right unit was left empty, and the comparison "does kilo equal I don't know?" did not come out false: it came out unknown. SQL's check rule only refuses what is **false**. The unknown passes. It is Fábio's shorter rule, written decades ago into the standard of the language. The reason for that logic is in [aula:null].

The closed version changes the question. Instead of "does this unit contradict the catalogue?", it asks "does this pair exist in the catalogue?".

```sql rodar falha
create table catalogue (
  item text, unit text not null, primary key (item, unit)
);
insert into catalogue values ('milk', 'box'), ('rice', 'sack');

create table orders (
  item text not null,
  unit text not null,
  foreign key (item, unit) references catalogue (item, unit)
);

insert into orders values ('milk', 'box');
insert into orders values ('beans', 'kilo');
```

The milk went through, and the beans were refused with a message that gives the reason. The two tables are almost the same size. The difference lies in who has to prove what: in the first, the control has to find evidence against the order; in the second, the order has to bring evidence in its favour.

# linhas
## Deny by default: the rule that came from security
The question "what does the control do when it does not know?" was answered clearly in 1975, on another subject. Jerome Saltzer and Michael Schroeder wrote down principles for protecting information in computers, and one of them says to base access on permission, and not on exclusion. The initial state is "you may not". The mechanism identifies when you may [@saltzer1975].

Their argument is about the **visibility of the error**, and it serves school meals as well as computers. If the rule that grants permission has a flaw, it tends to deny something it should accept, and somebody complains the same day. If the rule that excludes has a flaw, it tends to accept what it should refuse, and nobody notices in normal use [@saltzer1975].

| Design | When the rule fails | Who finds out | When |
|---|---|---|---|
| Only what is in the catalogue gets through | It blocks a correct order | The school, by phone | At once |
| Everything gets through, except what is banned | It accepts a wrong order | The kitchen, at the lorry | Days later, or never |

The price of closing is clear too. Somebody has to answer the phone. Closing by default with nobody at the other end of the line moves the cost of the error on to people who were right.

```svg alt="Two panels. On the left, the new item is held and an error in the rule leads to a phone call the same day. On the right, the new item is accepted and an error in the rule goes unnoticed" legenda="The same new item meets both rules. On the left, when the rule is wrong, somebody who was blocked complains. On the right, the error travels in silence until the lorry arrives."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="12" y="14" width="184" height="236" rx="12" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="104" y="40" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Only what I know</text><text x="104" y="62" font-size="15" fill="#b9c5d2" text-anchor="middle">deny by default</text><rect x="34" y="76" width="140" height="36" rx="8" fill="#0f1419" stroke="#94a3b8" stroke-width="1.5"/><text x="104" y="99" font-size="15" fill="#e6edf3" text-anchor="middle">new item</text><path d="M104 112V142" stroke="#34d399" stroke-width="3"/><path d="M104 150l-7 -11h14z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M104 112V146"/></circle><text x="104" y="174" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">is held</text><text x="104" y="204" font-size="15" fill="#b9c5d2" text-anchor="middle">if the rule is wrong:</text><text x="104" y="226" font-size="15" fill="#b9c5d2" text-anchor="middle">somebody rings today</text><rect x="204" y="14" width="184" height="236" rx="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="296" y="40" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">What I do not know</text><text x="296" y="62" font-size="15" fill="#b9c5d2" text-anchor="middle">accept by default</text><rect x="226" y="76" width="140" height="36" rx="8" fill="#0f1419" stroke="#94a3b8" stroke-width="1.5"/><text x="296" y="99" font-size="15" fill="#e6edf3" text-anchor="middle">new item</text><path d="M296 112V142" stroke="#fb8b8b" stroke-width="3"/><path d="M296 150l-7 -11h14z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M296 112V146"/></circle><text x="296" y="174" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">is accepted</text><text x="296" y="204" font-size="15" fill="#b9c5d2" text-anchor="middle">if the rule is wrong:</text><text x="296" y="226" font-size="15" fill="#b9c5d2" text-anchor="middle">nobody notices</text><text x="200" y="280" font-size="15" fill="#e6edf3" text-anchor="middle">On which side does a bad rule make a noise?</text></svg>
```

## Failing open or failing closed
There is a second "I don't know", which the security text deals with only briefly: the control itself has stopped. The catalogue server is down. The washing machine door is closed and the sensor is broken. What happens?

::: definicao Safe failure
A control fails **closed** when, on stopping, it blocks the process. It fails **open** when it lets everything through. The safe side is the one on which the failure does less harm, and that side depends on the process.
:::

Grout gives two examples that point opposite ways. A lorry's air brake comes on when the pressure disappears: stopping is safe. A diver's regulator, when it fails, releases air without stopping: carrying on is safe [@grout2007, p. 64]. The Brazilian standard for machinery chooses for you: safety systems must halt dangerous movements when a fault occurs [@nr12, item 12.5.2]. Away from machines, think case by case. A fire door with an electronic lock has to open if the power fails. A safe does not.

Write the answer before the failure, in three lines: what happens if the control stops, how long that is acceptable for and who is told. The third is the most often forgotten. A form that fails open and sends a message is a nuisance. One that fails open in silence is Fábio's beans across every item.

## The ladder of controls, read in a Brazilian standard
The pyramid in the first pass, prevent, warn and remind, has relatives with the force of law. Brazil's Regulatory Standard 12, on machinery, says that protections must be adopted in order of priority: first the collective ones, then the administrative or work organisation ones, and finally the individual ones [@nr12, item 12.1.8]. A guard on the machine comes before training, and training comes before the glove.

The text says two more things that could be in a systems handbook.

- **Procedure does not replace a barrier.** Work and safety procedures cannot be the only measures; they complement the collective protections [@nr12, item 12.14.1.1].
- **Expect bypassing.** Several items require the device to be installed in a way that makes it difficult to bypass. One of them asks for automatic monitoring when the risk assessment calls for it [@nr12, item 12.5.2].

The standard also tells the operator to inspect the safety conditions at the start of each shift [@nr12, item 12.14.2]. It is the rabbit part, in law. We read the wording published by the ministry in 2022; check the one in force before applying it, and turn to people qualified in occupational safety.

::: debate Does the ladder hold outside the factory?
**For.** Controls that do not depend on anybody remembering work at three in the morning, with new people and with tired people. That is an advantage no training has.

**Against.** Elisa Liberati, Mohammad Farhad Peerally and Mary Dixon-Woods followed four teams in British hospitals that planned 42 risk controls. By the ladder, 35 would be weak. They argue that the flaw may lie in the ladder: "training" covers anything from a lecture to a group simulation; the ladder does not ask whether the control suits the hazard; and it ignores what makes a control take hold, such as support and legitimacy. They conclude that applying it directly adds little in healthcare [@liberati2017].

**Where each is right.** The study classified plans and did not measure which controls worked. It brings down the claim that the ladder **predicts** the result, and not its use as a list of questions. This lesson's rule: use the ladder to generate options, and choose by the fit with the error. For a repeated slip, start at the top. For a hard decision with incomplete information, a colleague who disagrees may be worth more than a lock.
:::

## Physical, functional and symbolic barriers
Vidor and Saurin take from Erik Hollnagel a classification that shows what each barrier depends on [@vidor2011, p. 353-354].

- **Physical.** It stops the passage and does not need to be understood. A wall. A connector that only goes in one way round.
- **Functional.** It creates a condition to be met first. A password. A required field.
- **Symbolic.** It needs to be seen, understood and obeyed. A poster. A warning on the screen.

In a system, almost everything that looks physical is functional. The required field "allergy" does not oblige anyone to ask about allergies: it obliges them to write something in the field. People in a hurry type a full stop. The functional barrier can be satisfied without the condition being true, and that is the crack through which most shortcuts get in.

**A test for every required field.** Ask what is the shortest answer the form accepts. If it is both false and acceptable, the field produces false data that looks complete, which is worse than an empty field.

## Time is a barrier too
Not every barrier says no. Some say "tomorrow". In Brazil, a central bank rule obliges institutions to limit to a thousand reais, per account, the total of transfers between individuals from 8 pm to 6 am. And it lays down that an increase in limits requested by the customer, through electronic channels, only takes effect after at least 24 hours [@bcb142, art. 2º].

The second clause is an elegant device. The error it faces is not a slip. It is a decision taken under threat or deception: somebody who is frightened, or has been convinced by a fraudster, asks for the increase and transfers straight away. No confirmation question helps, because the person will confirm. What changes the situation is time, which gives them back company, calm or the police.

Read the rule with the tools in this lesson.

- **Where it acts.** Between the decision and the harm, with no attempt to guess the intention.
- **What it costs.** Those who really need to transfer more that night have to wait. It is $C_p$, and it falls on honest people.
- **What the way out is.** People can adjust their limits and register accounts in advance [@bcb142, art. 3º].
- **Who looks after it.** The institution must record frauds and attempts every day, and a monthly report goes up to the executive and the board [@bcb142, art. 4º].

The fourth item is rare and deserves copying: the rule demands the barrier **and** the measure that says whether it works. The text brings no study of its effect, and this lesson did not find one to cite. The resolution has changes already published, which take effect in 2027. We read the wording available on 28 December 2026; check the one in force.

The same principle fits a small process. A supplier record with a new bank account that can only be paid the next day, after a call to the old number, costs a day and stops a well-known fraud.

## Design the exception with the same care as the rule
A lock with no way out leads to the shortcut. A way out with no owner becomes the main entrance. In the study by Koppel and colleagues, staff overrode the barcode alert for 10.3% of the medicines charted [@koppel2008]. Exception, in a real process, means volume.

A good exception has five parts.

- **A reason chosen from a short list**, with "other" at the end. The list is what lets you count later. Compulsory free text produces "urgent" a thousand times.
- **A named person**, who opened it. Not to punish: to be able to ask.
- **A limited effect.** It holds for this order, and not for the day. The rule comes back by itself. The third option in the first pass's decision, switching off until after the holiday, fails exactly here.
- **Compensation.** If the check was not done before, somebody does it afterwards, within a day. The emergency postpones the control, and does not dispense with it.
- **A monthly reading.** A reason that appears ten times has stopped being an exception. It is a case the rule ought to know about.

The last part turns the emergency door into the best source of improvement for the control. West School's beans come in once through the emergency route and, the following month, are in the catalogue. If they come in that way for twelve months in a row, the door is working and the control is not.

## The message is half of the control
The refusal "order by the box" did three jobs in four words: it said that something was wrong, what it was, and how to get out. Compare it with "error 422: invalid unit". The control is the same, and the person is stuck.

Grout tells of a Christmas toy from 1997, made for moulding molten metal at home. It was so well protected that there were many reasons for it to lock, and all of them locked it in the same way. The children could not work out what was missing [@grout2007, p. 66]. The rule he draws serves any form: different reasons for stopping need to look different.

A good refusal answers four questions, and fits in two lines:

1. What was blocked?
2. By which rule, in the user's words?
3. What do I do to go on?
4. And if the rule is wrong, whom do I talk to?

The fourth hardly ever appears. Without it, the only way out for somebody who is right is the shortcut.

## What it costs and why nobody buys it
The price is surprising. Of the 112 examples in Shingo's book, in 1986 dollars, half cost up to about 100, and nine in every ten cost a thousand or less [@grout2007, p. 14]. They are examples chosen by the person who championed them, and a hospital system costs millions. Even so, money rarely explains why a team lives for years with a known error.

Nelson Repenning and John Sterman, at MIT, give another explanation in the very title of their article: nobody gets credit for fixing problems that never happened. Investing in prevention takes time from today's work and returns the gain later, thinly spread, and the pressure of the day wins [@repenning2001, p. 73]. The best result of a control is an afternoon with no news, and an afternoon with no news does not go into a presentation.

A practical answer is to **count what did not happen**. Ione's report can say: "19 orders corrected before leaving; average cost of a return, 600 pounds". The number is an estimate, and the sentence should say so. It gives the control a seat at the table where the budget is decided.

## Six steps for choosing
The script gathers what has come so far. It is the lesson's own proposal.

1. **Describe a single error, with a date.** "On 12 May South School ordered 48 boxes wanting 48 cartons." Errors in the plural cannot be barred.
2. **Ask what the person thought they were doing.** A slip calls for a barrier. A mistake calls for information. Pressure calls for another conversation.
3. **Find the first moment at which it was possible to know.** That is where the control has the best chance of being cheap.
4. **Go through the eight squares in the table of strengths.** Write an option in each, even a bad one. Discard later.
5. **Do the three sums.** Unfair refusals, stopping threshold and dead time between tests.
6. **Try it for two weeks in one place.** Count the shortcuts too. Shingo recommended keeping an inspection after the device at the start, to measure whether it works, and removing it bit by bit [@vidor2011, p. 356].

Step 6 is the one most often skipped. A bad control installed everywhere is harder to remove than the error it was fighting.

## The control's record card
Five parts, one page. The example is filled in with the town's case, and the numbers are invented.

| Field | Example |
|---|---|
| Error it bars | A unit different from the purchasing one |
| Kind of error | A slip and a misreading |
| Where it acts | In the form, before the order exists |
| What it does | Refuses and shows the right unit |
| When it does not know | An item outside the catalogue is held; Purchasing answers within one working day |
| If it stops | Fails closed; orders by phone, with a record |
| What it does not see | An absurd quantity in the right unit; the wrong item |
| Who can open the door | Ione and her deputy, Dalva; once, with a written reason |
| Test of life | "Milk, 1 unit", every Monday at 7 am |
| Measures | Refusals; refusals with good reason; emergency openings; days held |
| When to change it | More than half the refusals without good reason, for two months |
| When to retire it | The supplier starts selling only by the carton |
| Who answers for it | Ione, Purchasing coordination |

Two fields make a difference. **What it does not see** keeps the control from giving a confidence it does not deserve. **When to retire it** is what Vidor and Saurin did not find in any guide. Controls pile up, because removing one looks irresponsible and adding one looks prudent. An exit condition written on the first day settles the argument before it has owners.

# quebre
## The voting machine: a control that changed whose voice was heard
The best study we found of a device of this kind on a large scale is Brazilian, and it is not about a factory. Until the mid-1990s, people voted by handwriting on a ballot paper with written instructions. In a country where 23% of adults could not read or write a simple note, an enormous number of votes came out blank or with errors and were not counted [@fujiwara2015, p. 424].

The electronic voting machine brought four aids: it led the voter step by step, used a keypad like a telephone's, showed the candidate's photograph and said "wrong number" when the number did not exist [@fujiwara2015, p. 429-430]. In 1998, for lack of machines, only municipalities with more than 40,500 voters used it. Thomas Fujiwara compared those slightly above with those slightly below that cut-off, which are very alike in everything else.

Valid votes for the state legislature went from a little over 75% of turnout to close to 90%. The estimated jump at the cut-off is 12 percentage points [@fujiwara2015, p. 433-436]. Using the machine's arrival in different states in different years, he also calculates that state spending on health went up and that fewer babies with low birth weight were born to mothers with little schooling, and not to the others [@fujiwara2015, p. 426].

Three lessons belong here.

1. **The error was not evenly spread.** The paper ballot treated everyone alike and shut out mainly those who had studied less. A process that demands attention and reading chooses who is left outside.
2. **Almost all the aids were weak by the ladder.** Photograph, step by step and warning are cues and alerts. Voters could still confirm a number that did not exist. The fit with the right error was worth more than strength.
3. **Nobody planned the main effect.** The stated aim was to count faster. The person who led the design called the fall in lost votes a surprise [@fujiwara2015, p. 430].

The effect on votes comes from a strong design. The link with health and births goes through more assumptions, which the author tests and which deserve more caution.

## The lock that worked so well it was switched off
Two university hospitals in Philadelphia wanted to avoid prescribing together two medicines whose combination is dangerous. Ordinary warnings were ignored. Brian Strom and colleagues allocated 1,981 professionals at random: one group received an almost total lock in the system, the other followed usual practice.

The lock worked. The order was not placed again 57.2% of the time, against 13.5% in the other group. And the study was ended early, because four patients who needed those medicines had their treatment delayed by it [@strom2010].

Read the case with the sum in the earlier part. The lock was judged by the chance of blocking, and the chance of blocking went up. The cost of blocking wrongly, $C_p$, was somewhere else, in four people who were ill. Whoever measures only what the control prevents will always see a success.

```svg alt="At the top, two bars: 57.2% of the dangerous orders were not placed again with the hard stop, against 13.5% without it. At the bottom, four people whose treatment was delayed" legenda="The top half is the success that appears in the report. The bottom half is four patients who needed the medicine that was blocked. Both halves come from the same trial."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">What the control measures</text><text x="16" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">with the hard stop</text><rect x="16" y="66" width="229" height="20" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="252.8" y="82" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">57.2% withdrawn</text><text x="16" y="112" font-size="15" fill="#a9b7c6" text-anchor="start">usual practice</text><rect x="16" y="120" width="54" height="20" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="78.0" y="136" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">13.5% withdrawn</text><path d="M16 166H384" stroke="#263241" stroke-width="2"/><text x="16" y="194" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">What it does not measure</text><circle cx="40" cy="218" r="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><path d="M25 252q0-20 15-20t15 20z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="92" cy="218" r="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><path d="M77 252q0-20 15-20t15 20z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="144" cy="218" r="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><path d="M129 252q0-20 15-20t15 20z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="196" cy="218" r="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><path d="M181 252q0-20 15-20t15 20z" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="236" y="240" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">treatment delayed</text><text x="200" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">The lower half stopped the study.</text></svg>
```

Emily Powers and colleagues reviewed 32 studies of locks of this kind. Among those that measured a health outcome, 79% showed an improvement. Eleven reported unintended effects, such as people avoiding the locked route, more alerts and delayed care. The well-received experiences had a great deal of user involvement and adjustments in short cycles [@powers2018]. A lock is strong in both directions.

## Half the errors gone, and the question that remained
The move from paper prescriptions to prescribing in a system is one of the few cases in which somebody has added the studies up. David Radley and colleagues estimated that putting an order through the system cuts the chance of an error in it by 48%, with an interval of 41% to 55% [@radley2013]. That is a lot for a change of screen.

The next sentence in the abstract is the one that sellers cut: it is not clear whether this means less harm to patients [@radley2013]. Many of the errors avoided would have been corrected further on, or would have done no harm. Definitions of error also varied between the studies, and the hospitals were mainly large and academic.

Keep the distinction for any report. "Errors blocked" measures the control. "Harm avoided" measures the reason it exists. The distance between the two is where a presenter's honesty lives.

## Asking people to redo is worth more than asking them to confirm
Jason Adelman and colleagues compared two ways of keeping a medical order from being placed for the wrong patient. One showed a warning asking for the identity to be confirmed. The other required the identification to be typed again. There were 4,028 professionals, allocated at random to three groups, and 901,776 ordering sessions.

The warning cut the odds of the error by 16%, with an interval of 2% to 28%. Typing it again cut them by 40%, with an interval of 29% to 50% [@adelman2013]. The click on "yes, I am sure" becomes an automatic gesture. Typing forces the eyes back to the name.

Neither made the errors vanish, and the second costs seconds in every session, multiplied by hundreds of thousands. Counting that cost belongs to the decision. So does choosing **which gesture to ask for**: if you are going to ask for confirmation, ask the person to produce the answer, and not to agree with the one on the screen.

## Double checking: 92% compliance, almost no independence
The first pass turned down double checking on the strength of a review. The same research group later did a larger study. Johanna Westbrook and colleagues observed 298 nurses in a children's hospital in Sydney, over 5,140 doses of medicine.

For 3,563 doses the double check was mandatory. It nearly always happened. It was **independent** in 36, or 1%. In 92.5% of them, one person told the other what she expected to find. There was no association between checking in pairs and making fewer errors: an odds ratio of 0.89, with an interval of 0.65 to 1.21. Each check took on average 6.4 minutes of the second person's time [@westbrook2021].

When the double check was optional and people **chose** to do it, errors were less frequent: 0.71, with an interval of 0.54 to 0.95 [@westbrook2021]. It is tempting to conclude that choosing makes the check better. It may. It may also be that those who choose to check are more careful, or in less of a hurry. The study observed, without random allocation, and cannot separate the two stories.

The earlier review still holds: few good studies, mixed results and few descriptions of what "double" meant [@koyama2019]. What the newer study adds is the likely cause of the failure. The written rule asked for independence, with a flow chart. The real work produced copying. An audit that counted ticks would give this hospital top marks.

## The shortcut is information
Ross Koppel and colleagues followed the use of barcodes for giving medicines in five hospitals. The idea of the system is perfect: scan the patient's wristband, scan the medicine, and the computer checks. They found 15 kinds of shortcut. Patients' labels stuck to the trolley, to the doorpost, to the belt of whoever was on duty. They also counted 31 causes for them: wristbands soaked or chewed, a scanner with a flat battery, a network that drops, medicine with no code, emergencies [@koppel2008].

Faced with that list, there are two reactions. The first is to forbid the shortcuts, with a written warning. The second is to read the 31 causes as a list of flaws in the control, written free of charge by the people who use it. None of them is laziness. All of them say which real situation the design did not think of.

::: exemplo Three questions when you find the tape over the sensor
**What was the person trying to do?** Almost always, their job.

**What did the rule cost them at that moment?** Time, a trip to another floor, somebody waiting.

**What happens to the original error now?** It is back, and the report still says that it is under control.
:::

The worst outcome is the one in the middle: keep the rule on paper, tolerate the shortcut and save the written warning for the day of the accident. The organisation keeps the appearance of control, and the people who do the work keep the blame.

## Twenty to four: the lock refuses, and the telephone rings
The account below is of a fictional tourist cable car. The lock prevents departure when the wind goes above 50 km/h. The key that releases it is kept by whoever operates the control cabin.

- **15:40.** The sensor reads 56. The lock holds the cars. There are 240 people in the queue, with tickets at 45 reais.
- **15:44.** Dirceu, the manager, rings: "there is no wind at all down here. Turn the key".
- **15:45.** Safira, the operator, says that the sensor reads 56.
- **15:46.** "That sensor is always wrong. I will take responsibility."
- **15:47.** Safira looks at the key. She has been there for 7 months.

The whole of this lesson's design fits in that minute's question: why is the weightiest decision of the day in the hands of the person with the least power to refuse it?

### Dirceu is not making it up
The lock stopped the cable car 19 times in the season. On 4 of them, one in five, the sensor was faulty and the wind was light. He requested a replacement in October. The queue now is worth 10,800 reais, and there is a party of children who travelled for three hours. Vilma, the tourism secretary, rang him at 15:41, and it was not to ask about the wind.

He is also wrong about something he does not notice. "I will take responsibility" does not change the wind. And if something happens, the hand on the key is hers.

### What she did
Safira could turn the key: the boss gave the order, and on 4 out of 19 occasions he would be right. She could refuse and hang up, in the right, with three months of bad shifts ahead of her. What she did was move the request elsewhere: "I cannot tell from here whether the sensor is wrong. Baltazar, from maintenance, is on the tower and can read the other instrument in ten minutes. If both give less than 50, I will start. Could you let the queue know?".

The second instrument read 54. The cable car stood still until the end of the afternoon. The tickets were refunded. Dirceu did not speak to her that day.

**The price.** Ten thousand eight hundred reais, a party that went home without its ride and an operator who spent the night thinking about her job. There was no avoided accident to show. Perhaps there would have been no accident. A control that works leaves the person who respected it with no proof that it was worth it.

### A short course helps those who must object, and does not solve it alone
Zeev Friedman and colleagues put 34 trainee anaesthetists in a simulated emergency in which a senior took decisions that were clearly wrong. Some had a strict senior; others, an open one. The difference between the groups was not conclusive. In both, the trainees did not manage to challenge effectively [@friedman2015]. A friendly boss, on his own, did not solve it.

Two years later, the same researcher drew lots among 50 trainees. Those who received a short course on how to challenge scored 5.0 in a similar situation two weeks later; those who did not, 3.5 [@friedman2017]. We read the abstracts. These are simulations, with people in training, and we do not know how long the gain lasts. Together, the two suggest an order: train people and, at the same time, stop depending on their courage.

### The key changed hands
A week later, the new design fitted in four lines.

1. The key stays with maintenance, which does not report to the ticket office.
2. It is released with **two readings** below the limit, from different instruments, never with a phone call.
3. Whoever asks for the release writes down name and time, senior management included.
4. The number of needless stops goes every month to the same meeting that decides on buying the sensor.

The fourth line is Dirceu's, and it is the one that repairs the cause. The first has a daily cost: ten minutes of queue for every doubt, even when the wind is light. The limit of 50, by the way, is no business of any of them. It comes from the manufacturer and from whoever is technically responsible for the installation, and this lesson does not teach it.

::: exercicio "You can release it, I will answer for it"
You look after payments. The system refuses one of 60 thousand because there is no contract. The director, at the airport, rings: "it is the supplier for the building work, everything will stop. Release it, I will answer for it". Write your answer, in up to five sentences, and one change to the design so that the next person does not need to have it ready.
:::
::: solucao
"I understand that the work stops without this. I cannot release it without the contract, and a phone call does not let me prove it was you. Two quick ways: legal sends the signed contract, or you and the finance director open the exception in the system, with the reason. I am already ringing legal. If the building work is a danger to people today, tell me, because then it is a different conversation."

Design: an exception with two named people, neither of them reporting to the person who asks; and a call back to the number on file, because the urgent request by telephone is also the fraudsters' favourite method.

**Marking, from 0 to 5.** Refuses the release, and not the person (1). Offers a quick and legitimate way (1). Asks about danger to people (1). The change takes the weight off the person with the least power (1). Foresees that the caller may not be who they say (1).
:::

**One step up.** A principal tests every lock with a question about the organisation chart: who can order it opened, and what happens to the person who says no? A director adds up what she left in place: a bad sensor she did not replace, a ticket target that takes no account of the wind and the key in the hands of somebody who arrived seven months ago. The 15:44 call had been ready since October.

## The missing pin
In January 2002, two women died in the same hospital, in the same room, during a routine heart examination. They were given nitrous oxide instead of oxygen. The connectors for the two gases had pins in different positions, so that one would never fit in the other's place. One pin was broken [@grout2007, p. 63-64].

It was a physical device, the strongest type on the ladder. It failed in silence. Grout also raises a hypothesis, which he presents as speculation: the view of the outlet was obstructed, and perhaps this was tolerated because everyone trusted the pin [@grout2007, p. 68]. The barrier had replaced the look, and when it vanished there was neither.

Sagan would call this compensation. The lesson is not to distrust barriers. In the handbook's own sum, with an error that happens 5 times in 100 and a device that fails 1 time in 100, the chance of harm falls from 0.05 to 0.0005 [@grout2007, p. 64]. That is a hundred times less. The lesson is to treat the control's silent death as part of the design: a test of life, failure towards the safe side and the earlier protection kept, when it is cheap.

## The error that changed address
A barrier can work in the place where it was put and make the whole worse. Grout tells the case of the blades in a jet engine. Each slot was given a screw of its own size, so that only the right blade would fit. Assembly became proof against swaps, and the workshop that drills the slots now had to get dozens of different sizes right [@grout2007, p. 65].

Moving the error can be a good deal. He lists three conditions: that there are fewer interruptions in the new place, that it is easier to notice there, or that the consequence is smaller or reversible [@grout2007, p. 65]. In the town's form, the error moved from the cook to whoever keeps the catalogue. The exchange is a good one: Purchasing adds one item a week, calmly and with the supplier's invoice in hand. But an error there now holds for every school. **Centralising the rule centralises the mistake as well**, and so the catalogue entry deserves the blind second reading that each order no longer needs.

Sagan mentions another displacement, medicine bottles with child-proof caps. According to the studies he cites, poisonings increased, because parents began to leave the bottle outside the cabinet [@sagan2004, p. 941]. We read this in his article and not in the original research, so treat it as an example of the mechanism, and not as a figure.

The question for the meeting is short: if this error becomes impossible here, where will it turn up?

## The rabbit part and the silence of the organisation chart
Malheiro studied from the inside the devices in a car dashboard factory in Rio Grande do Sul, with a technical visit and four interviews: management, engineering, shift leadership and operation. The factory had devices at practically every stage and tested them with the rabbit part at the start of each shift.

The failures came from knocks to the bench, wrong calibration, lack of calibration and the end of a component's life. Some approved bad parts; others rejected good ones. He also noted that the most sophisticated device, with cameras, could be confused by a reflective vest [@malheiro2020, p. 48-58].

The most revealing part is a plain question put to all four: is there preventive maintenance for these devices? Management answered that all of them **should** be on the schedule. Engineering, that not all were. The shift leader was not sure. The operator said that was a matter for management [@malheiro2020, p. 49-50]. Four answers, and the hole appears between them.

They are four people in one company, and the author does not claim to generalise. You can repeat the question tomorrow, anywhere, about an important control. The pattern of the answers shows whether it has an owner.

## Who loses when work becomes mistake-proof
Grout tells a lovely story and, straight after it, its shadow. A vocational training centre for young people with learning disabilities assembled clamps for industry. With a jig that made it difficult to assemble them wrongly, hourly output went from about 62 to 167 good parts, and more people could do the work. The group's spirits rose [@grout2007, p. 69].

The same jig, he writes, serves a company that wants to spend less on training and to treat people as interchangeable parts [@grout2007, p. 69]. The device is the same. What changes is where the gain goes.

Bainbridge showed another loss, less visible. Automating the straightforward part leaves people with the difficult part, and with less practice for facing it. Those who only monitor lose the skill, and are called in exactly when something departs from the plan [@bainbridge1983, p. 775-777]. In a form this happens slowly. After three years of checked units, who still knows why milk comes in boxes?

Three precautions, which are the lesson's own proposal:

- Say, before installing it, what will be done with the time saved.
- Keep the skill alive: once a quarter, work through three cases together without the form.
- Ask the users whether it has become less difficult to get things right or more difficult to work. Both answers can be yes.

## What data types catch, and what they leave
People who work with software have a device like this to hand, type checking, which refuses to add a text to a number before the program runs. How much does it avoid? Zheng Gao, Christian Bird and Earl Barr drew at random 400 bugs already fixed in public JavaScript projects, went back to the faulty version, added the type annotations and looked at whether two tools would have flagged them. Each caught about 15% [@gao2017].

Fifteen per cent is a lot and a little. These are bugs that got past testing and review and reached the public, and the study does not count those the tool would have stopped earlier, during the writing. On the other hand, 85% are of another nature: the right unit with the wrong quantity, the misunderstood rule, the milk ordered for the week of holidays. The barrier at source is the first line of defence, and anyone who sells it as the only one is selling the other 85% as well.

## Seven ways of having a control and not having control
| Failure | Sign | Remedy |
|---|---|---|
| Accepts what it does not know | Nothing is ever held | Ask whether the pair exists, and not whether it contradicts |
| Refuses too much | Phone calls, spreadsheets on the side | Measure refusals with good reason; adjust or withdraw |
| Died in silence | Refusals fall to zero and nobody wonders | A rabbit order with a date |
| A pair that copies | Ticks seconds apart | A blind second reading |
| Required field full of rubbish | Many "no", "ok" and full stops | A "don't know" option, with a follow-up |
| Lock with no way out | People in the right are stuck | An emergency route with a record and a review |
| No owner | Each area points to another | One name, one deputy, one date |

# agora
## Exercises, from recognising to deciding

::: exercicio 1. Where does each one act?
A nursery wants to avoid a child being handed over to the wrong person. Classify each measure by moment (before the error, after the error and before the harm) and by strength (force, stop, warn, give a cue): (a) a poster saying "we only hand over to authorised people"; (b) photographs of the authorised people on the record; (c) a door that only opens after the teacher has checked the record; (d) an automatic message to the family when the child leaves; (e) an attendance list checked at the end of the day.
:::

::: solucao
(a) Before, a weak cue. It depends on somebody reading and remembering. (b) Before, a strong cue: it turns a name into a face. (c) Before, a stop. (d) After the error and before the harm, a warning: there are still minutes in which to act. (e) After, judgement. It comes too late for this child and only serves the next day.

A good combination is (b) with (c) and (d). The door stops, the photograph gives the teacher something she can compare, and the message covers the case in which both fail. Ask what happens to the grandmother who came because the mother is ill. If the answer is "the door does not open and that is that", the emergency route has not been designed yet.
:::

::: exercicio 2. The fraud filter
A payment system catches 90% of frauds and blocks 0.5% of legitimate payments. Fraud happens in 1 of every 1,000 payments. Of every 100 people blocked, how many were committing fraud? What does that demand of customer service?
:::

::: solucao
In 100 thousand payments, there are 100 frauds, and 90 are blocked. Of the 99,900 legitimate ones, 0.5% makes 499.5 blocked. The fair fraction is $90/589.5 = 15\%$. Of every 100 people blocked, 85 were customers acting in good faith.

It demands that the message should not accuse, that there should be a quick way out and that it should not ask for more than is needed. It also demands that somebody should check **who** the 85 are. If the filter blocks more payments from one neighbourhood or from one kind of name, the control is sharing out its own error, as the paper ballot used to do.
:::

::: exercicio 3. Three people in a line
Three people check in sequence. Each lets an error through with probability $q$. The second copies the first with probability $c$, and the third copies the second with probability $c$; when they do not copy, they check independently. Find the chance that the error gets past all three. Work it out for $q = 0.2$ and $c = 0.5$ and compare with two people.
:::

::: solucao
Given that the second let it through, the third lets it through with probability $c + (1-c)q$, by the same reasoning as in the theorem, and only the second's result matters. So $P_3 = q\,[c + (1-c)q]^2$.

With the numbers, $c + (1-c)q = 0.5 + 0.1 = 0.6$. $P_2 = 0.2 \times 0.6 = 0.12$ and $P_3 = 0.2 \times 0.36 = 0.072$. The third person brings it down from 12 to 7.2 errors in a hundred. Two independent people would give 4. Changing the rule for writing things down beats hiring one more person.

The model assumes that $q$ does not change with company. If the presence of colleagues makes each one relax, Sagan's sum applies, and $P_3$ may exceed $P_2$.
:::

::: exercicio 4. How often to test?
A control stops, on average, once every 200 days. Testing costs 6 pounds. Each day unprotected costs, on average, 30 pounds in errors that get through. Using the approximation that the fraction of time unprotected is $T/400$, find the interval $T$ that minimises the cost per day.
:::

::: solucao
The cost per day is $K(T) = \dfrac{6}{T} + 30 \times \dfrac{T}{400} = \dfrac{6}{T} + 0.075\,T$. The derivative is $-6/T^2 + 0.075$. Setting it to zero, $T^2 = 80$ and $T \approx 9$ days. The second derivative, $12/T^3$, is positive, and the point is a minimum.

A test every one or two working weeks is close to the optimum, and the cost is flat around it: with 5 days it is 1.58 pounds a day; with 9, 1.34; with 15, 1.53. Choose the interval that fits the routine. The general form is $T = \sqrt{2 \times 200 \times 6/30}$: the more often the control breaks and the more it hurts, the more often you test, with a square root. Doubling the loss does not call for doubling the tests.
:::

::: exercicio 5. Rewrite the refusal
A booking system for a sports court replies: "Operation not permitted. Code 17." The rule behind it is that each team may have two bookings a week. Write the refusal and point out a situation in which it would be wrong.
:::

::: solucao
"Your team already has two bookings this week, on Tuesday and Thursday. You can swap one of them here or book from Monday. If it is for the championship, talk to Neide, extension 12."

The message shows the facts the rule used, and that makes it possible to find out when it is wrong. If Tuesday's booking was cancelled because of rain and still counts, the person sees "Tuesday" and can explain the problem. With "code 17", all they could do was insist.
:::

## A qualifying case: the kitchen's trays
::: exercicio 6. Allergy at Santa Rita hospital
The fictional Santa Rita hospital serves 1,200 trays a day. A wrong tray for a person with an allergy can cause serious harm. Six months ago, the management created a required field "allergies" at admission and a double check of the trays, with two ticks. The numbers are invented.

- Wrong trays reported: 7 a month before, 3 a month after. Over the same period, reporting stopped being anonymous.
- Both ticks appear on 97% of trays. In a sample of 200, the gap between the first and second tick was under 5 seconds in 160.
- The "allergies" field is filled in on 100% of records. Before, it was on 71%. The text "none" went from 40% to 68% of records.
- A dietitian visited 50 people whose record said "none". Nine reported some food allergy.
- A supplier offers a camera that identifies wrong trays, with "99% accuracy". An internal count estimates 6 wrong trays a day, of every kind. Each stop of the belt takes 4 minutes.
- The management wants to publish "errors down by 57%" and buy the camera.

Write up to two pages to the management: (1) what the numbers allow you to say; (2) what is wrong with each control; (3) what you think of the camera; (4) what to do, with an owner, a price and a condition for review.
:::

::: solucao A defensible answer, with comments
**(1) The numbers.** The fall from 7 to 3 cannot be published as an improvement. Reporting stopped being anonymous over the same period, and that alone may explain the fall. The internal count estimates 6 wrong trays a **day**; the reports were 7 a **month**. The reporting system never saw most of the errors, and now it sees fewer.

**(2) The controls.** The required field produced filled-in forms, and not information. Before, 29% of records said, by their emptiness, "nobody asked". Now they say "none", and whoever reads that believes it. Nine in fifty is 18%. The confidence interval is wide, from some 10% to 31%, and even the lowest value is alarming. The control created a defect worse than the original one.

The double check is copying in at least 160 of 200. Under five seconds is not time enough to read two labels. The 97% of ticks measure obedience.

**(3) The camera.** Suppose "99% accuracy" holds for right and wrong trays. It would catch 5.9 of the 6 wrong ones and stop 11.9 of the 1,194 right ones. That is 18 stops a day, 72 minutes of the belt, and one in every three would be justified. It may be worth it, given the possible harm, as long as the kitchen can cope. The larger problem is another: the camera compares the tray with the record. If the record says "none" for somebody with an allergy, it confirms the wrong tray. It is the expensive version of Fábio's shorter rule.

**(4) What to do.** Start at the source. The field now has three answers: "yes, which", "I asked and there is none", "I have not asked yet". The third is accepted and creates a task for the dietitians, with a two-hour deadline; until then, the tray goes out without the foods that most often cause allergy. The second check becomes blind: the person reads the tray, writes what she sees and only then does the system compare it with the record. Reporting becomes anonymous again. **Owner:** the head of dietetics, with a deputy. **Test of life:** one rabbit tray per shift, taken out before it leaves the kitchen. **Price:** interviews for the "I have not asked yet" queue, some plainer meals in the first hours and a published number that will get **worse** before it gets better. **Review:** in 60 days, with a new visit to 50 people. The camera returns to the agenda if the record is reliable and assembly errors remain.

**Another answer also stands:** buy the camera now, as a temporary barrier against assembly errors, while the record is put right. It costs more and gives earlier protection in the cases where the record is correct. You have to say, in writing, what it does not see.

**What the answer has to admit.** We do not know how many of the 6 wrong trays a day involve an allergy. And the nine people reported an allergy; some may have an intolerance or an imprecise memory. When in doubt, the cost of treating it as an allergy is a dull meal.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Fall of 57% | Celebrates | Notices the end of anonymity | Compares reports per month with the estimate per day |
| Required field | "It is at 100%" | Sees the jump in "none" | Explains that the blank informed and that the false entry misleads |
| Double check | "97% comply" | Suspects the 5 seconds | Redesigns it to be blind |
| Camera | Accepts the 99% | Works out the unfair stops | Realises that it inherits the record's error |
| Decision | "Train the team" | Acts at the source | Gives an owner, a test, a price and a review, and warns that the number will get worse |

## A research project that fits in one term
**Question.** Does a refusal that explains the rule and offers a way out reduce shortcuts, compared with a curt refusal?

**Method.** An experiment with random allocation in the internal ordering system of an organisation that agrees to take part. Half the refusals show the present message. The other half answer this lesson's four questions. The draw is by department, and not by person, because colleagues talk.

**Data.** Time until the correct order; fraction of orders redone by another route within 24 hours; use of the emergency route; refusals without good reason that came to light. The first three come from the system log.

**Analysis.** Difference between the groups, with an interval that takes the departments into account. Register beforehand which measure is the main one.

**Threats to validity.** The most common shortcut may be the phone, which the system does not record: add a week of notes in Purchasing. The novelty of the message may only pay off at the start. And an organisation that agrees to be studied already takes better care of its users.

**Ethics.** Nobody is assessed on the shortcuts they used. Say so in writing, beforehand.

# lembrar
## What is in dispute today
**Lock or warning.** In the review by Powers and colleagues, the lock beat the warning in three of four direct comparisons [@powers2018]. The trial by Strom and colleagues shows why that does not close the conversation [@strom2010]. A lock decides for every future case on the day it is designed. A middle way is available, the lock with a key: it stops, and an identified person can open it, with a reason. The price is somebody on duty.

**Is the ladder theory or custom?** It ranks controls by their supposed strength. Liberati and colleagues say that evidence is lacking that the order holds in settings such as healthcare [@liberati2017]. The case of the voting machine, in which weak cues had an enormous effect, supports them. So does the case of the pin, in which the strong barrier failed in silence. What nobody has shown, as far as we know, is a better order.

**Artificial intelligence as the checker.** It is cheap, does not tire and reads the whole label. Three questions in this lesson apply without any change. Is it independent, or does it receive the first person's answer along with the order? When it does not know, does it say so, or does it answer with the same confidence? And what is its rabbit order, repeated at every change of version? Switching models helps less than it seems. Elliot Kim and colleagues compared hundreds of language models and saw, in one of the sets of questions, that two models that are both wrong give the same wrong answer about 60% of the time, when chance would give a third. Among the more accurate models, the errors are even more alike [@kim2025]. These are multiple-choice questions and CVs, and not trays or orders. The copying theorem says what to expect: with correlated misses, the second check is worth little.

## Three open questions and how to investigate each one
::: aberto When does checking in pairs help?
**Why it is open:** Westbrook and colleagues saw almost no independent checks, and so could not measure their effect [@westbrook2021].
**Method:** random allocation by ward between the usual check and a blind check, in which the second person records before seeing.
**Data:** errors found by direct observation, with observers who do not know the group; minutes spent.
**Threat:** being observed changes behaviour, and blindness may wear off over time.
**What would change the conclusion:** if the blind version does not reduce errors either, the time should go to another barrier.
:::

::: aberto How do you look after a control to the end?
**Why it is open:** Vidor and Saurin point to maintenance and withdrawal as phases missing from the guides, and to the lack of indicators of effectiveness [@vidor2011, p. 363].
**Method:** follow a set of controls in several organisations for a year, with periodic tests and a record of each change.
**Data:** time to the first silent failure; time until somebody notices; unused controls that are still switched on.
**Threat:** the study itself reminds people to look after them.
**What would change the conclusion:** if silent failures are rare, the test of life can be yearly, and not weekly.
:::

::: aberto Who pays for the unfair refusals?
**Why it is open:** Powers and colleagues ask that studies should also report the unintended effects of locks [@powers2018]. Fujiwara showed that the error of a process can fall mainly on those with less schooling [@fujiwara2015]; the reverse question, of who bears the error of the control, is the one we propose.
**Method:** in a system with recorded refusals, draw a random sample and reassess each one blind.
**Data:** fraction of refusals without good reason by region, age, language or access channel.
**Threat:** people who gave up after the refusal do not come back to be counted.
**What would change the conclusion:** if unfair refusals are evenly spread, the adjustment is technical; if not, it is also a matter of justice.
:::

## Take this into Monday morning
Choose a control your team considers settled. Then:

1. Ask four people, at different levels, who looks after it. Compare the answers.
2. Prepare a rabbit order, with permission, and see whether it is blocked.
3. Count, over the last month, the refusals and the refusals with good reason.
4. Find out what it does with a case it does not know. If the answer is "it accepts", there is already a task.
5. Look for the shortcut, and thank whoever shows it to you.
6. Write down the condition under which it should be withdrawn.

**When not to use a barrier.** When nobody knows what the right answer is: there, information or conversation is missing. When the error is cheap and can be undone in one click: a good "undo" is worth more than a lock. When stopping may cost more than the error and there is nobody to answer: warn and let people decide. And when the barrier is a way of not having to talk about workload: exhausted people make errors in places no form foresaw.
