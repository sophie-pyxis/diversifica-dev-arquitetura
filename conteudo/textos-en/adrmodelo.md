# ideia
## Complete means that someone else can retrace the path
The word "complete" is misleading. It suggests a form with every field filled in. There is a more useful meaning, and it can be tested.

::: definicao Complete record
A decision record is complete when a competent person who took no part can do one of two things using only the text: arrive at the same choice, or point to the exact sentence they disagree with.
:::

The definition belongs to this lesson. Notice what it does not ask for. It does not ask the person to agree. It does not ask for the choice to have been a good one. It asks for disagreement to have an **address**: "I accept everything except that the table goes wrong seventy times a year". With an address, the conversation takes ten minutes. Without one, it starts again from zero.

The definition also tells you what to cut. Remove a sentence and ask whether the person can still retrace the path. If they can, the sentence was decoration or belonged in another document. The right text is the smallest one that still passes the test.

The lesson [aula:adr] explained why we record decisions and what each part holds. The work here is different: to **build** a whole record, from the first conversation to the review condition, and to show where each number comes from.

## A record is an argument, and of a particular kind
Three options, pros, cons, a choice. What kind of reasoning is that? It proves nothing, in the mathematical sense. Every line may be true, and a sensible person may still prefer another option.

Informal logic, the area of philosophy that studies everyday arguments, has a name for it. A **conductive** argument gathers reasons that do not settle the matter one by one. It is good when it gathers enough of them to support the conclusion without proving it decisively [@groarke2026, section 4.1]. The idea has critics, and the encyclopedia itself cites them. Even so, it describes an ADR better than the word "proof" does.

Two tools from that field are useful straight away.

The first is a test with three questions for each reason [@groarke2026, section 4.1]:

| question | applied to "disagreed 14 times this year" |
|---|---|
| is it acceptable? | can someone check the count? |
| is it relevant? | does a mismatch have anything to do with *where* the fee is worked out? |
| is it sufficient? | do 14 mismatches cost more than keeping a service running? |

The third question is the one most often missing from records. A fact can be true and to the point and still be too small to hold up the choice.

The second tool is a distinction made by the philosopher Ralph Johnson. A set of reasons in favour of a conclusion is the core of an argument. It becomes whole only when it deals with other points of view and with objections [@groarke2026, section 3]. In an ADR, that second layer has a fixed place: **the rejected options**. Without them, what you have is a set of compliments.

## Deliberating, persuading, negotiating
The same text can serve different conversations, and each has its own rules. Douglas Walton and Erik Krabbe separated seven types of dialogue by what the participants are trying to achieve [@groarke2026, section 3]. Three of them compete for the page of an ADR:

| type | the underlying question | what counts as good behaviour |
|---|---|---|
| deliberation | what should we do? | bringing up what counts against your own preference |
| persuasion | how do I convince you? | choosing the best arguments for my side |
| negotiation | what does each side get? | protecting your own interest without lying |

The first two columns summarise the source. The third is this lesson's reading.

A record that helps the future is one of **deliberation**. The same document, used to obtain a budget, turns into persuasion: the rejected options shrink, and the cost of the chosen one moves to a footnote. Used to share out work between departments, it turns into negotiation, and what goes missing is who gave up what.

None of the three is dishonest. The problem is the **unannounced switch**. Someone who reads a piece of persuasion believing it to be a deliberation trusts it too much. If you need to convince people, write another text, under another name, and point to the record.

## The whole decision in one sentence
Before the page, it is worth trying the sentence. Olaf Zimmermann proposed a six-part format that he calls Y, because the drawing looks like the letter and the name sounds like "why" [@zimmermann2020]. With the co-operative's case:

::: exemplo The fee in six parts
**In the context of** working out the fee in the app, on the website and at the counter, **facing** the need to show the same amount in all three, **we decided for** a single fee service **and neglected** the rule copied into each channel and the price table for the day, **to achieve** one amount per delivery, **accepting that** all three channels come to depend on the service.
:::

The format was born of a complaint. Managers sponsoring a project did not want to read long documents and asked for each decision on a single slide [@zimmermann2020]. The sentence works as a draft and as a summary. As a record, it lacks what allows checking: who, when, how much, and what would make you turn back.

Use it as an **entry test**. If the team cannot finish "and neglected", there is no decision to record yet. If it cannot finish "accepting that", nobody has looked for the price.

## Where the rule of three options comes from
"Bring three options" circulates as office wisdom. It is worth looking at what lies behind it, because the origin tells you when the rule fits.

**Environmental law got there first.** In Brazil, a 1986 resolution requires the impact study to cover every alternative of technology and location and to compare them with the hypothesis of **not carrying out the project** [@conama1986, art. 5]. In the United States, the law asks for a reasonable range of alternatives that are feasible and meet the purpose, with an analysis of what happens if nothing is done [@usc4332].

**So did public procurement.** The Brazilian procurement law defines the market survey as an analysis of the possible alternatives, with a technical and economic justification of the choice [@lei14133, art. 18, § 1, V].

**The British Treasury gives a number.** Its 2026 guide to appraising projects recommends a shortlist of **around five** options. The stated reason is that decision makers should receive genuine choices rather than an outcome settled in advance. The five include the current situation, which always goes in even if it does not meet the objective, and a minimum option, which meets the objective and stops there [@greenbook2026, p. 26].

```svg alt="Four cards with what each rule asks for: Brazil 1986, every alternative and doing nothing; United States, a reasonable range and doing nothing; Brazil 2021, possible alternatives with justification; United Kingdom 2026, around five, including the current situation" legenda="Four public rules from different fields. Three of them require a comparison with leaving things as they are, and only one gives a number."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="12" y="12" width="376" height="68" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="35" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Brazil, 1986: environmental impact</text><text x="26" y="55" font-size="15" text-anchor="start" fill="#e6edf3">every alternative</text><text x="26" y="73" font-size="15" text-anchor="start" fill="#b9c5d2">compared with not building at all</text><rect x="12" y="92" width="376" height="68" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="26" y="115" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">United States: environmental impact</text><text x="26" y="135" font-size="15" text-anchor="start" fill="#e6edf3">a reasonable range of alternatives</text><text x="26" y="153" font-size="15" text-anchor="start" fill="#b9c5d2">looks at what happens if nothing is done</text><rect x="12" y="172" width="376" height="68" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="26" y="195" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Brazil, 2021: public procurement</text><text x="26" y="215" font-size="15" text-anchor="start" fill="#e6edf3">the possible alternatives</text><text x="26" y="233" font-size="15" text-anchor="start" fill="#b9c5d2">technical and economic justification</text><rect x="12" y="252" width="376" height="68" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="26" y="275" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">United Kingdom, 2026: public projects</text><text x="26" y="295" font-size="15" text-anchor="start" fill="#e6edf3">around five options</text><text x="26" y="313" font-size="15" text-anchor="start" fill="#b9c5d2">the current situation is always in</text></svg>
```

None of these rules says "three". The number is a practical agreement for a small decision: the current situation, the preferred idea and one serious rival. It is the minimum that stops a "yes or no?" question from dressing up as a choice.

And do more options help? There are clues, of varying quality. Paul Nutt studied 356 decisions in medium and large organisations in the United States and Canada. He reported that half of them failed, and linked the failures to managers who imposed a solution, limited the search for alternatives and used power to carry it through [@nutt1999]. John Ruple and Mark Capone analysed impact statements for oil and gas fields in four American states: those that considered more alternatives ended with larger reductions in environmental impact [@ruple2016].

Both studies show an association. A team with time, money and openness probably studies more options **and** decides better for other reasons. We read the abstracts of these two works, not the full texts. The section "Watch it unfold" offers an argument that does not depend on them.

## Staying as you are is an option and also a yardstick
The first option in ADR 12 is the rule copied into all three channels. It is what the co-operative already does. It plays two parts that are best kept separate.

As an **option**, it may win. If the mismatches cost little, the best decision is to build nothing, and recording that stops the idea from coming back every six months.

As a **yardstick**, it gives meaning to the others. "The service costs 15,600 a year" says nothing on its own. "It costs 15,600, and the mismatches cost 30,240" does. The British guide carries the current situation through to the end of the analysis for exactly this reason, as a benchmark [@greenbook2026, p. 26].

One caution: "as we are" does not mean "as we are today". It means what happens **from now on** if nobody acts. If the co-operative is opening a fourth channel in August, the copied rule will have four copies. That is the future that belongs in the comparison.

## What medicine learnt about giving someone options
Whoever writes an ADR decides what another person will know. Doctors live with that problem at much higher stakes, and a court has already drawn the rule.

In 2015, the Supreme Court of the United Kingdom judged the case of a pregnant woman with diabetes. The doctor acknowledged a risk of 9% to 10% of a complication in a vaginal birth and did not mention it. Her explanation was that, in her estimation, the risk of a *grave* problem for the baby was very small [@montgomery2015]. The court held that there is a duty to take care that the patient is aware of the material risks of the recommended treatment **and of any reasonable alternatives**. A risk is material if a person in her position would attach significance to it, or if the doctor should know that she in particular would [@montgomery2015, § 87].

The same judgment adds the limit. The duty is not fulfilled by bombarding the patient with technical information, and still less by routinely asking for a signature on a form [@montgomery2015, § 90].

Translated into a record, with the proviso that the comparison is the lesson's and not the court's:

- **What to include is judged from the reader's side.** The co-operative's counter cares about "what do I tell the customer when the service goes down?". If the record speaks only of latency, it has left out the risk that is material to them.
- **Leaving something out in good faith is still leaving it out.** "I thought it wasn't serious" is a decision taken in the other person's place.
- **Twenty pages do not inform more than one.** They inform less.

# imagine
## What the gate minutes get right
The second set of minutes is five lines long and works for the building because it holds three things: what there was to choose from, the reason that broke the tie, and the sign that the choice has run its course. Notice the "more expensive". Whoever wrote it recorded the weak point of their own decision, and that is what prevents an accusation two years later.

The reason, "because it opens in a power cut", is also good in a quiet way. It is a fact about the gate tied to a need of the building. If someone installs a generator, the reason disappears, and you can see that it has disappeared.

## Where they mislead
**Quotes arrive ready to compare.** Three suppliers answer the same request. In architecture, options are born crooked: one is a product, another is a way of organising the team, the third is a rumour heard at a talk. Putting them on the same yardstick is most of the work, and the minutes do not show it.

**The gate has a list price.** The cost of a fee service is an estimate made by the people who want to build it.

**The minutes do not say who was absent.** Perhaps the resident who uses a wheelchair would have asked for a fourth option, one that opens automatically. A list of options looks neutral and is already a decision. We shall come back to this.

**Who chose the condition "2,000 a year"?** It may be half the price of a new gate, and then it makes sense. It may be a number that sounded right. The minutes do not say, and two years from now someone will argue about whether 1,900 is "nearly". A limit with the sum beside it ends that argument. In the section "Watch it unfold", it comes out of the comparison between the options.

# preveja
## How many options does an official document usually hold?
Since 1986, Brazilian law has required the environmental study to compare alternatives and to include the hypothesis of not building. Before you read the numbers, make your prediction: out of 57 studies of power transmission lines, how many included the option of not building?

Karen Guimarães answered that in a dissertation at the Federal University of Itajubá, using studies held in the public repository of Ibama, the federal environmental agency. It was **14** [@guimaraes2024, p. 65]. The other 43, three in every four, left out a mandatory part [@guimaraes2024, p. 61].

The rest of the picture matters to anyone who writes records:

- On average there were 2.6 route options per study [@guimaraes2024, p. 62]. In 48 of them, the number was two or three [@guimaraes2024, p. 64].
- Only 14 compared technology options. And in those there were always two [@guimaraes2024, p. 64].
- Only 3 of the 57 included all three families: not building, another route, another technology [@guimaraes2024, p. 65].
- The option of not building, when it appeared, **always came last** [@guimaraes2024, p. 66]. Only 5 of the 57 treated it as a real possibility [@guimaraes2024, p. 74].

```svg alt="Bars with the count in 57 studies: another route 56, another technology 14, not building 14, not building taken seriously 5" legenda="Each bar counts how many of the 57 studies included that kind of option. The gap between the last two bars is the distance between mentioning and analysing."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Another route</text><rect x="16" y="33" width="330" height="20" rx="4" fill="#1b2430"/><rect x="16" y="33" width="324" height="20" rx="4" fill="#6aaeff"/><text x="356" y="49" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">56</text><text x="16" y="78" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Another technology</text><rect x="16" y="85" width="330" height="20" rx="4" fill="#1b2430"/><rect x="16" y="85" width="81" height="20" rx="4" fill="#c084fc"/><text x="356" y="101" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">14</text><text x="16" y="130" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Not building</text><rect x="16" y="137" width="330" height="20" rx="4" fill="#1b2430"/><rect x="16" y="137" width="81" height="20" rx="4" fill="#facc15"/><text x="356" y="153" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">14</text><text x="16" y="182" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Not building, taken seriously</text><rect x="16" y="189" width="330" height="20" rx="4" fill="#1b2430"/><rect x="16" y="189" width="29" height="20" rx="4" fill="#fb8b8b"/><text x="356" y="205" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">5</text><text x="16" y="250" font-size="15" text-anchor="start" fill="#b9c5d2">out of 57 studies of transmission lines</text></svg>
```

The pattern has an explanation that does not depend on bad faith. The author points out that the need for the line and much of the project are settled in planning stages that come before licensing [@guimaraes2024, p. 63]. When the study begins, the big decision has already been made. **The options that remain are variations on the choice.**

You can recognise the same shape in a software team. "We will use a queue. Alternative 1: supplier X's queue. Alternative 2: supplier Y's." There are two options on the page and none about what mattered, whether to use a queue at all.

Another study, covering several kinds of project in the state of São Paulo, found a different proportion. Natália Mattos, at the University of São Paulo, reports that about 23% did not include the hypothesis of not building, and that about 46% offered no alternative location at all [@mattos2019, p. 90]. The distance between 75% and 23% is a warning that the number depends on the sector, the agency and the period. The two agree on another point: when the option of not building appears, it tends to be shallow.

## The current option scores points for being current
In 1988, William Samuelson and Richard Zeckhauser showed that people choose an option more often when it is described as the current situation. In 2021, a team repeated four scenarios from the original study with 311 and 316 participants, with the plan registered beforehand. The effect appeared in three of the four. In the scenario about the colour of a car, it hardly appeared at all [@xiao2021, p. 1].

In one of the scenarios, about dividing a budget, the smallest odds ratio between "this is the current one" and "the current one is another" was 2.47, with a 95% interval from 1.37 to 4.44 [@xiao2021, p. 9]. In words: calling an option the current one raised demand for it a good deal. These are people answering an online questionnaire about imaginary money. A team that suffers from the copied rule every week may react the other way.

The lesson for the page is about wording. Describe the current situation in the same format as the others: what it gains, what it costs, in numbers. Do not call it "living with the pain" or "the safe option". Both phrases cast a vote.

## "Probably" does not say how much
The consequence "there will probably be more calls to the counter" sounds clear. Bonnie Wintle and colleagues measured how far from clear it is. In an experiment with 924 people, participants read sentences with terms such as "unlikely" and "very likely". Without help, the range they imagined matched the intended one 32% of the time, on average. A table of equivalents one click away helped little. What worked was putting the **range in brackets, in the sentence itself**: 66% [@wintle2019].

The study used members of the general public and sentences from intelligence reports, with funding from an agency in that field. Even so, the change costs five characters. Write "probably (60% to 80%)". Anyone who disagrees will disagree with the number, and that is already a better conversation.

## The prediction that fails most often is about the chosen option
Ask a team to estimate the three options and pick the best. A year later, compare the chosen one with what was promised of it. On average it will have fallen short, **even if nobody exaggerated**. It looks like bad luck. It is arithmetic, and the next section shows the sum.

# rodar
## Where the number 40 comes from
ADR 12 calls for a review if the service is down for more than 40 minutes in a month. Why 40, and not 30 or 120? In many records, the number in the trigger is a round guess. Here it comes out of a sum, and the sum uses the costs that are already in the options.

The values are invented. Each mismatch affects 120 orders, and putting each one right costs £18 in refunds and support. The service costs £900 a month to run, plus £4,800 a year to pay for building it. Every minute of downtime costs £30 in lost orders. The table for the day costs £1,200 a year. On the 70 days when rain changes the price in the afternoon, 25 orders go out with the wrong amount.

The service adds three amounts: 12 × 900 = 10,800 to operate it, 4,800 for building it and 12 × 30 = 360 a year for each minute down per month. The copied rule costs 14 × 120 × 18 = 30,240. The table costs 1,200 + 70 × 25 × 18 = 32,700. In pounds per year:

| minutes down per month | copied rule | single service | table for the day |
|---|---|---|---|
| 0 | 30,240 | 15,600 | 32,700 |
| 12 | 30,240 | 19,920 | 32,700 |
| 30 | 30,240 | 26,400 | 32,700 |
| 40 | 30,240 | 30,000 | 32,700 |
| 41 | 30,240 | 30,360 | 32,700 |
| 60 | 30,240 | 37,200 | 32,700 |

The point where it draws level with the copied rule takes one line: (30,240 − 15,600) ÷ 360 = 14,640 ÷ 360 = **40.7 minutes a month**.

Read down the columns. The copied rule always costs the same. So does the table. Only the service changes with downtime, and it crosses the line of the copied rule a little after 40 minutes a month.

**The trigger is the point at which the chosen option draws level with the runner-up.** It did not come from an operations manual. It came from the comparison. That is why the last line of the record can be written only once the costs of the options are on the page.

```svg alt="Chart of yearly cost by minutes down per month: the service line rises from 15.6 thousand and crosses the copied rule, at 30.2 thousand, at 41 minutes; the table stays at 32.7 thousand" legenda="Across, minutes down per month. Up, cost per year in thousands. To the left of the crossing the service is the cheapest. To the right, the copied rule is."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M64 36V232H372" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="56" y="237" font-size="15" text-anchor="end" fill="#b9c5d2">10k</text><text x="56" y="167" font-size="15" text-anchor="end" fill="#b9c5d2">20k</text><text x="56" y="97" font-size="15" text-anchor="end" fill="#b9c5d2">30k</text><text x="64.0" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">0</text><text x="162.0" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">20</text><text x="260.0" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">40</text><text x="358.0" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">60</text><path d="M64 73H358" stroke="#facc15" stroke-width="3" stroke-dasharray="4 5"/><path d="M64 90H358" stroke="#94a3b8" stroke-width="3" stroke-dasharray="12 5"/><path d="M64 193L358 42" stroke="#34d399" stroke-width="4"/><path d="M263 90V232" stroke="#f472b6" stroke-width="2" stroke-dasharray="3 4"/><circle cx="263" cy="90" r="7" fill="#f472b6"/><text x="72" y="64.09999999999997" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">table for the day</text><text x="72" y="110.32000000000002" font-size="15" text-anchor="start" fill="#cbd5e1" font-weight="700">copied rule</text><text x="132.60000000000002" y="196.8" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">single service</text><text x="271.43000000000006" y="214" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">41 minutes</text><text x="218" y="276" font-size="15" text-anchor="middle" fill="#b9c5d2">minutes down per month</text></svg>
```

## The other two conditions come from the same place
The architecture part of this lesson gives three reasons for a review: downtime, only one channel being left, and prices becoming fixed for the month. Check each one in the sum, on paper or in a spreadsheet.

- **Only one channel.** Change the 14 mismatches to 0. Without three copies there is no mismatch, and the copied rule costs nothing.
- **Fixed price for the month.** Change the 70 days of rain to 0. The table then costs 1,200 and wins comfortably.

Each condition is a number that, if it moves, changes who comes first. You can do this for all of them at once.

## Which number really decides?
The comparison between the service and the copied rule depends on seven numbers. For each one, with the others held still, we look for the value at which the service's lead falls to zero.

Today the service is ahead by 30,240 − 19,920 = 10,320 pounds a year. The question, for each number, is how far it has to move to eat up that lead. Two examples worked by hand:

- **Mismatches.** Each one costs 120 × 18 = 2,160. The copied rule draws level with the service at 19,920 ÷ 2,160 = 9.2 mismatches a year.
- **Running cost.** Each extra pound a month costs 12 a year. The lead vanishes with 10,320 ÷ 12 = 860 pounds more a month, that is, at 900 + 860 = 1,760.

All seven, with the same sum:

| number | today | turns at | how many times today's |
|---|---|---|---|
| mismatches per year | 14 | 9.2 | 0.7 |
| orders per mismatch | 120 | 79 | 0.7 |
| correction per order, in pounds | 18 | 11.9 | 0.7 |
| running cost per month, in pounds | 900 | 1,760 | 2.0 |
| building cost per year, in pounds | 4,800 | 15,120 | 3.1 |
| minutes down per month | 12 | 40.7 | 3.4 |
| loss per minute, in pounds | 30 | 101.7 | 3.4 |

The last column says how many times the number must grow or shrink to turn the decision. Close to 1 is fragile. Far from 1 has room to spare.

The result goes against the record's own intuition. The team worries about downtime, which would have to more than **triple**. The decision depends far more on the size of the problem: if there are 9 mismatches a year instead of 14, the copied rule draws level. The same goes for the 120 orders and the £18.

Two different tasks follow, and they are often confused:

- **Before accepting**, check the fragile numbers. Did someone count the 14 mismatches, or is it the memory of whoever suffered most from them? An hour with the refund notes is worth more here than a week studying availability.
- **After accepting**, watch what can still be seen. Once the service is running, the mismatches vanish and nobody can count them any more. The problem that justified the decision has become invisible because of it. What is left to watch is the cost, which is downtime.

The second point explains a common unease. Two years later someone looks at the service, sees only the cost and asks what it is for. **The context in the record is the only evidence that the problem existed.**

The method has a limit: it moves one number at a time. If three of them are slightly wrong in the same direction, the turning point comes sooner. With 12 mismatches, 105 orders and £16, all close to the values used, the copied rule costs 20,160 against 19,920 for the service. That is a tie.

The lesson [aula:tradeoff] does a similar sum for weights and scores. The difference is that the unit here is money, and the turning point can be measured in day-to-day operation.

## How often does the trigger go off for nothing?
The break-even sum uses an **average** per month. The trigger looks at **one month**. The two sound alike and are not. A good service, with an average of 20 minutes, can have a bad month.

To find out how often, assume stops that arrive at random, 1.6 a month on average, with lengths that also vary. It is a common, simplified model with invented numbers.

Start with the good service, with stops of 12.5 minutes on average: 1.6 × 12.5 = 20 minutes a month. For each number of stops, multiply the chance of the month having that number by the chance of their adding up to more than 40 minutes.

| stops in the month | chance of happening | chance of adding up to over 40 | the two together |
|---|---|---|---|
| none | 20.2% | 0% | 0% |
| 1 | 32.3% | 4.1% | 1.3% |
| 2 | 25.8% | 17.1% | 4.4% |
| 3 | 13.8% | 38.0% | 5.2% |
| 4 | 5.5% | 60.3% | 3.3% |
| 5 or more | 2.4% | about 81% | 1.9% |

The last column adds up to 1.3 + 4.4 + 5.2 + 3.3 + 1.9 = 16.1%. About 16% of months go over the limit. Over a year, the chance that **none** does is 0.84 multiplied by itself 12 times, about 12%. So the chance of at least one alarm is 88%.

The same sum, with stops twice as long, gives the second row:

| service's monthly average | one month over 40 | any month in 12 |
|---|---|---|
| 20 minutes | 16% | 88% |
| 40 minutes | 38% | over 99% |

A service that is down 20 minutes a month on average, half the limit, goes over 40 in one month out of six. In roughly nine years out of ten, the alarm rings at least once.

Is the trigger wrong? It depends on what it tells you to do. "Review" means opening the sum again, and that costs an hour. "Change the solution" would be another matter. The sentence in the record has to say which. If a review is expensive, use a three-month average, which swings less. The lesson [aula:discordar] works out both errors of an alarm, ringing for nothing and ringing late.

## How much the third option is worth
Back to the rule of three options, now with a sum. Suppose the possible options vary in value and the team estimates them with some error. It chooses the one with the highest score. What changes as the list grows?

We repeated this choice 40,000 times, by random draw, for each length of list. The options are worth 100 on average and differ from one another with a deviation of 10. The estimate misses with a deviation of 15. The numbers are invented, and the table gives the averages:

| options compared | promised, the winner's score | delivered, the true value | let-down |
|---|---|---|---|
| 1 | 100 | 100 | 0 |
| 2 | 110 | 103 | 7 |
| 3 | 115 | 105 | 11 |
| 5 | 121 | 106 | 14 |
| 8 | 126 | 108 | 18 |

The let-down was worked out before rounding: with three options, 115.29 − 104.75 = 10.54.

You can see the effect with dice. Suppose three options that are all worth exactly 100. The score of each is 100 plus the roll of a die, minus 3.5, which is the die's average. Roll three times and keep the highest score. Repeat about twenty times. The highest of three dice averages close to 5, so the winner promises about 101.5 and delivers 100.

The "delivered" column is the true value of the chosen option. With one option, it is worth 100 on average. With two, 103. With three, 105. With eight, 108. **Each extra option helps, and helps less than the one before.** Going from one to three yields 5 points. Going from three to eight yields 3 more, with five analyses to pay for.

This supports the rule of thumb by a different route from the studies: three serious options capture a good part of the gain. It also shows when the rule does not hold. If analysing an option costs half a day and the decision lasts ten years, eight is few. If the options hardly differ from one another, one will do.

The model assumes that the options are drawn independently. Three versions of the same idea count as little more than one. That is what happened in the environmental studies with three routes and no question about the project itself.

## The curse of choosing the best
Now look at the "promised" column, which is the winner's score. It grows faster than what is delivered. With three options, the team expects 115 and receives 105.

Nobody lied. The estimates are right on average. The problem lies in the **act of choosing the largest**: the winner tends to be a good option and, at the same time, an option that was lucky in its estimate. James Smith and Robert Winkler described the effect in 2006 and called it the optimiser's curse [@smith2006]. There is a short proof.

::: teorema Average let-down of the chosen option
Let $\mu_1, \dots, \mu_n$ be the true values of the options and $V_1, \dots, V_n$ unbiased estimates, with $\mathbb{E}[V_i] = \mu_i$. Let $i^*$ be the option with the highest estimate. Then
$$ \mathbb{E}[\mu_{i^*} - V_{i^*}] \le 0 $$
On average, the chosen option is worth at most what was estimated.
:::

::: demonstracao
Let $j$ be the option with the highest true value. It is fixed: it does not depend on how the estimates turn out.

Since $j$ has the highest value, $\mu_{i^*} \le \mu_j$. Since $i^*$ has the highest estimate, $V_{i^*} \ge V_j$. Subtracting,
$$ \mu_{i^*} - V_{i^*} \le \mu_j - V_j $$
This holds in every draw. Taking the average of both sides, the right-hand side becomes $\mu_j - \mathbb{E}[V_j] = 0$.
:::

The inequality is strict whenever there is some chance that the estimate puts another option ahead of the best one. That is the situation of any decision worth recording.

```svg alt="Two lines by number of options: the promised value rises from 100 to 126, the delivered one from 100 to 108; the distance between them grows" legenda="Across, how many options were compared. The upper line is what the team expected from the winner. The lower one is what it received. The distance is the average let-down."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M52 34V222H372" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="44" y="215" font-size="15" text-anchor="end" fill="#b9c5d2">100</text><text x="44" y="155" font-size="15" text-anchor="end" fill="#b9c5d2">110</text><text x="44" y="95" font-size="15" text-anchor="end" fill="#b9c5d2">120</text><text x="66" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="106" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="146" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="226" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">5</text><text x="346" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">8</text><polygon points="66,210 106,149 146,118 226,84 346,56 346,163 226,171 146,182 106,191 66,210" fill="#facc15" fill-opacity=".13"/><polyline points="66,210 106,149 146,118 226,84 346,56" fill="none" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><polyline points="66,210 106,191 146,182 226,171 346,163" fill="none" stroke="#34d399" stroke-width="4"/><circle cx="66" cy="210" r="5" fill="#facc15"/><circle cx="106" cy="149" r="5" fill="#facc15"/><circle cx="146" cy="118" r="5" fill="#facc15"/><circle cx="226" cy="84" r="5" fill="#facc15"/><circle cx="346" cy="56" r="5" fill="#facc15"/><circle cx="66" cy="210" r="5" fill="#34d399"/><circle cx="106" cy="191" r="5" fill="#34d399"/><circle cx="146" cy="182" r="5" fill="#34d399"/><circle cx="226" cy="171" r="5" fill="#34d399"/><circle cx="346" cy="163" r="5" fill="#34d399"/><text x="190" y="74" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">promised</text><text x="250" y="205.29783693843592" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">delivered</text><text x="272" y="136" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">let-down</text><text x="212" y="268" font-size="15" text-anchor="middle" fill="#b9c5d2">options compared</text></svg>
```

What should you do on the page? Three things, all of them cheap.

**Discount the winner.** In the model of the draw there is an exact rule. The expected value of an option, given the score $v$, is $100 + \frac{10^2}{10^2 + 15^2}(v - 100)$. The fraction is 0.31. A score of 115 becomes 104.6. Outside the model the fraction is unknown. The direction is this: the worse the estimate, the closer to the average you should stay.

**Write the consequence as a range, not as the score from the meeting.** "Between 16 and 27 thousand a year" survives the first year. "It will cost 15,600" does not.

**Be wary of narrow wins among many options.** That is where luck weighs most.

And one remark for anyone reading an old record. If the chosen option delivered less than promised, that alone **does not prove** that the choice was bad or that somebody inflated the numbers. The rejected ones would have disappointed too, had they been chosen by the same route.

# linhas
## How the page is born: five drafts in a week
The finished text hides the order in which it was written. Nobody starts with the title and ends with the trigger. The co-operative's case, reconstructed, runs like this:

| day | what Ivo and Dandara had | what was missing |
|---|---|---|
| 2 March | "we need a fee service" | the problem |
| 3 March | 14 mismatches in the year, counted from complaints | the options |
| 5 March | three options, one of them brought by the counter | the costs |
| 9 March | costs side by side, in the same unit | the review |
| 10 March | the whole page | accepting and dating it |

Look at the first day. The conversation began with the **solution**, as it nearly always does. There is no harm in that, provided someone asks "what problem does this solve?" before the solution becomes a title. The context line was the second to be written and the first to be read.

## Line 1: the title states the choice, not the subject
"Work out the delivery fee in a single service" informs someone who reads only the list of files. "Fee" does not. Michael Nygard recommends a short noun phrase [@nygard2011]. Martin Fowler asks for a name that captures the decision [@fowler2026]. Both formats work when the **chosen option** appears there.

The test is the list. Read only the titles of the last twenty records. If you can tell the story of the system from them, they are good.

## Line 2: status, date and people
"Accepted on 10 March 2026, by Dandara and Ivo." That is three pieces of information with different jobs. The status says whether you can still disagree. The date says which world the text is talking about. The names say whom to ask and who answers for it.

A person's name ages badly: in two years they move to another department. Add the role, "Dandara (operations)". The MADR format also separates who was consulted from who was only informed [@madr4]. It is worth doing when the decision reaches people who do not decide. In this case the counter team was consulted, and the record should say so. The line still lacks the **level** of the decision, which says who had to sign. It changes the names on ADR 12, as you will see below.

## Line 3: a fact with a size
"Disagreed 14 times this year" can be checked. The full context adds what makes the number large or small: 120 orders per mismatch, £18 per correction, £30,240 in the year.

That step changes the discussion. Before it, someone says "14 times is a lot", and someone else replies "it's about one a month, we can live with it". They are talking about the same number and do not disagree on anything measurable. After it, the question becomes whether £18 is right.

Two traps live here:

- **Context that has already chosen.** "We need a single source of truth for the fee" describes option B and presents it as a need. In his list of the mistakes he found most often when reviewing real records, Zimmermann warns that the context should not praise any solution [@zimmermann2026]. Compare it with "the three channels show different amounts for the same delivery".
- **Context without a border.** Say what is outside: "this record does not deal with commission rates". The lesson [aula:naoescopo] shows how.

## Lines 4 to 6: three options that answer the same question
Good options are **comparable** and **different**. The two qualities pull in opposite directions.

Comparable means that they answer the same question, at the same level. "A single service", "use the Go language" and "hire two more people" do not make a list. Write the question above them: *where and when is the delivery fee worked out?* If an option does not answer it, it belongs in another record.

Different means that they disagree on something that matters. To produce options like that, the British guide suggests breaking the problem into **categories** and varying the choices within each one [@greenbook2026, p. 27]. With the fee:

| category | choice 1 | choice 2 | choice 3 |
|---|---|---|---|
| where the rule lives | in each channel | in one place | nowhere: a fixed price |
| when it is worked out | on the spot | once a day | once a month |
| who corrects a mismatch | each channel | one team | the customer complains |

Option A is "in each channel, on the spot". B is "in one place, on the spot". C is "in one place, once a day". Looking at the table, a combination appears that nobody had mentioned: **a shared library**, with the rule written in one place and run in each channel. It works offline and creates no single point of failure. The cost is getting all three channels to update the version on the same day.

This fourth option is serious, and it is not in ADR 12. What do you do when you notice it later? If the record is still proposed, include it. If it has been accepted, do not slip it into the old text: the team did not consider it, and pretending otherwise falsifies the testimony. Add a new, dated line: "on 4 April, we noticed the library option; it was not assessed".

## The two verbs of each option
Each option gets a line with what it gains and what it costs. The discipline lies in using **the same criteria** for all. A practical way is to draw a table and forbid empty cells:

| | A: copied | B: single service | C: table for the day |
|---|---|---|---|
| same amount in all three | no | yes | yes, until it rains |
| works offline | yes | no, uses an estimate | yes |
| cost per year | 30,240 | 19,920 | 32,700 |
| who runs it | nobody | Ivo's team | whoever publishes the table |

An empty cell is a question nobody asked. A cell with "good" or "bad" is an opinion without an owner. The table need not go into the record in full. Rows on which all three tie can go, because they do not help you choose.

The figure for option B assumes 12 minutes of downtime a month. It is the team's assumption, with no history behind it, since the service does not exist yet. The record should say "we assume 12".

## Line 7: the decision, with a "because"
"We adopt the single fee service" can be verified. Someone can open the app and see whether it calls the service. What is missing is the hinge that joins the choice to the options: "**because** the mismatches cost more than running the service and its downtime put together, up to about 40 minutes a month".

Among the common mistakes, Zimmermann lists the decision section that repeats the title [@zimmermann2026]. The test is to delete the "because" and see whether any information has gone.

Repeat the option's full name. The section "Break it on purpose" shows what happens with "we chose the second".

## The line the draft did not have: what we do about the accepted cost
The co-operative's decision includes a precaution: each channel keeps the last amount per neighbourhood and says that it is an estimate. That is not a building detail. It is the answer to the main cost of the chosen option. Without it, the £30 per minute of downtime would be far more.

The general rule: **every accepted cost calls for one of three words**. *We reduce it*, and how. *We watch it*, and with what number. *We bear it*, and who does the bearing. A cost with none of the three was listed for show.

## Line 8: the condition that is measured
"Review if the service is down for more than 40 minutes in a month" has four parts: what is measured, the limit, the time window and what happens. The fifth is missing: **who looks**. A trigger with no observer never fires. The lesson [aula:adrvivo] carries on from here.

The trigger warns that the decision went wrong. The author's own practice adds the opposite question: **how will we know, in six months, that it was a good decision?** Not firing is too little, because a service nobody uses does not go down either. At the co-operative, the answer comes from the refund notes. With 14 mismatches of 120 orders, there were 1,680 corrections a year, about 840 per half-year. If six months of the service in use leave that number close to zero, within the expected cost, the decision did what it promised. Written beforehand, the measure cannot be chosen afterwards to please.

```svg alt="The page of ADR 12 with eight lines and two drawn links: from the context to the cost of option A, and from the cost of option B to the review condition" legenda="The curves join lines that have to agree. The blue one joins the problem to the cost of not changing. The pink one joins the accepted cost to the trigger. If one end changes, check the other."
<svg viewBox="0 0 400 352" font-family="system-ui"><rect width="400" height="352" fill="#0f1419"/><rect x="60" y="10" width="280" height="332" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="72" y="20" width="256" height="32" rx="6" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="84" y="41" font-size="15" text-anchor="start" fill="#e6edf3">Title</text><rect x="72" y="60" width="256" height="32" rx="6" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="84" y="81" font-size="15" text-anchor="start" fill="#e6edf3">Status, date and names</text><rect x="72" y="100" width="256" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2.5"/><text x="84" y="121" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Context: 30,240 a year</text><rect x="72" y="140" width="256" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2.5"/><text x="84" y="161" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Option A: costs 30,240</text><rect x="72" y="180" width="256" height="32" rx="6" fill="#0f1419" stroke="#f472b6" stroke-width="2.5"/><text x="84" y="201" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Option B: relies on the service</text><rect x="72" y="220" width="256" height="32" rx="6" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="84" y="241" font-size="15" text-anchor="start" fill="#e6edf3">Option C: wrong when it rains</text><rect x="72" y="260" width="256" height="32" rx="6" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="84" y="281" font-size="15" text-anchor="start" fill="#e6edf3">Decision, with a because</text><rect x="72" y="300" width="256" height="32" rx="6" fill="#0f1419" stroke="#f472b6" stroke-width="2.5"/><text x="84" y="321" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Review if down 40 minutes</text><path d="M72 116H42Q30 116 30 128V144Q30 156 42 156H60" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M70 156l-11 -6v12z" fill="#6aaeff"/><path d="M328 196H358Q370 196 370 208V304Q370 316 358 316H340" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M330 316l11 -6v12z" fill="#f472b6"/></svg>
```

## How sure are you?
Fowler suggests recording how confident the team is in the decision [@fowler2026]. It is the line that meets most resistance, because it looks like weakness. It changes what the future does with the text. "High confidence: the costs come from the refund notes" asks for a strong reason before anyone touches it. "Medium confidence (60% to 70%): we have never run a service that three channels call" invites someone with experience to speak up before the damage.

Say also **what** the uncertainty depends on. In this case, nearly all of it lies in the 12 assumed minutes.

## Eight lines that have to agree
Reviewing does not mean hunting for spelling mistakes. It means checking whether the parts tell the same story. These are the seams that split most often:

| if the text says... | then there must be... |
|---|---|
| a problem with a size, in the context | the same number as the cost of the current situation |
| a criterion used in the decision | that criterion in every option |
| a chosen option | its name, identical, in the title and the decision |
| a cost in the chosen option | the same cost in the consequences |
| an accepted cost | reduce, watch or bear, with a name |
| an assumption | a way of knowing whether it has failed |
| a trigger | a link to a cost or an assumption |
| someone affected, in the consequences | that person or department among those consulted |

The last row is the most revealing. Read the consequences, note who is worse off and look for them in the status line. If support will get more calls and was not consulted, the record has reported its own process.

It takes three minutes and catches the kind of error that a quick read lets through, because each sentence, on its own, is right.

## What the decision touches outside the team
The eight seams check what is written. It remains to look for what nobody wrote. In the author's own practice, a record that affects several teams answers three more questions before it is accepted. The lesson [aula:adr] shows at which level each demand comes in. ADR 12 affects three channels, so they are worth asking:

| question | what came up | what changed on the page |
|---|---|---|
| is there personal data? | the channels would send the full delivery address | the service receives only the neighbourhood, which already sets the price |
| which new door opens? | any program on the network could query the service non-stop | only the three channels may call it |
| what does it cost to exist? | £900 a month, with or without deliveries | nothing: it was already in the sum |

Nobody had been careless. Ivo was looking at the mismatches, and Dandara at the phone. The first two answers fit into one sentence of the consequences, and it is in the record below.

### Who signs ADR 12
The three questions come from the level. In the author's five-level model, explained in [aula:adr], the question that chooses it is "who changes together?". The app, the website and the counter have different teams. It is level 3, platform.

On the afternoon of 9 March, Dandara read the draft aloud: "by Dandara and Ivo". Then she asked: "Ivo, you proposed it. Do you approve it as well?". Ivo thought it was a formality. "If I were against it, would your signature be enough to get it through?", she insisted. It would not, and neither would hers alone. At level 3, architecture approves. The co-operative has no department with that name. It has Jorge, who looks after the links between the three channels, and the role is his. He read the page in twenty minutes and asked one question: who else can call this service?

| what level 3 asks for | where it is in ADR 12 |
|---|---|
| comments open to the neighbours | from 5 to 9 March; the price table for the day was born there, at the counter |
| basic cost | £900 a month to run and £4,800 a year for the build |
| attack surface | only the three channels may call the service |
| personal data, already asked at level 2 | only the neighbourhood leaves the channel |
| approval by architecture | Jorge, with Dandara for operations |

The level also says what **not** to write. Total cost over three years and a privacy analysis are demands of level 4. Putting them here would add two pages about a service that costs £900 a month. ADR 12 would move up to 4 if the co-operative handed the fee calculation to a supplier, on a long contract: going back would then be costly, and business management would have to sign.

In [adr_hub](https://github.com/sophie-pyxis/adr_hub), the author's published project, Dandara's question is a rule: the program refuses acceptance by whoever proposed, at any level. It does not know, though, that level 3 calls for architecture. That stays with whoever reads.

## The whole record
**ADR 12: work out the delivery fee in a single service**

**Level.** 3, platform: three channels change together.

**Status.** Proposed by Ivo (technology). Accepted on 10 March 2026 by Jorge (architecture) and Dandara (operations). Comments open from 5 to 9 March; the counter team and the support team replied.

**Context.** The app, the website and the counter work out the fee with copies of the same rule. Over the last year, the amounts disagreed 14 times. Each episode affected about 120 orders, at £18 of correction per order: £30,240 in the year. The price changes within the afternoon when it rains, on about 70 days a year. Outside this record: riders' commission.

**Question.** Where and when is the delivery fee worked out?

**Options.** *Rule copied into each channel*, the current situation: nothing new to run; costs the mismatches. *Single fee service*: one amount for everyone; costs about £19,920 a year, assuming 12 minutes of downtime a month, and all three channels come to depend on it. *Price table for the day*, suggested by the counter: works offline; wrong on rainy afternoons, about £32,700 a year.

**Decision.** We adopt the single fee service, because the mismatches cost more than running the service and its downtime put together.

**Consequences.** Better: the same delivery has the same price in all three channels. Worse: a stop hits all three at once. We reduce the damage by keeping the last amount per neighbourhood in each channel, shown as an estimate. The service receives only the delivery neighbourhood, and only the three channels may call it. Ivo's team has one more piece to run. We expect between £16,000 and £27,000 a year.

**Confidence.** Medium, 60% to 70%. The biggest doubt is downtime.

**Review if** the service is down for more than 40 minutes in a month (Ivo checks on the 5th), if only one channel is left, or if the price becomes fixed for the month.

**We will know it was worth it** if, six months after the service goes live, fee corrections fall from about 840 per half-year to fewer than 40. Dandara counts them in the refund notes.

That is about 360 words. The numbers are invented.

## Two days after it was accepted, someone counted eight
ADR 12 was accepted on 10 March. On the 11th, Selma, who leads the website team, read the context and wrote to Dandara: "it wasn't 14 divergences. I counted eight".

The turning-point sum says why the message matters. The service only wins if there are more than 9.2 divergences a year.

| count | copied rule, per year | service, per year | who wins |
|---|---|---|---|
| 14, Dandara's | 14 × 2,160 = 30,240 | 19,920 | the service, by 10,320 |
| 8, Selma's | 8 × 2,160 = 17,280 | 19,920 | the copied rule, by 2,640 |

Both used the same box of refund notes. Neither made anything up.

### Where six cases come from
Selma left out four differences of pence, because "rounding isn't a wrong rule", and two in which the counter typed the wrong neighbourhood. She was the one who wrote the website's rule, three years ago. Reading "they diverged 14 times" in a company document sounds like a defect with her name on it. And the single service takes from her team the part she knows best.

Dandara answers the telephone. For someone who is charged two amounts, pence are two amounts too. And she wants the service, because she is tired.

**Each of them chose the criterion before choosing the number, and reported only the number.** Notice that Ivo has an interest too: his team grows with the service. He had accepted the 14 without asking how it was counted.

### Agreeing on the count before counting
They could have answered "it's already accepted", and the record would have kept a number that was disputed in the corridor. They could have taken the average, 11, which describes nothing. Jorge, who approved the ADR, proposes a path that science has already tried.

Barbara Mellers, Ralph Hertwig and Daniel Kahneman called it **adversarial collaboration**. Hertwig and Kahneman disagreed about an effect. They agreed in advance which tests would settle the matter, and Mellers acted as arbiter. The result proved neither of them entirely right. In the end, the two still **interpreted** the findings differently [@mellers2001]. We read the abstract. It is one case, among three scientists who agreed to take part, and it tells of a method without proving that it always works. Both halves are worth keeping: the agreed test settles the fact, and may not settle the reading.

Jorge asks the two of them to write the criterion without opening the box. It takes twenty minutes: *it counts when someone corrected an amount, for a cause that the single service would avoid*. Only then do they read the 14 notes, each on her own.

The four differences of pence go in, because all of them led to a correction. The two typing errors come out, because the service would have been given the same wrong neighbourhood. That makes **12**. The copied rule costs 25,920. The service still wins, by 6,000, and not by 10,320.

The accepted text doesn't change. A dated note goes in:

::: exemplo The note of 13 March
**Count revised.** By a criterion agreed between Dandara and Selma, there are 12 divergences, not 14. The choice stands: the advantage falls to £6,000 a year, and the turning point is still 9.2. The starting point for "we will know it was worth it" goes from 840 to 720 corrections per half-year. Selma records that, in her reading, four cases were rounding, and that an agreement on decimal places would settle them with no service at all.
:::

**The price of the choice.** It meant three days with an accepted record in doubt, in full view. Had the count come to 9, Ivo would have had to undo in public what he had announced days before, and he agreed to that before he knew. Selma lost the rule, and gained the last sentence of the note, which is an option nobody had listed.

::: exercicio A criterion before the number
Sales says that the system "went down 20 times" in the quarter. The team that runs it says "3". Write the criterion that both could sign **without knowing the result**, say who would count, and what each side would do if it lost.
:::
::: solucao
A possible criterion: "it counts when a sale could not be recorded for more than five minutes, during shop hours, for any cause that operations can fix". One person from each side counts, separately, from the same logs; cases on which they disagree go to a third person, who doesn't know who said what. If it comes close to 20, operations opens a review of the contract. If it comes close to 3, sales looks for the cause of the other 17: the shop's internet, passwords, training.

**Marking, from 0 to 5.** The criterion speaks of the effect on someone, and can be checked (2). It was written before the count (1). Both sides count, and disagreement has somewhere to go (1). Says what each will do if it loses, and what to do with the cases left out (1).
:::

**One step up.** A principal asks, in front of the number that decides: "who counted, and what does that person gain if it's high?". The question also applies to one's own number. A director notices who didn't reply to the call for comments. It was open from 5 to 9 March; the counter and customer service wrote, and the website team didn't. Management had told Selma's team that March was for the campaign and nothing else. The silence had been ordered, and it almost became agreement.

## And when the best decision is not to do it
ADR templates nearly always show someone building something. The most useful record for a team may be the opposite. Here is another, from the same co-operative and equally fictional, in which the current situation wins.

**ADR 13: keep the delivery rota in a spreadsheet**

**Status.** Level 1, operational: only one group uses the spreadsheet, and changing later costs little. Accepted on 2 June 2026 by Dandara (operations), who answers for the rota. Heard: Ivo (technology) and the group that draws it up.

**Context.** Six people draw up the weekly rota for 48 riders in a shared spreadsheet. It takes three hours a week. In five months there were 4 uncovered shifts, none of them caused by a spreadsheet error: they were absences reported late.

**Question.** Where is the week's rota drawn up and consulted?

**Options.** *Spreadsheet*, the current situation: three hours a week and no new cost. *Ready-made rota system*: saves about two hours a week; costs £14,000 a year and asks everyone to install one more app. *A screen inside our own app*: can be consulted where people already are; takes the team seven weeks.

**Decision.** We keep the spreadsheet, because the problem that hurts, absences reported late, would stay the same in the other two.

**Consequences.** Whoever draws up the rota goes on spending three hours a week. We bear that cost; the group was heard on 28 May. The seven weeks go to absence alerts, which is another record.

**Review if** the co-operative goes over 80 people on the rota, or if there are two uncovered shifts in a month because of a spreadsheet error.

Notice how the context did the work. When someone counted the four shifts and looked at the **cause** of each one, the rota system project lost its reason. Without this record, the idea comes back in December with a new brochure. With it, the idea comes back with a question: what has changed in the numbers?

# quebre
## The second option on which list?
"We chose the second" fails because it points to a **position**, and positions change when someone improves the document. The flaw is a cruel one: the person who spoilt the record is the person who added the missing option.

The version with letters looks safer and has the same problem. "Let's go with B" survives the page and does not survive the conversation. Three months later someone writes "since B didn't work" in a message, and another team had a list with another B.

The full name solves almost everything. One case remains: the option whose **name stays and whose content changes**. "Managed database" is one product in 2026 and another in 2028. Record the version, or the date of what was assessed, when the difference matters.

## A 1962 record with four options
On 7 June 1962, Wernher von Braun closed six hours of presentations by reading out an eleven-page recommendation. NASA had to decide how to get to the Moon. The text is published as an appendix to James Hansen's monograph on the subject, and it has almost the shape of an ADR [@hansen1995, remarks].

He begins by saying that all four options are **feasible**, given enough time and money [@hansen1995, remarks, p. 1]. He then puts them in order of preference:

| option | what it had going for it, according to the text | why it did not come first |
|---|---|---|
| rendezvous in lunar orbit | highest confidence of meeting the deadline; a craft split into two simpler parts | **chosen** |
| rendezvous in Earth orbit | an even greater performance margin | more complex and costly; needs two successful launches in a row |
| direct flight with the Saturn C-5 rocket | feasible in the future | too little weight to spare for this decade |
| direct flight with a larger rocket | needed one day, for other planets | a delay of 14 to 24 months, according to the managers asked |

The reasons are on pages 5 to 10 of the remarks. Four qualities are worth copying.

**It defends the options it rejects.** The centre that von Braun ran had given the runner-up more time than any other: six volumes of studies. The text says so, praises the option and explains why it lost [@hansen1995, remarks, p. 5].

**It shows the fear behind its own choice.** The winner required a manoeuvre 240,000 miles from Earth, with no chance of rescue. The text records that the team was sceptical at first for that reason [@hansen1995, remarks, p. 4].

**It gives a loss its remedy.** The weak point of the choice was limited room to grow. The recommendation comes with a second one, a cargo vehicle, to cover that [@hansen1995, remarks, p. 1].

**It says what would bring a rejected option back.** Direct flight would become possible with more powerful engines and with what would be learnt about re-entry [@hansen1995, remarks, p. 6].

## And three things the same record does badly
Admiring a document is a good moment to be suspicious of it.

**It counts money already spent as a reason.** Among the arguments against the larger rocket is that more than a year of work and more than a hundred million dollars would become a total loss [@hansen1995, remarks, p. 10]. That money had already left the till under every option. It does not distinguish the future of any of them. A review of 98 effect sizes of the sunk-cost effect, from studies between 1976 and 2013, found that it exists, that it changes with the type of decision, and that training in economics **does not** reliably reduce it [@roth2014].

The same paragraph mixes this with a good argument: ending contracts would cost hundreds of millions of dollars **from then on**. The difference between the two is the tense of the verb. A cost that is still to come goes into the sum. A cost that has already happened goes into the context, as history.

**The people estimating are the people who would have to do it.** The average delay of 19 months came from a selected group of the centre's own executives [@hansen1995, remarks, p. 10]. The text declares this, which is honest. It is still an estimate by people with an interest in not changing rockets.

**The disagreement was left out.** The remarks speak of two centres reaching identical conclusions. Hansen tells us that many in the audience were taken by surprise, that the decision came from above, and that the president's science adviser was still firmly against it when it was announced on 11 July [@hansen1995]. Anyone reading only the remarks would think there was consensus.

One last caution. We know that the mission succeeded, and that pushes our reading in the document's favour. Success does not prove that the rejections were right. Nobody flew the other three.

## The winning option almost never made the list
The most instructive part of this story happens before the page. The engineer John Houbolt had been defending rendezvous in lunar orbit for more than a year. In November 1961 he wrote directly to the agency's second tier of command, going over the heads of his managers.

The letter complains about how the committees worked. The biggest objection to the idea was that it did not conform to the **ground rules**. First the rules were fixed, he says, and then people asked what it would take to satisfy them [@hansen1995, letter of November 1961, p. 3]. One committee thought it a good idea and dropped it for that reason [@hansen1995, letter of November 1961, p. 2]. Anyone dissatisfied could write a minority report. That, he says, is what he is doing.

This is the version of someone who had lost several meetings, written in anger. Even with that discount, it describes a mechanism that no document template detects. **The list of options is decided by the wording of the problem.** If the wording says "a rocket capable of landing on the Moon and coming back", two spacecraft do not fit into it.

The defence is a question about line 3, asked by someone from outside: *which option does this sentence forbid without saying so?* In the co-operative's case, "the three channels must **work out** the same amount" rules out the published table, in which nobody works anything out.

## How a software project records what it rejected
Git, the program that keeps versions of code, has a public document about changing the function that names every stored file. The old one, SHA-1, had been broken in practice in 2017. The text has four things that this lesson defends, and one flaw.

**Criteria before names.** First comes what the replacement must have: be trustworthy for at least ten years, have 256 bits, exist in high-quality libraries, meet Git's needs. Speed is only a **tie-breaker**. Then come the five contenders and the one picked, with the date [@git2026, section "Choice of Hash"].

**The rejection says what the option had going for it.** An earlier version of the project itself used a single signature for both functions. The document lists four advantages of it before the disadvantages [@git2026, section "Alternatives considered"]. The team turned down an idea of its own, and said why.

**A rejection based on the size of the agreement needed.** Moving everyone on the same day was discarded because large projects would have to co-ordinate people, servers and tools all at once [@git2026, section "Alternatives considered"]. It is a social reason, written without embarrassment in a technical text.

**Credit.** The history at the end names who suggested each change.

**The flaw.** The document says which function won and does not say, there, why the other four lost. It points to the mailing list threads. For someone reading years later, the reason for the main choice is several clicks away, in a long debate. The alternatives for *how* to change are better explained than the ones for *what* to change to.

## Three television standards and a criterion that arrived late
Brazil had its own three-option decision. Between 1994 and 2006 it debated which digital TV standard to adopt: the American, the European or the Japanese one. Renato Cruz reconstructed the process in a thesis at the University of São Paulo, with documents and interviews [@cruz2006].

From the data the thesis gathers, first place changes with the criterion:

| criterion | favoured | source cited in the thesis |
|---|---|---|
| robustness of the signal | Japanese | tests by a university, published in 2000 [@cruz2006, p. 100] |
| price to the consumer | European | study commissioned by the government, 2006 [@cruz2006, p. 101] |
| exports of TV sets | American | the author's analysis [@cruz2006, p. 101 and 223] |

The tests were carried out in partnership with broadcasters' associations, with support from a Japanese manufacturer [@cruz2006, p. 100]. The price study worked out that the basic Japanese set-top box would cost 18% more than the European one [@cruz2006, p. 101]. A record would have put these data side by side, with a note on who paid.

According to the thesis, that did not happen. The government had promised to compare a Brazilian system, created by universities, with the three from abroad. The comparison was not made. Americans and Europeans asked for new tests, because the technology had moved on since 2000. Those were not made either [@cruz2006, p. 223]. In the final stretch a new requirement came in, the building of a chip factory in the country. None of the contenders was in a position to guarantee it, and the thesis reads the requirement as a way of dispelling the appearance of a political decision [@cruz2006, p. 222].

The Japanese standard was chosen as the basis in June 2006. **It may have been a good choice.** The thesis does not prove otherwise, and its author has a clear position. What it shows is the cost of not having the page. Twenty years later, the answer to "why that one?" depends on whom you believe.

Two lessons carry over to the ADR. If the order of the options changes with the criterion, **write that down**: "on price, the other would win; we gave more weight to the signal because...". And note the date on which each criterion came in. A criterion that appears after the scores is suspect, even when it is fair.

## Who wrote the list of options?
The table for the day, the co-operative's option C, came from the counter. Someone who programs would hardly think of a printed sheet. The example is invented; the mechanism has evidence behind it.

Ashley Stava and colleagues examined 108 environmental impact processes in the United States over 22 years. In 78 of them the agency changed alternatives. In 69 of those 78, it credited the change to comments from the public [@stava2025]. In 21 out of 104, the preferred option was replaced, always with credit to the comments. The study counts what the agencies declared, which may overstate their courtesy towards the public. We read the abstract.

In Brazil, in the dissertation on transmission lines, no chapter on alternatives described any participation [@guimaraes2024, p. 93].

The remedy is cheap for a team: before closing the list, put a question to two people who will live with the result and do not decide. "What would you do in our place?" If the answer goes on the list, write down whose it was. It is credit, and it is also traceability.

## A reviewer who asks changes the page
Among the 57 studies of transmission lines, one shows the effect of someone really reading. The comparison of alternatives arrived incomplete, and Ibama asked for more. The second version brought the options redone, with more information. It also brought the old ones, unrevised, next to the new, which left the chapter longer and more confusing [@guimaraes2024, p. 61].

The episode teaches two things. Sending it back works: the information appeared. And the natural response to "not enough detail" is to **add**, not to redo. Whoever reviews an ADR should ask for the replacement in so many words: "replace this line with one that has a number", not "give more detail".

Another case from the same set sits at the opposite extreme. The chapter on alternatives was one page long and said there was nothing to compare, because the line was already running [@guimaraes2024, p. 60]. At least that is honest. A record that says "this had already been decided" helps more than three options assembled to suggest that it had not.

## Where the full record does harm
- **A decision already made.** If the board has chosen, putting together three options is theatre. Write one line of context, "the supplier was set by the board on 3 February", and record the decisions that were left to you.
- **A cheap decision.** The cost of going back is the first yardstick. The lesson [aula:decisao] gives the numbers.
- **Lack of knowledge.** When nobody can estimate, three options with invented costs look more solid than they are. Record a two-week experiment, with what it has to answer.
- **An emergency.** During an incident, act and note the time. The record comes later, with the date on which it was written.
- **As a weapon.** A flawless record can close a conversation that ought to go on. Whoever writes better is not more right for it.

::: limite What we do not know
We did not find, in this search, an experiment comparing teams with full records and teams with minimal ones and measuring how their decisions turned out. The arguments in this lesson come from neighbouring fields, from a model with invented numbers and from cases. The model shows that comparing options helps **if** the estimates carry some information. If they are pure noise, the third option adds nothing but work.
:::

# agora
## A ninety-minute plan
Set aside an hour and a half, with two or three people. If the decision is a large one, repeat the cycle.

1. **Ten minutes: the question.** Write in one sentence what will be decided, without naming any solution. Ask someone from outside: "which option does this sentence forbid?".
2. **Ten minutes: the size of the problem.** A number, a period, a source. If there is none, write "not measured" and who will measure it.
3. **Fifteen minutes: options in silence.** Each person writes their own before speaking. Start with the current situation. Merge those that are the same idea under different names.
4. **Ten minutes: the question for someone who is not in the room.** Ring a person who will live with the result.
5. **Twenty minutes: the table with no empty cells.** The same criteria for all, with units. Mark what is an assumption.
6. **Five minutes: the choice, with a "because".** One sentence, with the option's full name.
7. **Ten minutes: the price.** For each accepted cost, choose *reduce*, *watch* or *bear*.
8. **Five minutes: the tie.** What number would make the runner-up win? That is the trigger. Write who looks and when.
9. **Five minutes: the confidence.** A range, and what it depends on.

Silence in step 3 is not fussiness: whoever speaks first pulls the list their way. The lesson [aula:board] covers the studies on this.

## The blank sheet
Copy it and fill it in. Each line carries the question it answers.

| part | complete the sentence |
|---|---|
| title | verb or choice + object: "work out ... in ..." |
| level | "from 1 to 5, because ... changes together and going back costs ..." |
| status | who proposed, who accepted, with role and date; who was consulted |
| context | "... happens, on this scale, measured here" |
| question | "where, when, how or who ...?" |
| option A | the current situation, from now on |
| options B and C | "gains ...; costs ...; assumes ..." |
| decision | "we adopt ..., because ..." |
| consequences | "better ... for ...; worse ... for ...; we expect between ... and ..." |
| confidence | "from ...% to ...%; depends on ..." |
| review if | "... goes over ... in ...; ... checks on ..." |
| we will know it was worth it | "in six months, ... will have gone from ... to ..., measured in ..." |

If your company already has a template, use theirs and take only the questions with you. Changing templates halfway costs more than a field with an odd name.

## Exercises
::: exercicio Basic: the same question?
A team listed the options for "improving the site's search": (a) change the database; (b) hire a data person; (c) create a separate search index; (d) leave it as it is. Which options answer the same question? Rewrite the question and the list.
:::
::: solucao
(a), (c) and (d) are about how the search works. (b) is about who does it, and fits any of the others. "Improving" is not a question either.

A better version: *where does the site's search look up products, so as to answer in under 1 second?* Options: in the current table, as today; in the current table, with a text index; in a separate search service. Option (a) can come back if the current database has no text index, and that then goes into the context. Hiring becomes a consequence: "the separate service needs someone who knows how to operate it".
:::

::: exercicio Basic: the missing word
A record lists these accepted costs: "the team has to learn the tool"; "reports come out a day late"; "the contract ties us in for 24 months". Complete each one with *reduce*, *watch* or *bear*.
:::
::: solucao
One possible answer. We **reduce** the learning with a two-day course and an experienced person for a month. We **bear** the delay in the reports: the finance department receives them, was consulted on 4 May and accepted. We **watch** the contract: Ana checks usage in twelve months, and below half of what was contracted we start preparing the way out.

The second example teaches the most. "Bear" requires the name of whoever does the bearing. If that person has not been heard, it is not yet the right word.
:::

::: exercicio Intermediate: the right trigger
A school is comparing two ways of sending out reports. Post costs £6 per pupil each time. The portal costs £9,000 a year, plus £40 per family that cannot get in and has to come to the office, each time. There are 800 pupils, one family per pupil, and 4 mailings a year. The school chose the portal, assuming that 5% of families would have trouble. What is the trigger? What else does the record need to say?
:::
::: solucao
Post: 6 × 800 × 4 = £19,200 a year.

Portal: 9,000 + 40 × 800 × p × 4 = 9,000 + 128,000p. With p = 5%, that is £15,400.

Break-even: 9,000 + 128,000p = 19,200, so p = 10,200 ÷ 128,000 = 8.0%. The trigger is "review if more than 8% of families have to come to the office for one mailing", that is, 64 families.

The record has to say **who** these families are. The £40 is the school's cost. The family's cost, half a day's work and the bus fare, was left out of the sum. If those who cannot get in are the poorest, the average hides an injustice. A missing option solves it: the portal for everyone and paper for anyone who asks. It costs 9,000 + 6 × 800 × p × 4, and beats both. Anyone who spotted that option earns full marks.
:::

::: exercicio Advanced: discounting the winner
Four suppliers were assessed. The scores for expected savings, in thousands a year, are 60, 72, 75 and 110. The company's experience with estimates of this kind points to an error with a standard deviation of about 30. The team believes that suppliers like these really differ with a standard deviation of 15 around an average close to 80. What value would you write in the consequences for the one that scored 110? Does the order change? And if only that estimate had been made with a pilot, with an error of 8?
:::
::: solucao
With the formula in the section "Watch it unfold", the fraction is 15² ÷ (15² + 30²) = 225 ÷ 1,125 = 0.20. The expected value is 80 + 0.20 × 30 = **86**. Write "we expect about 86 thousand, not 110 thousand".

The order does not change: with the same fraction for all, shrinking keeps the positions. The others become 76, 78.4 and 79. The lead, which looked like 35 thousand over the runner-up, falls to 7 thousand. A difference in timing or risk may decide.

With a pilot only for the 110, its fraction becomes 225 ÷ (225 + 64) = 0.78, and the expected value goes to 80 + 0.78 × 30 = 103. Notice what happened: the **quality of the estimate** now weighs as much as the score. If the fractions differ, the order can change. An option scoring 95 with a pilot, which becomes 92, would beat one scoring 110 without a pilot, which becomes 86.

The fragile assumption is the average of 80 with a deviation of 15. Where does it come from? Without a history, do the sum with two or three values and say whether the choice holds.
:::

::: exercicio Qualifying: patient records across three clinics
**The case, fictional.** A network with three health centres wants any of them to see the vaccination and allergy history of the people it treats. You have been given:

1. A request from the co-ordinators: "we need a central database".
2. A count: in 60 days, 41 people were seen at a centre other than their usual one. In 9 cases, an allergy recorded at another centre was not seen.
3. An estimate from the system's supplier: a central database in 5 months, £180,000. It was made by the sales department.
4. A note from the nurse at the rural centre: "we lose the internet about two days a month".
5. A short opinion from the legal department: health data is sensitive; access must be limited to those giving care and must leave a trail.
6. A technician's memory: "two years ago they tried a shared spreadsheet, and there was trouble". Nobody knows what kind.

Write the ADR in no more than a page, with three options, and say what you would do before accepting it.
:::
::: solucao
**The question.** The request already brings the solution. The question is *how does the person giving care see vaccinations and allergies recorded at another centre, including without the internet?*

**The context** uses item 2 with care. There were 9 cases in 41, 22%, over 60 days. The number is small and does not say whether anyone was harmed. It is serious enough to act on and too small for a percentage with a decimal place.

**Three defensible options.** *As it is*: each centre with its own system, and the telephone between them. *Central database*: a single source; it stops when the internet goes down, at the rural centre of all places. *Separate systems with a daily copy of allergies and vaccinations*: works offline; shows data up to a day old. A fourth, a paper card kept by the person, deserves a mention. It works with neither network nor system, and depends on the person bringing it.

**The choice** may vary. Whoever picks the daily copy must say that an allergy recorded in the morning will not appear at another centre in the afternoon, and what is done about it: always ask the person. Whoever picks the central database must say what happens on the two days without the internet.

**The trigger** should be tied to the cost of the chosen option. For the daily copy: "review if, in a quarter, there is one consultation in which the previous day's data would have changed the treatment".

**Before accepting.** Ask for a second estimate, because the only one came from the seller. Talk to the team at the rural centre, not only read the note. Find out what went wrong with the spreadsheet: 30 minutes with two people may prevent a repeat. Confirm with the data protection officer who has access and how long the trail is kept. A decision about health data calls for proper legal advice, not a one-line summary.

**Marking, from 0 to 10.** Two points for rewriting the question without the solution. One for including the current situation with its cost. Two for options that deal with the lack of internet. One for marking the estimate as interested. Two for an accepted cost tied to a measurable trigger. One for showing the gap about the spreadsheet without inventing the reason. One for treating access to sensitive data as part of the decision. Anyone who presents the central database with two weak alternatives gets no more than four, even with an elegant text.
:::

## A research project that fits into a semester
**Question.** Does writing the question without the solution increase the variety of options a team produces?

**Method.** Prepare a case in two versions that differ by one sentence. One says "the company needs a central service for X". The other says "X shows different amounts in three places". Assign the versions at random among 40 pairs of practitioners or final-year students. Each pair has 20 minutes to list options. Two people who do not know the version sort the lists into families, using criteria written beforehand.

**Measure.** The number of different families per pair, and whether the current situation is there. Publish the plan before collecting data.

**Threats.** A case on paper has no boss, deadline or history. Pairs of students do not represent teams. Sorting into families is a judgement, so report how far the two people agree. With 40 pairs, only a large effect will show.

**What would change practice.** If the sentence makes no difference, the advice to rewrite the question loses its best reason, and the effort should go elsewhere, such as listening to people from outside.

# lembrar
## So how many options?
::: debate Two, three, five or as many as fit
**At least two.** Zimmermann says that a record with no identified options does not record a decision, and asks for a minimum of two [@zimmermann2026].

**Around five.** The British guide asks for a long list first and then a shortlist of around five, including the current situation and the minimum [@greenbook2026, p. 26].

**All the reasonable ones.** Environmental laws speak of every alternative, in the Brazilian case [@conama1986, art. 5], or of a reasonable range, in the American one [@usc4332].

**When each is right.** The right number depends on three things: how much the options may differ in value, how much it costs to analyse one more, and how long the decision lasts. A twenty-year public project justifies five analyses. One team's ADR, as a rule, does not. The model in the section "Watch it unfold" shows the gain shrinking with each option. It does not say where to stop without your own numbers. The part on which everyone agrees is more useful than the number: **leaving things as they are always goes in**.
:::

## Sum or conversation?
::: debate Should the table have a total?
**Do not add up scores.** The British guide advises against simple weighting and scoring, which it sees as lacking an objective basis and liable to reduce transparency. It allows a more rigorous version, with weights that take the range of variation into account and with an experienced facilitator [@greenbook2026, p. 25]. Zimmermann puts false precision among the tricks to remove from an ADR [@zimmermann2023].

**Add them up, and show the sum.** Part of the architecture evaluation tradition uses weights and scores, and the lesson [aula:tradeoff] explains what that sum assumes.

**When each is right.** When the criteria share a unit, such as money per year in the fee case, adding is ordinary arithmetic. When the units differ, the total hides an exchange rate that somebody chose. In that case, the table with its cells filled in and a written-out "because" say more than 3.7 against 3.5.
:::

## Writing the rule before seeing the result
Science faced a problem much like the trigger's. Anyone who analyses the data first and writes the question later will always find something. One response that has spread is to register the plan before collecting data. The study on the current situation, cited in "Predict", did so: its hypotheses and analysis were published before the participants answered [@xiao2021, p. 1].

The ADR borrows the idea in miniature. The "review if" line is a commitment made **while nobody yet knows who will turn out to be right**. That protects both sides. Those who defended the choice cannot move the limit to 60 when the service is down for 46 minutes. Those who were against it cannot demand a change at 25.

The comparison has an important limit. Registering a study prevents a change of **analysis**. The trigger of an ADR does not force a change of **decision**. It forces another look, with the sum open. If the sum shows that the limit was wrong, correct it in a new record, with the reason. What is lost, if that becomes a habit, is trust in any limit the team writes down.

## Too short to be complete?
There is a real tension between the single page that Fowler defends [@fowler2026] and everything this lesson has asked for. The way out is to separate what **supports** from what **demonstrates**. The page carries the sentence and the number. The spreadsheet, the test and the minutes sit behind a link, with a date.

The sign that the page is too short is a question from the future with no answer. The sign that it is too long is that nobody has pointed out a mistake in it: probably nobody read to the end. That second reading is the lesson's, and you can test it by leaving a deliberate mistake in a draft and seeing who notices.

## When a machine suggests the options
Asking a language model for "three more alternatives" has become a common gesture. By this lesson's reasoning, it helps at the right step: **making the list longer** before estimating. The risk is in the next step. The machine also offers costs, gains and numbers for each option, with the same fluency.

A prudent rule separates the roles. A suggested option may go on the list, with its origin noted. The cost goes in only when someone on the team can say where it came from. The lesson [aula:adr] tells of a tool that put into a record a number taken from another project. The lesson [aula:antiadr] shows six models assessing the same document and disagreeing about what is written in it.

## What is still open
::: aberto Do more options improve architecture decisions?
**What is known.** There is an association in management decisions [@nutt1999] and in impact statements [@ruple2016]. In advert design, an experiment drew lots for who created several versions before hearing criticism and who created one at a time. The parallel versions produced adverts that performed better and were more varied [@dow2010].

**Question.** Does it hold when the option is an architecture, whose quality shows only months later?

**How to investigate.** Among the teams of a large company, assign at random the requirement to compare three options in writing for decisions above a certain size. A year later, measure how many were reversed and the effort spent. **Threat.** Reversing can be a sign of attention rather than error. **It would change the conclusion** to see the same result in teams that were only given more time.
:::

::: aberto Do written costs come true?
**Question.** Do the consequences foreseen in records happen? And is the let-down as large as the model predicts?

**How to investigate.** Gather records with consequences in numbers and look for the real value a year later. The optimiser's curse predicts a larger let-down where there were more options and worse estimates [@smith2006]. It is a testable prediction, and we did not find, in this search, anyone who has tested it in architecture. **Threat.** A team that writes numbers is already a careful one. **It would change the conclusion** to find the same let-down with one option as with five: the cause would then be optimism, and the remedy a different one.
:::

::: aberto Who should be able to add an option?
**Question.** Does opening the list to those affected change the choice, or only how satisfied they are? In the American environmental processes, the alternatives changed far more often than the preferred option: 78 cases against 21 [@stava2025].

**How to investigate.** Compare decisions in which the list was opened before the analysis with others in which it was opened afterwards. **Threat.** Decisions opened early differ from the others from the start. **It would change the conclusion** to discover that options from outside are rejected as often as those from inside are accepted, with no written reason. That would be a sign of participation for show.
:::

## What to take away
A complete record is an argument that someone else can retrace. It has few parts, and they hold one another up: the size of the problem is the cost of not changing; the cost of the chosen option is what you watch; the break-even point is the trigger.

When time is short, ask three questions. **Which option does our wording of the problem forbid? What does the chosen one cost, and whom? What number would make us turn back?** Anyone who can answer all three already has most of the page.

And when the page is ready, hand it to someone who took no part and ask for one thing only: "point to the sentence you disagree with". If they point to one, the record has worked.
