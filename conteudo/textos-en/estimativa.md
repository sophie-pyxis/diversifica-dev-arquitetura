# ideia
## One word hides at least seven numbers
The first pass separated three conversations. Research shows that the confusion starts earlier, inside the word "estimate" itself.

Stein Grimstad, Magne Jørgensen and Kjetil Moløkken-Østvold went looking for the definition. They read three widely used software engineering textbooks, eleven surveys of estimation and three papers offering guidelines. None of the textbooks defined the term precisely. Among the surveys, only one tried to [@grimstad2006, p. 4-5]. The rest spoke of "estimates" as if everybody knew what the word meant.

They also followed 32 projects in a Norwegian company and asked, in each one, for an estimate of the **most likely** effort. Something else arrived. In 17 projects, the number already contained a buffer or was the agreed price. Only 6 gave what had been asked for, and 9 could not be classified. The 6 used 11% more than estimated on average. The 17 used 8% less. Once the declared buffer was removed, both groups were almost equally accurate [@grimstad2006, p. 3]. The difference lay in what the number meant, not in the skill of whoever estimated.

| Number | The question it answers | Who usually owns it |
|---|---|---|
| Most likely | What happens most often? | Whoever does the work |
| Fifty-fifty | Which value is as likely to be too much as too little? | Whoever does the work |
| Mean | What would it average if we repeated it many times? | Whoever adds up several projects |
| Plan | Which number do we work with day to day? | Whoever coordinates |
| Budget | How much is set aside, buffer included? | Whoever pays |
| Price | How much will the client accept? | Whoever sells |
| Target | What does someone need, and when? | Whoever is waiting for the result |

The first three rows are estimates. The other four are decisions that use an estimate. Mixing all seven in one spreadsheet column called "deadline" is the defect this lesson fights.

::: definicao Estimate, target and commitment, in this lesson
An **estimate** is a statement about uncertainty: given a scope and what is known today, which durations are possible and how likely they are. When it is boiled down to one number, it has to say which summary was used.

A **target** is a desired value with a reason and an owner. It exists even if nobody knows whether it can be reached.

A **commitment** is an accepted promise. It says who promises, to whom, what, by when, under which conditions and what happens if it fails.
:::

The definition is this lesson's. The first part follows the probabilistic view that Grimstad and colleagues recommend: "most likely", "planned" and "budgeted" are points on one curve, each with a different chance of being exceeded [@grimstad2006, p. 6].

```svg alt="Curve skewed to the right with four lines: most likely 162 hours, median 209, mean 236 and 80 per cent at 317" legenda="The curve shows how much work the same project might need. All four lines are honest answers to one question: how much will it take?"
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M24 190L38 190L44 190L51 188L58 182L65 173L72 161L78 146L85 130L92 115L99 101L106 90L112 81L119 75L126 71L133 70L140 71L146 73L153 76L160 80L167 85L174 90L180 96L187 102L194 108L201 113L208 119L214 124L221 129L228 134L235 138L242 142L248 146L255 150L262 153L269 156L276 159L282 162L289 164L296 166L303 168L310 170L316 172L323 174L330 175L337 176L344 178L350 179L357 180L364 180L371 181L378 182L384 183L391 183L391 190Z" fill="#16283d" stroke="#6aaeff" stroke-width="3"/><path d="M134 30V190" stroke="#facc15" stroke-width="2.5" stroke-dasharray="none"/><text x="141" y="34" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">most likely</text><text x="126" y="210" font-size="15" fill="#facc15" text-anchor="middle">162</text><path d="M166 52V190" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 4"/><text x="173" y="56" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">half: 50%</text><text x="166" y="228" font-size="15" fill="#34d399" text-anchor="middle">209</text><path d="M184 74V190" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="3 4"/><text x="191" y="78" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">mean</text><text x="192" y="210" font-size="15" fill="#f472b6" text-anchor="middle">236</text><path d="M240 116V190" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="9 3"/><text x="247" y="120" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">80% fit</text><text x="240" y="210" font-size="15" fill="#c084fc" text-anchor="middle">317</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">hours of work; Jørgensen's example</text></svg>
```

## One forecasts the world, the other asks the world to change
Why not treat all three as numbers of the same family? Because they are different **acts**. The philosophy of language has studied this since J. L. Austin, who noticed that speaking can be doing. Someone who says "I promise" does not describe a promise: they make one.

An example from Elizabeth Anscombe, told in the Stanford encyclopedia, separates the cases. A man goes to the shop with a shopping list. A detective follows him and writes down everything he puts in the trolley. At the till, the two lists are identical. Even so, they do opposite jobs. The detective's list has to fit the trolley. The trolley has to fit the shopping list [@green2020].

An estimate is the detective's list. If it doesn't match what happened, the mistake is in the list. A target is the shopping list. If it doesn't match, what is missing is work, money or time. Correcting the target when the estimate is wrong, or the other way round, is like sending the detective out to buy milk.

A commitment asks for something more. Austin calls **commissives** the acts by which people bind themselves to a course of action, such as promising and betting. And some acts fail if the other side doesn't take them up: there is no bet if nobody accepts it [@green2020]. Applied to our minutes, "the team committed" needs two people present: one who takes on the obligation and one who accepts it as a promise. The sentence "we'll try" stopped halfway. Davi took on no obligation, and Claudia accepted one anyway.

::: exemplo One sentence, three acts
"Twelve weeks" can be a forecast ("I think it takes twelve"), a request ("I need it in twelve") or a promise ("you can count on twelve"). The number doesn't tell them apart. The verb does. That is why the minutes of Jatoba School gain more from a verb than from a decimal place.
:::

## Why a promise binds: four answers
If the difference between forecasting and promising is that a promise binds, it is worth asking where the obligation comes from. Philosophers disagree, and the disagreement has practical effects.

- **Convention.** For David Hume, promising is a human invention, useful because it allows cooperation. John Rawls continues the line: the practice exists, you benefit from it, so breaking it is taking a free ride on other people's effort [@habib2022].
- **Expectation.** Thomas Scanlon objects that this account picks the wrong victim. When a promise falls through, the one who suffers is the person who relied on it, not the institution of promising. The obligation comes from having led someone to count on it [@habib2022].
- **Trust.** Daniel Friedrich and Nicholas Southwood ask for more: to promise is to invite the other person to trust you [@habib2022].
- **The power to bind oneself.** In an older line, taken up again by present-day authors, people create the obligation by declaring it, through a power of their own [@habib2022].

Take all four to the meeting. On the last one, Davi owes nothing: he never declared a commitment. On the expectation view, things get tighter. He **knew** Claudia would write to the families and kept quiet when he read the minutes. Letting someone count on a number you know to be fragile already creates a duty, even without the word "promise". This application is the lesson's, and it yields a rule: correcting the minutes on the same day is part of the estimator's job.

## Brazilian law already tells the three conversations apart
The law treats the subject with more care than many minutes do.

| Situation | What the rule says | What it means for this lesson |
|---|---|---|
| Quotation for a consumer service | The supplier hands over a prior quotation with values and with start and finish dates. Once the consumer approves it, it binds both sides and changes only by negotiation [@cdc1990, art. 40] | The estimate becomes a commitment at the moment of **approval** |
| Advertisement with precise information | It binds the advertiser and becomes part of the contract [@cdc1990, art. 30] | Announcing a target with a date may create an obligation |
| Contract proposal | It binds the proposer, unless its terms, the deal or the circumstances show otherwise [@codigocivil2002, art. 427] | Writing "forecast, subject to revision" changes what the paper does |
| Broken promise | Whoever fails to perform answers for losses and damages [@codigocivil2002, art. 389] | A commitment has a price, and an estimate does not |

Look at article 40: a consumer quotation already carries the finish date. A garage that writes "ready on the 20th" and gets the customer's signature has made a promise, even if it privately thought of it as a forecast. Contracts between companies and public contracts have their own rules, and other countries have other laws. This section explains concepts and is not legal advice; with a real contract in front of you, consult a lawyer.

Brazilian public procurement shows the three conversations in sequence, each in its own document. The preliminary technical study carries the **estimate** of value, together with the working behind it [@lei14133, art. 18]. The tender notice may carry a matrix that says who answers for each risk [@lei14133, art. 22]. The contract carries the **commitment**, and unjustified delay leads to a fine [@lei14133, art. 162].

The same law recognises that a promise can fail without fault. If the authority orders work to stop, the schedule is extended by the corresponding time [@lei14133, art. 115]. When the contract is for a defined scope and the object is not finished, its term is extended automatically. If the contractor is to blame, sanctions follow [@lei14133, art. 111]. The legal text separates what ran late for one reason from what ran late for another. Many project meetings never get that far.

## Scrum swapped one word in 2011
Agile methods went through the same confusion. The official history of the Scrum Guide records the change from 2010 to 2011: the team stopped committing to finish everything planned for the Sprint. It now made a **forecast**, which changes as people learn [@scrumrev].

The word came back in 2020, in another place. Each artefact gained a commitment: the Product Backlog has the Product Goal, the Sprint Backlog has the Sprint Goal and the Increment has the Definition of Done [@scrumrev]. The team forecasts **items** and commits to a **purpose** and to a standard of quality. It is a good answer to the question "what does it make sense to commit to when the work is uncertain?". [aula:scrum] covers the rest.

## Commitment also means attachment, and that gets in the way
There is yet another sense, which comes from organisational psychology. There, commitment is not a promise with a date. It is the **bond** between a person and a project, a team or a profession. Pekka Abrahamsson, who brought that literature into software engineering, sums up the forms most often cited: people stay because they believe, because they have invested too much to leave or because they feel they owe it to others [@abrahamsson2002, p. 3-4]. He criticises the idea that there are recipes for getting someone committed [@abrahamsson2002, p. 5].

The two senses blend in a common sentence: "this team lacks commitment". It may mean "they missed the date" or "they don't care". Those are very different accusations. A team may care a great deal and refuse a promise it believes to be false. Another may accept any date precisely because it doesn't care. Anyone who hears the sentence should ask which of the two is meant. Measuring attachment by willingness to promise punishes the most careful person in the room.

## Neighbours that get mistaken for the three
- **Hard deadline.** A date imposed from outside, such as one set by law. It works as a target whose owner isn't in the room. The conversation becomes one about scope.
- **Plan.** The sequence of actions someone chose. A plan may aim for a better value than the estimate, as long as that is written down.
- **Confidence.** The chance that goes with a range. It is the subject of [aula:faixa].
- **Forecasting error.** The distance between what was estimated and what happened. It only makes sense for estimates. A target doesn't "miss".

# imagine
## What Grandma's lunch shows and what it hides
**Where it gets things right.** The three sentences have different owners. Noon belongs to the family, two to four hours belongs to the road, and "two o'clock" belongs to whoever makes the call. Grandma doesn't need to know about traffic to plan lunch.

**Where it misleads.** On the road, nobody gains anything from saying a false number. At work, people do. Those who want the project approved say less. Those who fear being held to account say more. A good part of this lesson deals with that difference, which the road doesn't have.

**What it hides.** Grandma appears as someone who waits, and her cost drops out of the sum. If the car arrives at four, she is the one who reheats the food, keeps the children going and cancels her afternoon. Every promised date has a Grandma: someone who organises their own life around the number and wasn't in the meeting.

# preveja
## An expectation slips into the estimate without asking permission
Many people predict that an experienced professional, warned that the client's wish is not data, can ignore it. This has been tested, and they can't do so completely.

Jørgensen and Grimstad hired 46 software companies from several countries to estimate the same five projects. The companies were paid for the work and did not know they were part of an experiment. A draw decided which of them would receive one extra piece of information [@jorgensen2011]. The medians below are in the author's own slides about the study [@jorgensen2008, p. 8-9].

| What was added to the request | Without the sentence | With the sentence | Difference |
|---|---|---|---|
| "The preliminary budget is 10 thousand dollars", with a warning that the figure had no basis and could grow | 956 hours | 724 hours | 24% less |
| "The client expects everything to be ready in three weeks" | 214 hours | 142 hours | 34% less |

The second row is the strangest. A tight deadline should, if it changes anything, **increase** the effort, because it forces more people to work together. The estimate fell. The client's wish pulled the number towards itself.

The effect is larger in the laboratory. In another experiment reported in the same slides, people who first saw the number 1,000 estimated 555 hours on average. Those who saw no number estimated 456. Those who saw the number 50 estimated 99. Hardly anyone thought they had been influenced [@jorgensen2008, p. 5]. The name for this is **anchoring**.

::: limite What changes from the laboratory to real work
The authors' abstract makes the right reservation. In the field, totally irrelevant information hardly mattered. What mattered was information that was **relevant to the project and misleading for the estimate**, such as a budget or a desired date [@jorgensen2008b]. That is precisely the kind of number a target contains.
:::

The consequence is about order, not character: whoever estimates shouldn't know the target before writing down their range. In the Jatoba School meeting, Claudia said 12 before Davi opened the files. Even if he were the most honest of professionals, the order was already working against him.

## Three in ten in the past doesn't guarantee 30% in the future
The first pass counted: 12 weeks were enough in 3 of 10 deliveries, and 17 were enough in 8 of 10. As a description of the past, that is correct. The hasty prediction is to turn it into "we have an 80% chance of meeting 17".

We can work out how much that reading exaggerates, with a single assumption: the next delivery resembles the earlier ones so closely that the order in which they happened doesn't matter. The technical name is **exchangeability**.

::: teorema The chance that the next one fits the k-th value
Let there be $n$ past durations and the next one, exchangeable and with no ties. Let $Y_{(k)}$ be the $k$-th smallest of the past ones. Then the chance that the next is smaller than $Y_{(k)}$ is $k/(n+1)$.
:::

::: demonstracao
Line up all $n+1$ durations from shortest to longest. Since no order is more likely than another, the next one takes each of the $n+1$ positions with the same chance, $1/(n+1)$. It is smaller than $Y_{(k)}$ exactly when it takes one of positions $1$ to $k$: if it takes position $j \le k$, there are only $j-1 \le k-1$ past ones below it, and the $k$-th is above. If it takes a position greater than $k$, at least $k$ past ones are below. That makes $k$ favourable positions out of $n+1$.
:::

With $n = 10$ and $k = 8$, the chance is $8/11$, about 73%. With $k = 3$, it is 27%. Not even promising the longest duration on the list reaches 100%: it gives $10/11$, or 91%. The next one may always turn out to be the worst of all. Ties, such as the two 14-week deliveries, can only raise the chance of fitting.

This result is the seed of a family of methods called **conformal prediction**, which gives guarantees without assuming the shape of the curve [@angelopoulos2022]. The same theory warns that the guarantee is an average over possible histories. For **this** history of ten cases, the true chance follows a Beta distribution [@angelopoulos2022, p. 14]; here, with parameters 8 and 3, it lies between 49% and 91% in nine out of ten histories. Ten cases inform; they don't give precision.

The honest sentence for Claudia becomes: "in the ten we have, 17 weeks were enough in eight; for the next one, count on something close to seven in ten, if it is similar". Forecasting with a longer history is the subject of [aula:previsao].

## "The average sorts it out" is another prediction that fails
If ten tasks each have a most likely value of 162 hours, how long do the ten take? The answer that comes out of the spreadsheet is 1,620. The next part shows why that total almost never happens.

# rodar
## One project has several honest estimates
In the Jatoba meeting, the list of ten durations became a range. If someone insists on a single number, which one is right? Statistics answers: it depends on the question, and the question has to come with the request.

Tilmann Gneiting showed why this isn't fussiness. Asking for "a forecast" and then judging it with whatever yardstick is at hand can lead to grossly wrong conclusions. There are two ways out: say beforehand how the number will be judged, or say which summary of the distribution is wanted, such as the mean or a given quantile [@gneiting2011, p. 1]. Jørgensen took the argument to software. His example is a project whose effort follows a curve that leans to the right, as work tends to: there is a limit to finishing early and almost none to finishing late [@jorgensen2022, p. 6-7].

| Summary requested | Value, in hours | Chance that the work fits |
|---|---|---|
| Most likely | 162 | about 31% |
| Median | 209 | 50% |
| Mean | 236 | about 60% |
| The one that covers 80% | 317 | 80% |

The first three values are from the article. The last row and the chances are this lesson's sums, using the same curve. Four competent people looking at the same uncertainty can say 162, 209, 236 and 317 without any of them being wrong. The argument "you are being pessimistic" is often, underneath, an argument between the first row and the fourth.

The most likely value deserves attention, because it is what many people have in mind when they hear "how long does it take?". On this curve, it fails seven times out of ten. The person who promises it is neither an optimist nor a liar. They answered one question and were held to another.

## Adding up most likely values promises the unlikely
The problem grows when tasks are added together. Take ten independent tasks, all with the curve above. The sum of the most likely values is $10 \times 162 = 1{,}620$ hours. The sum of the means is 2,360.

The mean of a sum is always the sum of the means. For the most likely value that doesn't hold. We drew this ten-task project 200 thousand times, in a simulation made for this lesson. The total fitted into 1,620 hours in about 1.5% of the draws. It fitted into the total of the medians, 2,090, in about 25%.

Read the first number again. Each task had a 31% chance of fitting its value. The whole plan, made only of those values, had less than 2%. Nobody got a single line wrong, and the total became impossible. Real tasks also depend on one another, which changes the sum. [aula:pert] works out the total with care, and [aula:dependencia] deals with what links them.

::: exemplo The rule that fits on a sticky note
Add up means, never most likely values. If the most likely is all you have, write next to the total: "this total is optimistic by construction".
:::

## Which date to promise depends on who pays for being wrong
In the third scene, Claudia changed the question: "which deadline would have worked for 8 of the 10?". Why eight, and not five or ten? She chose by instinct. There is a sum behind it, and it shows that a promised date mixes two kinds of information: the uncertainty of the work and the cost of error.

Suppose each week promised beyond what was needed costs $a$. It is the price of waiting: the school loses enrolments, the room stands empty. Suppose each week late costs $b$: families who took a day off for nothing, queues, lost trust.

::: teorema The cheapest promise is a quantile
If the duration has distribution $F$, the average cost of promising the date $q$ is as low as it can be when $q$ is the smallest value with
$$ F(q) \ge \frac{b}{a+b} $$
:::

::: demonstracao
Raise the promise from $q$ to a little more, $q + \delta$. If the work already fitted into $q$, the wait grows by $\delta$ and the cost rises by $a\delta$. That happens with chance $F(q)$. If the work didn't fit, the delay shrinks by $\delta$ and the cost falls by $b\delta$, with chance $1 - F(q)$. The average change, per unit, is
$$ a\,F(q) - b\,(1 - F(q)) = (a+b)\,F(q) - b $$
While $F(q)$ is smaller than $b/(a+b)$, that change is negative: it pays to move the promise later. When $F(q)$ reaches $b/(a+b)$, it stops being negative and, since $F$ only grows, it never becomes negative again. The first point where this happens is the minimum.
:::

The result is a classic of decision theory. Gneiting presents it from the other side: the yardstick that charges $a$ one way and $b$ the other is the one that rewards people for reporting exactly that quantile [@gneiting2011, p. 21].

For Jatoba, use the ten durations as if they were the distribution. The costs per week are invented.

| Promised date | Late and early cost the same | Late costs 4 times more | Waiting costs 4 times more |
|---|---|---|---|
| 12 weeks | 3.3 | 12.0 | **4.5** |
| 14 weeks | **2.7** | 7.5 | 6.0 |
| 17 weeks | 3.7 | **5.5** | 13.0 |
| 22 weeks | 7.5 | 7.5 | 30.0 |

```svg alt="Bars of average cost by promised date: 12 weeks costs 12, 14 costs 7.5, 17 costs 5.5 and 22 costs 7.5" legenda="Each bar is the average cost of promising that date, when a week late costs four times as much as a week of waiting. The lowest point is at 17."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="34" y="46.0" width="58" height="132.0" rx="5" fill="#6aaeff"/><text x="63" y="38.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">12.0</text><text x="63" y="199" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><rect x="126" y="95.5" width="58" height="82.5" rx="5" fill="#6aaeff"/><text x="155" y="87.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7.5</text><text x="155" y="199" font-size="15" fill="#e6edf3" text-anchor="middle">14</text><rect x="218" y="117.5" width="58" height="60.5" rx="5" fill="#34d399"/><text x="247" y="109.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5.5</text><text x="247" y="199" font-size="15" fill="#e6edf3" text-anchor="middle">17</text><rect x="310" y="95.5" width="58" height="82.5" rx="5" fill="#6aaeff"/><text x="339" y="87.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7.5</text><text x="339" y="199" font-size="15" fill="#e6edf3" text-anchor="middle">22</text><path d="M20 178H384" stroke="#94a3b8" stroke-width="2"/><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">promised date, in weeks</text><text x="200" y="242" font-size="15" fill="#34d399" text-anchor="middle">17 is the cheapest promise here</text></svg>
```

One list of ten deliveries justifies three different promises. If being late costs four times more, the quantile is $4/5$, and the answer is 17. Claudia was right to ask for eight in ten, **provided that** lateness costs about four times as much as waiting. For a science fair, where missing the day ruins everything and an early finish costs nothing, the number would go up. For an internal trial, where being wrong is cheap, 12 weeks would be a reasonable bet.

The sum separates the roles. Davi knows $F$. Claudia knows $a$ and $b$. Neither can work out the promise alone. That is why a commitment is negotiated, and it is also why an order ("it's 12") and a technical refusal ("it's 17 and that's that") fail for the same reason: each uses half of the information.

::: limite What the sum leaves out
It assumes that cost grows in a straight line, that someone can estimate $a$ and $b$, and that the promise doesn't change the work. The third assumption is the most fragile. People given slack may use it, and people under a squeeze may cut quality. The part on what goes wrong returns to this. And some losses can't be added to money: a date that protects people doesn't belong in this table.
:::

## An estimate alters the work it measures
A weather forecast doesn't change the rain. A project estimate changes the project. People who know they have 17 weeks work in one way; people who know they have 12 work in another. That creates a problem for anyone who wants to learn from history.

Jørgensen reports that estimates that were too low led teams to invest little in design and in interaction with users, in an attempt to fit the number [@jorgensen2006, p. 18-19]. In the other direction, too much slack may be consumed: a manager interviewed by Magazinius and Feldt said that the surplus turns into decoration on the product [@magazinius2011, p. 6].

Now imagine someone comparing estimated and actual. In both cases, the gap is small. The report concludes that the estimates were good. Were they? In the first, the work shrank until it fitted. In the second, it grew until it filled the space. The agreement was manufactured.

Three precautions are possible, and none solves it completely:

- record, along with the time, what left the scope and which tests weren't done;
- ask the team, at the end, "what would we have done with two more weeks?";
- now and then, keep an estimate without telling the people who carry out the work, and compare later. Tell them beforehand that this will be done, because hiding numbers from a team eats away at trust.

Jatoba's ten durations carry that history with them. The 9-week delivery may have been a small job or a rushed one. Before using it as proof that "it can be done in 9", ask someone who was there.

## The Jatoba meeting, in 45 minutes
This running order brings together what we have seen so far. The times are the lesson's suggestion. The order has a reason.

1. **Beforehand, without the target (15 min, only those who do the work).** The team gathers similar cases and writes the range. Nobody mentions the desired date. This is the defence against anchoring.
2. **The target, with its reason (5 min).** Whoever needs it states the date and why. "12 weeks" becomes "12 weeks, because the enrolment period opens".
3. **The gap, on the board (5 min).** The two lines stand side by side. Nobody proposes a solution yet.
4. **The cost of being wrong (5 min).** Ask: "if we are a week late, who suffers and how much? And if we promise a week more than we need?".
5. **What can change (10 min).** Scope, date, people, accepted risk. The forecast work only changes if one of these does.
6. **The promise, with a verb (5 min).** Whoever promises says it aloud: what, by when, under which conditions. Whoever receives it repeats it in their own words.

Step 6 looks too formal and is the cheapest. It forces the two acts a commitment requires: declaring and accepting.

# linhas
## When interests drift apart, the estimate loses detail
Line 4 of the sheet said "We'll try", and the first pass explained that the sentence has two possible readings. Economics offers a less innocent explanation: sometimes a vague answer is the most that the relationship allows.

In 1982, Vincent Crawford and Joel Sobel studied a plain situation. One person knows something and speaks. Another listens and decides. Talking costs nothing and can't be checked on the spot. Their interests are similar, not identical [@crawford1982]. That is the position of someone who estimates in front of someone who approves. It is worth rebuilding the smallest version of the model here.

The true size of the work is $t$, a value between 0 and 1, all equally likely. Whoever decides wants to set aside exactly $t$. Whoever estimates prefers $t + d$, a little more, to have some slack. Both lose in proportion to the square of the distance. The number $d$ measures the **misalignment**.

::: teorema With too much misalignment, not even "large" and "small" survive
In the model above, a conversation in which "small" and "large" mean different things can only be sustained if $d < 1/4$. In that case, the border between the two words sits at $x = \tfrac{1}{2} - 2d$.
:::

::: demonstracao
Suppose "small" means that $t$ lies between 0 and $x$, and "large" between $x$ and 1. Whoever decides responds with the middle of each piece: $x/2$ and $(1+x)/2$. For nobody to want to swap words, the person right on the border, with $t = x$, must be indifferent between the two responses. They want $x + d$. With a quadratic loss, indifference means being equally far from both, that is, at their midpoint:
$$ x + d = \frac{1}{2}\left(\frac{x}{2} + \frac{1+x}{2}\right) = \frac{1 + 2x}{4} $$
Hence $x = \tfrac{1}{2} - 2d$. For a "small" piece to exist we need $x > 0$, that is, $d < 1/4$. The other values remain to be checked. Someone with $t < x$ wants $t + d$, below the midpoint, and so prefers the smaller response, "small". Someone with $t > x$ prefers the larger. Nobody gains by swapping words.
:::

Read what this says about a meeting. With identical interests, $d = 0$, the border sits in the middle and the word informs well. With $d = 0.2$, the border drops to 0.1: almost everything is announced as "large", and the word says next to nothing. From $0.25$ upwards, the listener does better to ignore what is said. The conversation still takes place, only empty.

| Misalignment $d$ | Border | Error left for whoever decides |
|---|---|---|
| 0 | 0.50 | 0.021 |
| 0.10 | 0.30 | 0.031 |
| 0.20 | 0.10 | 0.061 |
| 0.25 or more | none | 0.083, the same as hearing nothing |

The model is a toy. It doesn't predict your company. It does show that imprecision can be an equilibrium rather than incompetence. Training estimators doesn't solve a case in which people have a reason not to speak. The remedy the model suggests is to reduce $d$: to make sure that telling the truth isn't expensive for the person who tells it.

## Paying for hitting the target buys wrong numbers
The economist Michael Jensen gave the argument a blunt title: paying people to lie. When a bonus depends on the distance between result and target, managers and teams distort the **setting** of the target and then manipulate how it is **met**. The information that the budget should carry between departments disappears along the way [@jensen2003]. His proposal is radical: take targets and budgets out of pay formulas and reward in a straight line, with no step at the point of the target [@jensen2003]. The abstract itself admits that the evidence on the costs is not extensive. Treat it as a strong argument with weak measurement.

There is a small-scale version of this problem with no bonus at all: the "estimate accuracy" spreadsheet. The most common measure divides the difference by the actual value:

$$ \frac{\text{actual} - \text{estimated}}{\text{actual}} $$

Jørgensen showed that it rewards low estimates. His example is a game: roll two dice and multiply the results. The mean is 12.25 and the median is 10. If you are judged by the average of this measure, the guess that gives zero bias is 6 [@jorgensen2022, p. 1-2]. We redid the sum over the 36 combinations: 6 brings the measure to zero, and the true mean, 12.25, shows up as an exaggeration of 104%.

Those who estimate the mean well are accused of padding. Those who estimate half of it are praised. Nobody needed to lie: the yardstick taught them. The repair is to divide by the **estimate**, if the mean was requested, or to use the median of the deviations, if the median was requested [@jorgensen2022, p. 4-5]. For the most likely value, he concludes that there is no practical measure of bias [@jorgensen2022, p. 6]. That is one more reason not to ask for it when you intend to hold people to it.

## The winning bid tends to be the most mistaken estimate
So far, one person has estimated and another has decided. Often, though, the date and the price come out of a competition. There, an error appears even if everyone is competent and honest.

Imagine a job that costs 100. Each company errs a little, upwards or downwards, and is right on average. The client picks the lowest bid. The table is a simulation made for this lesson, with a typical error of 25% and 200 thousand competitions drawn for each row.

| Companies competing | Lowest bid, on average | How often it is below the real cost |
|---|---|---|
| 1 | 100 | 55% |
| 3 | 80 | 91% |
| 5 | 74 | 98% |
| 10 | 67 | more than 99% |

Nobody lied. Choosing the lowest value picks out, efficiently, whoever erred furthest downwards. The name is the **winner's curse**. Jørgensen lists the conditions that favour it in software: many competitors, a lot of uncertainty, a fixed price and a focus on price [@jorgensen2006, p. 17].

::: demonstracao Why the minimum falls even without bias
Let $X_1, \dots, X_n$ be independent bids with the same distribution and mean $\mu$. The minimum $M$ always satisfies $M \le X_1$, so its mean is at most $\mu$. If the bids really vary and $n \ge 2$, there is a positive chance that $X_2 < X_1$, and in those cases $M < X_1$. The mean of $M$ is then strictly below $\mu$. Adding a bid can only keep or lower the minimum, and the drop grows with $n$.
:::

The same study describes an experiment with thirty companies. Some priced the full version first and then a reduced one. Others did it the other way round. Those who began with the full version asked, on average, for less for both versions [@jorgensen2006, p. 9]. The differences in means are imprecise, because the bids varied enormously, from 2 thousand to 37 thousand dollars for one and the same request [@jorgensen2006, p. 11]. The author advises against using the order to squeeze the price: the saving comes back as shortcuts, rigidity and rework [@jorgensen2006, p. 18-19].

This holds for competitions without a contract. When a head teacher asks three teams "who can do it fastest?" and hands the project to the shortest answer, she has set up an auction of deadlines. The defence is to ask for the **basis** of each number before comparing the numbers, and to distrust a bid that sits far from the others without explaining why.

## Norway writes two numbers and gives each one an owner
Does the separation work on a large scale? There is a case that is more than twenty years old. Since 2000, Norway's largest public projects have gone through an external check before parliament decides [@volden2026, p. 2]. The circular in force, translated by the government itself, asks for a risk analysis and takes two values from it [@noruega2025, p. 14]:

- the **target**, usually at the point with a 50% chance of fitting (P50). It is the cost at which the agency is expected to deliver;
- the **ceiling**, usually at the point with an 85% chance (P85), minus the cuts already listed. It is the value parliament approves.

```svg alt="A bar divided into two parts: up to P50 is the agency's target; from P50 to P85 is the reserve; P85 is the ceiling approved by parliament" legenda="Read from left to right. One calculation yields two numbers, and each number has a different owner."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="20" y="96" width="230" height="44" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><rect x="250" y="96" width="110" height="44" fill="#332c12" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 4"/><text x="135" y="124" font-size="15" fill="#e6edf3" text-anchor="middle">forecast work</text><text x="305" y="124" font-size="15" fill="#facc15" text-anchor="middle">reserve</text><path d="M250 72V150M360 72V150" stroke="#e6edf3" stroke-width="2.5"/><text x="250" y="40" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">P50</text><text x="250" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">target</text><text x="350" y="40" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">P85</text><text x="350" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">ceiling</text><text x="135" y="172" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">delivery agency</text><text x="135" y="192" font-size="15" fill="#a9b7c6" text-anchor="middle">works to this one</text><text x="310" y="172" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">parliament</text><text x="310" y="192" font-size="15" fill="#a9b7c6" text-anchor="middle">approves this ceiling</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 146H356"/></circle><text x="200" y="224" font-size="15" fill="#e6edf3" text-anchor="middle">It is written down who may release the reserve.</text></svg>
```

The difference between them has a name, the uncertainty provision, and the proposal has to say who may authorise its use [@noruega2025, p. 16]. The slack exists, it is in plain view and it isn't mistaken for the working target. Compare it with our school. The estimate is the whole curve. The target is the goal for the work. The ceiling is the commitment to society. Three things, one uncertainty and known owners.

The published results are good. In a sample of 96 completed projects, the final cost was on average 4% below the budget, and 73% finished within it [@volden2026, p. 3]. Another study, with 111 projects, found an average of 5% below. It also found what presentations leave out: on **schedule**, performance is worse, with completion on average ten months after the planned date, and only about a third of the projects met both targets [@welde2024].

::: debate Does the scheme work, or did it move the starting line?
**In favour.** Finishing within budget in three out of four cases is rare in the literature on public works.

**Against.** The same authors report that costs used to rise by 40% on average between the first assessment and the second, before the final decision [@volden2026, p. 3]. Part of the optimism may have moved into the phase nobody was measuring.

**What was done.** In 2019, the government began to require a cost target on entry to the pre-project phase and a log of every change. The first study after that found an average change close to zero in that phase [@volden2026, p. 3].

**How to read it.** The story is told by researchers in a programme funded by the ministry that created the scheme. That gives them access to rare data and a reason to want it to succeed. The country is also rich, small and transparent. The idea of two numbers travels well; whether the result does is unknown.
:::

## What to answer when the date comes from above
The theory is lovely until the person who decides your salary says "I need a yes". The way out isn't abstract courage. It is having sentences ready that respond to the need without falsifying the forecast. The sentences below are this lesson's proposal.

| The person in charge says | An answer that hands over the gap | An answer that hides it |
|---|---|---|
| "Can you do it in 12?" | "The form and the places fit into 12. Everything does so only 3 times in 10." | "We'll try." |
| "The other team says 10." | "Good, that may be a way. What did they base it on, and are tests included?" | "Then we'll do it in 9." |
| "Don't bring me problems." | "I'm bringing two options, with the price of each. I need you to choose." | Silence |
| "The date has been announced." | "Then the date is fixed. Let's decide today what goes into it." | "We'll manage somehow." |
| "Why so long?" | "These ten deliveries took this long. Which of them looks different from ours to you?" | "I can cut a little." |

The answers in the middle column share a structure: they accept the target as legitimate, show the basis and hand back a choice. None of them says "no". Look at the last row. Cutting "a little" without changing anything in the work teaches the person asking that there was always fat. Next time, the cut they ask for will be bigger.

Power isn't equal on both sides. People on temporary contracts, on probation or in a minority in the room take a bigger risk when they speak. So the larger responsibility lies with those in charge: ask for the basis before asking for the yes, give public thanks for the first uncomfortable number and don't punish whoever brought it.

## Stating the uncertainty is a professional duty
There is a code of ethics for software engineering, written jointly by two large associations in the field, the IEEE Computer Society and the ACM. It includes estimating among the duties. It asks for realistic figures for cost, schedule, staffing and quality **and** an assessment of their uncertainty [@codigoetica, item 3.09]. The duty is repeated for those who manage [@codigoetica, item 5.05].

The wording helps in a common argument. Someone says: "I passed on the number they asked for; the rest is management's problem". By that standard, reporting 12 without saying that 12 was enough in 3 of 10 cases leaves half of the duty undone. And a manager who receives the range and publishes only its lower end fails on the same item. A professional code doesn't have the force of law. It does something else: it turns "I'm a pessimist" into "I'm doing what is expected of someone in my profession".

## Minutes that prevent the argument in March
Put it all on one sheet. The template below is filled in with the fictional Jatoba case. Each field is there because of a failure described in this lesson.

| Field | Filled in | What it is for |
|---|---|---|
| Scope estimated | Form, places, payment and tests | Without it, nobody knows what the number measures |
| Estimate | 11 to 18 weeks; 17 were enough in 8 of 10 | The range and the summary used, always together |
| Basis | Ten deliveries from 2023 to 2026, list attached | Someone else can redo it |
| Was the target known when estimating? | Yes, it was mentioned first | Marks the risk of anchoring |
| Target | 12 weeks | The wish, under its proper name |
| Reason and owner of the target | Enrolment opens; Claudia | Without a reason, there is nothing to negotiate |
| Gap | 5 weeks, compared with 17 | The line the slide erased |
| Cost of being late and of waiting | Late: families lose the day. Waiting: double work at the office | Justifies the point chosen |
| Commitment | Form and places in 12; full enrolment in 17 | What and when |
| Who promises, to whom | Nair, for the team; to Claudia | Both acts, with names |
| Conditions | One person fewer, or a change of rule, reopens the agreement | What makes a review fair |
| Next review | In week 4, with the range redone | Avoids finding out late |

The fourth field is the least usual and the most instructive. It accuses nobody. It records a condition of the experiment, as a laboratory would note the temperature.

::: limite Minutes don't replace the relationship
A perfect sheet, in a place where saying 17 costs you your career, will contain 12 in every field. The record helps when people are able to speak. [aula:segpsico] studies that condition.
:::

# quebre
## The plan that fitted the budget and paid people wrongly
The spreadsheet in the first pass shrank every task until the sum came to 12. It looks like a caricature. The government of Canada did something similar with the system that pays its employees, Phoenix, and the case was examined by the auditor general and by a committee of the House of Commons.

The figures come from the committee's report, which draws on the audit [@pacp2018]:

1. In 2009, a budget of 155 million Canadian dollars was approved to build and implement the system.
2. In 2012, IBM reported that it would cost 274 million.
3. Faced with the gap, the project's executives decided to reduce what the system would do.
4. The department had listed 984 functions it needed. The audit examined 111. Of those, 30 were missing when the system went into use.
5. Of the remaining 81, 20% had not passed testing before going live, and they were not tested again.
6. The pilot was cancelled because of serious defects. The recorded choice was to go ahead without a pilot rather than delay.
7. In June 2017 there were 494,500 outstanding pay requests and 520 million dollars in errors, both over and under.

A Senate committee worked out about 2.2 billion in unplanned spending, in place of annual savings of 70 million [@pacp2018].

Put the facts on the three-line sheet. The target, 155, had an owner and a reason. The estimate from those who would build it, 274, arrived and was heard. The gap, 119 million, existed on paper. It was the most valuable information in the project. It was treated as a defect to correct and not as a question to ask. Cutting scope is, in itself, a legitimate answer: Jatoba did it. The difference lies in who knew. The school wrote down what would be left out and told the families.

::: limite What the case doesn't prove
Audit reports are written after the disaster and look for causes. Nothing guarantees that spending 274 would have avoided the problem. The report itself points to other failures, such as governance and letting go of people who knew how to pay others. The case shows a mechanism. It doesn't measure how often it ends like this.
:::

## Who changes the number on purpose, and in which direction
When an estimate turns out wrong, the usual explanation is optimism. Ana Magazinius, Sofia Börjesson and Robert Feldt asked something else: what about changes made on purpose? They interviewed 15 people in six large companies in Sweden, most of them managers. Thirteen reported some kind of distortion [@magazinius2012, p. 18].

| Direction | Reported reason | How many people |
|---|---|---|
| Upwards | Hiding other activities inside the number | 6 |
| Upwards | Avoiding the risk of an overrun | 4 |
| Upwards | Securing jobs in the team | 4 |
| Downwards | Pressure from management | 7 |
| Downwards | Selling the idea of the project | 6 |
| Both ways | Negotiation | 6 |
| Both ways | Copying the budget as if it were an estimate | 3 |

The data are from table 6 of the study [@magazinius2012, p. 17]. One person said that experienced managers would ask what the budget was and hand it back as their estimate [@magazinius2012, p. 22-23]. It is Jatoba's spreadsheet without the spreadsheet. Two others said it should be plain to everyone that a single number isn't a promise. Asked later what happened in practice, they admitted that first estimates were indeed seen as promises [@magazinius2012, p. 22].

In a second study, 48 professionals from eight companies said how often they saw each behaviour, from 1, never, to 5, always. The most common of all was expecting the first estimate to match the final result, with an average of 3.7 [@magazinius2011, p. 4]. The awkward detail comes in the comparison: in companies that called themselves **agile**, that item averaged 4.0; in those with traditional planning, 3.2 [@magazinius2011, p. 4]. Changing the method didn't change the expectation.

::: limite How much weight these two studies bear
The first is exploratory and has 15 voices from one country. In the second, 29 of the 48 answers came from a single company, where only 17% of those invited replied [@magazinius2011, p. 3]. The averages speak of what people **perceive**. The studies serve to show that the phenomenon exists and which forms it takes. They don't serve to say what percentage of estimates is distorted.
:::

Notice that padding and shrinking feed each other. Those who expect a cut add beforehand. Those who expect padding cut more. Each side acts sensibly given the other, and the final number informs nobody. It is the model of the previous part working with real people. Magazinius's doctoral thesis adds a late effect: if the recorded number was crooked from birth, the comparison made at the end of the project teaches the wrong lesson for the next one [@magazinius2012t].

## Error or lie? A debate that isn't over
Bent Flyvbjerg, Mette Skamris Holm and Søren Buhl gathered 258 transport projects, spread over 20 countries [@flyvbjerg2002, p. 22]. Cost was underestimated in 86% of them, and the average project cost 28% more [@flyvbjerg2002, p. 8]. The decisive argument is about the shape of the error. If technique were lacking, there would be mistakes on both sides and improvement over time. In 70 years there was neither. The authors conclude that the best explanation is strategic misrepresentation, that is, lying [@flyvbjerg2002, p. 14-22]. They also warn that they don't offer final proof, because that would require hearing from the people involved [@flyvbjerg2002, p. 4].

Peter Love and Dominic Ahiaga-Dagbui dispute the method, the analysis and the conclusion. For them, "error or lie" is a false choice that doesn't match the way large works are procured [@love2018]. The tone is harsh on both sides.

Brazil has data for this conversation. Alan de Oliveira Lopes analysed 429 contracts for building and restoring federal roads, signed between 1993 and 2017. Of these, 78.79% ran late. The median delay was 1.02 times the planned duration: half of the contracts took double the time, or more [@lopes2023, p. 101]. The thesis starts from a suspicion we already know, that experts who are involved may have opposing interests, and so it builds its forecast from objective data in the tender [@lopes2023, p. vii].

Where is each position right? Flyvbjerg's pattern is solid: the errors lean one way. The word "lie" depends on intention, and intention doesn't show up in a cost spreadsheet. For someone coordinating a project, the practical decision needn't wait for the verdict. Both explanations call for the same remedy: compare with past cases, separate those who estimate from those who gain from approval, and leave the gap in plain view. [aula:atraso] deals with optimism.

## The long tail ruins promises that looked prudent
A common defence against error is to add 20% and promise. It works if errors have a typical size. In technology, there are signs that they don't.

Flyvbjerg, Alexander Budzier and other authors gathered 5,392 technology projects completed between 2002 and 2014. They had both estimated and actual cost for 4,677 of them [@flyvbjerg2022, p. 615]. What they found was a **power law**: many projects with a small overrun and a few with an enormous one, far more than a bell-shaped curve would predict [@flyvbjerg2022]. The proposed explanation is dependence between components, in which one problem drags in another. The authors acknowledge that this mechanism was simulated, not tested in the field [@flyvbjerg2022, p. 633].

For anyone making a promise, the consequence is direct. With a long tail, the mean of the past is unreliable, because a single extreme case shifts it. A percentage buffer protects against ordinary delay and doesn't protect against the rare one. What protects against the rare one is something else: being able to stop, to deliver one part, to fall back on doing it by hand. That is what saved Jatoba's promise. The office could go on taking payments. Every serious commitment should answer the question "and if it is the extreme case?" with a plan, and not with a bigger number.

## A target pushes, and it also covers your eyes
It would be comfortable to conclude that targets do harm. Research won't allow it. Specific, difficult goals raise performance, and that has been repeated in hundreds of experiments, as even their fiercest critics acknowledge [@ordonez2009, p. 3].

Lisa Ordóñez, Maurice Schweitzer, Adam Galinsky and Max Bazerman list the side effects: narrow focus, more risk, more cheating, less learning and less cooperation [@ordonez2009, p. 2]. The comparison they draw is with a medicine that needs a prescription and supervision. Edwin Locke and Gary Latham, the authors of the theory, replied in defence of goals. According to the group's rejoinder, they accuse the critique of resting almost entirely on a few anecdotes [@ordonez2009b]. We read only the abstract of that rejoinder, and not Locke and Latham's text.

And tight deadlines in software? The review by Miikka Kuutila and colleagues brought together 102 papers. The predominant effect of time pressure is to increase efficiency and **reduce quality** [@kuutila2020, p. 49]. Small or moderate pressure may help. Very high pressure brings no further gain [@kuutila2020, p. 50]. Its most cited cause is, precisely, a wrong estimate [@kuutila2020, p. 1]. A recent study of eight open source projects found a mixed result: in some, technical debt grew as the date approached; in others, it stayed the same [@edbert2025].

Put together, Jatoba's 12-week target may have done some good. It focused the team on the form and the places. The harm begins when it is written over the estimate, because then the extra effort and the cut in tests become invisible. Grimstad and colleagues tell a story of their own: a project that "delivered on time" after cutting its tests. In any survey, it would appear as a spot-on estimate [@grimstad2006, p. 1-2].

## The tradition that starts from the target on purpose
There is a serious objection to this lesson. Industry knows a method that does the opposite of what is recommended here: it starts from the wish and forces the design to fit it. It is **target costing**. The starting point is the price the market would accept. The desired profit is taken off. What remains is the cost allowed. Joilson Magalhães, whose thesis at the Federal University of Santa Catarina studied the suppliers based inside Ford's plant in Camaçari, Brazil, sums up the reversal, drawing on Cooper and Slagmulder: cost becomes an input to the design of the product, and not its result [@magalhaes2007, p. 53].

Isn't that Jatoba's spreadsheet with a factory accent? The difference lies in what changes. In target costing, the **product** changes: another part, another material, another function. The discipline falls on the design, at the start, when it can still be altered. In the spreadsheet, the numbers changed, and the form, the places and the tests stayed identical.

That gives a quick test for any plan that "fits now": point to what became different in the work. If someone can show it, the target has done its job. If only the spreadsheet changed, it was written over the estimate. The exercise in the first pass, which chose the parts that fit into 12 weeks, is a small target-costing exercise for time. The comparison is this lesson's. The thesis is about cars, where a product is repeated by the thousand and its cost is well known. Software made for the first time has no such advantage, and an estimate is still needed to find out whether the new design really fits.

## The number changes at the moment of speaking
Medicine offers the experiment that engineering hasn't run. Elizabeth Lamont and Nicholas Christakis asked physicians in Chicago for two answers about patients with cancer who were entering hospice care. The first: how long do you think this person will live? The second: what would you say if they insisted on knowing? [@lamont2001].

```svg alt="Three bars: actual survival 26 days, formulated prognosis 75 days, prognosis that would be communicated 90 days" legenda="There are two steps. The first, from 26 to 75, is forecasting error. The second, from 75 to 90, appears at the moment of speaking."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="32" font-size="15" fill="#e6edf3" text-anchor="start">what happened</text><rect x="20" y="40" width="83" height="26" rx="5" fill="#94a3b8"/><text x="111" y="59" font-size="16" fill="#94a3b8" text-anchor="start" font-weight="700">26 days</text><text x="20" y="94" font-size="15" fill="#e6edf3" text-anchor="start">what the physician predicted</text><rect x="20" y="102" width="240" height="26" rx="5" fill="#facc15"/><text x="268" y="121" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">75 days</text><text x="20" y="156" font-size="15" fill="#e6edf3" text-anchor="start">what they would tell a patient who asked</text><rect x="20" y="164" width="288" height="26" rx="5" fill="#fb8b8b"/><text x="316" y="183" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">90 days</text><text x="200" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">median survival</text></svg>
```

The median forecast was 75 days. The one that would be spoken, 90. The real one, 26 [@lamont2001, p. 1100]. In 37% of cases, the physician would say exactly what they thought. In 40%, they would give another number, and in seven out of ten of those it would be a more optimistic one. In 23%, they would give no number at all [@lamont2001].

The second step has nothing to do with a lack of technique. The speakers knew what they thought, and changed the number out of care, fear or habit. The listeners ended up twice removed from reality without knowing it. A software project doesn't compare with a life, and the reason for the kindness is different. The mechanism helps us look at our own meetings: always ask "is this the number you believe, or the one that can be said here?". If the answer is the second, the important conversation hasn't happened yet.

## Three sentences that sound like one: "it is planned", "it will be ready", "we'll try"
Jatoba's minutes separate forecast, wish and promise. In the corridor nobody carries the minutes. What circulates is a sentence, and one swapped word undoes the whole sheet.

Two weeks after the agreement, Claudia speaks to the families at the gate: "full enrolment will be ready in 17 weeks". The sentence lost the line with the conditions. And a new one has appeared: payment has to pass the finance team's check, with Ivo, who has not yet set a day. Until he replies, week 17 is a forecast again. And Davi, full of energy, had said over coffee: "we'll try to get everything in by week 12".

| Sentence | What it states | What has to come with it |
|---|---|---|
| "It is planned for week 17" | A forecast | The dependency: "after the finance team's check" |
| "It will be ready in week 17" | A promise | Who promised, and under which conditions |
| "We'll try for week 12" | An effort | The chance, and what does **not** depend on it |
| "Soon" | Nothing | The day on which there will be a date |

In the author's practice, a date that awaits another team's yes goes out with the dependency **in the same sentence**. In two sentences, the second gets lost.

### What the listener does with "can"
Karl Halvor Teigen and Petra Filkuková showed people the variation in a product and asked for sentences with *will* or *can*. If a laptop battery lasts from 1.5 to 3.5 hours, people wrote that it **will** last 1.5 or 2.5 hours and **can** last 3.5. "Can" went to the highest value. In another experiment, people who read sentences with "can" took the outcome to be probable [@teigen2011].

Put the two halves together. The speaker chooses "can" for the best case, which is rare. The listener hears something with a good chance. We read the abstract, and the study is about sentences on products. That the same happens with "we can try for week 12" is this lesson's inference. The case in the first pass shows the same stumble: Davi said "we'll try", and Claudia heard a yes.

### Where to put an attempt
Trying is legitimate. The mistake is to rest other dates on the attempt. The list of ten deliveries helps: within 12 weeks, everything was ready in 3 out of 10. If the school office lets its extra desk staff go in week 12 counting on that, its plan fails 7 times out of 10.

The author puts the attempt in the plan under its proper name and with one rule: **it does not enter the sum of any other date**. If it happens, very good. If not, nothing breaks.

Look at who loses by this honesty. Claudia wanted to give good news to the families, who have been waiting since last year. Davi wanted to show ambition, and hearing "don't count on it" cools the team. Ivo finds out that his name is on a sheet he has not seen. Nair has two reasonable ways out.

| Route | Gains | Loses |
|---|---|---|
| Tell nobody about the attempt | No false expectation | If it works, nobody is prepared; the team feels it is hiding something |
| Tell people, under the proper name, and say what does not change | Trust, and Davi's energy stays in place | Someone will hear "week 12" all the same, and will need correcting |

She chooses the second and rings Ivo first: "the day of your check decides week 17. What date may I write?". Then she agrees the wording with Claudia: "The form and the places arrive in week 12. Payment is planned for week 17, after the finance team's check. We'll try for sooner, and the school office keeps its desk open until then".

Claudia makes the correction at the gate, a week later. It is uncomfortable for a minute. A correction in week 3 costs a sentence. In week 17, it would cost a queue.

::: exercicio Mend the sentences
Rewrite them so that each says what is known. (a) "The new system goes live in May." Security approval is missing, with no date. (b) "I think we can bring the house move forward." The chance is 2 in 10, and the van is already booked for later. (c) "There will be news soon."
:::
::: solucao
(a) "The new system is planned for May, if security approves it by the end of April. I will ask them for the date today." (b) "We'll try to bring it forward. The chance is small, 2 in 10, and the van stays booked for the agreed day." (c) "There is no date yet. On Monday the 8th I will tell you when there will be one."

**Marking, from 0 to 5.** In (a), dependency and date in the same sentence (1), and someone is going to ask security (1). In (b), the chance appears (1) and nothing starts to depend on the attempt (1). In (c), there is a day for the date (1).
:::

**One step up.** A principal listens to the meeting through its verbs and mends them on the spot, without embarrassing anyone: "planned or promised?". A director knows that her sentence changes verb on the way down and on the way up. When she repeats "planned", everyone hears "will". So she writes the condition even when it looks like weakness. And she protects whoever used the right verb: if the team that said "we'll try" is chased as though it had promised, nobody will tell her again what they would like to try.

## The wrong word reaches parliament
In 2003, a Norwegian survey found, in government projects, a larger distance between most likely and actual effort. The country's largest morning newspaper announced on its front page that there were yearly overruns of 6 billion kroner. The matter reached parliament. The study wasn't about overspent budgets. It measured the distance from the **most likely** value, which usually sits below the budgeted one [@grimstad2006, p. 1]. The survey became part of Moløkken-Østvold's thesis: in public projects the average overrun was 67%, against 21% in private ones [@molokken2004, p. II].

The difference exists and calls for an explanation. The headline, however, swapped an estimate for a commitment, and public debate turned on whether to believe the number, instead of on how to buy software better. When you read that "projects overrun by X%", ask: compared with which of the seven numbers?

## When separating the three gets in the way
- **Small, reversible work.** For a half-day task, three lines cost more than the error they prevent.
- **Exploration.** If nobody knows whether the path exists, a range for the date has false precision. Promise a date for **deciding**, not for delivering.
- **A date set by law.** The target isn't negotiable. Write the estimate all the same, because it says how much scope has to go.
- **Theatre.** If the decision has already been made, asking for an estimate only lends it the look of method. Estimators have the right to ask: "what would change if the number were different?".

Some people also lose from clarity. A manager who survived on ambiguity is exposed. A team that hid maintenance inside its estimates no longer has anywhere to put that work. If the organisation doesn't open an honest line for maintenance, the three-line sheet will take away the only defence the team had. Whoever introduces the practice should open that line first.

# agora
## Exercises, from the sentence to the contract
::: exercicio 1. Which act is this?
Classify each sentence as an estimate, a target, a commitment or "impossible to tell", and rewrite the ones that leave doubt: (a) "The health centre needs to open before winter." (b) "Works like this took between 5 and 15 months." (c) "It'll be ready in August." (d) "You can tell the patients: room 2 opens on 3 August." (e) "I'll do my best for August." (f) "The budget foresees August."
:::

::: solucao
(a) A target, with a reason and no declared owner. (b) An estimate, based on history. (c) Impossible to tell: it may be a forecast, a wish or a promise. Rewrite it with a verb: "I forecast August, with half of similar works finished by then" or "I commit to August". (d) A commitment. It authorises someone else to act on the date. (e) Impossible to tell, and it is the most dangerous sentence on the list. The speaker means "no guarantee", and the listener keeps "August". (f) Impossible to tell: "foresees" suggests an estimate, and a budget is a decision. Ask whether the value already includes a buffer.

The test that settles doubtful cases: could someone rearrange their life on the strength of this sentence, and does the speaker know it? If so, treat it as a promise and confirm it.
:::

::: exercicio 2. The chance of the next one
The health centre has nine similar works: 5, 6, 6, 7, 8, 9, 9, 11 and 15 months. (a) How many fitted into 9 months? (b) What chance would you give the next one, under exchangeability? (c) Someone suggests promising 15 months "to be certain". Comment.
:::

::: solucao
(a) Seven: 5, 6, 6, 7, 8, 9 and 9. In the past, 78%. (b) By the theorem, $7/(9+1) = 70\%$; the tie at 9 may raise slightly the chance of fitting into 9 or less. (c) The longest of the nine gives $9/10 = 90\%$, and not certainty. The next one may be the worst of all. Besides, 15 months has a cost: six months of a closed room compared with promising 9. Certainty isn't for sale. What you buy is less risk, at a price.
:::

::: exercicio 3. The cheapest promise
In the same health centre, each month late costs 6 (patients sent to another town) and each month promised in excess costs 2 (the contract for the rented room). Use the nine cases as the distribution. (a) Which date gives the lowest average cost? (b) What if both costs were equal to 3? (c) Who should supply each number in the sum?
:::

::: solucao
(a) The quantile is $6/(2+6) = 0.75$. The smallest date with at least 75% of the cases is 9, with $7/9 \approx 78\%$. The average cost is 8.22. For comparison: 8 months cost 9.78 and 11 months cost 8.67. (b) The quantile becomes 0.5, and the answer is 8 months, with a cost of 6.67. (c) The durations come from those who know the works. The cost of being late comes from those who treat the patients, with the patients taking part. The cost of waiting comes from whoever pays the rent. If one person filled in all three columns, be suspicious.

The difference between 9 and 11 months is small, 0.45. The sum isn't precise enough to decide between them. It clearly rules out the extremes: 5 months would cost 20.67, and 15 would cost 13.11.
:::

::: exercicio 4. The yardstick that teaches error
A company rewards teams on the average of (actual − estimated) ÷ actual, and the closer to zero the better. An item may take 2 or 6 days, with equal chance. (a) Which estimate gives an average of zero? (b) What is the true mean? (c) What happens to planning if every team learns to play the game?
:::

::: solucao
(a) The average of the measure is $1 - e \cdot \tfrac{1}{2}\left(\tfrac{1}{2} + \tfrac{1}{6}\right) = 1 - e/3$. It is zero at $e = 3$. (b) The mean is 4. (c) Everyone starts reporting 3 instead of 4. The sum of a hundred items promises 300 days and uses close to 400. The accuracy report looks perfect and the portfolio runs a third over. The correction is to divide by the estimate: the average of $(actual - e)/e$ is $(4 - e)/e$, which is zero at 4.
:::

::: exercicio 5. The value of not informing
In the conversation model of the previous part, the misalignment is $d = 0.15$. (a) Where is the border? (b) What fraction of cases is called "large"? (c) Name two changes in an organisation that would reduce $d$ and one that would increase it.
:::

::: solucao
(a) $x = 0.5 - 2 \times 0.15 = 0.2$. (b) 80%. (c) They reduce it: guaranteeing that slack handed back won't be cut from the next budget; judging people by the quality of the basis they used, and not by distance from the target. It increases it: announcing that the first number given will be the ceiling. Other answers count if they explain why they change what the person **gains** from the answer. "Running a training course on estimation" doesn't change $d$.
:::

## A qualifying case: the vaccine app
::: exercicio 6. Three numbers and a press conference
The Health Department of Tres Barras, a fictional town, wants an app for booking vaccinations. The numbers are invented. The press conference is tomorrow. You coordinate the project and have these facts:

- **Mayor:** "I'm going to announce that it will be ready in 10 weeks, before the winter campaign." The campaign starts in week 11, by decision of the ministry.
- **Supplier:** a signed proposal for 10 weeks. In conversation, the manager said "it's tight, but we'll find a way".
- **The department's team:** it estimated 14 weeks. After hearing the mayor's date, it sent a "revised" version of 11, without explaining what had changed.
- **History:** in 12 projects by the same supplier, the ratio of actual to promised time was 0.9, 1.0, 1.0, 1.1, 1.1, 1.2, 1.3, 1.3, 1.5, 1.6, 1.8 and 2.4.
- **Community health workers:** the app replaces the queue with paper tickets. In the rural district, 30% of older people have no mobile phone.
- **Legal department:** the contract has a penalty for delay, and nobody has discussed the scope of testing.

Write, in no more than two pages: (1) what each number is; (2) an estimate, and what it is worth; (3) what the mayor can announce tomorrow; (4) the agreement you propose to the supplier; (5) what would make you change your position.
:::

::: solucao A defensible answer, with comments
**(1) Each number.** The mayor's 10 weeks are a target, with a strong reason and an external date. The supplier's 10 are a commitment on paper and, from what the manager said, a fragile forecast. It is a promise made with the target in hand. The team's 14 are the only estimate made before hearing the date. The 11 are suspect: nothing changed in the work, and the number moved towards the wish. Ask what changed. If the answer is "nothing", go back to 14.

**(2) Estimate.** Apply the ratios to the 10 promised weeks: 9 to 24 weeks, with a median of 12.5. It fitted into 10 weeks in 3 of the 12 cases. It fitted into 16 weeks in 10 of the 12. For the next one, under exchangeability, the chance of fitting into 10 is around $3/13$, 23%, and into 16, $10/13$, 77%. The team's 14 fall inside the range, which gives some support to both sources. Limits: there are 12 cases, we don't know whether the projects were similar, and the ratio may reflect changes requested by clients.

**(3) The press conference.** The mayor can announce the **campaign** on the right date, because it doesn't depend on the app. The mayor can say that digital booking will arrive in stages, with the first on trial in one unit. "App ready in 10 weeks" shouldn't be announced. Precise information, given in public by an authority, makes families organise themselves. Telephone booking and paper tickets continue, and that needs to be said first, for the sake of those without a mobile phone.

**(4) The agreement.** Swap a single promise for two: in 10 weeks, booking for one vaccine in one unit, with the tests described; the rest in 16, with a review in week 5. Write down what the penalty covers. A penalty on a date that the supplier itself considers tight buys cuts in testing, not speed. Ask the legal department to assess the change. **Price:** two ways of booking for six weeks and a less striking news story.

**(5) What would change it.** If the three projects that met the date were precisely the booking apps, the chance of 10 weeks rises a great deal. If the supplier shows a finished product in use in another town, the work is a different one. If the ministry postpones the campaign, the target loses its reason.

**Another answer also stands:** drop the app for this campaign and use the 10 weeks to improve the telephone line. It is preferable if the present queue works and the team can't keep two channels going. **What doesn't stand** is asking for "an extra effort" without saying what goes, or publishing 24 weeks for self-protection without offering the campaign anything.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Naming the numbers | "They are all estimates" | Separates the three acts | Points out that the 11 were contaminated and asks for the basis |
| Using the history | Only the mean of the ratios | Counts how many fitted | Tells past from forecast and states the limit of 12 cases |
| Communicating | Repeats the target or dumps the range | Announces stages | Starts from what the family will do with the sentence |
| People | Absent | Mentions those without a mobile | Changes the decision because of them |
| Reversal | Says nothing | "If there are new data" | Says which datum would change which part |

## A research project that fits into a semester
**Question.** In public technology contracts in Brazil, does the duration in the tender notice work as an estimate or as a target?

**Measurement idea.** Forecasts tend to produce varied numbers. Wishes prefer round ones: 6, 12 and 24 months. If durations pile up at those points and actual durations don't, there is a sign that the notice records a wish.

**Data.** Between 150 and 300 software development contracts with an initial duration and amendments, from transparency portals. Record the dates of publication, signature, each amendment and closure.

**Analysis.** Compare the proportion of round durations in the notice and in execution, with an interval. Then see whether contracts with a round duration have more amendments, controlling for value and agency. Sort the justifications for the duration into "a study is attached" and "none", with two people classifying without conferring.

**Threats to validity.** A round duration may come from the rule on yearly contracts and not from a wish: compare with continuous services. Contracts closed early disappear from the sample. A time amendment may be a legitimate change of scope. The study shows association, not intention.

**What would change the conclusion.** If notices with a study attached show the same concentration of round numbers and the same rate of amendments, the preliminary study is making no difference. That would be a more awkward finding than the original one.

# lembrar
## The debate that divides the field
::: debate Is it worth estimating?
**Those who defend estimating** remind us that someone is always waiting on the other side. A school doesn't hire, a family doesn't book a day off and a hospital doesn't change systems without some idea of when. Refusing the number only passes the risk to whoever has less information.

**Those who defend estimating less** point to what this lesson has shown. The number is contaminated by the target, distorted by interests and read as a promise. Better to deliver in small parts and leave the decision for when something is ready.

**Where each is right.** If the decision changes with the number, estimate. If it doesn't, save the effort. Small deliveries reduce the size of the bet; they don't remove the question asked by whoever is waiting. The lesson's position is that the fault lies less in estimating than in erasing the difference between forecasting, wanting and promising.
:::

## Open problems, and how to attack each one
::: aberto What do people understand when asked for "an estimate"?
Jørgensen concludes that the bias in a good share of studies can't be interpreted, because they don't say which kind of number they asked for [@jorgensen2022, p. 7-8]. **Question:** faced with "how long does it take?", which quantile do people report, and does it change with their role? **Method:** ask for the same task with four randomly assigned wordings and compare with the actual time. **Data:** short tasks that finish within days. **Threat:** a short task may not represent a long project. **What would change the conclusion:** if all four wordings give the same number, the choice of words matters less than this lesson supposes.
:::

::: aberto Does separating the three numbers improve anything?
The Norwegian case is the best evidence we found, and it has no comparison group. **Question:** do teams that record estimate, target and commitment on separate lines cut fewer tests and renegotiate earlier? **Method:** introduce the sheet at randomly chosen moments, team by team, within one organisation. **Data:** the week of the first renegotiation, and planned tests that weren't done. **Threat:** teams talk, and those who haven't received the sheet may copy it. **What would change the conclusion:** no difference after two cycles. We didn't find an experiment like this in our search. That doesn't prove that none exists.
:::

::: aberto How much of the distortion is intentional?
Magazinius and Feldt measured perception. Flyvbjerg and colleagues inferred intention from the shape of the error. Love and Ahiaga-Dagbui reject the inference. **Question:** how much does the number change when only the estimator's interest changes? **Method:** ask two randomly formed groups for the same estimate, one that gains from approval and one that doesn't. **Data:** the difference between the groups. **Threat:** in a laboratory the interest is small and reputation isn't at stake. **What would change the conclusion:** if both groups err equally, optimism explains more than strategy.
:::

## What would make this lesson change its mind
- If experiments show that knowing the target **improves** accuracy, the "estimate first" order loses its reason. There is a plausible path: the target also conveys the size the client has in mind.
- If the evidence on difficult goals in complex work turns out more favourable than it looks, writing a bold target into the plan, openly, may pay off.
- If organisations with detailed minutes renegotiate **less**, for fear of what was signed, the sheet needs to be lighter.

## Take this into Monday
Next time a date comes up in conversation, ask five questions:

1. Is this number a forecast, a wish or a promise? Which verb belongs here?
2. Whose is it, and what does that person lose if it fails?
3. Did whoever estimated know the desired date before estimating?
4. What is the gap between forecast and wish, and who is in charge of it?
5. Who will organise their life around this date, and what do they need to hear?

And a sentence to keep in your pocket for when someone asks "can you do it in 12?": "I can tell you how often 12 was enough, and what would have to go for me to promise 12. Which would you like first?".
