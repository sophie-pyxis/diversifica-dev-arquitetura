# ideia
## A task stands alone for somebody, never for everybody
The first pass gave you three questions and a test with an outsider. We still have to say what “alone” means, because the word promises too much. No text carries everything. “2 boxes at £55, with delivery at £20” only works because Téo knows what delivery is, where the orders screen lives and that the co-operative ships by the box. Somebody hired today, in another country, would need more. The person who wrote it would need less.

::: definicao Self-standing task, in this lesson
A task is self-standing for a **reader** $L$ and a set of **decisions** $D$ when $L$, using what she already knows and what the text contains or points to, can take every decision in $D$ the way the person who asked would take it, with no questions. Four decisions matter to us: whether to start, how to choose between two routes, how to tell it is finished, and whether it is still worth doing.
:::

The definition is ours and has three practical consequences. Standing alone depends on who reads, so you cannot measure it from the text by itself. It depends on the decisions: a card may be enough to start and fail you at the finish, like “improve the screen”. And it allows pointing: a card with a link to the delivery rule still stands alone, as long as the reader can open the link.

Notice too what the definition does **not** ask. It does not require the reader to do what the author would do. It requires her to decide the same way on **what was decided**, and leaves her free on the rest. The result is agreed, and the route belongs to whoever does the work.

```svg alt="Four bars, one for each reader: someone who was in the conversation, someone in the team, someone who joins a year from now and someone from outside; the part the card has to bring grows from one to the next" legenda="Each bar is everything the reader needs in order to decide. The blue part she already knows. The yellow part has to be on the card or one click away. The proportions are illustrative."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="20" y="22" font-size="15" fill="#e6edf3" text-anchor="start">was in the conversation</text><rect x="20" y="30" width="360" height="26" rx="6" fill="#facc15"/><rect x="20" y="30" width="270" height="26" rx="6" fill="#6aaeff"/><text x="20" y="84" font-size="15" fill="#e6edf3" text-anchor="start">is in the team</text><rect x="20" y="92" width="360" height="26" rx="6" fill="#facc15"/><rect x="20" y="92" width="200" height="26" rx="6" fill="#6aaeff"/><text x="20" y="146" font-size="15" fill="#e6edf3" text-anchor="start">joins a year from now</text><rect x="20" y="154" width="360" height="26" rx="6" fill="#facc15"/><rect x="20" y="154" width="120" height="26" rx="6" fill="#6aaeff"/><text x="20" y="208" font-size="15" fill="#e6edf3" text-anchor="start">comes from outside</text><rect x="20" y="216" width="360" height="26" rx="6" fill="#facc15"/><rect x="20" y="216" width="60" height="26" rx="6" fill="#6aaeff"/><rect x="20" y="272" width="16" height="16" rx="3" fill="#6aaeff"/><text x="44" y="286" font-size="15" fill="#e6edf3" text-anchor="start">already knows</text><rect x="190" y="272" width="16" height="16" rx="3" fill="#facc15"/><text x="214" y="286" font-size="15" fill="#e6edf3" text-anchor="start">has to read</text></svg>
```

## The inventors of the card wanted an incomplete text
This lesson's title goes against a respectable tradition, and it is better to know that early. In August 2001, Ron Jeffries described the user story, the short task of Extreme Programming, as having three parts: **card, conversation and confirmation**. The card does not hold all the information. It has enough to identify the request and remind people what it is about. The request itself travels through conversation. And the confirmation, the acceptance test, gives the certainty that neither talk nor documents can give [@jeffries2001].

In that tradition, a card that does away with the conversation is a defect. It invites each person to work in silence, with the customer far away. The other tradition comes from those who receive the card. Juliana Medeiros collected data for ten months in six companies, three of them in Brazil, and carried out 59 interviews for the doctoral thesis she defended at the Federal University of Pernambuco. The people who wrote the software complained of two things at once: the text was too long, and it was not enough. It was written for the customer to approve, in words that did not help, and it left out validation rules, technical constraints and acceptance criteria [@medeiros2017, p. 72-73].

| | Card as reminder | Card as instruction |
|---|---|---|
| Where the request lives | In the conversation | In the text |
| What the card does | Reminds people that the conversation has to happen | Stands in for the conversation that will not happen |
| It assumes | The person who asked is nearby and available | The reader is far away, in space or in time |
| Typical failure | The conversation happened and nobody wrote it down | The text settled early a decision nobody had understood |

The two traditions agree on a point that hardly anyone notices: **the confirmation is written**. Jeffries, who trusts conversation for almost everything, does not trust it to say when the work is over. That is why this lesson treats the proof as the last part to be cut.

The way out we propose is a matter of sequence. The conversation produces the understanding; the card keeps what the conversation decided. “Write for somebody who was not there” does not mean “do not talk”. It means that Friday's conversation has to survive until Monday, and until a Monday in another year.

## Repairs are cheap in conversation and costly in text
Why does a request that is clear out loud become an obscure card? Herbert Clark and Susan Brennan explained the mechanism in 1991. To converse is to build **common ground**: with every turn, people look for signs that they have been understood well enough for the purpose of the moment. A nod, a “right”, a puzzled face. The medium changes the price of those signs [@clark1991].

They list the costs, and the whole list fits on a card. Formulating and producing are paid for by the speaker. Receiving and understanding are paid for by the listener. The others, such as the cost of delay and the cost of repair, are paid for by both [@clark1991, p. 142]. In a conversation, a repair takes one second: “which total?”. In a written message, a repair started by somebody else becomes expensive, and so it pays to revise before sending.

Writing has two advantages that speech lacks. The writer can revise beforehand. The reader can go back to the text afterwards. A good card uses both. A bad card gets the worst of both worlds: it was written in the hurry of speech and will be read without the repairs of speech.

## Writers believe they were clear, and it is not carelessness
Dalva was not being lazy when she wrote “fix the total”. To her, the sentence was complete. Justin Kruger and colleagues ran five experiments on electronic messages and found a pattern: people believe they communicate in writing better than they actually do. The last two experiments tie the overconfidence to the difficulty of leaving one's own point of view. The writer “hears” the sentence in the tone she meant, and the reader receives only the letters [@kruger2005]. The study dealt with tone and emotion; carrying the conclusion over to tasks is an extension of ours. The lesson [aula:visoes] has other experiments from this family.

The same thing happens where more is at stake and training is long. Lawrence Shattuck studied four United States Army battalions. Each commander wrote an order stating his intent. Then something unexpected changed the scenario, and the researcher compared what each subordinate would do with what the commander expected. In 32 episodes, the commanders themselves judged that the response matched their intent in 17. Take away three matches by coincidence and three that only looked alike, and 11 remain, or 34% [@shattuck2000].

Time spent together showed no link with getting it right: some had worked together for one week and others for 21 months [@shattuck2000]. With 32 episodes the range of uncertainty is wide (from 20% to 52%, by our calculation, which also pretends that the episodes are independent). The lesson that fits is a modest one: neither a standard form nor familiarity guarantees that the intent arrived. Somebody has to check.

## Five neighbours that the card tends to swallow
| Name | It answers | Where to study it |
|---|---|---|
| Task | What changes now, for whom, and how to tell | This lesson |
| Definition of done | What applies to **every** item | [aula:dod] |
| Architecture decision | Why this route, and what was turned down | [aula:adr] |
| Trace | Which commit served this request | [aula:rastrearmudanca] |
| Estimate | How big it seems to be | [aula:estimativa] |

The costliest confusion is with the second row. If the team copies “tests passing, code reviewed, no security flaw” onto every card, the card's own proof disappears in the middle of identical text. What applies to everything lives in one place. The card keeps what is its own: **2 boxes come to £130**.

The definition of “ready to start”, which some teams use as an entrance gate, is also covered in the lesson on the definition of done. One warning belongs here, and the part on failures picks it up again: an entrance gate checks whether there are letters in the field.

# imagine
## The neighbour's note gets the proof right and hides who chooses the plant
**Where it is right.** “If the soil sticks to your finger, it is fine” is a real proof. The neighbour checks it on her own, with what she has to hand, and the answer is yes or no. The note also gives the reason, “dries out in two days”, and the reason solves the case you did not foresee. If the weather turns very hot, she understands that she can bring the next glass forward.

**Where it misleads.** You have known your fern for years. The note comes out right at the first attempt because the problem is already understood. In a team, the hard half usually comes before the note: nobody knows yet why the plant is drying out. Describe the wrong cause well and you get an efficient neighbour watering a plant that needed shade.

**What it hides.** The neighbour agreed out of kindness, and can say “I can't this week”. Someone who receives a card on a board rarely has the same freedom. And there is a third interested party who writes no notes: the plant. On the co-operative's board, she is the customer who pays for two deliveries and has no idea that a card about it exists.

# preveja
## People who report know what is missing, and still leave it out
Faced with a bad card, the usual prediction is: “this person doesn't know what the team needs”. The best research on the subject shows that, in general, they do.

Thomas Zimmermann and colleagues put questions to the people who fix defects and the people who report them in the Apache, Eclipse and Mozilla projects. After inconsistent answers were discarded, 130 people remained on one side and 215 on the other. They compared three orders of importance, using a correlation that runs from $-1$ (opposite orders) to $1$ (identical orders) [@zimmermann2010, p. 620-622]:

| Comparison | Correlation |
|---|---|
| What helps the fixers and what reporters **think** helps them | 0.839 |
| What the fixers use and what reporters provide | 0.321 |
| What helps the fixers most and what reporters provide | 0.035 |

The first row is close to agreement. The last is close to nothing. The gap between the two is not one of knowledge. It is one of **cost**: the most useful items, such as a test case, are also the hardest to produce [@zimmermann2010, p. 621-622].

That changes the remedy. A course on “how to write a good ticket” attacks the first row, which is already good. What moves the last one is a lower price: a button that copies the version and the device, an example to adapt, ten minutes of somebody from the team sitting beside the person who reports.

::: limite Who answered this survey
Only experienced people were invited: the fixers had at least 50 defects assigned to them, and the reporters had sent in at least 25 [@zimmermann2010, p. 619]. These are open source projects, with voluntary participation. Someone in customer service reporting the first problem of her life may well not know what helps.
:::

## “I'll ask later” fails nearly half the time on the first day
The second hopeful prediction is that a question will close the gap. Silvia Breu and colleagues read 600 defect reports from Mozilla and Eclipse and pulled out the questions asked inside them. There were 940 left to analyse. More than one in four asked for missing information (143) or for something confusing to be clarified (114) [@breu2010, p. 3].

Of the total, 67.7% received some reply. Among those with a reply, 79.4% had it within a day [@breu2010, p. 5]. Multiply the two: about 54% of the questions had been answered within a day. The other 46% waited longer, or for ever.

$$ 0.677 \times 0.794 \approx 0.54 $$

Now chain them. If a card needs two round trips in sequence, and each has a 54% chance of closing within a day, both close in two days, one on each, in 29% of cases. The sum assumes that the questions are independent, which is debatable, and open source projects are not your team. The shape, though, is general: questions in a queue multiply the delay. So it pays to ask them all at once, in writing, on the card itself.

## More text is not what is missing
The third prediction belongs to the person who has already suffered: “let's write everything down, then”. Three results call for calm.

Lloyd Montgomery and colleagues showed 26 practitioners a list of 31 “bad smells” in issue trackers, taken from the literature, and asked whether each one was really a problem. In 98 out of 290 answers, the person said “no” or “it depends” [@montgomery2026, p. 12]. A short or empty description was defended by 6 of the 17 who gave a view: sometimes the title is sufficient, or the parent item already explains [@montgomery2026, p. 14].

A study of 3,180 changes made by a programming agent found that the accepted ones came from **shorter** and well-bounded tasks [@sayagh2025, p. 1 and 3].

And Medeiros's thesis found text that was long and insufficient at the same time, in the same document [@medeiros2017, p. 73]. Length and standing alone are different things. The right question is which sentence, if removed, would make the reader decide wrongly.

# rodar
## The price of a gap depends on who notices it
On the co-operative's Monday, card 1 caused questions. That looks like the worst case. There is a worse one: Nilo does **not** ask, assumes it is the pennies and works half a day in the wrong direction. A small model separates the two situations.

Take one part of the card, such as the proof. Let:

- $w$ be the time it takes to write it now;
- $q$ be the chance that it will be missed;
- $s$ be the chance that, when it is missed, nobody notices and the reader carries on with a wrong assumption;
- $A$ be the cost of a question, adding up the one who asks, the one who answers and the interruption;
- $R$ be the cost of doing the work again.

The expected cost of **leaving it blank** is

$$ C = q\,\big[(1-s)\,A + s\,R\big] $$

and writing pays when $w < C$.

::: teorema A silent gap weighs more than a frequent one
If $R > A$, the cost $C$ grows with $s$, and each extra point of $s$ is worth $q(R-A)$. For $w > qA$, there is a threshold
$$ s^{*} = \frac{w/q - A}{R - A} $$
above which writing pays, provided that $w < qR$.
:::

::: demonstracao
Write $C = q\,[A + s(R-A)]$. Since $R > A$ and $q > 0$, $C$ is a rising straight line in $s$ with slope $q(R-A)$. At $s=0$ it equals $qA$, and at $s=1$ it equals $qR$. If $qA < w < qR$, the line crosses the value $w$ at a single point. Solving $q[A + s(R-A)] = w$ gives $s = (w/q - A)/(R-A)$. To the right of that point, $C > w$.
:::

With numbers invented for the lesson: writing the proof takes 6 minutes; a question costs 25 minutes, adding both people; doing the work again costs 240 minutes, half a day.

| Chance of being missed | Nobody notices in 0% | in 20% | in 40% |
|---|---|---|---|
| 10% | 2.5 min | 6.8 min | 11.1 min |
| 30% | 7.5 min | 20.4 min | 33.3 min |

Compare each value with the 6 minutes of writing. If every gap were noticed, writing would only pay when the chance of being missed went above 24%. With 20% of silent gaps, the limit falls to 9%. In the top row the chance is 10%, and the turning point is $s^{*} \approx 16\%$.

```svg alt="Bar chart: with a ten per cent chance of being missed, leaving it blank costs 2.5 minutes if every gap is noticed, 6.8 if twenty per cent pass in silence and 11.1 if forty per cent do; a dashed line marks the 6 minutes of writing" legenda="Compare each bar with the dashed line. In the first, asking is cheaper than writing. In the others it is not. The only change is how many gaps nobody notices. Invented numbers."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Leaving the proof blank, in minutes</text><rect x="60" y="177.5" width="70" height="32.5" rx="5" fill="#34d399"/><text x="95" y="169.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2.5</text><text x="95" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">0%</text><rect x="168" y="121.60000000000001" width="70" height="88.39999999999999" rx="5" fill="#fb8b8b"/><text x="203" y="113.60000000000001" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">6.8</text><text x="203" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">20%</text><rect x="276" y="65.70000000000002" width="70" height="144.29999999999998" rx="5" fill="#fb8b8b"/><text x="311" y="57.70000000000002" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">11.1</text><text x="311" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">40%</text><path d="M36 210H384" stroke="#94a3b8" stroke-width="2"/><path d="M36 132H384" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="40" y="124" font-size="15" fill="#facc15" text-anchor="start">writing: 6</text><text x="200" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">gaps that nobody notices</text></svg>
```

The model teaches you which question to ask in front of an empty field. “Could this be missed?” is the weak question, because almost anything could. The strong one is: **“if it is missed, will anyone notice before spending the day?”** The title “improve the screen” is so vague that everybody asks. The title “fix the total” is more dangerous, because it looks clear.

::: limite What the sum leaves out
Waiting goes into $A$ as an average, and in life it varies a great deal. The model ignores that a question also teaches, and that answering builds a working relationship. It assumes a single reader; with three readers over time, multiply $q$ by the number of times the card will be read by somebody new. And nobody measures $s$ well. Estimate it by looking back: of the last ten pieces of rework, in how many did the person only discover at the end that they had understood something else?
:::

## The one who pays for the text is not the one who gains from it
The model adds up the minutes as if they belonged to one person. They do not. The writer spends the 6 minutes. The reader saves the 33. Dane Bertram found this tension in four North American teams, through 15 interviews: the number one complaint of people using a tracker with configurable fields was that there were too many. The quality team saw value in every field, because they filtered by it later. The people filing saw an endless list. Bertram borrows a phrase from Jonathan Grudin to name the problem: the disparity between who does the work and who gets the benefit [@bertram2009, p. 65-66].

Dewatripont and Tirole took the idea into economics. They model communication as a problem of **moral hazard in teams**: sender and receiver each choose how much effort to put into the message, and neither of them receives the result alone [@dewatripont2005]. We read the paper's abstract; the version below is a simplification of ours, meant to show the size of the effect.

Suppose that spending $x$ minutes on the card brings the team a benefit of $2a\sqrt{x}$, in minutes saved. The first minutes yield a lot, the later ones yield less. The writer feels a fraction $\beta$ of that benefit, between 0 and 1.

::: teorema Half the concern produces a quarter of the text
The best choice for the team is $x = a^2$. A writer thinking only of her own share chooses $x = \beta^2 a^2$, and the team gets the fraction $2\beta - \beta^2$ of the possible gain.
:::

::: demonstracao
The team's gain is $G(x) = 2a\sqrt{x} - x$. The derivative $a/\sqrt{x} - 1$ is zero at $\sqrt{x} = a$, and the second derivative is negative, so $x=a^2$ is the maximum and $G = 2a^2 - a^2 = a^2$. The writer maximises $2\beta a\sqrt{x} - x$, and the same sum gives $\sqrt{x} = \beta a$, that is, $x = \beta^2a^2$. Putting that value into $G$: $2a\cdot\beta a - \beta^2 a^2 = a^2(2\beta - \beta^2)$. Divide by $a^2$ and the fraction appears.
:::

If the ideal is 12 minutes and the person feels half the benefit, she spends 3. If she feels a quarter, she spends 45 seconds. And here is the encouraging part: with 3 of the 12 minutes, the team already has 75% of the gain. The first minutes are the ones that matter, which is why three good lines beat a compulsory page.

The theorem also organises the remedies. You can raise $\beta$: take turns between writing and doing, or invite whoever reported the problem to see the result. Or you can make the minute cheaper: an example to adapt, a button that fills in the device and the version. What touches **neither** is a required field. It forces people to spend some $x$, and they comply with “work properly”.

## An example that fails today still leaves three readings alive
This lesson's challenge chose the proof “two boxes come to £130” because it fails today and passes afterwards. That condition is necessary. Let us see why it is not sufficient.

Four people read “one delivery charge per order” and imagined four rules, all of them honest:

- **Today**: add delivery to every box.
- **Order**: one charge per order, to any address. It is what Jussara wants.
- **Address**: one charge for each delivery address.
- **Discount**: take off one charge when there are two boxes or more. Three boxes pay for two.

Apply all four to different examples, with a box at £55 and delivery at £20:

| Example | Today | Order | Address | Discount |
|---|---|---|---|---|
| 1 box | 75 | 75 | 75 | 75 |
| 2 boxes, one address | 150 | **130** | 130 | 130 |
| 2 boxes, two addresses | 150 | **130** | 150 | 130 |
| 3 boxes, one address | 225 | **185** | 185 | 205 |

The second row is the proof on the card. It rules out “Today” and leaves three rules standing. Somebody could program “Discount”, pass the proof, close the task and charge the wrong amount on the first order of three boxes. Everybody will have kept to what was agreed.

```svg alt="Grid with four readings in the rows and three examples in the columns: two boxes to one address rules out only today's rule; two addresses rules out today and address; three boxes rules out today and discount" legenda="Read one column at a time. The cross marks a reading that the example rules out; the circle, one that survives. The first column leaves three standing. The last two, together, leave only the intended one."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="178" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2 boxes</text><text x="178" y="44" font-size="15" fill="#a9b7c6" text-anchor="middle">1 place</text><text x="258" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2 boxes</text><text x="258" y="44" font-size="15" fill="#a9b7c6" text-anchor="middle">2 places</text><text x="338" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">3 boxes</text><text x="338" y="44" font-size="15" fill="#a9b7c6" text-anchor="middle">1 place</text><text x="18" y="85" font-size="15" fill="#e6edf3" text-anchor="start">Today</text><path d="M169 70l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M249 70l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M329 70l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><rect x="8" y="106" width="384" height="42" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="18" y="133" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Order</text><circle cx="178" cy="127" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="258" cy="127" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="338" cy="127" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="18" y="181" font-size="15" fill="#e6edf3" text-anchor="start">Address</text><circle cx="178" cy="175" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M249 166l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><circle cx="338" cy="175" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="18" y="229" font-size="15" fill="#e6edf3" text-anchor="start">Discount</text><circle cx="178" cy="223" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="258" cy="223" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M329 214l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M222 254V262H374V254" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="298" y="284" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">together: Order</text><text x="140" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">alone: three left</text></svg>
```

Sally Goldman and Michael Kearns studied this situation in 1995, in the field of machine learning. Imagine a teacher who knows the right rule and a learner with a set of possible rules in mind. She can only show examples with their answers. A **teaching sequence** is a list of examples that leaves a single rule compatible. The **teaching dimension** is how many examples are needed in the hardest case of the set [@goldman1995]. Whoever writes the proof on a card is in the teacher's place.

::: teorema When examples pin down the request
Let $h^{*}$ be the intended rule and $H$ the finite set of readings that the reader considers. The examples $E$ pin down $h^{*}$ if, and only if, for each rival $h \in H$, $h \ne h^{*}$, there is an example $x$ in $E$ with $h(x) \ne h^{*}(x)$. If every rival differs from $h^{*}$ on some possible example, then $\lvert H\rvert - 1$ examples are sufficient.
:::

::: demonstracao
A rule $h$ survives the examples when it gives, on all of them, the same answer as $h^{*}$. If every rival differs on at least one example in $E$, none survives, and $h^{*}$ is left. In the other direction, if some rival differs on no example in $E$, it survives alongside $h^{*}$, and the request is not pinned down. For the bound, choose for each rival one example on which it differs; that is at most $\lvert H\rvert - 1$ choices.
:::

In the co-operative's case there are three rivals, and two examples settle it: two addresses and three boxes. The original proof is dispensable, and “fails today” comes free, because both of these fail today as well. Finding the **smallest** set is equivalent to the set cover problem, as the authors themselves show [@goldman1995], a problem with no known fast method in general. On a card that is nothing to fear: there are three or four rivals, and you can solve it by eye.

The hard point is a different one. The theorem assumes that you **know** $H$. Dalva did not know that somebody would think of two addresses. The rival readings live in the heads of those who read. That is why the test with an outsider remains irreplaceable: it does more than check the text, it reveals a reading that nobody had listed.

::: experimento Find your rival readings in fifteen minutes
1. Choose a card that will start this week. Hide the proof.
2. Ask three people, separately, to write two examples with the answer they expect.
3. Put the six examples together and ask each person to answer the others'.
4. Where the answers differ, there is a rival. Take **that** example to the card, with the answer the team chooses.

If all three agree on everything, you have spent fifteen minutes and gained a good reason to be confident.
:::

## An example helped more than text, in one small experiment
The theory says that examples rule out readings. Has anyone measured it with people?

Filippo Ricca and colleagues gave 15 master's students in Trento six requirements for a library system, with ambiguities planted on purpose and taken from real cases. Each person received three as text alone and three as text with tables of examples, and answered one question per requirement [@ricca2007, p. 3-5].

| | Right | Wrong | Rate |
|---|---|---|---|
| Text with examples | 27 | 18 | 60% |
| Text alone | 8 | 37 | 18% |

The difference is large, and the average time per question was similar: 8 minutes 23 seconds against 7 minutes 48 seconds, with no statistical difference [@ricca2007, p. 5-6]. The gain was not the same everywhere. On two of the six questions, the examples did not help [@ricca2007, p. 5]. It is what the theorem predicts: an example only helps when it separates the readings that this person had.

::: limite Fifteen people, one exercise
The statistical test treated the 90 answers as independent, and each person gave six. The ambiguities were planted, and the examples resolved them. These are students, in a two-hour lab session. The study shows that the mechanism exists. It does not say how big it is in your team.
:::

## One outsider is worth more than two people who were in the room
One last calculation, a short one. Let $d$ be the chance that a reader notices a gap in the card. If $m$ readers notice independently, the chance that somebody notices is $1-(1-d)^m$.

Suppose that someone who was in the conversation notices 20% of the gaps, because she fills in the rest from memory, and that someone who was not there notices 60%. The numbers are invented; the order between them is what the research on overconfidence suggests. Two insiders reach 36%. One outsider, alone, reaches 60%. It would take **five** insiders to beat that ($1-0.8^5 \approx 67\%$; four give 59%).

And the sum was generous to the insiders. They heard the same conversation and fill in the same gaps in the same way, so they are not independent. Inviting more people from the same room yields less than the formula promises.

# linhas
## The problem: a fact, somebody and a consequence
“An order with 2 boxes pays for 2 deliveries” is a good fact. To be complete it needs two pieces that the short part left out: **who** feels it and **what happens** because of it. “The customer sees a total higher than the one advertised and gives up; there were 9 conversations with customer service this week.” With that, anyone can compare the card with another and decide which comes first.

The most popular form for writing requests has a place for those pieces: “as a *role*, I want *goal*, so that *benefit*”. Garm Lucassen and colleagues heard from 182 practitioners who use user stories. The template with the benefit is used by 59%. Another 10% use the same template **without** the benefit [@lucassen2016, p. 5]. And the part they cut is the very one that the people interviewed called essential: the why clears up confusion between the parties, shortens discussion and gives autonomy to those who program. They also said that it is hard to find, and that the right answer tends to come after asking “why?” a few more times [@lucassen2016, p. 9].

The same study carries a warning about abuse. One developer said that, in his experience, business people used the template to dress up a solution already decided [@lucassen2016, p. 9]. “As a customer, I want a blue button, so that I can click the blue button” has all three parts and no information.

Three quick tests for the problem line:

1. **Can you watch it happen?** If nobody can repeat the case on screen or on paper, it is an opinion or a suspicion. It may go in, under its proper name: “we suspect that”.
2. **Does the problem contain the solution?** “There is no colour filter” has already decided. “People looking for a colour open 14 pages on average” leaves the decision open.
3. **Does it go away if nobody does anything?** Some problems do. Write down since when it has been happening.

## The result: what must not change is also a result
“One delivery charge per order” describes the destination. The reader can still reach it while breaking something else, and be right to say that nobody warned her. Two lines prevent that.

The first is **what stays the same**. “Orders with one box remain at £75.” It is the sum that this lesson's challenge set aside: it does not prove the change, and it protects what already works. The second is **what is out of scope**. “This card does not cover delivery abroad.” Without it, a careful person spends an afternoon solving what nobody asked for, and a hurried one fails to mention it.

People who evaluate programming agents arrived at the same pair. In SWE-bench, each problem comes with two groups of tests: those that fail before the fix and pass after it, and those that pass both before and after, to show that nothing else has broken [@openai2024]. They are this lesson's proof and its “stays the same”, written for a machine.

## How much to say about the route: the question that divides the sources
The lesson answers “only when there is a real constraint”. It is a good rule, and the sources disagree enough for it to need a defence.

**In favour of keeping quiet about the route.** Whoever is close to the work sees options that the person asking does not. A route written down early tends to become an obligation, even when it was a hunch.

**In favour of saying more.** The people Medeiros interviewed wanted more technical information, not less: design constraints, validation rules, quality requirements. The author concludes that the specification should be written for the team, close to what will be built [@medeiros2017, p. 73 and 95]. In another Brazilian study, Lauriane Moraes's master's dissertation at PUCRS, with 24 interviews, one person reports that developers miss architectural information in the scenarios [@moraes2016, p. 71]. In the study of 3,180 changes made by an agent, suggesting a direction for the solution went with 6 percentage points more acceptance, and so did pointing at the right files [@sayagh2025, p. 6-7].

The two positions are talking about different things that the board mixes together. It is worth separating three:

| Type of information | Example | How to write it |
|---|---|---|
| Constraint | “The delivery price comes from the carrier; we do not calculate it” | A statement, with its source |
| Lead | “The total is added up in `basket`; I saw it there on Friday” | A fact, with who saw it and when |
| Hunch | “I think we could add it at the end” | Marked as a hunch, free to be disagreed with |

What does harm is the hunch dressed as a constraint. The reader obeys, and the most important decision in the task will have been taken by the person who thought about it least. The words “I think” at the start of the sentence solve a good part of the problem.

## The proof: four questions for every line
A good proof answers yes to all four:

1. **Does it fail today?** Run it, or redo the sum, before you start. If it already passes, either the proof does not show the change or somebody has already fixed it.
2. **Does another person reach the same answer?** “Work properly”, no. “2 × 55 + 20 = 130”, yes.
3. **Does it rule out the most likely wrong reading?** That is the job of the second example, with three boxes or two addresses.
4. **Does it accept any correct solution?** If the proof requires one route, it has become a hidden specification.

The fourth is the least known and has the best data. In February 2026, OpenAI published an audit of 138 SWE-bench problems that one of its models often got wrong. At least six experienced people looked at each one. In 35.5% of the cases, the test required a detail that the request did not mention, such as the exact name of a function, and failed correct solutions. In 18.8%, the test checked things that the request never brought up [@openai2026].

```svg alt="Two drawings: with the narrow proof, a small proof circle sits inside the request circle; with the wide proof, the proof circle is larger than the request and spills outside it" legenda="Blue is what the card asked for. Yellow is, on the left, what the proof accepts and, on the right, what it demands. In both cases a correct solution can be failed."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="102" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">narrow proof</text><text x="298" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">wide proof</text><circle cx="102" cy="122" r="76" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><circle cx="102" cy="136" r="34" fill="#facc15"/><text x="102" y="141" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">proof</text><text x="102" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">the request</text><circle cx="298" cy="122" r="76" fill="#facc15"/><circle cx="298" cy="136" r="46" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="298" y="141" font-size="15" fill="#e6edf3" text-anchor="middle">the request</text><text x="298" y="74" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">the proof</text><text x="102" y="222" font-size="15" fill="#fb8b8b" text-anchor="middle">fails another</text><text x="102" y="242" font-size="15" fill="#fb8b8b" text-anchor="middle">correct way</text><text x="298" y="222" font-size="15" fill="#fb8b8b" text-anchor="middle">demands what</text><text x="298" y="242" font-size="15" fill="#fb8b8b" text-anchor="middle">nobody asked</text></svg>
```

These are the defects of someone who wrote the proof after seeing a solution. On a card they look like this: “the total is in the variable `final_total`” (narrow) and “the total comes to £130 **and** the page opens in one second” when nobody asked for speed (wide). One is a criterion for a single way of doing it. The other is a second card in hiding.

::: limite Whose numbers these are
The company is auditing its own material and recommends another test in its place. The sample comes from the problems that were hard for its model, and not from the whole set. The percentages serve to show that both defects exist even in a set that experienced people had already reviewed, and not to estimate how many of your cards have the problem.
:::

## When the proof is not a sum
Not everything comes to £130. Four common situations, with an honest way of writing the proof in each:

| Situation | Weak proof | A proof that somebody can check |
|---|---|---|
| Text or design | “It is clear now” | “Three people who have never seen the screen say how much they will pay, with no help” |
| Investigation | “Understand the problem” | “One page that answers: at which step do people stop? With three observations, by Thursday” |
| Internal tidying | “Better code” | “Nothing changes for the buyer; the delivery rule appears in one place, not three” |
| Real uncertainty | “Increase sales” | “Half the visits see the new screen for two weeks; we decide with the result, whatever it is” |

The last row separates two things that the board confuses. The **work** ends when the new screen is live for half the visits. The **effect** may not appear, and that is a result too. A card that closes only if sales go up puts on the doer's shoulders something that depends on the world.

## One card for the team and for whoever comes later
A card has readers at different times. Bertram heard this clearly: the comment history was described as indispensable, because it showed how the decision had been reached [@bertram2009, p. 54]. The same record served as a to-do list for those who programmed and as a memory for those who looked after the customer.

Three habits help the later reader, and cost little:

- **Rewrite the top.** If the conversation changed the request, change the request. Tomorrow's reader should not have to piece the truth together from twenty comments. Five people in Montgomery's study gave a view on changing acceptance criteria in the middle of a sprint, and all five disagreed that it was a problem: leaving the wrong criterion in writing is worse [@montgomery2026, p. 15].
- **Note what changed and who decided.** One line with a date. “15 March: also applies to two addresses. Jussara, after talking to customer service.”
- **Close with what happened.** What was done, what was left out, where the remainder went.

The third is the most forgotten. The link between the card and the code is in [aula:rastrearmudanca].

## The title says what, and the fields say the rest
The cooperative's board has grown. Three groups now use it: the online shop, cutting and deliveries. Jussara wants to tell the members' assembly, in five minutes, what is stuck and why.

She opens the board and reads three titles: “NILO delivery URGENT Friday”, “Adjust pattern (with Dalva)” and “Deliveries: test, awaiting approval”. The first has already changed hands. The Friday was last month's. The third was approved yesterday. Each title was true on the day it was born.

Nilo has a solution ready. He spent his Sunday building a template with twelve fields, and it is a good one. He shows it to the cutting group and hears: “very nice, but we don't work like that”. Nilo hears indifference. The cutters hear that their way, which has worked for two years, was judged by somebody who never looked at it.

| Way out | In favour | Against |
|---|---|---|
| Adopt Nilo's template in all three | It is ready, today | Two groups comply on paper |
| Each group keeps its own | Nobody loses a habit | The assembly still has no answer |
| Read the cards of all three and join up what already works | The standard is familiar from birth | It takes two weeks, and Nilo's template shrinks |

Jussara chose the third and asked Nilo to run it. He read ten cards from each group **with somebody from that group beside him**, asking “why do you write this?”. Cutting put the piece and the stage in the title: “Market bag: pattern”. Deliveries had a date field nobody ever forgot, because the lorry really does leave. The shop had the proof that fails today. The agreement came down to one sentence, which is the author's practice: **the title carries the subject and the stage; whatever changes lives in a field**.

| Before, in the title | Now |
|---|---|
| NILO | The *who* field. Empty on purpose is written out: “nobody until the 24th, when the group chooses” |
| URGENT | The *what gets worse if it waits* field |
| Friday | The *date* field, with day and month |
| awaiting approval | The column on the board |
| delivery | Title: “Delivery per order: fix” |

The rule has the same motive as keeping each piece of data in one place: when the person changes, one field changes, and not twenty titles. And Jussara's report comes out of a filter, not out of her memory.

Why did showing the good template fail? Gabriel Szulanski studied 122 attempts to carry a good practice from one place to another inside eight companies. The biggest obstacles were not about motivation, as people tend to say. They were the receiving side's lack of the background needed to use the novelty, doubt about **why** the practice worked, and a difficult relationship between the two sides [@szulanski1996]. Nilo's Sunday tripped over all three. Sitting beside people and asking tackles the second and the third. We read the abstract. Those are large companies, the link is statistical, and none of them was a sewing cooperative.

**The price of the choice.** Of Nilo's twelve fields, four remained. He lost a Sunday and some of his pride. Jussara told the assembly where each piece came from: the date, from deliveries; the stage, from cutting; the proof, from the shop; and the stitching of the three, from Nilo. It is the truth, and it is also what will make somebody build the next draft.

::: exercicio Five titles to repair
Rewrite: “Carla - look at spreadsheet”, “URGENT!!! website”, “Phase 2 (after the 10th)”, “Meeting with the supplier about the boxes that came wrong”, “Test”. Say which information moved to a field. Then write the first question you would ask a neighbouring team before offering it your standard.
:::
::: solucao
For example: “Cost spreadsheet: check” (who: Carla); “Website down: diagnosis” (what gets worse: orders lost per hour); “New range: second batch” (date: from the 10th); “Wrong boxes: exchange with the supplier”. The fifth cannot be repaired without asking: a test of what? Question for the neighbouring team: “which part of your card is never left blank, and why?”.

**Marking, from 0 to 5.** The titles stay true if the person or the date changes (2). No information was lost on the way (1). Recognises that the last one calls for a conversation (1). The question looks for the reason behind the neighbours' practice, and not for a fault in it (1).
:::

**One step up.** A principal proposes the smallest standard that lets the three groups be read together, and leaves the rest alone. A director looks at what she does with the reading: if the filter by person becomes a list for telling people off at the assembly, the *who* field will be filled with the name of whoever complains least.

## Language: write for the reader with the least context
Zimmermann's study has two uncomfortable observations. One person described seeing reports closed on the spot because they were not in English, with nobody asking for a translation. And several said that reports from well-known people get more attention, even when they are vague [@zimmermann2010, p. 624]. The card arrives with a name attached, and the name carries weight. Someone who is new, speaks another language or works in customer service needs a better text to receive the same attention. That is an unfairness to be corrected in those who read, and not a piece of advice for those who write.

Brazil's plain language law, Lei 15.263 of November 2025, applies to communication between public bodies and the population, and not to your team's board. But its list of techniques is a good guide: short sentences in direct order, one idea per paragraph, the most important thing first, abbreviations spelled out the first time, technical terms explained. The last item on the list is the one that matters most here: **test with the target audience whether the message can be understood** [@lei15263, art. 5]. It is the outsider test, written into law.

An honest doubt is left for the next part: not every rule of good writing has evidence behind it. The one about the passive voice, for example, has less than it seems.

## The public sector writes the three questions in another order
Lei 14.133, Brazil's public procurement law, calls for a preliminary technical study that shows the problem to be solved and the best solution. Its elements include a description of the need, from the point of view of the public interest, and the intended results [@lei14133, art. 18, para. 1]. The conditions of acceptance, which are the proof, have to be defined in the preparatory phase, before the purchase [@lei14133, art. 18, III].

Problem, result and proof, then, are also a legal requirement when the money is public. The difference lies in the price of being wrong. A badly written card is repaired in a conversation. A badly written tender obliges you to pay for what was asked, or to start again months later. The dearer the repair, the earlier and more complete the text has to be. It is the model's sum again, with a much larger $R$. Anyone who works with public contracts should start from the text in force and from their institution's legal advice.

# quebre
## The Horizon tickets: the proof was inside the card, and the last field said the opposite
The defect in the short part is a field that is full of letters and empty of meaning. There is a real case in which that defect helped to ruin people, and the tickets were read aloud in court.

Post Office branches in the United Kingdom used an accounting system called Horizon. When money was missing from a branch's accounts, the person who ran it was liable for the difference. The wider story is in [aula:stake]. One piece matters here: the ticket system of the supplier, Fujitsu. Every problem became a record, called a PEAK, with the report, the notes of the investigation and, at the end, a closure code. In 2019, the High Court of England and Wales examined several of them [@fraser2019].

**The phantom sales ticket, 2001.** Branches reported items that appeared on screen without anybody having touched them. Royal Mail's own engineers went to a branch and it was noted, on the ticket itself, that they had seen it happen, and that it was no longer the branch's word alone. The recorded conclusion was that the phantom sales had not been proven in conditions that ruled out user error, with the code “no fault in product”. The judge found that conclusion unsupportable given the notes on the very same ticket [@fraser2019, paras 210-213].

**The disappearing money ticket, 2013.** Someone reported losses that jumped from £2,000 to £4,000. The ticket recorded that a team had been to the branch and ruled out user error. The final text said it could not tell why the figures differed and told the branch to investigate. The code: “no fault in product”, cause “user” [@fraser2019, paras 490-493].

```svg alt="A ticket with four bands: the report that money disappears, the note that a visit ruled out user error, the final text that cannot tell the cause and the code that says cause user; an arrow takes only the code to the report" legenda="Read from top to bottom. The first three bands are what people wrote. The last came from a list, and it alone travels to the report. The lesson's summary of the judgment, in the lesson's words."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><rect x="10" y="8" width="380" height="236" rx="12" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="22" y="18" width="356" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="34" y="38" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Report</text><text x="34" y="57" font-size="15" fill="#e6edf3" text-anchor="start">the branch's money disappears</text><rect x="22" y="74" width="356" height="48" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="34" y="94" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Note</text><text x="34" y="113" font-size="15" fill="#e6edf3" text-anchor="start">a visit ruled out user error</text><rect x="22" y="130" width="356" height="48" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="34" y="150" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Final text</text><text x="34" y="169" font-size="15" fill="#e6edf3" text-anchor="start">we cannot tell the cause</text><rect x="22" y="186" width="356" height="48" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="34" y="206" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Code picked from a list</text><text x="34" y="225" font-size="15" fill="#e6edf3" text-anchor="start">cause: user</text><path d="M200 244V272" stroke="#fb8b8b" stroke-width="3"/><path d="M200 282l-7 -12h14z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 234V272"/></circle><rect x="70" y="284" width="260" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="309" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">this is what the report adds up</text></svg>
```

The judgment describes the pattern: user error was assigned routinely, not because it had been found, but because nobody could explain what had happened. It worked as a default setting [@fraser2019, para. 493]. When a tally of the codes was presented in the defence as a portrait of the system, the judge rejected it as unreliable.

Three lessons apply to any board.

1. **“We don't know” has to be an option on the list.** If the system closes only with a cause, somebody will pick one. The cause chosen under pressure tends to be the one that blames whoever is not in the room.
2. **The last field is the one that travels.** Reports add up codes, and nobody rereads the text. If the text and the code disagree, the code wins, and the error becomes invisible.
3. **Closing needs a proof as well.** The question “how do I check?” applies to “resolved” and applies twice over to “it was not a defect”. And whoever reported it must be able to disagree.

There is one more detail, small and very human. In 2010, a member of the technical staff asked for a ticket **not** to be closed as a duplicate, because that counted as a black mark against them [@fraser2019, para. 353]. The code had stopped describing the problem and started describing the person. The lesson [aula:goodhart] deals with this mechanism: a measure that judges people is filled in to protect people.

::: limite What the judgment does not say
The judge wrote that it was not for him to decide **why** each person closed tickets that way, and he heard opposing accounts of the influence of financial penalties in the contract [@fraser2019, paras 182 and 493]. The tickets were chosen by the parties to the case, and are not a random sample. Do not treat the bad codes as the cause of the scandal. They were one of the places where the signal existed in writing and was switched off.
:::

## A compulsory form cuts the back-and-forth, and cuts reports too
After a bad card, the natural reaction is to create a form. Zhixing Li and colleagues measured what happens. They followed, month by month, widely used open source projects, twelve months before and twelve after they adopted a template for reports [@li2022, p. 5-9].

- The number of new reports per month began to **fall** gradually.
- Comments per report went down, which fits with fewer round trips.
- The time taken to close a report began to **rise**, reversing the earlier fall.

The third result seems to condemn the form. The explanation the authors raise is more interesting: perhaps invalid reports, which close quickly, stopped arriving, and the average went up because what remained was the real work [@li2022, p. 9]. It is a hypothesis, and the study does not prove it. The same goes for the fall in reports: it may be less noise, or it may be people who gave up. Some said, in the survey that accompanied the data, that the template turns a short report into a huge chore. The most frequent complaints were irrelevant information (15 mentions) and too many fields (13) [@li2022, p. 9-10].

Think about who gives up first. The person with little time, the one who finds writing difficult, the one using a screen reader on a badly made form, the one in customer service with a customer on the line. Their silence shows up on the dashboard as an improvement. In Bertram's study, the team that sold an issue tracker chose to have **no** required field for a new defect: better to receive it incomplete and ask later. Another team built a minimal screen for people from outside the area, and people who had never reported a defect started to report them [@bertram2009, p. 67-68].

Hence a design rule: **ask for little to get in and for plenty to start.** Between the two moments, somebody from the team completes the card, preferably with whoever reported it. The work of completing belongs to those who gain from it.

## The evidence that better text speeds up the work is weaker than people say
This is the point where a lesson on writing well has to be honest against itself.

Zimmermann and colleagues examined 150,000 reports. Those with a stack trace and those that were easier to read were resolved in less time, in all three projects [@zimmermann2010, p. 634]. One page later, they compared the **rating** that developers gave to the reports with the time to resolution. The correlation lay between 0.002 and 0.068: none, for practical purposes. They explain that a poor report may describe an urgent problem, and an excellent one may describe a hard problem [@zimmermann2010, p. 635].

The two findings are compatible. With 150,000 cases, a tiny difference becomes statistically visible. And “time to close” measures urgency, difficulty and queueing before it measures clarity.

Research on requirements has a similar problem. Of 57 studies proposing quality criteria for text, 40 discuss the impact and only 11 bring any empirical evidence of it [@frattini2024, p. 2]. The passive voice is the most instructive example. Many guides forbid it. One experiment had found harm. Julian Frattini and colleagues redid the analysis of the same data with an explicit causal model, and the effect was no longer significant: what looked like the fault of the passive voice ran through other variables [@frattini2024, p. 5-6].

| Common advice | What we found to support it |
|---|---|
| Give an example with numbers | A small experiment, a large effect [@ricca2007] |
| State the why | The perception of practitioners interviewed [@lucassen2016] |
| Bring steps to reproduce the defect | A strong request from those who fix [@zimmermann2010] |
| Avoid the passive voice | One experiment, weakened on reanalysis [@frattini2024] |
| Always use the template “as a, I want, so that” | Favourable opinion; no template shown to be better than another [@lucassen2016, p. 8] |
| Fill in every field | Disputed by those who use them [@montgomery2026] |

What does this allow us to say? That there is a well-supported mechanism for the example that separates readings, and support from opinion for the rest. This lesson recommends the rest because it costs little and the possible loss is large, and not because anybody has proved that it shortens deadlines.

## The record tells one version of the story, and often the wrong one
Even a well-kept card leaves things out. Jorge Aranda and Gina Venolia chose ten recently closed defects at Microsoft and rebuilt each story: first from the data in the system, then from messages and documents, and finally by interviewing those who took part. The record was incomplete in all ten and wrong or misleading in seven [@aranda2009, p. 302].

In the survey they ran next, with 110 responses, the steps to reproduce were missing or wrong in 18% of cases, the cause in 26% and the correction made in 35%. The person marked as the owner was in fact driving the resolution 34% of the time [@aranda2009, p. 303]. Only 7.3% of those invited replied, so read the numbers as an order of magnitude.

What was hardest to recover was the **why**: why a defect was closed with no fix, why the record sat still for weeks. And that, the authors say, came out only in the interviews [@aranda2009, p. 304].

Two consequences. For those who read an old card: it is a testimony, not a recording; if the decision is expensive, find somebody who was there. For those who measure the team by the board: dates, owners and states are among the least reliable fields in the record, and a dashboard made only of them describes the board, not the work.

## The agent does not raise an eyebrow
When the work is done by a programming agent, the silent gap takes on a new weight. A person who reads “fix the total” may frown. The agent receives an instruction and carries it out.

Nicholas Edwards and Sebastian Schuster measured the effect with 500 real open source tasks, in two versions: the original and a summary from which details had been removed. An agent using the Claude Sonnet 4.5 model solved 70.8% with the full text and 54.8% with the summary, when it could not ask. When a second agent was put in charge of noticing what was missing and asking, the result went back to 69.4%, close to the full text [@edwards2026, p. 4].

Read alongside the first part of this lesson, the experiment repeats the debate of 2001: conversation recovers what the card did not bring. The difference is that, with an agent, somebody has to **set up** the conversation. In the study, the one answering was another program, always available and with the answer to hand. The authors warn that real people are less co-operative than that [@edwards2026, p. 5-6].

The original set those tasks came from tells the same story from the other side. In 2024, 93 software developers reviewed 1,699 tasks. In 38.3% the statement was flagged as insufficient, and in 61.1% the tests could fail a correct solution [@openai2024]. These were real reports, from respected projects, written for people who already knew the project. They stood alone for that reader, and ceased to for another.

And what helps an agent? In the study of 3,180 changes, tasks with a high score on every positive criterion were accepted in 77.1% of cases; with a low score on all of them, in 45.9%. What went most with acceptance was a contained size and a text that holds up by itself. A surprise: good reproduction steps went with **less** acceptance, 11.5 points less [@sayagh2025, p. 6-7].

::: limite An association, and in a single agent
A hard defect tends to have detailed steps and also tends to be rejected. Difficulty may explain both. The scores for the criteria were given by a language model, with a manual check of a portion, and the study covers one agent only [@sayagh2025, p. 5-6 and 11]. “Write like this and it will be accepted” is not a conclusion on offer.
:::

The practical rule is one of responsibility. An agent that does not ask turns every gap into a decision taken. Before you hand over the card, ask it to **list the assumptions** it will make, and read the list. It is the outsider test, adapted. And the proof is still checked by somebody who did not write it.

## In Brazil, the well-written scenario that nobody rereads
One popular way of writing the proof is a scenario in everyday language: “given that there are two boxes, when I close the order, then the total is £130”. Tools turn that text into an automated test. Moraes's dissertation heard from 24 practitioners who work this way, many of them in Brazilian teams.

They report gains that speak to this lesson: clarity about what to do, fewer requests garbled on their way from those who ask to those who do, newcomers becoming productive sooner [@moraes2016, p. 72]. They also report what gets in the way: slower development at the start, difficulty in showing the value to the customer and little involvement of the customer in the writing [@moraes2016, p. 62 and 77]. One person was blunt: if nobody is going to look at the scenarios afterwards, do not spend time writing them [@moraes2016, p. 81].

These are the perceptions of people who adopted the practice, and those who gave it up were not heard. The advice is good all the same, and applies to any format. The form “given, when, then” organises the sentence. What gives it meaning is the reader at the other end.

## The card as a leash
A card that stands alone gives freedom to whoever does the work: she knows the destination and chooses the route. The same card can take that freedom away. Three signs show which way the board has gone.

**The card dictates every step.** The writer thinks, the doer obeys. It is the separation between conception and execution that scientific management defended at the start of the twentieth century, in digital form. The team loses the person who would have noticed the mistake in the plan.

**The card becomes a time clock.** Bertram recorded both sides of ownership. Having a name on the card gave accountability, and people valued it. It also gave the boss a place to come and ask [@bertram2009, p. 71-72]. When the number of closed cards becomes a score, people slice the work into tiny cards and stop recording whatever does not count.

**What has no card does not exist.** Helping a colleague, calming a customer, studying. That work tends to fall on the same people, and it vanishes from the dashboard. One line in the team's agreement solves half of it: “not all work needs a card, and nobody is assessed by the count”.

The three signs are this lesson's own reading. We did not look for a measure of how common they are, and so we cite none.

## The most common defects, and the question that catches them
| Defect | What it looks like | The question that reveals it |
|---|---|---|
| A title that fits everything | “Improvements to the basket” | If I swapped this title for another on the board, would anyone notice? |
| A solution in place of the problem | “Create a recalculate button” | What happens to the customer if there is no button? |
| Two cards in one | “Fix delivery **and** revise the wording” | Could we deliver only the first half? |
| A proof that already passes | “One box comes to £75” | What does this proof show today? |
| A proof with no owner | “Validate with the department” | Who, by when, and what will that person look at? |
| An attachment that vanishes | “See yesterday's message in the group” | Could an outsider open this a year from now? |
| An invented cause | “User error” | Which observation supports this cause? |
| Urgency with no reason | “Urgent!!!” | What gets worse, and for whom, if it waits until Monday? |

The last row but one deserves to be remembered. It is the shortest in the table and the one that cost most, in the case that opened this part.

## When not to write a card like this
- **The change costs less than the text.** A wrong accent: correct it and record it in one sentence.
- **The two people are solving it together right now.** Write afterwards, in three lines, what was decided.
- **The system is down.** First the service comes back. The record of an emergency has another format, in [aula:itil].
- **Nobody understands the problem yet.** A complete card would give a false look of clarity. Open an investigation with a question and a time limit.
- **The reader is you, today.** A one-word reminder will do. Rewrite it if it moves to someone else or to next week.

The criterion behind the list is the model's: a small chance of being missed, a cheap repair or a reader who already knows. When all three fail at once, write with care.

# agora
## For Monday: a whole card, with the reason for each line
This is the delivery card after everything the lesson has discussed. It is fictional and fits on one screen. The right-hand column does not go on the board: it explains why the line exists.

| Line on the card | Why it is here |
|---|---|
| **Charge delivery once per order** | The title states the change |
| **Today:** an order with 2 boxes pays for 2 deliveries. The total looks higher than the one advertised, and 9 customers wrote to customer service last week. | A fact, who feels it, a consequence |
| **Afterwards:** one delivery charge per order, for any number of boxes and addresses. | The destination, without the route |
| **Stays the same:** 1 box comes to £75. | Protects what already works |
| **Out of scope:** delivery abroad. | Avoids work nobody asked for |
| **Proof 1:** 2 boxes, two addresses: £130. Today it gives £150. | Fails today; rules out “one charge per address” |
| **Proof 2:** 3 boxes, one address: £185. Today it gives £225. | Fails today; rules out “one charge taken off” |
| **Constraint:** the delivery price comes from the carrier. | A real limit, with its source |
| **Nilo's hunch:** the total seems to be added up in two places. | A lead marked as a lead |
| **Who answers questions:** Dalva, until Wednesday; then Jussara. | The conversation is still possible |
| **Read without help by:** Téo, Monday. He asked about two addresses; it became proof 1. | The test, and what it yielded |

That is eleven lines, and hardly any card needs all eleven. The four that rarely come out are: today, afterwards, a proof that fails today and who answers questions. The others go in when their absence would be silent.

## Twelve minutes, from draft to “ready to start”
1. **Minutes 1 to 3, on your own.** Write today, afterwards and one proof. No template, in your own sentences.
2. **Minute 4, on your own.** Try the proof on the system as it is now. Does it fail? If it passes, stop: the problem is a different one.
3. **Minutes 5 to 9, with somebody from outside the conversation.** The person reads in silence and answers three questions aloud. You neither fill in nor correct. You take notes.
4. **Minutes 10 to 12, on your own.** Rewrite only where the answer came out different from yours.

The three questions:

- “What changes, and for whom?”
- “Which example would you test first, and what answer do you expect?”
- “What would you do if you found out that *(make up something unexpected)*?”

The third comes from the study of the battalions. The orders looked clear until the unexpected arrived. An invented surprise takes a minute and shows whether the person understood the reason or memorised the instruction.

The question that does **not** work is “is it clear?”. Almost everybody says yes, out of kindness or because they believe they have understood.

## For the team: a half-page agreement
| Agreement | Sample text |
|---|---|
| To get onto the board | One sentence saying what happened. Nothing else is required |
| To start | Today, afterwards, one proof that fails now, and an outside reader |
| Who completes it | Whoever is about to start, together with whoever reported it |
| When a question comes up midway | Asked on the card, with a deadline and with what we will do if nobody answers |
| When the request changes | We change the top of the card and note who decided |
| To close | The proof was checked by somebody who did not do the work; the card says what was left out |
| Closure codes | “We did not find the cause” exists. Whoever reported it can reopen it |
| Forbidden use | Counting cards to compare people |

The line in the middle, “what we will do if nobody answers”, turns waiting into a decision. “With no answer by 12 noon on Wednesday, we go ahead with one charge per order, to any address.” Anyone who disagrees has a reason to reply.

## Four objections that will come up, and what to answer
**“Agile is conversation, not documents.”** Agreed, and Jeffries asks for the confirmation in writing all the same. The card does not replace the conversation: it keeps what the conversation decided. Ask who will remember the decision in six months.

**“We have no time for this.”** Three minutes yield most of the gain, in this lesson's model. Propose a trial: two weeks, with only “today, afterwards and proof”, noting rework caused by misunderstanding before and after.

**“Let's make everything compulsory, then.”** Show the result from the open source projects: fewer reports, and no way of telling which ones disappeared. Suggest compulsory to start, and free to get in.

**“Artificial intelligence writes the card for us.”** It writes well what is already known. What is missing from the card tends to be in Dalva's head. Use the machine to point out gaps and list assumptions, and people to answer them. A fluent text about a fact that nobody has checked is the silent gap in its best clothes.

## Exercises
::: exercicio 1. Basic: fact, constraint, lead or hunch?
Classify each sentence from a card at the local library. (a) “People who return books late find the fine unfair.” (b) “On Tuesday, 4 of the 11 people at the desk disputed the fine.” (c) “The maximum fine is set by a municipal law.” (d) “I saw on the returns screen that the sum uses the date of the stamp.” (e) “It must be the bank holiday getting in the way.”
:::
::: solucao
(a) A **hunch** that looks like a fact: it generalises, without saying who saw it. (b) A **fact**: who, when, how many. (c) A **constraint**, and it lacks the number of the law, so that somebody can check. (d) A **lead**: an observation about the system, with the person who saw it; it is not the cause yet. (e) A **hunch**, and the words “it must be” already give notice. It is welcome, as long as it stays marked.
:::

::: exercicio 2. Basic: repair it without inventing
“As a reader, I want a better search, so that I can find books better.” Rewrite whatever is possible and write down the questions that need an answer. You may not invent facts.
:::
::: solucao
Almost nothing can be rewritten, and noticing that is the exercise. The honest text is: “We suspect that the search does not help people looking for books. We do not know in which case.” The questions: who complained, and what did they type? What appeared, and what did they expect? How often? What did they do next: give up, ask at the desk?

The right card for now is an investigation: “watch five searches at the desk by Thursday and note what was typed and what was missing”. Anyone who wrote “the search cannot find names with accents” invented a plausible fact, the most expensive kind of error in this lesson.
:::

::: exercicio 3. Intermediate: is the proof worth writing?
Writing the proof costs 4 minutes. A question costs 30 minutes, and doing the work again costs 180. (a) The proof will be missed in 20% of cases. How much silent gap does it take for writing to pay? (b) And if it is missed in 10%? (c) What changes if three new people read the card over the year?
:::
::: solucao
(a) Even with $s=0$, the cost of leaving it blank is $0.2 \times 30 = 6$ minutes, more than 4. Writing always pays. The formula for $s^{*}$ would give a negative number, $(20-30)/150$, and the theorem gives warning: it only holds when $w > qA$.

(b) Now $qA = 3 < 4$, and there is a threshold: $s^{*} = (4/0.1 - 30)/(180-30) = 10/150 \approx 6.7\%$. If more than one gap in fifteen goes by unnoticed, write.

(c) The text is paid for once, and every new reading brings its own chance of a gap. With three independent readings, the expected cost of leaving it blank triples: in (b), with $s=0$, it goes to 9 minutes, and writing pays with no silent gap at all.
:::

::: exercicio 4. Intermediate: how many examples pin down the fine?
The library wants: “£2 for each day late, counted only after three days of grace”. Four possible readings, for $d$ days late: **P** (intended), $2(d-3)$ when $d>3$; **T**, past three days it charges for all of them: $2d$; **M**, the same as P with a cap of £20; **I**, the grace period ends on the third day, which is already charged: $2(d-2)$ when $d>2$. You may use $d=3$, $d=5$ and $d=15$. What is the smallest set that pins down P? Is it what you would put on the card?
:::
::: solucao
| $d$ | P | T | M | I |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 2 |
| 5 | 4 | 10 | 4 | 6 |
| 15 | 24 | 30 | 20 | 26 |

One example is enough: with $d=15$, all four answers are different, and only P gives 24. In the delivery case two were needed. The number depends on the readings, and not on the size of the rule.

On the card, I would put **two**: 15 days come to £24, and 3 days come to £0. The first pins down P **among these four**. The second sits on the boundary of the grace period, where a fifth reading, one I did not list, is most likely to appear. The theorem guarantees the result for the $H$ you wrote down. The boundary example is insurance against the $H$ you did not imagine.
:::

::: exercicio 5. Advanced: what taking turns changes
In a team of five, cards are drawn by lot: the writer has one chance in five of doing her own card. Use the benefit model $2a\sqrt{x}$ with $a^2 = 12$ minutes and suppose that $\beta$ is that chance. (a) How long does she spend, and what fraction of the gain does the team receive? (b) What happens if the writer always sits in on the first half hour of the work, and that doubles $\beta$? (c) Criticise the assumption about $\beta$.
:::
::: solucao
(a) $\beta = 0.2$. The time is $0.04 \times 12 = 0.48$ of a minute, about 29 seconds. The fraction is $2(0.2) - 0.04 = 0.36$. The team receives 36% of what is possible.

(b) $\beta = 0.4$: a time of $0.16 \times 12 = 1.92$ minutes, four times as much, and a fraction of $0.8 - 0.16 = 0.64$. Doubling the share the person feels almost doubles the team's gain.

(c) People are not that indifferent: there is care for colleagues, reputation and habit, and all of these raise $\beta$. It can also go down, if the writer is held to a number of cards. The model is for comparing arrangements, and not for predicting seconds. The honest use is the direction: bringing the writer closer to the doer improves the text with no new rule at all.
:::

::: exercicio 6. Advanced: read the result as a reviewer would
A team read that, after adopting templates, open source projects began to take longer to close reports. The team's conclusion: “templates slow the work down; let's delete ours”. List three alternative explanations, say what data would tell each one apart, and explain why the team's case may be different.
:::
::: solucao
**A different mix.** Invalid reports, which close fast, stopped arriving. Data: compare the time among valid reports only, before and after. It is the authors' hypothesis [@li2022, p. 9].

**Load.** The project adopted the template **because** it was overloaded, and the overload continued. Data: the number of open items, which the study partly controls for, and similar projects that adopted nothing in the same period.

**Selective giving up.** People reporting small problems gave up, and the hard ones were left. Data: the size of the fixes before and after, and a survey of people who opened a report and did not send it.

The study's design compares the trend before and after adoption in each project. It detects the change, and does not prove the cause. The team's case differs on points that matter: those who report are colleagues, are obliged to report and can be called over for a chat. A good decision would be to cut the template in half and measure round trips per card, and not the total time.
:::

::: exercicio 7. Qualifying: the clinic that wants a shorter queue
**The case, fictional.** The Jardim Aurora health centre uses a booking system built by the city council. This card reaches the team, marked urgent:

“Reduce missed appointments. Problem: 31% of the people booked do not come. Result: missed appointments below 15%. Proof: the dashboard shows less than 15% for a month. To do: send a message the day before and block for 60 days anyone who misses twice.”

The facts the team gathered in two days:

- the dashboard counts as missed anyone who arrived late and was fitted in; reception estimates that this is a third of the missed appointments;
- out of 40 people who missed theirs, a community health worker managed to speak to 22: 9 did not know about the appointment, 7 could not leave work, 4 had no way of getting there, 2 felt better;
- a neighbourhood without a stable mobile signal has 18% of the bookings and 29% of the missed appointments;
- the health department wants the number and has already announced the target;
- a doctor defends the block: “the lost slot belongs to somebody who needed it”;
- the system's supplier can deliver the message in a week and the block in two days.

Rewrite the request as one or more cards and write an opinion of up to one page for whoever signed it. Treat the doctor's argument fairly.
:::
::: solucao
**What a good opinion notices.** The original card looks complete. It has a problem, a result and a proof with a number. It fails in three places that this lesson has taught you to look at.

**The problem mixes two things.** “31%” comes from a field that calls lateness a missed appointment. If reception's estimate is right, the true figure is close to 21%. It is only an estimate, and it needs checking before it becomes the basis for a decision.

**The proof passes without the problem going away.** You can get below 15% by changing the count, or by blocking those who miss: a blocked person does not show up on the dashboard, because she cannot book. The number improves, and she goes without an appointment. The proof is too wide in one direction and blind in the other.

**The block is a solution dressed as a request.** Of the 22 people heard, 20 gave reasons that a block does not solve: they did not know, could not leave work, had no transport. The sample has a flaw that must be stated: the 18 who did not answer may be the very ones who are hardest to reach.

**Defensible cards:**

1. *Count missed and late separately.* Today: someone who arrives late and is seen appears as missed. Afterwards: two counts. Proof: the person who arrived at 9.20 for 9.00 and was seen appears under “late”, and not under “missed”. Stays the same: the total number of bookings.
2. *Give notice the day before, by a route that arrives.* Today: 9 of 22 did not know about the appointment. Afterwards: every person booked receives notice, by message or, where the signal fails, through the community health worker. Proof: on a list of 30 people booked, all 30 have a notice on record, including those in the neighbourhood with no signal. The effect on missed appointments is followed separately, for eight weeks.
3. *Investigate opening hours.* Question: how many appointments could be in the evening or on Saturday? Time limit: two weeks. Deliverable: one page, with the staffing cost.

**On the block.** The doctor is right on the central point: the lost slot is missed by somebody. There are answers that protect the slot without punishing, such as a standby list and cancellation by message. The block falls hardest on those whose work is inflexible and those who live where the signal fails, and it may infringe rights of access to healthcare. That is a question for management and for the legal team, and not for a system card.

**Another defensible answer** accepts a mild block, on online booking only, keeping the desk open, for a short period and with a review. It has to show how it avoids punishing people who were never told, and it can only begin after card 2.

**A weak answer.** Carrying out the request as it came because “the department said so”, or refusing all of it without offering anything to do on Monday.

**Marking criteria, 10 points.** Notices that the dashboard mixes lateness with missed appointments and treats the proportion as an estimate (2). Shows that the proof passes with the problem intact (2). Separates work delivered from the effect hoped for (1). Writes at least one proof that fails today and that another person can check (2). Recognises who was not heard: the 18 people (1). Meets the doctor's argument with a concrete alternative (1). Says what is not for the team to decide (1). Lose 2 points for inventing a fact that the case does not contain.
:::

## A research project that fits into one semester
**Question.** Does adding a second example, chosen to separate readings, reduce wrong execution more than adding the same amount of time in text?

**Method.** Prepare twelve short cards about a test system, each with three plausible readings discovered beforehand, in a pilot with other people. Three versions of each: text alone; text plus a paragraph; text plus an example that separates. Sixty participants, each with four cards of each type, in random order. The task is to say what the system should answer in five new cases.

**Measure.** Accuracy on the new cases, time, the number of questions the person would like to ask and how confident she is. High confidence combined with a mistake is the silent gap, measured directly.

**Analysis.** A model that treats the person and the card as sources of variation, with the plan published before collection. Ricca's results, with 15 people, help you plan the size, with caution: effects from small studies tend to shrink when repeated.

**Threats.** The readings come from a pilot, and the example may work only for those: include cases in which no version helps. Students are nobody's team: if possible, repeat it with ten practitioners. Participants may learn the trick by the third card: compare the first half with the second. Check with your institution whether the study has to go through the ethics committee.

# lembrar
## What is firm and what is shaky
| Statement | Strength | Where it comes from |
|---|---|---|
| People who report know what helps and still do not provide it | A survey of 345 experienced people from three projects | [@zimmermann2010] |
| Questions inside reports often go unanswered | A count over 600 reports from two projects | [@breu2010] |
| Examples help people understand an ambiguous request | An experiment with 15 students | [@ricca2007] |
| An example only helps if it separates readings | Proved, for known readings | [@goldman1995] and this lesson's own sum |
| Forms reduce comments and also reduce reports | A before-and-after association, in open source projects | [@li2022] |
| The record leaves things out, and the why is the hardest to recover | Ten cases and 110 responses in one company | [@aranda2009] |
| Better text shortens the deadline | Weak and contradictory | [@zimmermann2010; @frattini2024] |
| An outsider is worth more than two insiders | A model with invented numbers | This lesson's own sum |

The last row but one is the one that most deserves to be repeated aloud. Anyone who defends the well-written card by promising speed will lose the argument at the first measurement. The promise that holds is a different one: fewer people working with conviction in the wrong direction.

## What is in dispute today
::: debate Should the card be incomplete or complete?
**Incomplete on purpose.** Detailed text kills the conversation, closes decisions early and ages. The card is a reminder [@jeffries2001].

**Complete for whoever does the work.** The conversation does not reach those who are far away, those who join later or an agent. The people who do the work ask for more technical information, not less [@medeiros2017, p. 95].

**Where each one is right.** With five people in the same room and instant repair, the reminder is sufficient. With distance, time or a machine in between, it fails. The criterion is the price of the repair. The mistake is to decide by taste, or by the name of the method.
:::

::: debate Should an agent ask or assume?
**Ask.** Edwards and Schuster's experiment shows that asking recovers almost all the performance lost to a vague request [@edwards2026].

**Assume and show.** Every question interrupts somebody. If doing it again is cheap, a first version with its assumptions written down may teach more than a list of questions.

**What decides it** is, once more, the cost of doing it again and the chance that nobody notices. With a fast agent, doing it again has become cheap. **Checking** has not, and that is where the silent assumption hides.
:::

## Three open problems, and how to investigate them
::: aberto Which quality criteria for text change anything?
**Why it is open:** only 11 of 57 studies proposing criteria bring empirical evidence of the impact [@frattini2024, p. 2].
**Method:** small, repeated experiments, one criterion at a time, with the causal model declared beforehand.
**Data:** wrong decisions by the readers, and not the score the text receives.
**Threat:** student participants, toy tasks.
**What would change the conclusion:** if only examples hold up, most guides to writing requirements can shrink to half a page.
:::

::: aberto Who stops reporting when the form grows?
**Why it is open:** the study of templates sees the fall in reports and can only speculate about the cause [@li2022, p. 8].
**Method:** randomly assign, within one system, a short or a long form to each visit.
**Data:** abandonment by field, the value of the reports received and, with permission, a conversation with those who gave up.
**Threat:** people who give up are, by definition, hard to find.
**What would change the conclusion:** if the lost reports are all noise, the long form is acquitted.
:::

::: aberto What keeps a card useful to a reader in another year?
**Why it is open:** Aranda and Venolia showed what is missing from the record of recent defects, in one company, and ask for the study to be repeated elsewhere [@aranda2009, p. 307]. We did not find, in this search, a study that followed old cards with new readers.
**Method:** give two-year-old cards to people who have recently joined and ask for decisions that the team has already taken.
**Data:** whether the decision was right and which part of the card was used.
**Threat:** the only cards that survive belong to systems that survived.
**What would change the conclusion:** if the why does not help the late reader, the advice to write it down loses its main argument.
:::

## What would make this lesson change its mind
- A larger experiment in which examples did not help people understand ambiguous requests.
- A measurement in professional teams showing that an outside reader finds no gaps that insiders miss.
- Evidence that the habit of asking early, with no text, gives the same result in distant teams.
- Agents that notice their own assumptions as well as an attentive colleague does. On that day, part of the work of writing becomes the work of answering.

## To keep
Three sentences fit on the edge of your screen.

1. If this is missing, will anyone notice before spending the day?
2. Which example separates what I meant from what she might understand?
3. Has somebody who missed the conversation read it, and what did they ask?

The third is the most work and teaches the most. The card gets a little better. The writer gets better still.
