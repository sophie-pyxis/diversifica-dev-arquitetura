# ideia
## Every decision carries a hidden "while"
The short part says that a decision holds for as long as its context is true. That sentence is worth taking apart, because it changes what gets written in the record.

"We shall keep the videos on the school computer" looks like a complete statement. Half of it is missing. The team decided so **because** the archive was small, **because** the disk had room and **because** nobody needed to watch the lessons from home. The whole sentence is: while these three things are so, we shall keep them there.

::: definicao Decision in force
A decision is made of three parts: the **choice**, the **premises** on which it rested and a way of **noticing** when a premise falls. It is in force on a given day if it had been accepted by that day, if no other has taken its place and if the premises still stand.
:::

The definition is the lesson's own. Notice that the first two conditions can be checked in the folder of records. The third can be checked only **in the world**. A file may say "accepted" for years after the decision has lost its support. Nobody made a mistake in filing it. It is only that nobody looked outside.

::: definicao Review trigger
An observable condition, written next to the decision, that obliges a named person to look again at the premises within a set time.
:::

Observable, obliges, person, time. Take away any of the four and the trigger becomes an ornament. The part "Line by line" shows how.

## In force, obeyed and good are three questions
In conversation, "does this decision still hold?" mixes three doubts. Separating them settles half the arguments.

| question | where it is answered | who answers |
|---|---|---|
| is it **in force**? | in the record and in the premises | whoever keeps the folder |
| is it being **obeyed**? | in the system and in daily work | those who build and those who operate |
| is it **good**? | in the results | those who use it and those who pay |

The answers do not go together. A decision may be in force and ignored by all: the rule exists, and each team does it in its own way. It may be obeyed and not in force: the new document came out, and people carry on along the old path from habit. It may be in force, obeyed and bad, and then no alarm on premises will ring.

Each combination calls for its own remedy. For the ignored one, find out why nobody follows it before enforcing it. For the one obeyed from habit, close the old path. For the bad one, a trigger on results. Whoever treats all three with "let us review the ADR" writes a better text and changes nothing in the world.

This lesson looks after the first question and touches the other two where they cross. The second, checked by machine, is in [aula:fitness].

## Lawyers have an old name for this
The idea of an agreement with a built-in "while" is far older than computing. In law it has a Latin name: *rebus sic stantibus*, things standing thus.

The place where it teaches most is the **judgment**, the firmest decision there is. Once a case is over, nobody may judge the same question again. Brazil's code of civil procedure opens one exception. If the relation continues in time, like a maintenance payment due every month, and "a change in the state of fact or of law" has come about, the party may ask for a review [@cpc2015, art. 505, I].

Marcela Cardozo studied the subject in a master's dissertation on tax rulings. She shows how the country's Superior Court of Justice puts the rule: a judgment's effect lasts **while the presuppositions** of fact and law that supported it **remain unaltered** [@cardozo2022, p. 33]. It is the definition of a decision in force, written by a court.

The most discussed case came on 8 February 2023. Two companies held final judgments, from the 1990s, saying that they did not owe a certain tax. In 2007, the Supreme Court declared the tax constitutional. Did the judgments still hold? The court decided that, for taxes paid continuously, the effects cease from a ruling of its own to the contrary, in certain kinds of case, and **without anyone having to bring another action** [@stf2023].

The ruling split the court over from **when**. It left a lesson that serves any folder of records: a decision may stop holding on the day the world changes, and not on the day someone updates the paper. Those who trust only the paper find out later, and with interest.

The law also warns against abuse of the idea. To end a contract because it has become too heavy, the civil code requires **extraordinary and unforeseeable** events [@codigocivil, art. 478]. An ordinary business risk is no excuse. Without that brake, every agreement would last until the first inconvenience. It is the same with architecture decisions: "the context has changed" must point to **which** premise fell. "Now I prefer something else" is a change in the decider, and not in the context.

## Four ways for a decision to leave the stage
Record templates usually offer a field with "superseded" and "deprecated". Those are loose words for quite different situations. Public law separated four, and the separation avoids costly mistakes.

| exit | what happened | does the past still hold? | example at the school |
|---|---|---|---|
| **superseded** | another decision took its place | yes, until the date of the swap | ADR 11 takes the place of ADR 4 |
| **withdrawn** | it stopped being suitable, and nothing replaces it | yes | the school stops sending text messages and gives no notice in any other way |
| **spent** | it did what it had to do | yes | "migrate the tapes by June", with the tapes already migrated |
| **annulled** | it was born with a defect | no: what was done on the strength of it must be reviewed | the 700-gigabyte disk always held 500 |

The difference between the second and the fourth is in the law. Brazil's public administration **must annul** its own acts when they are legally flawed, and **may revoke them** for reasons of suitability, with acquired rights respected [@lei9784, art. 53]. The third appears in the decree that ordered a clear-out of the stock of federal rules: it made it compulsory to repeal in writing those whose effects were already spent [@decreto10139, art. 8].

Why does the fourth row deserve so much care? Because it changes what is done next. When a decision is superseded, people look ahead. When it was born wrong, they look **back** as well. If the disk never held 700 gigabytes, how many lessons were recorded over others? Marking "superseded" in that case is a polite lie. It says that the decision was good and grew old.

```svg alt="Four bands: superseded, another took its place, look ahead; withdrawn, no longer suitable, look ahead; spent, its task is done, nowhere; annulled, born with a defect, look back as well" legenda="Read each row from left to right. The right-hand column says where to look after changing the record's status."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="40" width="236" height="54" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="24" y="63" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Superseded</text><text x="24" y="83" font-size="15" text-anchor="start" fill="#d3dde8">another took its place</text><text x="318" y="73" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">ahead</text><rect x="12" y="106" width="236" height="54" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="24" y="129" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Withdrawn</text><text x="24" y="149" font-size="15" text-anchor="start" fill="#d3dde8">no longer suitable</text><text x="318" y="139" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">ahead</text><rect x="12" y="172" width="236" height="54" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="24" y="195" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Spent</text><text x="24" y="215" font-size="15" text-anchor="start" fill="#d3dde8">its task is done</text><text x="318" y="205" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">nowhere</text><rect x="12" y="238" width="236" height="54" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="24" y="261" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Annulled</text><text x="24" y="281" font-size="15" text-anchor="start" fill="#d3dde8">born with a defect</text><text x="318" y="271" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">back as well</text><text x="130" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">what happened</text><text x="318" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">look</text><text x="200" y="318" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Only the annulled one casts doubt on the past</text></svg>
```

## Taking one idea out of a set forces a choice
There is a logical theory of what happens when a belief is taken out of a set in which several rest on one another. It became known by the initials of Carlos Alchourrón, Peter Gärdenfors and David Makinson, who published it in 1985. Part of its origin lies in law: the model came, in part, from attempts to formalise changes in **norms**, and not in beliefs [@hansson2026]. The question facing someone who repeals a law and someone who supersedes an ADR is the same.

The result that matters here can be seen in three sentences:

1. The school keeps the videos in a single place.
2. The office computer is that place.
3. So anyone who wants to watch a lesson again goes to the office.

The school decides that sentence 3 can no longer be true: people want to watch from home. What falls? It may be 2, and the single place becomes another. It may be 1, and there will be copies. **Logic requires one of the two to fall and does not say which.** Something else decides: what is more important, firmer or dearer to give up.

That is why "decision 4 no longer holds" is incomplete news. The new record has to say **which premise was given up**. If it was 2, everything that depended on there being a single place still stands. If it was 1, there is more to review: the backup, the rule on who deletes, the answer to families.

## Neighbours that get mixed up
- **Writing the record well.** The format and the reasons belong to [aula:adr]. Here the record already exists, and the subject is its life.
- **Changing a design.** A design brings together many decisions, and the change of version is in [aula:versaodesign]. An ADR holds one, and so the swap is whole.
- **Recorded debt.** An accepted deviation has a day to end, as in [aula:dividaregistro]. A decision with a trigger has no day: it may hold for twenty years.
- **Architecture erosion.** That is the system moving away from what was decided. Here it is the other way round: the system obeys, and it is the world that has moved. Ruiyin Li and colleagues gathered 73 studies on erosion. Among the non-technical reasons, the most often cited is knowledge that evaporates, in 11 of them [@li2022, p. 32]. An expired decision that nobody reviews feeds both problems.
- **The cost of turning back.** What it costs to undo is the subject of [aula:reversivel]. The dearer it is, the sooner the trigger has to ring.

# imagine
## The label and the pressure gauge
The extinguisher gets two things right. The date was written calmly, and not in the middle of a fire. And the sheet keeps which one was on the wall in each month.

It misleads because it **expires by date**. The powder cakes with time, fire or no fire. An architecture decision does not go off by itself on the shelf. It may hold for fifteen years in one place and three months in another. The date is a good reminder to look. As proof of expiry, it will not do.

Look at the extinguisher again. Besides the label, many have a small pressure gauge with a green band. The needle measures the condition that matters: is there pressure for it to work? **The label is a date; the gauge is a trigger.** A good record has both. The gauge warns when something has changed. The label makes sure that someone comes by even if the needle is stuck.

The comparison still hides one person: whoever does the rounds. A gauge in the red, in a corridor nobody walks along, has the same effect as no gauge at all.

# preveja
## How long does a good decision last?
The lesson's question had a number and an answer. Before it comes a prediction that hardly anyone makes aloud: for how long will this hold?

We did not find, in this search, a study that measures the useful life of architecture decisions. Medicine has measured that of their two closest relatives, and the answers are surprising.

**Guidelines.** Paul Shekelle and colleagues examined 17 clinical guidelines from a United States agency, asking those who had written them and looking for new evidence. Seven needed a major update and six a minor one. Three were still valid. Half were out of date in 5.8 years, with a confidence interval of 5.0 to 6.6. And 90% still held up to 3.6 years [@shekelle2001].

**Reviews of studies.** Kaveh Shojania and colleagues followed a hundred systematic reviews, the texts that bring together all the research on a question. The median time until a sign that an update was needed was 5.5 years. Almost the same as for guidelines. But in 23% of them the sign came in under two years, in 15% in under one, and in 7% **it already existed on the day of publication** [@shojania2007].

Half fall at about the same time in both cases. The road there is the opposite, and the road matters more.

::: exemplo Two ways of growing old
If each year brought the same chance of expiry, a median life of 5.5 years would give 12% expired in one year and 22% in two. The figures for reviews are 15% and 23%. They age almost like a coin tossed every month: the risk is there from the first day.

Do the same sum with the guidelines. With a median of 5.8 years and constant risk, the first 10% would expire in about 11 months. The study found 3.6 **years**. Guidelines stay firm for a good while and then fall almost together, like tyres from the same batch.
:::

The sums are the lesson's, made from the abstracts of the two studies, and there are few documents behind them: 17 in one case, a hundred in the other. They serve for a question that alters routine: **does your decision age like a tyre or like a coin?**

```svg alt="Two curves over eight years. The one for guidelines stays near 100% until the third year and then falls fast. The one for reviews falls from the first day. Both cross 50% between 5 and 6 years" legenda="Curves drawn by the lesson to pass through the figures in the two abstracts. They meet near the halfway mark and tell different stories in the first three years."
<svg viewBox="-14 0 414 290" font-family="system-ui"><rect x="-14" width="414" height="290" fill="#0f1419"/><path d="M44 40V236H388" fill="none" stroke="#64748b" stroke-width="1.5"/><path d="M44 46 L54 46 L65 46 L76 46 L86 46 L96 46 L107 47 L118 47 L128 48 L138 49 L149 51 L160 53 L170 55 L180 59 L191 63 L202 68 L212 74 L222 81 L233 89 L244 97 L254 107 L264 117 L275 128 L286 139 L296 150 L306 161 L317 172 L328 182 L338 192 L348 200 L359 208 L370 214 L380 220" fill="none" stroke="#facc15" stroke-width="3.5"/><path d="M44 46 L54 52 L65 58 L76 63 L86 68 L96 74 L107 79 L118 84 L128 88 L138 93 L149 97 L160 102 L170 106 L180 110 L191 114 L202 118 L212 121 L222 125 L233 128 L244 132 L254 135 L264 138 L275 141 L286 144 L296 147 L306 150 L317 152 L328 155 L338 157 L348 160 L359 162 L370 164 L380 167" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M44 141H388" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 5"/><text x="40" y="51" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="40" y="146.0" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><text x="44" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="128" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="212" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="296" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="380" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">years</text><text x="250" y="72" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">guidelines: tyre</text><text x="64" y="206" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">reviews: coin</text><text x="44" y="22" font-size="15" text-anchor="start" fill="#e6edf3">share that still holds</text><text x="195.20000000000002" y="0" font-size="15" text-anchor="start" fill="#e6edf3"></text></svg>
```

Decisions resting on something that grows slowly, such as volume, team or cost, tend to be tyres. It is not worth looking every month at the start. Decisions resting on something that may change in a morning, such as a supplier's policy, a regulation or one person's departure, are coins. For them, only a warning from outside will do.

## "If it had changed, we would know"
Another common prediction is that an expired decision gives itself away. A set of real records suggests caution.

Priyabanta Sandulu and colleagues gathered 1,060 ADRs from 36 open source projects. Of these, 572 had the status "accepted". Those marked as superseded were 59, and in 283 no status could be read at all [@sandulu2026, p. 3].

There are two readings. The optimistic one: 9 in every 10 decisions are still good. The pessimistic one: people change the decision and do not go back to the file. The study does not separate the two, and the presence of so many records with no status weighs in favour of the second. **The number of superseded records measures how much the team writes, and not how much the world changes.** If your folder is three years old and has no superseded record, the likeliest explanation is not that you are always right.

## "It will be the technology that changes"
Ask a team to predict what will bring the decision down, and the answer is usually technical: volume, version, a new tool. It is worth looking at what brought down the decisions told in this lesson.

| decision | premise that fell | where the change came from |
|---|---|---|
| videos on the computer | it fits comfortably | use grew |
| judgment on a tax | the law is unconstitutional | another decision, in another case |
| Thames defences by 2065 | the risk rises slowly | the sea rising faster, and better models [@te2100news] |
| a wall of 5.5 metres | the past shows the worst case | a new sum about the same sea |

In the last row, **the world had not changed: what was known about it had**. Japan's sea was the same before and after the sum. In the third, the two things added up.

Triggers tied to measures of volume do not catch this kind. For it, the question on the rounds is another: "has any new way of estimating this appeared?". In technology, these are the load tests nobody had run, another company's incident report, the survey of those who use the system. A premise may fall through knowledge, and the day on which that happens is usually an ordinary Tuesday, with an e-mail attachment.

## "Whoever decided is the best person to review"
It seems natural to hand the decision back to whoever took it, because they know the context. Research on persistence in bad courses recommends company. Dustin Sleesman and colleagues gathered 35 years of studies on why people keep investing in something that is going badly [@sleesman2012]. The subject is large enough to sustain a meta-analysis, and that is already a warning.

Whoever decided has the knowledge and also has something to lose. The lesson's way out is to separate the roles: whoever decided explains the premises; another person answers whether they still stand. A trigger with a number helps because it was written when nobody yet needed to defend themselves.

# rodar
## The school's trigger rang too late
In the lesson's case, the trigger was 500 gigabytes, the disk holds 700 and the reading was 620. The decision goes on the agenda for the next meeting. Was there time?

It depends on two things the record did not say: how much the archive grows in a month and how long it takes to change solution. Suppose 40 gigabytes a month and three months to choose, contract and copy everything.

::: teorema Where to put the trigger
A measure grows by at most $c$ a month. The system fails on reaching $L$. The team measures every $m$ months and takes $t$ months between the alarm and the new solution being live. The solution always arrives in time if, and only if, the trigger $g$ satisfies
$$ g \le L - c\,(t + m) $$
:::

::: demonstracao
In the worst case, the measure passes $g$ right after a reading, and is seen only $m$ months later. By then it stands at almost $g + c\,m$. During the move it grows by a further $c\,t$. The value when the solution arrives is at most $g + c\,(m+t)$. Requiring this not to exceed $L$ gives the inequality. If $g$ is above that limit and growth is at its maximum, the final value goes beyond $L$, and the solution arrives late.
:::

With monthly readings, the school's sum is $700 - 40 \times (3 + 1) = 540$. The trigger of 500 was well placed, with a small margin. The problem is another: the reading of 620 shows that it rang about three months ago and **nobody heard**. There are 80 gigabytes left, two months of lessons. The move takes three. The school will need an interim measure, such as deleting repeated rehearsals or buying an external disk, before the final decision.

```svg alt="A line rising from 460 in April to 700 in October. It crosses the trigger of 500 in May and stands at 620 in August. The move, started in August, runs to November, after the disk fills in October" legenda="The white line is the archive. The trigger fired in May, at the yellow dot. The school heard it only in August, at the blue one. The purple bar is the time the move takes."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><path d="M30 84H390" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="32" y="75.6" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">disk full: 700</text><path d="M30 188H390" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="388" y="207.6" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">trigger: 500</text><path d="M40 208L328 84" stroke="#e6edf3" stroke-width="4"/><rect x="232" y="133" width="144" height="24" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="304" y="150.2" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">move: 3 months</text><circle cx="232" cy="125" r="7" fill="#6aaeff"/><text x="222" y="117.19999999999999" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">620</text><circle cx="88" cy="188" r="7" fill="#facc15"/><text x="40" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">Apr</text><text x="88" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">May</text><text x="136" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">Jun</text><text x="184" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">Jul</text><text x="232" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">Aug</text><text x="280" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">Sep</text><text x="328" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">Oct</text><text x="376" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">Nov</text><text x="200" y="304" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">The disk fills before the move is over</text></svg>
```

Almost every badly written trigger goes wrong here. Someone takes the system's limit, knocks off 10% "to be safe" and moves on. The right deduction is not a percentage. It is the time to react, converted into the unit of the measure.

## An alarm that rings for nothing teaches people not to hear
Measures tremble. One month has a festival and many recordings. Another has holidays. If the trigger fires in the first month above the limit, it sometimes fires by chance.

The classic way out is to require the measure to pass the limit for two or three months in a row. That costs time. Both can be measured. In the first test, the archive stands still at 400 and only wobbles: every alarm is false. In the second, it grows by 10 a month, and what matters is how much space was already taken when the alarm rang.

The invented tremble has a deviation of 40 gigabytes. With the archive standing still at 400, a reading passes 500 only if chance adds more than 100, or 2.5 deviations. On a normal curve, that happens in 0.62% of months. It sounds rare. Over 60 months, the chance that it never happens is 0.9938 multiplied by itself 60 times, about 69%. That leaves 31% of schools with at least one false alarm. Two months in a row call for 0.62% of 0.62%, and the chance over five years falls to about 0.2%.

We checked this with a random draw of 2,000 schools for each row, and also measured the real space on the day of the alarm, with the archive growing:

| months in a row required | schools with a false alarm in five years | space already taken when the alarm rings |
|---|---|---|
| 1 | 30% | 474 gigabytes |
| 2 | under 1% | 514 gigabytes |
| 3 | under 1% | 538 gigabytes |

Requiring one month gives a false alarm in 30% of the simulated schools, over five years. Requiring two months removes almost all the false alarms and costs 40 gigabytes of delay. Requiring three costs a further 24 and buys nothing. The figures are invented, and the shape of the result recurs: **the second confirmation is worth a great deal, and the third, little.**

Put the two ideas together. Each confirmation required increases the $m$ of the theorem. If you ask for two months in a row, the trigger has to come down by one more month of growth.

## Going back calls for another limit
Suppose the monthly cloud bill passes 200 and the school returns to the computer. The next month, the price falls to 190. Does it go back to the cloud? And if it rises to 205?

With a single limit, the school spends the year swapping. Each swap costs hours of copying and weeks of confusion. The solution is to have **two** limits, with a gap between them: leave the cloud above 200 and return only below 120. Inside the band, stay put.

::: lema The band that prevents coming and going
If a swap costs $k$ and the monthly advantage of being in the right place is proportional to the distance from the break-even price, swapping pays only when the accumulated advantage, over the time it is expected to last, exceeds $k$. Near break-even, the advantage is almost zero, and no swap with $k > 0$ pays.
:::

::: demonstracao
Let $x$ be the distance of the price from the break-even point, $b\,x$ the monthly advantage and $n$ the months it should last. The gain is $n\,b\,x - k$. It is positive only if $x > k/(n\,b)$. As $k$, $n$ and $b$ are positive, there is always a band around break-even in which the gain is negative, in both directions.
:::

Thermostats work this way, and for the same reason. For the record, the consequence is one more line: besides what would make you **leave** the decision, write what would make you **return** to the rejected one. The two numbers are different, and the difference is the cost of swapping.

The band also explains why two companies in the same market may both be right in opposite choices. One went in when it was cheap and has not yet reached the limit for leaving. The other never went in, and today's price does not tempt it.

## How often to look at what is not measured
Many premises have no measure. "The supplier is still the best." "The team still knows this language." For those, all that remains is to set a date. Which one?

Let $r$ be the cost of a review, $\lambda$ the chance per month that the premise falls and $h$ the monthly cost of carrying on with an expired decision without knowing. Whoever reviews every $T$ months pays $r/T$ a month in reviews. A premise that falls between two reviews stays hidden, on average, for $T/2$. The approximate monthly cost is
$$ \frac{r}{T} + \lambda\,h\,\frac{T}{2} $$

::: teorema The interval that costs least
That cost is lowest at $T^{*} = \sqrt{2r / (\lambda h)}$.
:::

::: demonstracao
The derivative in $T$ is $-r/T^2 + \lambda h / 2$. It vanishes at $T^2 = 2r/(\lambda h)$. The second derivative, $2r/T^3$, is positive, so the point is a minimum.
:::

An invented example. A review costs 2 hours. Carrying on with an expired decision costs 5 hours a month. The chance of falling is 1% a month, similar to that of medical reviews. The interval comes to $\sqrt{4 / 0.05}$, about 9 months. If the wrong decision costs four times as much, the interval falls by **half**, and not to a quarter, because of the root.

Two practical consequences. Cheap decisions can wait for years with no guilt. And the "once a year for all of them" that many companies use is right only by luck: it is too little for the dear ones and too much for the others.

The sum assumes constant risk, the coin. For what ages like a tyre, start late and tighten afterwards: nothing in the first year, a look every six months from the third. Shekelle's own group recommended reassessing guidelines every three years, because before then almost all of them still held [@shekelle2001].

### The level of the decision sets the pace of the review
The author's five-level model, presented in [aula:adr], sets a yearly review only for level 5, the one for principles. The sum above helps to see why. At level 1, a review costs one hour, carrying on with the expired decision costs another hour a month, and the chance of the premise falling is 2% a month. The best interval comes to 10 months, and the total spend to 12 minutes a month. Calling a meeting for that costs more than the problem. At level 5, ten people spend 40 hours on a review, the expired decision costs 100 hours a month, and the chance of falling is 0.5%. The interval comes to almost 13 months. The numbers are invented. What they show is that **a high level costs more to get wrong and also more to review**, and one offsets part of the other.

The table completes the model. Only the row for level 5 comes from it; the others are this lesson's proposal.

| level | what prompts the review | who has to be in the review |
|---|---|---|
| 1 operational | someone was bothered by it | the team |
| 2 component | the written trigger | the system's technical lead |
| 3 platform | the trigger, and the monthly round of the folder | architecture and one team that uses it |
| 4 strategic | the trigger, and the real cost against the forecast, every six months | architecture and business management |
| 5 principle | a set date, once a year, with or without a trigger | architecture, business and legal |

Whoever signed for the decision to come in has to sign for it to go out. [adr_hub](https://github.com/sophie-pyxis/adr_hub), the author's published project, enforces part of this: a record at a lower level cannot replace one at a higher level, and whoever wrote the new one cannot retire the old one alone. It keeps the dates on which each decision was in force. It does not yet warn that the year of a level 5 has passed, so someone has to put the date in the calendar.

**The level itself expires too.** At the school, one teacher decided alone to name the videos after the class and the date. Level 1. A year later, the office finds the videos by that name, and so does the backup. Nobody took any decision, and it became level 3. If the teacher changes the name on Monday, two groups stop. The question fits into the round: *who uses this today, and did not when it was decided?* If the list has grown, write a new record, at the right level, with the signatures that were missing.

## Two dates for the family's question
The family wants to know where the video of March 2025 was. The remedy in the short part answers with one date per decision. One case is missing, and it turns up in every audit.

Imagine the case with a delay. The school started using the cloud on 15 August, and the person who looks after the records wrote ADR 11 only on 10 September. On 1 September, someone deleted files from the computer, thinking they were copies. They had looked in the folder, and it said "school computer". Was that person at fault?

There are two questions. **What was in force** on that day? And **what was written** on that day? To answer both, each decision needs two dates: since when it has held and since when it has been on file. The table below shows the two.

| decision | in force since | written on |
|---|---|---|
| ADR 4: school computer | 5 February 2024 | 5 February 2024 |
| ADR 11: cloud | 15 August 2026 | 10 September 2026 |

To find out **what was in force** on 1 September, look at the "in force since" column and keep the most recent date that had already arrived. To find out **what could be read** that day, first cross out the rows that had not been written yet.

| question about 1 September | rows that count | answer |
|---|---|---|
| what was in force? | ADR 4 and ADR 11 | cloud |
| what did the folder say? | only ADR 4, because 11 had not been written yet | school computer |

On 1 September the cloud was in force, and anyone looking would have read "school computer". The person followed what was written. The fault lies in the 26 days between deciding and writing it down. Without the second date, the investigation would blame someone who did the right thing.

Databases call this valid time and recorded time, a subject that appears in [aula:sourcing]. In a folder of ADRs, two lines at the top of the file settle it: "in force since" and "written on". When the two are the same, write only one. When they differ, the difference is the most important information on the page.

# linhas
## Anatomy of a trigger that works
"Trigger: over 500 gigabytes, measured on the 1st by Irene, on the computer's storage screen; review within 15 days." The line has six pieces. Take them away one at a time and see what happens.

| piece | at the school | what happens without it |
|---|---|---|
| premise watched | "the archive fits comfortably" | the measure fires and nobody knows what has been shaken |
| measure and source | gigabytes, on the storage screen | each person measures in their own way |
| limit | 500 | the discussion starts when there is already pressure |
| frequency | the 1st | it is found out by chance |
| person | Irene | everyone saw it, and nobody said so |
| time for the review | 15 days | the alarm rings and goes on ringing |

The first piece is the one usually missing, and it is the one that prevents theatre. A limit with no premise becomes superstition: the number passes 500, the team buys a bigger disk, and that is that. With the premise written down, the question is another. "Does the archive still fit comfortably?" If the school has decided to stop recording in high quality, the answer may be yes, even at 620.

So is the last. An alarm with no deadline is a notice that the team knows about the problem. Knowing and not acting weighs more, in any later investigation, than not knowing.

## Five families of trigger
The short part mentioned three: a measure, a date and an outside event. Experience asks for five, and each fails in its own way.

| family | example | how it fails | protection |
|---|---|---|---|
| measure | cost per month above 800 | nobody measures, or the number trembles | an owner, a day and two readings in a row |
| date | review in August 2027 | it becomes automatic renewal | on the date, someone rewrites the premise or closes the decision |
| outside event | a new regulation; end of support for a product | nobody is listening | a name on the source's notification list |
| people | the last person who can run the database has left | the departure is treated only as a staffing matter | the question goes into the handover |
| exception | third request to escape the rule | each request is judged alone | count exceptions per decision |

The fifth family has a Brazilian finding behind it. João Arthur Brunet Monteiro, in a doctoral thesis at the Federal University of Campina Grande, compared architecture rules with real systems from the inside. In two of them, he asked the teams what to do with each violation found. **Accepted exceptions** made up 71% and 68% of them. In two versions of Eclipse, a widely used open source program, 64% and 99% of the violations were never dealt with [@monteiro2014, p. 64]. The thesis concludes that the rule, in those cases, was written too generally.

Read the number the other way round. When most violations are exceptions, the rule has stopped describing the system. Someone has already taken a new decision, one exception at a time, and no record says so. **The third exception to the same decision is a trigger.** Three is the lesson's number. Choose your own, and do choose one.

## A premise that can be seen to fall
A trigger is only as good as the premise it watches. Compare:

| premise as written | can it be seen to fall? |
|---|---|
| "the solution is suited to the school's needs" | no: nothing in the world contradicts it |
| "the archive is small" | more or less: small for whom? |
| "the archive grows by up to 20 gigabytes a month" | yes, on the 1st of every month |
| "nobody has asked to watch lessons from home" | yes, at the first request |

The test is to imagine the headline that would bring the sentence down. If no headline will do, the sentence is a compliment.

The fourth row shows a valuable kind, the premise about **absence**. "Nobody has asked", "there is no regulation on this", "only one team uses it". These are the ones that most often fall in silence, because nobody writes down the day something ceased not to exist. For each one, write who would get the news first. At the school it is the front desk, and they probably do not know that there is an ADR 4.

## It fired: three exits, and one thing to do first
The trigger has rung. The review ends in one of these ways:

1. **Keep, with a new reason.** The premise fell, and the choice is still good for another reason. Do not edit the record: add a dated note with the new premise and the new trigger. If the reason has changed altogether, write another ADR with the same choice. It looks like bureaucracy, and it stops someone two years from now judging the decision by a dead reason.
2. **Supersede.** The new record says what changes and which premise fell.
3. **Close with no replacement.** The problem is over.

"Postpone" is not on the list. To postpone is to keep, and keeping calls for a reason.

There remains the thing to do **before** finishing the review. Reviewing takes weeks. Throughout that time, the system goes on resting on a premise under suspicion. The International Atomic Energy Agency wrote the rule after Fukushima, a case we shall come to: faced with a new estimate above the old one, **interim corrective actions should be taken against the new estimate while its accuracy is being checked** [@iaea2015, p. 70].

It is an important reversal. The custom is to wait for confirmation before acting. The rule says to act in a cheap and reversible way so as to be able to confirm calmly. At the school: an external disk today, the choice of cloud next month.

## "Kept" needs proof as well
In most reviews, the decision stays. That is a good sign. The risk is that the word loses its weight, and "kept" becomes a stamp.

Three lines are enough for it to say something. **What was checked:** "archive at 310 gigabytes; growth of 12 a month". **What nearly changed:** "we considered the cloud; the price is still three times as high". **Until when:** "next round in August". Anyone reading a year from now can see the trend: 310, 450, 520. A row of "kept, kept, kept" shows nothing.

Brazilian law has moved in this direction. The decree that governs the prior assessment of federal rules requires the report proposing a rule to state the **maximum time for checking** whether it needs updating [@decreto10411, art. 14]. And it asks public bodies for an agenda for assessing the rules in force, giving preference to those of wide effect, to those already causing problems and to those that weigh on specific groups [@decreto10411, art. 13].

Copy the order of preference. A team with a hundred records and two hours a month does not review by age. It reviews first what affects many people, what already draws complaints and what weighs most on those with the least voice to complain.

## The record that supersedes
ADR 11 has the parts of any record and four more lines that only a replacement has:

1. **Which record it supersedes**, and to what extent. If only part of the old one falls, say which. It is best for each record to hold a single decision, and then the swap is whole.
2. **Which premise fell**, with the fact and the date. "The archive reached 620 gigabytes on 1 August."
3. **What rested on the old one** and what happens to each item. In the study by Sandulu and colleagues, in a sample of 58 premises, 16 were not mentioned in the text [@sandulu2026, p. 2]. A search for the number of the old ADR does not find those.
4. **Since when it holds, and what happens in between.** Do videos recorded up to 14 August stay on the computer? Are they copied? Until when do both rules hold?

The fourth line is the most often forgotten. Hardly any swap is instantaneous. During the transition, "the decision in force" depends on **which video**. One sentence settles it: "new videos, in the cloud since 15 August; the old ones are copied by 30 September; until then, look on the computer first".

## What is written on the old record
The old one changes in one line only: its status. "Superseded by ADR 11 on 15 August 2026." The rest stays as it was, because it tells what was known in 2024.

That line has to live at the **top**. Whoever reaches ADR 4 comes by a search, in the middle of a problem, and reads the first few sentences. If the notice is at the end, the person will have carried out the expired decision before finding it.

And the address goes on working. Deleting the old file breaks every place that cites it, and takes away the answer from anyone asking "why is this like this?". The challenge in the first pass follows the chain to its end. In a large folder, put on the old one the number of the **current** replacement as well: "superseded by 11; today 15 holds". The reader saves a trip, and someone has to update that second part when 23 comes along. A small program can do this and check that there is no circular chain.

## Who gets the news
ADR 11 has been accepted. Who hears of it? A new record in the folder informs those who read the folder, which is almost nobody.

The list comes from three questions. **Who is still obeying the old one?** The teachers who save the videos. **Who built on top of it?** The person who does the backup. **Who promised something on the strength of it?** The front desk, which tells families where to look. For each group, a different sentence: what changes **for you**, and since when. Sending the whole of ADR 11 to everyone is a way of saying that notice was given without having given it.

Code and screens read decisions too. Every place that cites ADR 4 needs a visit: the comment beside the setting, the manual, the guide for newcomers. A search for "ADR 4" gives the list in a minute. It is the reward for having written the number in those places, as [aula:adr] suggests.

## Annulling is not superseding
Return to the fourth exit in the table at the start. The disk never held 700 gigabytes. It was 500, and someone misread the label. What changes in the text?

The word changes, and so do the tasks. "Annulled on 3 September: the premise about the size of the disk was wrong from the start." And, below, the list of what was done trusting in it: the recordings made after the disk filled up, the promise to the families, the year's purchasing plan.

Brazilian law has a brake worth copying. The administration's right to annul acts that benefited someone ends after five years, except in bad faith [@lei9784, art. 54]. After a certain time, those who trusted the decision in good faith deserve stability, even if it was born crooked. In a team, the version of this is a question: "who built something counting on this, and what do we owe them?". Sometimes the answer is to keep the wrong decision for those who already depend on it and to change only for the new ones.

# quebre
## The alarm that rang three years earlier: Fukushima
On 11 March 2011, an earthquake in Japan caused a tsunami that struck the Fukushima Daiichi nuclear power plant. The wall had been designed for a wave of up to 5.5 metres. The second wave reached a height of 14 to 15 metres [@iaea2015, p. 31]. What came next is well known. Less well known is the history of the decision about the height of the wall.

The original premise came from historical records. After 2002, with a new method accepted in the country, the company redid the sum, found higher values and carried out some reinforcement. Up to this point, the decision was **alive**: the premise changed, and the protection changed with it.

In 2008, the company also ran trial calculations [@synolakis2015, p. 13], with another model, proposed by an official earthquake research body. The result was a tsunami far larger than the one provided for. The International Atomic Energy Agency describes what was done with it. Further evaluations were under way and, in the meantime, **no additional measure was taken**. The values calculated were similar to those the water reached in March 2011 [@iaea2015, p. 4].

```svg alt="Four bars: original wall, 5.5 metres; trial of 2008, far higher, dashed; reanalysis of 2010, 5.7; wave of 2011, from 14 to 15" legenda="The dashed bar has no exact value: the international report says that the trial gave figures similar to those of the real wave. The others have their source in the text."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><rect x="30" y="157" width="66" height="63" rx="4" fill="#94a3b8"/><text x="63" y="148.75" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">5.5</text><text x="63" y="241" font-size="15" text-anchor="middle" fill="#e6edf3">wall</text><text x="63" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">original</text><rect x="122" y="53" width="66" height="167" rx="4" fill="#332c12" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="155" y="45.25" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">far higher</text><text x="155" y="241" font-size="15" text-anchor="middle" fill="#e6edf3">trial</text><text x="155" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">2008</text><rect x="214" y="154" width="66" height="66" rx="4" fill="#6aaeff"/><text x="247" y="146.45" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">5.7</text><text x="247" y="241" font-size="15" text-anchor="middle" fill="#e6edf3">reanalysis</text><text x="247" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">2010</text><rect x="306" y="53" width="66" height="167" rx="4" fill="#fb8b8b"/><text x="339" y="45.25" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">14 to 15</text><text x="339" y="241" font-size="15" text-anchor="middle" fill="#e6edf3">wave</text><text x="339" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">2011</text><path d="M20 220H384" stroke="#64748b" stroke-width="2"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">height in metres</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">The trial gave warning, and the old decision stood</text><text x="200" y="310" font-size="15" text-anchor="middle" fill="#a9b7c6">between 2008 and 2011, no further measure</text></svg>
```

Costas Synolakis and Utku Kânoğlu, tsunami specialists, are harsher. For them, the accident was preventable had international good practice been followed, and a last chance was lost in 2010, when the company redid the analysis and concluded that the highest water level would be 5.7 metres [@synolakis2015, p. 1 and 10]. The agency's report explains the delay by another road: the assumption that the plant was safe enough was so basic that nobody saw it as an assumption [@iaea2015, p. 68-69].

One detail takes away the case's air of fate. Another Japanese plant, at Onagawa, was struck by a tsunami of similar height and came through almost undamaged. The same authors observe that plants close to one another had different design conditions, with no explanation [@synolakis2015, p. 1]. Two sister decisions, about the same sea, with different numbers: that difference was, by itself, a trigger. It is worth looking for the equivalent in your company. When two teams have answered the same question in different ways, one of the premises is wrong, or there is a reason nobody wrote down.

Look at the case with this lesson's pieces. There was a premise. There was a measurement. The value passed the limit by a wide margin. What was missing was the plainest piece: **what to do while arguing over whether the measurement is right**. Asking for one more study is a reasonable answer to a strange number. It becomes a mistake when it is the only one. With no deadline and no interim measure, doubt worked in favour of the old decision to the end.

The case is extreme, and the mechanism is common. "That number must be wrong, let us check" is the sentence that keeps most expired decisions standing. The next sentence has to be "and, until we have checked, we do this".

## The decision that was made to change: the Thames Estuary
On the other side of the world, a plan began by admitting that it was wrong somewhere. In 2012, England's Environment Agency published a plan to protect London from flooding to the end of the century, Thames Estuary 2100. Nobody knew how much the sea would rise. Instead of choosing a number and building, the plan set out what to watch and when to decide.

It runs on two clocks. Every five years, indicators are measured: sea level, the condition of the defences, the number of people and homes. Every ten, the whole plan is reviewed [@te2100adapt]. It is the extinguisher's label and gauge.

The first full review came out in 2023, and the plan did change [@te2100mud]:

- the deadline for raising the defences upstream of the great barrier **came forward from 2065 to 2050**;
- the deadline for choosing the future of the barrier itself **came forward from 2050 to 2040**;
- two options that looked like favourites lost their lead, and **all of them went back on the table** until the choice is made.

The third item is rare and admirable. An organisation wrote, in public, that the comparison of ten years earlier no longer separated the options, and that it preferred to wait with all of them open.

The next measurement, in 2026, brings a finer lesson. Between 1990 and 2018, the sea had risen by 3.65 millimetres a year, **below** what the plan assumed. Between 1993 and 2024, the average was 4.10, **equal** to the assumption [@te2100rev]. Anyone looking only at the first figure might have relaxed. The plan also looked at the acceleration, and did not relax.

There is a method behind the idea. Marjolijn Haasnoot and colleagues proposed, in 2013, plans that combine immediate actions with signals that warn when to move to the next, and applied the approach to the Rhine delta, in the Netherlands [@haasnoot2013]. The reasoning fits in an ADR: next to the choice, write **what the next step is** if the trigger rings. "If it passes 500, the candidate is the cloud; the budget is 200 a month." The review starts halfway down the road.

The case has limits as a model. It is a plan for a century, with public money and its own staff. And it is not yet known whether it will be right: what is known is that it changes when the measurement changes.

## The decision that was never good
We have spoken of decisions that grow old. There is another kind: the one that was always wrong, and nobody had checked.

Medicine has given this the name of **reversal**. Diana Herrera-Perez and colleagues read more than 3,000 trials published in three leading journals and found 396 practices in use that, when tested rigorously, were no better than the alternative [@herrera2019]. The world had not changed. The practice had been adopted because it seemed logical, and the proof came later.

The distinction changes the trigger. A decision that grows old is watched with measures of the **context**: volume, cost, regulation. A decision that may never have been good is found out only with measures of the **result**: has the problem it was meant to solve grown smaller? A small archive on a roomy disk can live alongside the sad truth that nobody watches the recordings.

So every record needs two triggers. One looks at the premise: "if it passes 500". The other looks at the promise: "if, in six months, fewer than ten families have asked for a video, we review **whether recording is worth it**". The second is uncomfortable, because it may show that the effort was for nothing. It is also the only one that saves the next five years.

## The password that expired every ninety days
There is an example almost everyone has felt in their fingers: the system that demands a new password from time to time. The premise seems good. If someone has stolen the password, changing it cuts off their access.

The United States standards institute, NIST, explains why it fell. People who know they will soon have to change choose a weaker password. And, when the time comes, they alter a small piece of the old one, in a way the thief can guess as well [@nistfaq]. The rule produced the opposite of what it promised.

Notice how the rule left the stage, in steps. In one version of the guidelines, systems **should not** require periodic change [@nistfaq]. In the next, they **may not** require it [@nist80063b, section 3.1.1]. And changing is still compulsory when there is a sign that the password has leaked. What altered was the type of trigger: out went the **date**, in came the **event**.

Three lessons for a folder of records. The old decision did not grow old; it rested on a mistaken idea of how people behave, and only a measure of the result would show it. The step from "should not" to "may not" is a good model for a transition: first give notice, then forbid. And, if the system you work with still asks for a new password every ninety days, there is an expired decision being obeyed there. Look for the record. Probably there is none, and the answer will be "it has always been like that".

## The expired record goes on giving orders
The short part shows the damage done by erasing the old text. Keeping it has the opposite risk: someone obeys it.

The risk has grown, because there are now readers who find nothing odd. Rayaan Sheikh placed one and the same outdated sentence in different places in eight software projects and asked automatic assistants to fix 24 defects. In some cases, the old value ended up in the final program. The pattern of the error is instructive: when the old sentence cited a name that **no longer existed**, the assistant searched, did not find it and corrected its course. The old value got through only when the old rule **still ran without error**, although it no longer held [@sheikh2026].

The study is small, by a single author, and its main comparison gave no conclusive result, as he says himself. The distinction between the two failures, the loud and the silent, holds for people too. "Save in the folder `videos-2024`", with the folder deleted, makes a noise. "Save on the school computer", with the computer still there, does not. **An expired decision is most dangerous when it can still be obeyed.**

The protection has two layers. In the text, the notice at the top, before any instruction. In the system, making the old decision impossible to carry out: the old folder becomes read-only, the old library comes off the permitted list. As long as the old path is open, the replacement is a suggestion.

## Too much reviewing destroys as well
A decision exists so that people can stop arguing and start doing. If everything may be reopened at any time, nobody builds on anything.

The cost shows up in three places. In **time**: every review meeting takes hours from people who could be hearing something else. In **trust**: whoever invested six months counting on the chosen database needs to know that it will not be replaced because somebody came back from a conference. And in **power**: when every decision is always open, the winner is whoever has the most breath to return to the subject.

The trigger protects against both excesses. It obliges people to review when it rings and gives them the right **not** to review when it has not. "ADR 9 has a trigger at 800. We are at 310. Do you bring a fact it did not foresee?" The question is fair to both sides. If the person brings the fact, the review begins, trigger or no trigger. If not, the conversation ends in a minute, with no hard feelings.

## "I want to review everything that was decided before me"
In February 2027, Caleb leaves the school's directorship and Regina arrives. In her second week, she asks Irene for the folder and says the sentence in the title.

Irene hears an accusation. She spent two months of last year copying videos. Dora hears a chance, because she has never liked the rule that stops teachers from deleting recordings. Both are reacting to a sentence that means several things.

### What happened in Brazilian schools when the party changed
Mitra Akhtari, Diana Moreira and Laura Trucco compared municipalities where the mayor's party narrowly lost with municipalities where it narrowly won. Where the party changed, replacement of head teachers in municipal schools rose by 28 percentage points, and of teachers by 11. Test scores were 0.05 to 0.08 of a standard deviation **lower**. In schools in the same town that the mayor's office didn't run, none of this changed [@akhtari2022, p. 3-4 of the manuscript]. We read the introduction and the part on staff replacement, in the 2020 version.

Take care with the bridge. The study measures the replacement of **people** for political reasons, not the review of decisions, and the authors point out that renewal can also serve the public [@akhtari2022, p. 2 of the manuscript]. For the school, it suggests where to look: the cost of a change at the top shows in what gets interrupted, and not in the inaugural speech.

### What each of them risks
**What Regina is holding.** From now on, she answers for 14 decisions she didn't make. When a mother complains about the price, she won't be able to say "that was before my time". She doesn't know which ones still have a reason. And the trust that runs the school, which hired her, asked for "a new face in ninety days". Asking to review everything is the most direct way not to inherit a mistake in silence.

**What is lost if she gets it.** Four people, two hours per record: 14 × 2 × 4 = 112 hours of people's time, in a school with a recital in April. And, worse than the hours, nobody builds on anything until she has finished.

### A change of boss doesn't bring down a premise
This lesson's trigger protects both sides. A record doesn't fall because the director changed. Nor does it stand because the previous one signed it. Irene proposes sorting the folder with three questions, in one afternoon:

| pile | question | how many | what to do |
|---|---|---|---|
| carries on | has any premise fallen? No | 9 | in force, with the trigger it already has |
| check | Regina brings a fact that the record didn't foresee | 3 | a real review, with all four people |
| choose | it is a matter of direction, and the direction is now hers | 2 | she may revoke it, and she signs |

That is 3 × 2 × 4 = 24 hours, and not 112. The third pile is the one usually missing from these conversations. **There are decisions that a new director may change without anyone having been wrong**: for convenience, as the law separates revoking from annulling. What she can't do is pretend that the premise has fallen.

In the middle pile, Regina hits the mark. She came from a school that had trouble over a pupil's image, and asks who authorises the filming of minors. ADR 11 said to watch the authority's rules, and the notice still goes to Caleb's inbox. Nobody had foreseen checking the authorisations already signed. Seventeen are missing.

**The price of the choice.** Regina reached her ninety days with two decisions of her own and three reviewed, which makes little news for the trust. Dora saw the rule on deleting videos land in the "carries on" pile, and was put out. And Irene spent two weeks defending texts that weren't hers.

::: exercicio The first reply
A new director writes: "suspend all decisions of the previous management until I have analysed them". You look after the folder. Reply in up to six sentences, without defending the management that left.
:::
::: solucao
One version: "Received. Suspending them all at once would stop the backups and the attendance sheet, so I need a choice from you first. I've sorted the folder into three: nine where nothing has changed, three that lack a fact you may have, and two that are about direction and are yours to decide. We could start with those two today. For the three, I need you and three other people for two hours each. What fact worries you that isn't in the records?"

**Marking, from 0 to 5.** Shows the concrete consequence of suspending everything, without refusing the order (1). Recognises the decisions that really are the director's (1). Separates a fallen premise from a change of direction (2). Asks what the director knows and the folder doesn't (1). If the suspension stands, ask in writing which ones stop today: it is the director's right, and the record has to say who decided.
:::

**One step up.** A principal leaves the folder ready for someone who hasn't arrived yet: premise, trigger and a sentence on what it would be reasonable to change. Whoever sits above Regina looks at what they asked for. "A new face in ninety days" rewards undoing, because keeping doesn't show up in a photograph. The trust could have asked for something else: **in ninety days, tell me which decisions you stand by, and why**.

## An end date does not guarantee an end
Many people propose the radical solution: every decision is born with a date of death and continues only if somebody renews it. Laws already try this, with sunset clauses.

Two warnings come from legal research. The first is about routine. Kristen Underhill and Ian Ayres recall that temporary tax cuts, in the United States, have been renewed as a habit [@underhill2022, p. 31]. The date falls on a busy Friday, someone writes "renewed", and the review has not happened. Ittai Bar-Siman-Tov observes that there is much theory about temporary laws and little measurement of how they are really used [@barsimantov2017].

The second is about the **purpose** of the date. The same two authors gave texts of laws at random to 1,639 adults, with and without an expiry date. The date was expected to raise support, because it would give a second chance to those who disagree. Overall, it did not [@underhill2022]. In meetings, the version of this is well known: "approve it now, we shall review it in six months". If those who disagree accept because of the date, the date is a promise. Breaking it costs the next negotiation.

## Who loses when the decision is reviewed, and when it is not
- **Those who adapted to the decision.** The families who learned to go to the office. The teachers who arranged their timetable around the computer. The swap is good for the majority and throws work into their hands. Ask first and give time.
- **Those who warned early.** Someone said, in April, that the disk was going to fill. In August, the record says that "the archive grew". Put in ADR 11 the date of the first warning, with that person's consent. People erased from the story do not warn again.
- **Those who decided the first time.** "Superseded" may be read as "wrong". The 2024 choice was good, given what was known in 2024. The new text should say so in one sentence. A team in which changing a decision humiliates someone is a team that does not change.
- **Those who suffer and do not measure.** The trigger in gigabytes protects the disk. And the student who cannot watch the lesson because she works in the daytime? If her trouble does not become a measure, it fires nothing. Choosing what to measure is choosing who can reopen the conversation.
- **Those who measure.** Irene has gained a monthly task. If nobody recognises that work, it vanishes within three months, and the trigger dies without notice.

::: limite What is known and what is analogy
We did not find, in this search, a study comparing teams with and without triggers in their records. The measurements of useful life come from medicine, in samples of 17 and 100 documents. Fukushima and the Thames are one case each, chosen for being instructive. The Campina Grande thesis examined few systems. What supports the practice is the mechanism, proved in the sums of the part "Watch it unfold": a well-placed alarm gives time, and an alarm with no owner gives nothing. How much that yields in a company, nobody has measured, as far as we saw.
:::

# agora
## Write the trigger in ten minutes
Do it on the day of the decision, with the record still open.

1. **List the premises.** Complete the sentence "we chose this because today..." three times. Keep those which, if they fell, would change the choice.
2. **Imagine the headline that brings each one down.** If there is no headline, rewrite the premise.
3. **Choose the family:** measure, date, outside event, people or exception.
4. **If it is a measure, do the sum backwards.** The system's limit, minus the monthly growth times the time to react added to the interval between readings.
5. **Put a name and a day.**
6. **Write the interim measure:** "if it rings, the same day we...".
7. **Write the next candidate.** Whoever reviews does not start from nothing.
8. **Add a trigger on results.** "In six months, we expect to see X. If we do not, we review whether this is worth it."
9. **Set a date for a round**, in case everything else fails.

## Twenty minutes a month for the whole folder
A folder with sixty records is not reread every month. What is done is a round.

1. **Five minutes: measures.** Whoever measures brings the list of numbers. Only those that have passed, or are less than a month from passing, are discussed.
2. **Five minutes: outside.** Has any regulation, supplier, contract or person changed? Which records mention it?
3. **Five minutes: exceptions.** Which rule has gained another request for a deviation?
4. **Five minutes: one drawn by lot.** An old record, taken at random. Read the premises aloud. Has any fallen without notice?

The fourth item is for the extinguisher's stuck needle. It is the only defence against premises nobody thought of watching. In a year, twelve records go through it. If three of them have expired, you have measured the health of the folder: about one in four, with a good deal of uncertainty, because twelve is few.

## What to say when the alarm rings
"ADR 4 has passed its trigger: 620, and we had agreed on 500. The premise was a comfortable fit, and at the present rate the disk fills in October. Today I have already plugged in an external disk, which gives us about two months. The review is by the 15th. The candidate written in the record itself: the cloud, up to 200 a month. I need someone who uses the videos in the conversation. Dora, could it be you?"

The message neither apologises nor looks for whoever let it slip. It gives the number, the premise, the deadline, what has already been done, the proposal and who is missing. Compare it with "folks, the disk is filling up, we need to look at this". The second sentence has been true for three months.

## ADR 11, complete
**ADR 11: keep the lesson videos in a cloud service**

**Status.** Level 3, platform: the office, the director and the teachers change together. Accepted on 12 August 2026 by Irene (office), Caleb (director) and Dora (teachers). In force since 15 August. Written on 12 August. **Supersedes ADR 4**, in full.

**What fell.** ADR 4 assumed that the archive would fit comfortably on the 700-gigabyte disk. The trigger was 500. The reading passed it in May, according to the computer's dashboard. Zelia warned in April that the disk was filling up. The review happened only in August: nobody had the task of measuring.

**The 2024 choice was good.** There were 90 gigabytes and no request to watch lessons from home.

**Decision.** New videos go to the cloud. The old ones are copied by 30 September.

**Alternatives.** *A bigger disk.* Cheaper in the first year. Rejected because it does not serve those who want to watch at home: there have been 23 requests since March. It returns if the requests vanish. *Deleting videos more than a year old.* Settles the space with no spending. Rejected because the graduation show uses clips from earlier years. *Stopping recording.* Assessed: in 2026, 61 families asked for at least one video. It stays on record as the question for the next review.

**Consequences.** Better: watching at home. Worse: about 200 a month, and with no internet there is no video. Those without internet at home watch in the office, at the usual times.

**What rested on ADR 4.** ADR 6, backup of the computer every Friday: has to change, with Irene, by 30 September. ADR 8, who may delete videos: continues, and the permission has to be set up again in the cloud.

**During the move.** Until 30 September, look on the computer first.

**Triggers.** Monthly bill above 200, seen by Irene on the invoice, two months in a row; review within 15 days; candidate: lower the quality of the recordings. A new rule on images of minors: Caleb receives the authority's notices. Result: if fewer than 20 families ask for videos by August 2027, review **whether recording is worth it**. Round: August 2027.

That is a little over 300 words, with invented figures. Compare it with the ADR in [aula:adr]. What is new is the memory of the swap: what fell, who gave warning, what rested on the old one and how to live during the change.

## I have inherited a folder of sixty records with no triggers
Do not write sixty triggers. Sort them out in an afternoon.

1. **Separate those that still give orders.** A record about a system that has been switched off is spent. Mark it and move on.
2. **For each of the rest, one question:** if this decision has expired, who gets hurt, and what does it cost? Put them in order by the answer.
3. **For the first ten, piece the premises together**, taking care to say that they were written afterwards. The method is in [aula:adr].
4. **Check each premise in the world**, and not in memory. It is common to find one or two dead.
5. **Write triggers for those ten.** The other fifty are left for the draw in the monthly round.

## When not to write a trigger
A trigger costs attention every month. There are four situations in which it does not pay for itself.

- **The decision can be undone in a day.** If it is wrong, someone will notice and change it. The yardstick is in [aula:decisao].
- **The decision will end by itself before long.** Write the end date, and that is all.
- **There is nothing to be done if it rings.** A legal requirement is not reviewed because it became dear. What is watched, in that case, is the law.
- **Nobody agrees to own it.** A trigger with no person is worse than none, because it gives the impression that someone is looking. Better to write "not watched" and leave the record to the round.

A team of eight can manage, without suffering, some ten triggers with a measure. That is the lesson's estimate, made to fit the twenty-minute round. If you have forty, thirty of them are being ignored. Choose.

## Exercises
::: exercicio Basic: which of the four exits
Say whether the record was superseded, withdrawn, spent or annulled. (a) "Use the old system until the move to the new building." The move has happened. (b) "We chose service B because it is certified." It turns out that it never was. (c) "Notice by text message." From today, notice by app. (d) "Weekly architecture meeting." The team decided to stop and put nothing in its place.
:::
::: solucao
(a) Spent: it did what it had to do. (b) Annulled: the premise was false from the start. It is necessary to look back and ask what was promised to customers on the strength of the certification. (c) Superseded, with a swap date and a rule for the transition. (d) Withdrawn. It is worth saying what is lost and what would bring it back.

Anyone who marked (b) as superseded changes supplier and leaves the false promise standing.
:::

::: exercicio Basic: mend a trigger
Rewrite: "Review when performance gets bad."
:::
::: solucao
One version: "Premise: the search answers fast enough for the counter. Measure: response time of 95% of searches, on the dashboard, every Monday, by Rob. Limit: 1.5 seconds for two weeks in a row. If it rings: the same day, switch off the automatic suggestions; review within 10 days; candidate: a dedicated index for the search."

The original sentence fails in five of the six pieces. "Bad" for whom? Who measures? The new version also says what to do at once, and that takes the haste out of the review.
:::

::: exercicio Intermediate: where to put the limit
A cooperative uses a service that accepts up to 10,000 requests a day. Today there are 6,000, and the largest growth observed was 500 a month. Changing service takes four months. Readings are monthly, and the team wants two readings in a row above the limit. (1) Where does the trigger go? (2) Is the cooperative late? (3) What changes if the move comes to take two months?
:::
::: solucao
(1) Requiring two readings makes the discovery take, in the worst case, two months: one to the first reading and another to the second. With $t = 4$ and $m = 2$, the limit is $10{,}000 - 500 \times 6 = 7{,}000$.

(2) No. At 6,000, there are at least two months to go before it rings.

(3) The limit rises to $10{,}000 - 500 \times 4 = 8{,}000$. The most interesting answer is here: **cutting the time of the move is worth the same as gaining capacity**. Preparing the move in advance, with a contract negotiated and a trial done, buys two months without buying anything.
:::

::: exercicio Advanced: the premise that was missing
ADR 3: "Keep students' documents indefinitely, because space is cheap." ADR 7: "Give the whole team read access to the documents, because they are only attendance lists." ADR 12, new: "Start keeping medical certificates together with the attendance lists." ADR 12 cites nobody. Which premises fell, in which decisions, and what kind of exit does each one call for?
:::
::: solucao
ADR 7 rested on "they are only attendance lists". With certificates, there is health data seen by the whole team. The premise fell on the day ADR 12 came into force. It is not a review for next month: the interim measure, today, is to close the access.

ADR 3 rested on "space is cheap", which is still true. It falls all the same, through a premise that **was not written down**: that keeping things harmed nobody. Keeping a certificate for ever does. It is the hardest case, because no trigger written in ADR 3 would have rung. What finds it is the question asked at the time of ADR 12: "what kind of data are we adding, and which decisions were taken when it did not exist?".

Both exits are replacements. If ADR 12 has already been in use for months, there is also something to look back at: who opened the certificates? As it involves health data, the person in charge of data protection and the legal department come in before the text.
:::

::: exercicio Qualifying: the four-year-old decision
**The case, fictional.** Banco Alameda decided, in 2022, to process notices to customers in batches, every hour. ADR 31 gives the reason: "the cost of notifying at once would be eight times as high". The trigger says: "review in 2024". It is now 2026. You are given:

1. An e-mail of January 2024: "ADR 31 renewed for two years. No changes." Signed by one person, with no attachments.
2. A quotation of March 2026: notifying at once would today cost 1.6 times the current cost.
3. A survey of 400 customers: 12% say the delay has already caused them a problem. The marketing team, which wants the change, ran the survey.
4. Four exceptions approved since 2023, for notices that go out at once: fraud, password, card blocking and purchases abroad.
5. The team that runs the batches has three people. They heard about the discussion in the corridor.
6. A sector regulation, out for public consultation, may require immediate notice of certain operations. There is no date.

The board asks: "does the decision still hold?". Answer in one page. Say what you would do this week, what evidence is missing and what triggers the next record would have.
:::
::: solucao
**The short answer.** The stated premise has fallen: the difference was 8 times and today it is 1.6. The decision has to be reviewed, and that does not yet say that it should change.

**Reading the facts.** The 2024 e-mail is a renewal without a review. There is no way of knowing what notifying at once cost in January 2024, and it is worth saying so without accusing anyone: the trigger was a date and asked for no measurement. The four exceptions are the strongest evidence in the folder. Fraud, password, blocking and purchases abroad are the notices in which time matters most. The bank **has already decided**, little by little, that what is urgent goes out at once. It is the record that does not know. The survey points to a problem and has two defects: those who ran it want a result, and "has already caused a problem" says neither how much nor in which notice. The 12% may belong precisely to the notices that already go out at once. The regulation under consultation is an event trigger, with no date.

**This week.** Talk to the three people who run the batches, before any document. They know what breaks, and the decision changes their work. Ask for the survey to be split by type of notice. Put a name to follow the public consultation.

**Two conclusions are defensible.** *Supersede now*, with a two-level rule: notices with a short deadline go out at once; the rest stay in batches. It describes what the bank does, costs less than changing everything and leaves the door open to the regulation. Or *keep for six months with a new reason*, if the move would compete for people with something more urgent, with the exceptions gathered in a single record. What cannot be sustained is "renew with no changes", nor changing everything because 1.6 is small: small on top of how much?

**The next record** watches three things. The premise on cost, with a yearly measurement and a source. The exceptions: the next one asking to leave the rule opens a review. The regulation, with a person and a 15-day time to respond. And a trigger on results: complaints about delay, by type of notice.

**Marking, from 0 to 10.** Two points for recognising that the premise fell without concluding that the decision must change. Two for reading the exceptions as a decision already taken. One for pointing out the empty renewal without blame. Two for criticising the survey and saying what to ask for. One for hearing the three people first. Two for triggers with premise, person and deadline. Anyone who answers only "yes" or only "no" stays below four.
:::

## A small study that can be done
**Question.** How often do recorded decisions lose a premise without anyone noticing?

**Method.** Choose a company or an open source project with at least a hundred records. Draw forty from those "accepted". For each, two people write down separately the premises the text states. Then they check in the system, in the invoices and with the team whether each premise is still true. Note as well the record's age and the family of the premise.

**Data.** The proportion of records with at least one fallen premise, by age. With forty records, a proportion of 30% carries an uncertainty of some 14 points each way. Say so in the result. If the numbers allow, draw the curve and compare it with those of medicine: tyre or coin?

**Threats.** Unwritten premises are left out, and they are the worst. Projects that keep a hundred records are more careful than average. And "true" calls for judgement: hence two people, and the rate of agreement published.

**What would change practice.** If almost all the fallen premises belong to one or two families, triggers can concentrate on those, and the monthly round grows shorter.

# lembrar
## In doubt, does the old decision hold or fall?
::: debate What to do with a rule nobody can explain
**It falls.** The decree that ordered a review of Brazil's federal rules made it compulsory to repeal rules in force "whose necessity or whose meaning **could not be identified**" [@decreto10139, art. 8, III]. It is a bold wager: the burden of proof passes to the rule. If nobody knows what it is for, it goes. Without this, the stock only grows. The decree, as it happens, followed its own fate and was replaced in 2024.

**It holds.** Those who work with old systems have learned the opposite. A strange line, with no explanation, is often holding up something that appears only when it falls. The fact that **you** do not know the reason is a fact about you. In Tang's thesis, told in [aula:adr], specialists guessed at reasons and got them wrong.

**Under what condition each is right.** It depends on what happens if you are wrong. A rule repealed by mistake can be reissued within weeks, and someone will complain before then. A safety rule removed by mistake may take its price in a single day. Hence a way out in stages, the lesson's own: suspend with notice, where that can be undone; observe for an agreed period; and only then repeal. Where it cannot be undone, look for the reason until it is found, or keep the rule and write "reason unknown since such a date".
:::

## Does a decision fall by itself, or must someone bring it down?
::: debate Automatic or declared
**By itself.** In the 2023 decision, Brazil's Supreme Court held that the effects of a judgment on a continuing tax cease automatically when the court rules to the contrary, in certain kinds of case [@stf2023]. The argument: it would be unfair for two identical companies to pay different taxes for ever because one of them has an old piece of paper.

**Declared.** Automatic means that nobody gave notice. Those who trusted the paper have to find out for themselves that it has died. In that ruling, part of the court wanted the effect to count only from then on [@stf2023], because many people had acted in good faith.

**Under what condition each is right.** The two positions answer different questions. *Since when has the decision stopped being good?* Since the premise fell, whether or not anyone noticed. *Since when are people responsible for not following it?* Since they were told. A record with the two dates from the part "Watch it unfold" keeps both answers and stops one from swallowing the other.
:::

## Predict or adapt?
::: debate What to do with a future nobody knows
**Predict.** A team with a good estimate of growth can choose at one go the solution that will serve for ten years, and save three moves.

**Adapt.** Haasnoot and colleagues start from deep uncertainty, in which not even the probabilities are known, and exchange prediction for signals and prepared pathways [@haasnoot2013]. The Thames plan is the living example: instead of getting the sea level of 2100 right, it gets right what to observe [@te2100adapt].

**Under what condition each is right.** Adapting costs vigilance and requires that the move be possible in time. If each step destroys the one before, or if the move takes longer than the warning allows, the adaptable path is an illusion. The sum in the trigger theorem serves as a test. If $g$ comes out below today's value, there is no longer time to wait for the signal: decide now.
:::

## What is still open
::: aberto The life curve of architecture decisions
**Question.** Do they age like a tyre or like a coin? Nobody has measured it, as far as we saw. Some of the 1,060 records of Sandulu and colleagues have a date and a status [@sandulu2026, p. 3], and the status may be out of date.

**How to investigate.** By survival analysis, the same technique as in the medical studies, taking as the end of life a change in the **code**, and not the label on the file. **Threat.** Code that changes may be violating the decision, and not superseding it; cases have to be read by hand. **It would change the conclusion** to find different curves for decisions about suppliers and about structure: the review intervals ought to differ too.
:::

::: aberto Can a machine watch premises?
**Question.** A program reads the record, extracts the premises and gives notice when one falls. How often is it right? Sandulu and colleagues show that finding premises that are **other decisions** is already hard: the best model chosen before the test reached 0.756, on a scale from 0 to 1 [@sandulu2026, p. 1]. Premises about the world, such as "nobody has asked", are in no file at all.

**How to investigate.** Compare a program's warnings with those of a human round, on the same folder, for six months. **Threat.** People who know that a program is watching watch less. **It would change the conclusion** if the program found fallen premises that the round did not, without multiplying false alarms.
:::

::: aberto Does a written trigger change what is done under pressure?
**Question.** At Fukushima, a large number was not enough. Would a limit written in advance, with an interim measure, have been obeyed? We did not find, in this search, a study that tests this in technology teams.

**How to investigate.** Give two groups the same case, with bad news arriving little by little. One group wrote triggers at the start, the other did not. Measure when each one acts. **Threat.** In the exercise, nobody loses their job for acting. **It would change the conclusion** if both groups acted at the same moment, or if the trigger group acted **later**, waiting for the limit to ring in spite of clear signs. A trigger can become an excuse for not looking.
:::

## What to take from here
A decision is a wager about the world. The record keeps the wager, and the world goes on moving.

Four sentences settle almost everything. **Write "holds while" with a premise that can be seen to fall.** **Put the alarm before the limit, at the distance of the time you take to react.** **When it rings, do something cheap the same day and think calmly afterwards.** **Change the decision in a new record, with both dates, and let the old one tell its story.**

And keep the image of the wall. There were people who calculated a wave higher than it. The number existed, on a desk, waiting for one more study. **A trigger exists so that a number like that need not convince anyone: it was already agreed, on a day when nobody was afraid.**
