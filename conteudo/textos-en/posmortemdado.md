# ideia
## A system that is down stops; wrong data goes on working
When the co-operative's website goes down, everyone notices, because the screen does not open. When litres go in as kilos, the screen opens. The board refreshes on time, the forecast runs, the feed order goes out. **Nothing stopped, and that is the problem.**

The review after an incident in general, without hunting for culprits, already has its lessons: [aula:posmortem] runs the analysis and [aula:aposincidente] tells what happened to people who were not there. This lesson is about what changes when the failure is a number. There are four differences, and each one displaces a habit of the ordinary review.

| | Service down | Wrong number |
|---|---|---|
| Who raises the alarm | The failure itself | Someone who finds it odd, sometimes months later |
| When it ends | When the service returns | When the last decision made with it has been revised |
| Who was affected | Whoever tried to use it at that time | Whoever used it, copied it or received it from someone who copied it |
| What gets fixed | The service | The value, the process **and** what was done with the value |

The second row costs most. For Breno's table, the incident ends on Friday at ten in the morning, with the kilos corrected. For Ivone, it ends when the second feed delivery has been adjusted. For the animals, when the feed arrives.

::: definicao Data incident, in this lesson
A value that was published as reliable, was not, and **could be used** in the meantime. It closes when three debts are paid: to those who decided, to the record and to the process.
:::

The definition is the lesson's own. The words "could be used" are there on purpose. An error caught before it goes out is a near miss: it deserves a line in the notebook and praise for whoever checked.

## Three debts, with three creditors
**To those who decided.** Ivone bought too little. She needs to know in time to do something, and in words that serve her work.

**To the record.** Someone, in June, will compare March with February. The wrong value, the right value and the time of the change need to be kept, or that person will discover a fall that never happened.

**To the process.** The field was called "volume", with no unit. As long as it is called that, the mistake will return with another person at the keyboard.

The three are often paid in reverse order of importance to whoever suffered. The value is changed first, because that is what Breno knows how to do. The process comes next, because a meeting is booked. Those who decided come last, or never hear.

```svg alt="A timeline with five moments: went in, noticed, warned, corrected, revised the decision. One bracket covers up to corrected, named the end for the table; another covers everything, named the end for the user" legenda="Compare the length of the two brackets. Most reviews measure the top one. The last dot appears only if someone asks the people who used the number."
<svg viewBox="0 0 400 204" font-family="system-ui"><rect width="400" height="204" fill="#0f1419"/><path d="M36 104H280" stroke="#6aaeff" stroke-width="4"/><path d="M280 104H358" stroke="#facc15" stroke-width="4" stroke-dasharray="7 5"/><circle cx="36" cy="104" r="9" fill="#0f1419" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="120" cy="104" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3.5"/><circle cx="200" cy="104" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3.5"/><circle cx="280" cy="104" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3.5"/><circle cx="358" cy="104" r="9" fill="#0f1419" stroke="#facc15" stroke-width="3.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M36 104H358"/></circle><text x="30" y="84" font-size="15" text-anchor="start" fill="#fb8b8b">went in</text><text x="120" y="138" font-size="15" text-anchor="middle" fill="#e6edf3">noticed</text><text x="200" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">warned</text><text x="280" y="138" font-size="15" text-anchor="middle" fill="#e6edf3">corrected</text><text x="392" y="70" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">revised</text><text x="392" y="88" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">the decision</text><path d="M36 40V30H280V40" fill="none" stroke="#6aaeff" stroke-width="2"/><text x="158" y="22" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">the end for the table</text><path d="M36 156V168H358V156" fill="none" stroke="#facc15" stroke-width="2"/><text x="197" y="190" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the end for the user</text></svg>
```

## Five ways for data to be wrong, and who tends to notice each
"The number is wrong" covers defects that behave in different ways. It is worth naming them in the first half hour, because the kind tells you who was affected and which check to look for. The real cases in the table are told in the part "Break it on purpose".

| Defect | How it appears | Real case | Who tends to notice |
|---|---|---|---|
| Wrong **value** | Everything in place, with the wrong unit or sum | The Mars probe | Whoever compares it with another measure |
| **Absence** | Rows that did not get in; the total looks a little low | The Brazilian Central Bank's currency flow | Whoever counts what should have arrived |
| **Time** | The right value, from another date | Equifax credit scores | Whoever knows a particular case |
| **Population** | The right sum, over the wrong group | The IBGE survey | Whoever knows the subject and finds the result odd |
| **Learning** | The table has been corrected, and the model has not | Unity's advertising | Whoever measures the result, weeks later |

The second is the most treacherous. An absurd value attracts attention. A missing row does not, because there is nothing to look at. If your list of checks examines only what arrived, it is blind to every case in which the problem was what did **not** arrive.

## Telling those who received it is already the law, in one case
The idea of following a number to whoever received it is not a courtesy invented by people who like process. When the data is about a person, Brazil's data protection law, the LGPD, turns it into an obligation.

The law guarantees people accurate and up-to-date data, as the use requires [@lgpd, art. 6, V]. It gives them the right to ask for correction of what is incomplete, inaccurate or old [@lgpd, art. 18, III]. And then comes the paragraph that matters here: whoever corrected the data **must immediately inform those with whom it was shared**, so that they repeat the correction, unless this is demonstrably impossible or requires disproportionate effort [@lgpd, art. 18, § 6].

Notice the engineering hidden in the sentence. Only someone who knows with whom they shared can comply with it. The co-operative's sheet of links stops being a nicety and becomes a condition for obeying the law. How far it reaches in a specific case is a matter for legal advisers and for the data protection officer.

Official statistics reached the same place through trust, and not through an individual right. The British code asks for users to be told promptly about errors, and for the correction to explain its **scale, nature, cause and impact** [@ons2025carta]. Those four words fit on a card. The part "Line by line" uses them to write the warning.

## Food solved the same difficulty with a one-step rule
The bakery analogy has a law behind it. In Brazil, Resolution 655 of Anvisa, the health regulator, dates from 2022 and deals with food recalls. It is worth reading with the daily volume in mind, because three of its ideas serve almost without translation.

**Everyone knows their neighbour.** No company needs to know the whole path. Each keeps a record of who supplied it and whom it supplied, with contact, batch and date [@rdc655, art. 6 and 7]. By going from neighbour to neighbour, you reach the end. For data: each table knows whom it reads and who reads it. The complete drawing is put together on the day, from pieces that somebody maintains.

**The plan and the message exist beforehand.** Every company must have a recall plan, with the people responsible and with the **template of the warning message** already written [@rdc655, art. 4]. Nobody writes well with the telephone ringing.

**First you hold, then you investigate.** A recall means immediately suspending sales of the batch, in every company along the chain [@rdc655, art. 10]. The banner on the board is that: it stops the use while the cause is sought.

The rule also brings a limit that helps you think. It deals in **batches**. When a batch is bad, the batch is withdrawn, and not the whole brand. Data without batches, where nobody knows which rows came from which load, forces you to distrust everything.

## The neighbours
| Question | Where it is |
|---|---|
| Two numbers disagree, and neither is wrong? | [aula:conflitonumero] |
| Does the data arrive on time and whole? | [aula:metricadado] |
| What do you write in the first hour? | [aula:primeirahora] |
| Has the known cause become a record with an owner? | [aula:itil] |
| How do you design a process where the mistake does not fit? | [aula:poka] |
| Why did Breno almost fix it quietly? | [aula:mamensageiro] |
| Did personal data leak? | [aula:lgpdregistro] |

Four jobs stay here: finding who used it, warning them in a way that changes what they do, keeping both values, and asking what let the number look right.

# imagine
## The delivered bread teaches almost everything, except what happened to those who ate it
**Where it works.** Baking another batch does not reach the school. The bakery needs a list of deliveries, and the list has to exist **before** the bad day. The third part, the two identical jars, is right as well: whoever swapped the salt was misled by the shelf.

**Where it misleads.** Bread comes to an end. The school served it, and that was that. A number is copied without being used up. The school can send it to ten others that have never heard of the bakery. And the taste of sugar gives a warning at the first bite. A litre in place of a kilo tastes the same.

**What it hides.** The story ends with the phone call. It leaves out what the cook does with the news. She can throw the bread away, if she has not served it. If she has, "the bread was wrong" only leaves her worried. The question the baker should ask is another: "what have you already done with it, and how can I help?".

# preveja
## We predict that the correction reaches whoever used the error
"We have already corrected it at the source" sounds like the end of the matter. There is one place where, for decades, it has been possible to measure what happens to a result after it is declared wrong: retracted scientific papers. A retraction is public, permanent and made to be seen.

Tzu-Kun Hsiao and Jodi Schneider analysed 7,813 retracted biomedical papers and what was written when citing them. In 13,252 citations made **after** the retraction, only 722, or 5.4%, mentioned that the paper had been withdrawn. The way of citing hardly changed [@hsiao2021]. One case followed for eleven years shows the detail: 96% of the later citations said nothing about the retraction, and the authors found 23 possible passages of the error to a **second generation** of papers, which cited those that cited it [@schneider2020].

It is the feed purchase in other clothes. Whoever stands at the second step has no way of suspecting, because they never saw the first.

## We predict that a direct warning settles it
Perhaps each person needed to be told. Alison Avenell and colleagues tested this with random assignment. Twenty-seven clinical trials had been retracted. Eighty-eight reviews and treatment guidelines used them as evidence, and in half of these the conclusion would probably change without them. The group wrote to the authors of 86, with up to three messages, varying who received them [@avenell2022].

| One year later | Result |
|---|---|
| Replied | 44 of 86, or 51% |
| Writing to three authors, and not one | More replies: 62% against 40% |
| Published some correction | 9 |
| Did the size of the likely damage influence the reply or the action? | No |

The percentages in the second row come from the abstract the same group presented at a congress [@avenell2022congresso]. The last row is the harshest. One would expect those with more to correct to move more. That is not what happened. The authors conclude that an alert by message is inadequate, and ask for the affected work to be **marked**, in view of anyone who opens it, until somebody resolves it [@avenell2022].

::: limite What a scientific journal does not share with a co-operative
Correcting a paper means reopening an old piece of work and admitting the problem in public, with no boss asking for it. In a company, the decision is recent and the person answers the telephone. The figure of 9 in 86 does not carry over. The lesson we take, and it is an inference of our own, has two parts: a reply is not an action, and the warning has to live **in the data**, as well as going out by message.
:::

## We predict that admitting it destroys trust
Breno wanted to fix it quietly. His fear has studies on both sides.

**In favour of admitting.** Marlene Altenmüller and colleagues showed lay people a researcher talking about an old finding of his. When he recognised weaknesses and promised to change his method, trust did not fall. The version that lost trust was the one that **doubted nothing**, compared with a group that heard nothing on the subject [@altenmuller2021]. And promising a concrete change helped.

**Against the illusion that it costs nothing.** In 2020, Sarah Kreps and Douglas Kriner told some of their participants that a forecast of Covid deaths had **doubled** compared with the previous month's. Support for science in general fell by about a tenth of a standard deviation. Giving a wide range from the start also had a cost, and a slightly larger one [@kreps2020].

**A case in which hiding worked, in the short term.** Rebecca Files, Edward Swanson and Senyo Tse compared companies that had to restate their accounts. Those that put the news in the headline of the press release lost 8.3% of their value in three days. Those that left it at the end, near the notes, 1.5%. And they were sued less [@files2009].

The three results live together. Correcting has a small and immediate price. Hiding can save that price for a few days. The study of accounts does not measure what happens when somebody finds out, and the co-operative's case has an aggravating factor: Ivone works along the corridor and is about to receive less feed than she needs.

## We predict that a small error costs little
A tenfold error in the milk would be seen before breakfast. The 3% one lived a little over three days. The size of an error acts twice: it raises the damage per day and it raises the chance that somebody notices.

::: teorema A small error does not cost less than a floor
Suppose an error of size $x$ causes damage $x$ per day and that, each day, somebody notices it with probability $1 - e^{-x/a}$, where $a$ measures how hard people are to startle. The average total damage is $\dfrac{x}{1 - e^{-x/a}}$, and it is always greater than $a$, however small $x$ may be.
:::

::: demonstracao
The average number of days until somebody notices is the inverse of the daily probability. Multiplied by the damage per day, it gives the formula. For every $u > 0$, $1 - e^{-u} < u$. With $u = x/a$, the denominator is less than $x/a$, and the fraction is greater than $x \div (x/a) = a$.
:::

When $x$ shrinks, the total damage does not go to zero. It approaches $a$, because the tiny error lives a long time. The model is plain on purpose, and the shape of the startle curve is our assumption. The direction finds support in the cases below: the error that survived fifteen months touched 2% of the total. **The question "why did nobody see it?" often has the answer "because it was small", and not "because they were careless".**

## We predict that the right number erases the wrong one
Whoever planned the week with 9,800 kilos still has 9,800 in mind. Nathan Walter and Riva Tukachinsky gathered 32 studies, with 6,527 people, on false information that was corrected. On average, a remnant of the influence stays, and it is small. Correction works better when it comes **from whoever gave the wrong information**, when it is coherent and when it comes soon. It works worse if the error was repeated many times [@walter2019].

Three instructions follow. Breno signs the warning, and not "the data team". The warning explains why the old value looked plausible, so that the new story closes. And every day the board stays up is one more repetition.

# rodar
## Who was affected is a question about paths
The sheet of links from the first pass is a drawing of points and arrows. An arrow from $A$ to $B$ means "$B$ uses $A$". Looking for who needs a warning means walking along the arrows until there is nowhere left to go.

::: teorema Whoever is off the paths is safe, provided the drawing is complete
Suppose each output is calculated only from the inputs drawn. If there is no path from the wrong table to an output $S$, then $S$ has the same value it would have without the error.
:::

::: demonstracao
Order the outputs so that each comes after its inputs; this is possible because the drawing has no cycles. Consider those not reached by the error, in that order. The first has no input that was reached, because if it had, there would be a path to it. Its inputs are therefore equal in both worlds, with and without the error, and so is the result. Suppose this holds for all the earlier ones. The inputs of the next unreached output are unreached too, hence equal in both worlds, and it comes out equal.
:::

That is what allows payroll to be left in peace. And the theorem warns where the danger lies: **provided the drawing is complete**. The program shows what changes when you add to the sheet what people tell you on the telephone.

```python rodar
def who_was_affected(source, links):
    seen, queue = set(), [source]
    while queue:
        point = queue.pop(0)
        for target in links.get(point, []):
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return sorted(seen)


sheet = {
    "daily volume": ["route board", "forecast"],
    "forecast": ["feed purchase"],
}
told = {
    "route board": ["Zuleide's spreadsheet"],
    "Zuleide's spreadsheet": ["haulier's bill"],
    "daily volume": ["message to the board members"],
}
every = {p: sheet.get(p, []) + told.get(p, []) for p in {**sheet, **told}}

official = who_was_affected("daily volume", sheet)
complete = who_was_affected("daily volume", every)
print("from the sheet:", len(official))
print("after asking people:", len(complete))
for name in complete:
    if name not in official:
        print("  missing:", name)
```

Half of those affected were not on the sheet. One of them, the haulier's bill, leaves the co-operative: it is money paid to another company, calculated by a spreadsheet that copied the board. The names are invented. The pattern should look familiar.

```svg alt="A network of six uses starting from the daily volume. Solid arrows lead to the board, the forecast and the feed purchase. Dashed arrows lead to the spreadsheet, the haulier's bill and the message to the board members" legenda="Solid arrows are on the sheet. Dashed ones appear only when somebody asks to whom the number was passed. Half the network is dashed."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="130" y="12" width="140" height="38" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200.0" y="37" font-size="15" text-anchor="middle" fill="#e6edf3">daily volume</text><path d="M160 50V70H76V84" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M76 94l-6 -10h12z" fill="#6aaeff"/><path d="M200 50V84" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M200 94l-6 -10h12z" fill="#6aaeff"/><path d="M240 50V70H326V84" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M326 94l-6 -10h12z" fill="#facc15"/><rect x="10" y="94" width="132" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="76.0" y="119" font-size="15" text-anchor="middle" fill="#e6edf3">route board</text><rect x="152" y="94" width="96" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200.0" y="119" font-size="15" text-anchor="middle" fill="#e6edf3">forecast</text><rect x="260" y="94" width="132" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="326.0" y="119" font-size="15" text-anchor="middle" fill="#e6edf3">members</text><path d="M76 132V156" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M76 166l-6 -10h12z" fill="#facc15"/><path d="M200 132V156" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M200 166l-6 -10h12z" fill="#6aaeff"/><rect x="16" y="166" width="120" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="76.0" y="191" font-size="15" text-anchor="middle" fill="#e6edf3">spreadsheet</text><rect x="146" y="166" width="136" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="214.0" y="191" font-size="15" text-anchor="middle" fill="#e6edf3">feed purchase</text><path d="M76 204V228" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M76 238l-6 -10h12z" fill="#facc15"/><rect x="10" y="238" width="132" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="76.0" y="263" font-size="15" text-anchor="middle" fill="#e6edf3">haulier</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M160 50V70H76V238"/></circle><path d="M176 250H216" stroke="#6aaeff" stroke-width="3"/><text x="226" y="255" font-size="15" text-anchor="start" fill="#6aaeff">on the sheet</text><path d="M176 274H216" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="226" y="279" font-size="15" text-anchor="start" fill="#facc15">only by asking</text></svg>
```

## Being on the path does not mean having decided wrongly
The theorem gives one direction only. Whoever is off the paths is safe. Whoever is on them **may** have been affected. The co-operative's error is of a well-behaved kind: every value came out divided by 1.03. That lets you say, before picking up the telephone, which decisions are still good.

::: teorema An error that multiplies everything by the same number preserves order and shares
Let $x_1, \dots, x_n$ be the correct values, positive, and $c\,x_1, \dots, c\,x_n$ the published ones, with $c > 0$. Then the order from largest to smallest is the same, and so is each one's share of the total. A comparison with a fixed limit $T$ can change sides only if the correct value lies between $T$ and $T/c$.
:::

::: demonstracao
If $x_i > x_j$, then $c x_i > c x_j$, because $c$ is positive: the order stays. Each one's share is $c x_i / \sum_k c x_k = x_i / \sum_k x_k$: the $c$ cancels. As for the limit, in the case $c < 1$ the conclusion changes when $x_i > T$ and $c x_i \le T$, that is, when $T < x_i \le T/c$. For $c > 1$, the interval turns round: $T/c < x_i \le T$. Outside it, both sides agree.
:::

Now the list of calls has priorities. The numbers are invented.

| Who used it, and for what | What the error did | Need to act? |
|---|---|---|
| Zuleide: which farm to visit first | Nothing, the order is the same | No; tell her in writing |
| Board members: what share of the total each route represents | Nothing, the shares are the same | No; correct the message |
| Routes: does it fit in the 10,000 kg lorry? | 9,800 published are really 10,094 | **Yes, today**: the lorry leaves over the limit |
| Ivone: 1 kg of feed for every 3 kg of milk | 2,000 kg ordered a day, when it was 2,060 | **Yes, before the second delivery** |
| Haulier: payment by the kilo | Received 3% too little | **Yes, with money** |

The most dangerous case is the lorry, and it sits right at a limit. Three per cent is an error nobody sees on a chart. Between 9,709 and 10,000 published kilos, it turns "does not fit" into "fits".

There is a fourth comparison, which misleads whoever looks back: **before against after**. Up to Sunday, the numbers were right. On Monday, they began to come out divided by 1.03. The chart shows a fall of 2.9% on 2 March, without a single cow having changed its habits. Someone may already have blamed that fall on the heat.

```svg alt="A line chart of milk per day. The true line, dashed, runs straight. The published line follows it until Sunday, drops a step on Monday and rises again on Friday" legenda="The step was born in the load, and not on the farm. If the correction erases the history, the line becomes straight again and nobody will know why March had a meeting about the heat. Illustrative drawing."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><path d="M40 24V170H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M44 70H376" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><path d="M44 74H160V122H296V74H376" fill="none" stroke="#fb8b8b" stroke-width="4"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M44 74H160V122H296V74H376"/></circle><text x="228" y="58" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">the real milk</text><text x="228" y="146" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">what was published</text><text x="228" y="112" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">−2.9%</text><text x="100" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">Sunday</text><text x="180" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">Monday</text><text x="300" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">Friday</text></svg>
```

How many of those on the path usually need to revise something? One measured case gives an idea. Avenell and colleagues examined 68 publications, among reviews, guidelines and trials, that cited twelve studies later retracted. Redone without them, 13 would probably change their conclusion, 8 remained in doubt and the other 47 still stood. Two years later, only **one** of the 68 seemed to have been reassessed [@avenell2019]. It is another world, and the proportion does not hold for a co-operative. Both halves of the news do: most of those affected need change nothing, and finding out who does is work that nobody does of their own accord.

## Warn now or wait for certainty?
The first pass asks when to warn, without the right value in hand. There is a sum for that, and it explains why the right answer changes from person to person.

Call $p$ the chance that the number really is wrong. Waiting for confirmation takes time, and in that interval the person will make $n$ decisions, each with a loss $L$ if the number is wrong. Warning for nothing costs $C$: work stopped, a little credit spent. Warning in two stages costs $D$, the work of the second message.

::: teorema From what level of doubt it is worth warning
Warning now costs less, on average, than waiting when
$$ p > \frac{C + D}{nL + C} $$
:::

::: demonstracao
Waiting costs $p\,nL$ on average: with chance $p$ the number is wrong and the $n$ decisions come out bad. Warning always costs $D$, plus $C$ when the alarm was false, which happens with chance $1-p$. Warning is better if $D + (1-p)C < p\,nL$. Gather the terms in $p$: $C + D < p\,(nL + C)$. Divide by $nL + C$, which is positive.
:::

Put in invented numbers. A false alarm costs £600 and the second message, £200.

- **Ivone** will make one purchase in the interval, with a loss of £4,000. The threshold is $800/4600$, about 17%. With a weak suspicion, it is already worth calling.
- **The route board** feeds two departures before confirmation, at £300 each. The threshold is $800/1200$, about 67%. It is better to be almost sure.

The same suspicion, at ten in the morning, calls for a telephone call to Ivone and another hour of checking before alarming the routes. That was the second option of the decision in the first pass. **The question "when do we warn?" does not have one answer per incident. It has one per decision.**

And if a safety limit is at stake, such as the weight of the lorry, the loss $L$ is no longer money. Warn.

## How long an error lives depends on the rhythm of checking
The exercise in the first pass showed that 76 of the 100 hours went by before anyone noticed. An automatic check shortens that stretch. By how much?

::: teorema The average life of an error under regular checking
Suppose the check runs every $T$ hours, that the error comes in at any moment of the interval, with the same chance for all, and that each run catches it with probability $d$, independently. The average time until it is noticed is
$$ T\left(\frac{1}{d} - \frac{1}{2}\right) $$
:::

::: demonstracao
From the moment the error comes in to the first run, half an interval passes on average: $T/2$. The first run to catch it is number $k$ with probability $(1-d)^{k-1}d$, and the average of $k$ is $1/d$. After the first, there are on average $1/d - 1$ runs to go, each of $T$ hours. The sum is $T/2 + T(1/d - 1) = T(1/d - 1/2)$.
:::

| Check | Every | Catches | Average life of the error |
|---|---|---|---|
| An attentive person, once a week | 168 h | Always | 84 h |
| A weak rule, every day | 24 h | Half the time | 36 h |
| A good rule, every day | 24 h | Always | 12 h |
| A weak rule, every hour | 1 h | Half the time | 1.5 h |

The last row is a surprise. Running often makes up for a mediocre rule, **if the misses really are independent**. In the case of the milk, they are not. A rule that does not look at the unit lets the same error through every hour, for ever. There $d$ is zero, and no frequency helps. Before running it more often, ask whether the rule is able to see that defect.

And there is a check of another kind: the one that runs **before** publishing. It does not shorten the life of the error. It prevents the error from starting to be used.

## Thursday again, with what was said to each person
**10.05 am.** Zuleide shows the identical numbers. Breno checks an old day: in February, the kilos were higher. Strong suspicion.

**10.20 am.** Before looking for the cause, he puts a banner on the board: "kilos from 2 to 5 March under review; do not use for loading or payment". It takes five minutes and also warns whoever is on no list at all.

**10.30 am.** He calls Ivone. He does not say "there was a problem with the volume table". He says: "the milk forecast may be about 3% below the real figure; your order came out smaller. Can the second delivery still be changed?".

**11 am.** He asks Zuleide, Ivone and the board members: "to whom did you pass this number?". The spreadsheet and the haulier turn up.

**3 pm.** General warning, with what is known. At 5 pm, as promised, the next one goes out, even without news.

**Friday, 10 am.** Values corrected, with the old ones kept. The banner changes its text and stays for another week.

**Friday, 4 pm.** Breno asks each of the six: "what did you change?". Four changed something. One did not need to. The haulier has not replied yet. The list stays open.

This last step does not exist in the first pass, and it is what the research on retractions recommends most. Without it, the warning counts as sent and nobody knows whether it was of use.

# linhas
## The arrows the sheet of links does not show
Zuleide reads the sheet line by line and finds three outputs. The exercise works because the sheet exists. It is usually made in one of two ways, and the thesis of Natacha Brasileiro, of the Federal University of Pernambuco, names the difference. **Prospective** provenance describes the steps that should be followed to produce a piece of data. **Retrospective** provenance records the steps that were in fact executed [@brasileiro2025, p. 31].

For an incident, each has its own use. The prospective one answers "who ought to read this?" and grows old when nobody updates it. The retrospective one answers "who read it between 2 and 5 March?" and exists only if somebody switched the recording on beforehand. The second is the one you will want at ten in the morning.

Neither sees what left the system.

| Invisible arrow | Example | How to find it |
|---|---|---|
| The copy in a spreadsheet | Zuleide's sheet | Ask; see who downloaded the file |
| The picture | A photo of the board in a group chat | Put the time and version on the board, so that the photo carries them |
| The spoken word | "We are at 9,800 a day", in a meeting | Search the minutes and presentations of the period |
| The rule born from the number | "Routes above 9,700 go in two lorries" | Ask which limits were adjusted that week |
| Another company | The haulier, the bank, the ministry | A list of what is shared, with a contact |
| The trained model | The forecast learned from four wrong days | Know which days went into each training run |

The question that yields most is short and is put to each person affected: **"to whom did you pass it?"**. It walks along the arrows no program records. Stop when two rounds in a row bring no new name.

The last row of the table deserves attention. Changing the value in the table does not teach the model to forget. It has to be trained again without the bad days, and that costs. The part "Break it on purpose" brings a case in which it cost more than a hundred million dollars.

## The warning, sentence by sentence
The British code asks for scale, nature, cause and impact [@ons2025carta]. The first pass adds two things that serve people with work in their hands: what to do and when there will be news again. This is the 3 pm warning, complete. The case is fictional.

::: exemplo Warning 1, Thursday, 5 March, 3 pm
**To:** whoever uses the daily volume, the route board or the demand forecast. If you passed these numbers on, please pass on this warning too.

**What to do now.** Do not use the kilos from 2 to 5 March for loading, purchases or payments. For today's load, multiply by 1.03. Rankings and percentages for each route are still valid.

**What is wrong.** Litres were stored in the kilos column. The published kilos are about 3% below the real figure.

**What was not affected.** The days up to 1 March, the count of deliveries and payroll.

**What we do not know yet.** Whether Friday's forecast will use the wrong days. I will answer by 5 pm.

**Why it looked right.** The value was plausible, the load finished on time and no check compared the two measures.

**Next update:** today, at 5 pm, even if there is no news.

Breno, daily volume. Extension 214.
:::

Four choices there are open to argument, and it is worth knowing why they were made.

**What to do comes first.** Whoever reads on a phone, in the yard, reads two lines.

**There is a provisional sum.** "Multiply by 1.03" lets people work at once. It is honest only because the error is uniform. If it were irregular, the sentence would be "stop".

**It says what was not affected.** Without that, everybody stops everything, and at the next warning nobody stops anything.

**It explains why it looked right.** It is the sentence supported by the research on corrections, the one that closes the story [@walter2019], and the one that best teaches colleagues to be suspicious next time.

The final warning, on Friday, gains a line that is almost always missing: **"if you decided something with the old number, this is the difference for your decision"**, with the cases of the routes, the feed and the haulier, one by one.

## Keep both values, with the time of each
Breno could erase 9,800 and write 10,094. The table would be right and the history wrong. In June, nobody could answer the most common question after an incident: **what did Ivone see when she decided?**

Keep two dates for each value: the day it refers to and the time it was stored. A correction is a new row, and not a rubber.

```sql rodar
create table volume (
  day date, kilos integer,
  stored_at timestamp, reason text
);
insert into volume values
  ('2026-03-02', 9800, '2026-03-02 06:00', 'daily load'),
  ('2026-03-03', 9500, '2026-03-03 06:00', 'daily load'),
  ('2026-03-02', 10094, '2026-03-06 10:00', 'litres became kilos'),
  ('2026-03-03', 9785, '2026-03-06 10:00', 'litres became kilos');

select day,
  arg_max(kilos, stored_at)
    filter (stored_at <= '2026-03-04 12:00') as ivone_saw,
  arg_max(kilos, stored_at) as valid_now
from volume
group by day
order by day;
```

For each day, the query takes the last value stored up to Wednesday at noon, and the last of all. The two columns side by side protect Ivone. Her purchase was correct for what was on the screen. Without that proof, the June review would conclude that she got the sum wrong.

When to redo the past and when only to warn from now on, and what the accounting standard says about it, is in [aula:conflitonumero].

## A check is worth only what it is able to refuse
The co-operative's review created a rule: the load stops if kilos are not above litres. It would have caught this error. Which others would it catch?

Milk has a measured property. The Brazilian standard for refrigerated raw milk requires a relative density, at 15 degrees, between 1.028 and 1.034 [@in76, art. 5]. Since the reference is water at the same temperature, that gives 1.027 to 1.033 kilos per litre. The co-operative can then compare two checks.

| What went in by mistake | Kilos per litre | "Kilos above litres" | "Between 1.02 and 1.04" |
|---|---|---|---|
| Litres as kilos | 1.00 | Stops it | Stops it |
| Conversion done twice | 1.06 | **Lets it through** | Stops it |
| Decimal point in the wrong place | 10.3 | **Lets it through** | Stops it |
| Litres and kilos in each other's column | 0.97 | Stops it | Stops it |
| Day repeated in both columns | 1.03 | Lets it through | **Lets it through** |
| Milk with added water | Close to 1.02 | Lets it through | It depends |

The second check costs the same and catches more, because it uses **what is known about the world**, and not only about the last mistake. The fifth row shows the limit of both: a day loaded twice keeps the ratio perfect. For that, the check is another one, counting deliveries.

The range was left a little wider than the standard's on purpose. Scales round, temperatures vary. A check that rings every day for no reason is switched off within a month. The sixth row shows the price of that slack, and laboratory tests exist because of it.

::: experimento Test the check, and not only the data
(1) Copy a good day. (2) Spoil the copy in five ways: change the unit, duplicate rows, delete a farm, move the decimal point, delay a day. (3) Run the checks on each copy. (4) Mark the ones that got through. Each spoiled copy that passes in silence is an incident you have not had yet. Do it on the copy, never on the real data.
:::

## The fifty-minute meeting, with whoever used it in the room
The co-operative's review takes place within five days. This is a script proposed by the lesson. The session itself follows the rules of any blameless review; what changes is who is present and what fills the first minutes.

| Minutes | What is done | Who leads the talk |
|---|---|---|
| 0 to 5 | The incident sheet is read in silence. Everyone corrects what is wrong about themselves | Everyone |
| 5 to 20 | **What each person did with the number.** Ivone, Zuleide and whoever talks to the haulier tell it, in order of damage | Whoever used it |
| 20 to 30 | The path of the error: where it went in, what it passed through, which checks it crossed and why each accepted it | Breno |
| 30 to 40 | Where else could this exist? | Whoever knows the other tables |
| 40 to 48 | Three actions at most: one that stops it, one at the source, one that improves the sheet of links | The group |
| 48 to 50 | What is still missing before closing, and who calls | Whoever runs it |

The fifteen minutes for those who used it come **before** the cause for a practical reason. Told first, the technical story takes up the whole hour, because it is interesting to those who understand it. And the decisions that can still be undone lose value with every minute.

If you can invite only one person from outside the data team, invite the one who was affected without ever opening the table. Ivone asks what nobody in the area asks: "how could I have known?". The honest answer tends to be "you could not", and it becomes an action.

## Eight questions that only a data failure asks
Bring the usual questions into the room, about what allowed it and what changes. And add these. The session changes when Ivone is present, because half the answers are hers.

1. Who used the value between its arrival and the warning, and for what?
2. Which decisions have been made, and which can still be undone?
3. To whom did the number go, out of our sight?
4. Did anyone find it odd earlier? What did they do about it?
5. Which check should have refused the value, and why did it let it through?
6. Does the same defect exist in another field, another table, another month?
7. What explanation have we already given for the wrong number that now has to be withdrawn?
8. How will we know that the last user received it and acted?

The sixth avoids the second piece of bad news. If "volume" had no unit, perhaps "weight" and "distance" have none either. The seventh is the most forgotten: if Monday's fall became "the effect of the heat" in a presentation, somebody has to take that sentence back.

# quebre
## A probe lost through the same mix-up, with the warning kept in an inbox
In September 1999, the Mars Climate Orbiter passed too close to Mars and was lost. The NASA board named the cause: a program on the ground stored the thrusters' impulse in pound-force seconds, and whoever calculated the trajectory read the file as if it were in newton seconds. The effect of the manoeuvres was underestimated 4.45 times [@nasa1999, p. 6, 16].

It is the co-operative's milk on the scale of a planet. The details that almost never travel with the anecdote are those that matter to your review.

**The unit was written down.** The document describing the file required metric units. It was not followed, and nobody tested the program end to end against it [@nasa1999, p. 16-17, 24]. "The field will state the unit" is a good action and, on its own, it is the one that already existed there.

**The oddness appeared five months earlier.** In April, a week after starting to use the files, the navigation team noticed that something was underestimating the manoeuvres [@nasa1999, p. 18]. Nobody joined the dots.

**The doubt went round by message.** There was a formal procedure for recording anomalies. The team relied on email, and the problem slipped through the cracks [@nasa1999, p. 22]. A doubt without a record has no owner, deadline or answer.

**There was another source to compare with.** The probe itself calculated the right value and sent it to Earth. The team learned of this only long after launch [@nasa1999, p. 22].

Bring all four to Breno's table. Is the unit in the name **and** in a check? Does whoever finds something odd have somewhere to write it? What do we already have that measures the same thing by another route? In the case of the milk, it is the scale that weighs the lorry on arrival.

## A changed sign lasted one day, and the headline was already out
On Thursday, 18 September 2014, IBGE, Brazil's statistics office, released the national household survey for 2013. Income inequality had risen, the first break in a fall that dated from 2001. The next day, the institute went back on it. Inequality had fallen [@bbc2014].

| Gini index | 2012 | 2013, released | 2013, corrected |
|---|---|---|---|
| Income from work | 0.496 | 0.498 | 0.495 |
| All income | 0.504 | 0.505 | 0.501 |

The cause was small on paper. In seven states, the sample weights used the population of **all** metropolitan areas, instead of the area around the capital. Since incomes are higher there, the average and the inequality went up. The error moved the Gini by three or four thousandths. That was enough to turn "fell" into "rose" [@bbc2014].

```svg alt="A ruler of the Gini index for all income. In the centre, 0.504 in 2012. On the right, 0.505, published for 2013, on the rose side. On the left, 0.501, the corrected one, on the fell side" legenda="The line in the middle is the previous year. The error was four thousandths, and the sentence changed because the point crossed the line."
<svg viewBox="0 0 400 190" font-family="system-ui"><rect width="400" height="190" fill="#0f1419"/><rect x="20" y="40" width="200" height="104" fill="#12302a"/><rect x="220" y="40" width="160" height="104" fill="#3a1d22"/><path d="M220 30V150" stroke="#e6edf3" stroke-width="3"/><path d="M20 110H380" stroke="#64748b" stroke-width="2"/><text x="110" y="64" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">fell</text><text x="300" y="64" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">rose</text><circle cx="70" cy="110" r="9" fill="#34d399"/><circle cx="270" cy="110" r="9" fill="#fb8b8b"/><text x="70" y="92" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.501</text><text x="274" y="92" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0.505</text><text x="70" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">corrected</text><text x="282" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">published</text><text x="220" y="22" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2012: 0.504</text><text x="200" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">Four thousandths changed the sentence.</text></svg>
```

It is the theorem of the previous part in flesh and blood. The danger does not depend on the size of the error. It depends on the **distance to the limit at which the sentence changes**. Here, the limit was zero.

What the institute did well: one day between release and correction, a public apology, the cause in a sentence a newspaper can reproduce, old and new values side by side. What came next shows another face. The government, a few weeks before an election, announced two commissions, one of them to establish "staff responsibilities" [@bbc2014]. In November, the inquiry concluded that the error had been **accidental**, in the handling of population spreadsheets, and was closed, with a recommendation to improve the process [@ebc2014].

Two months of investigation to answer "who did it?" ended at the question Zuleide asked on the first day. The public inquiry had reasons of its own, because there was suspicion of interference in an election year. In a co-operative, start with the second question and save the two months.

## Three weeks of wrong scores, and the letter that went out in summer
On 17 March 2022, a program change at Equifax, which calculates credit scores in the United States, began to use a **fixed date** in place of the current one. Attributes such as "has ever been 60 days late on a card" came out wrong. The defect was fixed on 8 April. More than 600,000 people had their score lowered by at least 10 points [@cfpb2025, p. 36, 38].

Those who bought the score were lenders and insurers. Those who paid the difference were other people, who knew nothing about it. The regulator concluded that thousands may have been offered worse credit terms, and that they had no way of avoiding either the error **or the method and speed with which the company responded** [@cfpb2025, p. 36, 39].

The timeline, from the open sources:

| Moment | When | Since it went in |
|---|---|---|
| The error goes in | 17 March | |
| Investigation begins | 22 March | 5 days |
| Fixed at the source | 8 April | 22 days |
| Notice to lenders and insurers | "Summer of 2022", June to September | More than two months |
| Settlements with the state and with the federal regulator | January 2025 | Almost three years |

The dates of the investigation and the fix come from the document signed with the State of New York [@nyag2025termo, p. 2]; that of the notice, from the attorney general's press release [@nyag2025]. The release also holds the part worth copying: the company offered to reimburse lenders that corrected their customers' interest rates, and dozens did so [@nyag2025]. **Repair the decision, and not only the data.**

And there is a quiet sentence in the document. An **unknown** number of people were affected through inquiries that did not enter the company's count [@nyag2025termo, p. 2]. Three years later, the sheet of links was still incomplete.

## Fifteen months of an error nobody felt
In January 2023, the Central Bank of Brazil corrected its statistics on contracted foreign exchange. Operation codes that came into force in October 2021 had not all entered the routine that adds up imports. The year 2022 went from a net inflow of US\$9.6 billion to an **outflow** of US\$3.2 billion [@neofeed2023]. The head of the area apologised and said that the cause had been found and the procedures reviewed [@suno2023].

Once again, the sign changed. And, this time, nobody noticed for more than a year. An economist quoted in the press gave a reason: the failure represented about 2% of the year's foreign trade [@neofeed2023]. The gross total looked normal. The balance, which is the difference between two large numbers, was wrong by more than 100%.

This yields a general check. **When what you publish is a difference, check the difference, and not the parts.** A 2% error in the parts can be larger than the whole balance.

The case also holds a silence that deserves attention. The report says there was no loss to companies or to the bank, because the defect was only in the statistics [@neofeed2023]. What none of the sources we read says is who used the number in those fifteen months, and for what. "Nobody complained" answers a different question.

The cause also recurs in this lesson. A list of codes changed on one side, and the program on the other side went on with the old list. The new data raised no error. It **did not appear**.

## Holding back a release is also a decision
Almost everything so far has dealt with numbers that had already gone out. In 2025, the British statistics office, the ONS, lived through both sides within a few weeks, with the same product.

**The error already on the street.** Imports of goods came from another body, the customs authority. A technical change made by mistake left out the records of one procedure code, from January 2023. The difference appeared when the annual data was compared with the monthly data. The corrected values arrived on 22 January. The public notice went out on 13 February. The correction, on 28 March [@ons2025carta].

**The error caught at the door.** In services, an odd jump in the numbers led the team to look at the system. Replies from some companies had been left out. The error was confirmed on 12 March, **two days before** the planned release. On the 13th, the office gave notice, with the likely size of the problem, and postponed the bulletin [@ons2025carta].

Compare the waits. In the first case, three weeks passed between receiving the right data and giving notice, because the institute wanted to calculate the effect first. In the second, one day. The first pass of this lesson would put one question to both: what decisions were made in that interval? The letter does not say.

Postponing has a cost that shows at once, because people are waiting for the bulletin, and a benefit nobody sees. That is why permission to hold back has to exist **beforehand**. Write down who may postpone, on what sign, and that they will not have to justify themselves if the sign proves false.

And notice the cause of the first one. A code stopped entering the sum. It is the same defect as at the Central Bank of Brazil, in another country, with other systems, a couple of years apart. Counting codes on the way in and on the way out is an action that serves both.

## The bad data the model had already learned
In May 2022, Unity, which sells technology for games and advertising, told investors it would lose about US\$110 million in the year. One of the two reasons was that it had taken in bad data from a large customer, which removed the value of part of its models' training [@unity2022, p. 2].

The recovery was described in three stages that do not overlap: rebuilding the data, training again, and only then the revenue returning, as customers come back. The company put the weight of the problem at about 60% in the second quarter, 30% in the third and 10% in the fourth [@unity2022, p. 2, 8]. It is the company's own word, in a conversation with those who invest in it, and another technical fault is part of the same sum.

The lesson for your review is about the calendar. "Corrected on Friday at ten" holds for tables. Everything that **learned** from the table has a second, slower clock. Ask about it on the first day.

## The whole world was warned, and the error went on
Spreadsheet programs turn gene names into dates. SEPT1 becomes 1 September. In 2016, a study found the problem in about a fifth of genomics papers with lists of this kind. Five years later, Mandhri Abeysooriya and colleagues went to see the effect of the alert. No fall. With a wider and more sensitive search, they found the error in 30.9% of 11,117 papers [@abeysooriya2021].

The two percentages cannot be compared in a straight line, and the study says so: the sample and the detector had changed. The year-by-year comparison, within the same study, is the one that shows the lack of improvement.

What did change something was of another nature. The committee that names genes **changed the names**: SEPT1 is now called SEPTIN1, and no spreadsheet confuses it [@abeysooriya2021]. The authors think this is not yet enough, because spreadsheet errors remain silent and hard to audit.

Put it beside the co-operative's three actions. "Take more care with units" is the 2016 paper. "The field will be called volume_litres" is SEPTIN1. And the check on the load is what catches the error nobody has named yet.

## The fix was put in the nearest place, and not in the right one
Lilia Tang and colleagues studied 120 failures born **between** two systems, each correct from its own point of view. Half of them, 61, lay in the exchange of data. And of these, 50 came from disagreement about the description of the data: name, type, schema, special property [@tang2023, p. 5-6 of the file]. Litre or kilo is one such disagreement.

The most useful finding is in the fixes. In 46 of the 115 cases corrected, 40%, the solution was to add a check or handle the exception, without repairing the conversation between the two sides. The authors observe that this avoids that case and leaves the same defect waiting for another system [@tang2023, p. 10-11 of the file].

These are open source programs, and not dairy companies. Still, the picture serves as a mirror. The check "kilos above litres" is a check on the receiving side. It is good and should stay. The missing question is for the sending side: **why does the milk collector send a number without stating the unit, and to whom else does it send it?**

::: debate Quick fix or fix at the source?
**Quick.** The error stops today. The sender may be another area, another company, old equipment. A good check is worth more than a promise of reform.

**At the source.** Every consumer will have to create its own check, and whoever arrives tomorrow will not know they need one.

**Where the lesson stands.** Both, with different names and dates in the minutes. The check goes in this week, with Breno. The change at the source has an owner on the other side, and a date. If the second action is written as "talk to the supplier", it is already dead.
:::

## What a single case cannot prove
A data review ends with a convincing story: the field had no unit, hence the error. Every convincing story about one case deserves some suspicion.

Harald Foidl and colleagues examined 600 problems in 11 public data processing projects. Incorrect data types appeared as the most common cause, at 33% [@foidl2024]. These are programming projects, where people report what breaks. A litre stored as a kilo breaks nothing, and is unlikely to appear there. The frequency of the causes **that get noticed** is not that of the causes that exist.

A meta-analysis with 46 samples found better performance, by 20% to 25% on average, in teams that hold well-run debriefs [@tannenbaum2012]. The study joins medical teams and others, in real work and in simulation. It does not deal with people who review published numbers. In this search we did not find a study that measures whether data incident reviews reduce data incidents. The reason for doing them is good. The proof does not exist yet, and saying so costs little.

## Who pays for the wrong number
**Whoever does not know there is a number.** The American borrower and the owner of the lorry are on no list of users. Always ask: behind each person who read it, is there someone about whom a decision was made?

**Whoever found it.** Zuleide stopped her own work to point out someone else's error. If the review ends with three tasks for Breno and no thanks to her, the next odd thing stays unsaid.

**Whoever corrected it.** Breno worked on Friday to redo everything. If the following week brings the same tasks as before and three more, the review has become a punishment under another name. Take something off the list.

**Whoever comes from outside the area.** "You should have checked", said to Ivone, throws onto the user the work of the publisher. A user may find something odd. They cannot redo the sum of everything they read.

## When the full review is too much
- **The error was caught before going out.** Note the near miss and which check worked.
- **Nobody used it, and you verified that.** Correct it, keep both values and write one line.
- **It is an expected revision.** Preliminary numbers change by design. That is announced beforehand, with a calendar, and is not an incident.
- **Both numbers are right.** Different definitions call for reconciliation, and not a post-mortem.
- **The value is about one person, who asked for the correction.** Correct it and tell whoever received it, within the legal deadline. The review comes in only if the case shows there are others like it.

# agora
## Exercises, from the sheet of links to the proof
::: exercicio 1. Who gets the call?
A fictional network of nurseries discovers that the enrolment table counted twice the children who changed class. Say, for each use, whether the error may change the decision. (a) Buying nappies, by total number of children. (b) A birthday list, with no repeated names. (c) Each unit's share of the network total. (d) A notice to child protection about absences, per child. (e) A ceiling of 20 children per room.
:::

::: solucao
(a) It may: the total is inflated. (b) No, because the repetition is removed before use; check the rule that removes it. (c) It may. The error is **not** uniform: units with more changes of class swelled more. The theorem about shares does not apply, because it assumes the same factor for all. (d) Perhaps, and it is the most delicate case: a repeated child may appear present on one row and absent on the other. Verify by hand before any contact with the family. (e) It may, in rooms close to 20. Call first about (d) and (e), because there are people at the end of the arrow.
:::

::: exercicio 2. The danger band
A sensor published the temperatures of a vaccine refrigerator 0.8 degrees **below** the real ones, for six days. The upper limit is 8 degrees. (a) Which published values need to be reviewed? (b) Show that, for an error that adds a constant, the order between days is preserved and each one's share of the total is not. (c) What changes if the error is "up to 0.8"?
:::

::: solucao
(a) The real value is the published one plus 0.8. The problem appears when the real value passes 8 and the published one does not: published above 7.2 and up to 8. Anything published above 8 had already set off the alarm. If there is a lower limit, the error there is on the safe side, but may have caused false alarms.

(b) With $y_i = x_i + a$, if $x_i > x_j$, then $y_i > y_j$: the order stays. Each one's share becomes $(x_i + a)/(\sum_k x_k + na)$. Take $x = (1, 3)$ and $a = 1$: the first one's share was $1/4$ and became $2/6 = 1/3$. One counterexample is enough.

(c) The error is no longer equal on every day, and not even the order is guaranteed. Review everything published above 7.2, as before, and treat the sequence of days as unknown. Do not use the "corrected" value: use the range. The decision about the vaccines belongs to whoever is technically responsible for them.
:::

::: exercicio 3. Everyone's own threshold
Use the lesson's formula, with a false alarm costing £500 and a second message £100. (a) A person will sign a contract in the interval, with a loss of £9,500 if the number is wrong. (b) A monthly report will be read by someone who decides nothing before the end of the month. (c) What happens to the threshold when $nL$ grows without end? And when $nL$ is smaller than $D$?
:::

::: solucao
(a) $(500 + 100)/(9500 + 500) = 0.06$. At 6% suspicion it is already worth warning. (b) $n = 0$: the threshold is $600/500 = 1.2$, greater than 1. No certainty justifies two messages; wait and send one. (c) When $nL$ grows, the threshold tends to zero: any doubt will do. When $nL < D$, we have $(C + D)/(nL + C) > 1$, and it is never worth warning in two stages. The model ignores what the person would feel on finding out that you already knew. If that weighs, and it usually does, add a value to $L$ and redo it.
:::

::: exercicio 4. The balance and the parts
Inflows and outflows are 300 and 290, in billions. The balance is 10. (a) Outflows were underestimated by 4%. What are the published balance and its relative error? (b) Show that, if only the outflows $S$ have a relative error $\varepsilon$, the relative error of the balance $E - S$ is $\varepsilon S/(E - S)$, in absolute value. (c) What check would you propose?
:::

::: solucao
(a) Published outflows: $290 \times 0.96 = 278.4$. Published balance: 21.6. The error is 11.6 over 10, or 116%. (b) The published balance is $E - S(1 - \varepsilon) = (E - S) + \varepsilon S$. The absolute error is $\varepsilon S$, and the relative one, $\varepsilon S/(E-S)$. With $290/10 = 29$, each 1% of error in the outflows becomes 29% in the balance.

(c) Three that complete each other: count how many operation codes exist in the register and how many entered the sum; compare the outflows with another source, such as customs records; and set an alert on the change in the **balance**, and not only in the parts. The first would have caught a new code on the first day.
:::

::: exercicio 5. Rewrite the warning
A fictional bus company sent: "Dear all, we have identified an isolated inconsistency in the occupancy data, already being handled by the technical team. We appreciate your understanding." Facts: from 3 to 9 August, the turnstile on route 12 counted every passenger twice; the control room took two buses off route 30 to reinforce route 12; the other routes are right; the correction comes out tomorrow at 9 am. Write up to 90 words.
:::

::: solucao
"**Do not decide on extra buses using route 12 data from 3 to 9 August.** The turnstile counted every passenger twice: real occupancy is about half.

The other routes are right. Two buses were taken off route 30 because of this number. **Control room: can they go back today?** If you passed on route 12's occupancy, please pass on this warning.

Corrected numbers come out tomorrow at 9 am. The old ones are kept. I will answer until 6 pm. Nilo, operations data, extension 40."

The original gives no route, no period and nothing to do. And it hides the only fact still causing harm: route 30 is short of buses **now**.
:::

## A qualifying case: the schools' score
::: exercicio 6. The bonus has already been paid
The education department of a fictional city publishes an index per school every year. On 10 April, a teacher notices that her school's score does not match the spreadsheet she kept. Facts on the table:

- The index of 62 schools used the **previous** year's attendance in 17 of them. The change of system, in January, kept the old code in those schools.
- The index came out on 20 March. On the 28th, 20 schools received a bonus. When the sum is redone, 4 of them would not have been entitled to it, and 4 others would.
- A newspaper published the ranking. One of the 17 appeared as "the worst in the city" and lost 9 enrolments in the week. In the new calculation, it is 38th.
- A university researcher downloaded the table on 2 April.
- The data team has two people. One is on holiday. The other asked to "correct it in the system and announce it next year".
- The head of the department wants the name of whoever made January's change. A city councillor asks for explanations by Friday.
- Nobody knows yet whether the 2024 and 2025 indices have the same defect.

Write: (1) who is told, in what order and in what words; (2) what to do about the bonus; (3) the answer to the head of the department; (4) the questions for the review and at most three actions; (5) what would make you change your decision.
:::

::: solucao A defensible answer, with comments
**(1) Warnings.** First, a banner on the published index, within minutes: "17 schools with attendance from another year; do not use to compare". It reaches whoever is on no list. Then, the same day and by telephone, the school called the worst: harm is under way, and the sentence is "the number was wrong, the correction will be public today, and we want to help you write to families". Next, the other 16, the 8 affected by the bonus, the newspaper, with a request for a correction in the same space, and the researcher. Last, the general warning, with the list of the 17, both values for each and what is not yet known about 2024 and 2025. The councillor receives the same text, before Friday.

**(2) The bonus.** Paying the 4 that were entitled is a debt of the department. Taking it back from the other 4 is another conversation: they received it in good faith, through an error of the payer. The decision is a legal one and should be requested as such, with a recommendation: pay the missing ones now, and deduct nothing until there is an opinion. State the price aloud: 24 bonuses instead of 20.

**(3) To the head of the department.** "The change was made in January, and the system accepted an old code in 17 schools without complaint. I can tell you today which check was missing and when it goes in. The name changes neither answer." If there is any sign of bad faith, the path is another, separate one, and does not go through this review.

**(4) Review.** Invite the teacher who noticed, one of the 17 head teachers and whoever pays the bonus. Central questions: what plain comparison would show attendance identical to the previous year's? Who else uses the old code? What explanations have we already given for the wrong scores? Actions: (a) publication stops if any school repeats the previous year's attendance, by 30 April; (b) check 2024 and 2025, with a public result by 15 May, whatever it is; (c) between calculating and paying, each school has five days to contest its own number. The third gives the teacher's spreadsheet an official place.

**(5) What would change it.** If earlier years have the same defect, the warning changes in size, and the index should be suspended until the review ends. If the difference for the 17 were tiny and no decision changed, a note would be enough. If the new attendance also has problems, publishing "corrected" today would create the second incident.

**Another answer holds up:** take the whole index down, and not only mark it. It protects more and costs more: the 45 correct schools lose their number, and withdrawal without explanation feeds rumour. It is preferable if the team cannot guarantee that there are only 17.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Order of warnings | All together, at the end | Schools before the newspaper | Banner first; then, wherever harm is under way |
| The "worst" school | Does not appear | Receives the news | Receives help with families and a correction in the same newspaper |
| Bonus | Swaps the 4 for the 4 | Pays the missing ones | Separates debt from repayment and asks for an opinion |
| Reach | Only the 17 | Mentions 2024 and 2025 | Gives a date for the result and says it does not know yet |
| Process | "More care in the migration" | One check | A check, a right to contest and other uses of the old code |

## A data incident sheet, to copy
One screen, filled in as it happens. Whatever does not fit will probably not be read.

| Field | Example |
|---|---|
| Data and period | Daily volume, 2 to 5 March 2026 |
| Nature and size | Litres stored as kilos; 3% too low, the same for all |
| Went in, noticed, warned, corrected | 2/3 6 am; 5/3 10 am; 5/3 3 pm; 6/3 10 am |
| Who noticed, and how | Zuleide, kilos equal to litres |
| Who used it, for what, need to act | Six lines, one per use, with a name |
| Decisions revised | Second feed delivery; load on route 4 |
| Where both values are | Volume table, with the time stored |
| Explanation withdrawn | "Fall due to the heat", in the presentation of the 4th |
| Which check was missing | Ratio of kilos to litres, from 1.02 to 1.04 |
| Same defect elsewhere | Check "weight" and "distance", by 13 March |
| Closed when | The haulier confirms the settlement |

## A research project that fits in one semester
**Question.** Does a banner on the board itself make more people stop using a wrong number than a message does?

**Method.** In an organisation that agrees, set up an announced simulation: for a month, some test boards will contain a known error, and everyone knows this may happen. Randomly assign to each person the kind of warning: message only, banner only, or both. Give everyone the same task, which depends on the number.

**Data.** Who used the corrected value in the task, and how long it took. Also ask to whom each person passed the number.

**Analysis.** Compare the proportions with a confidence interval. To tell 50% from 70%, with an 80% chance of seeing it, about 91 people per group are needed.

**Threats to validity.** Whoever knows there are planted errors reads with more attention than usual, which may shrink the difference. A test board does not move money. People in the same department talk.

**Ethics.** Never plant an error in real data. Do not record who got it wrong for management's use, and tell the results to those who took part.

# lembrar
## What is firm and what is a bet
| Statement | Status |
|---|---|
| Whoever is off every path was not affected, if the drawing is complete | Proved in this lesson |
| An error that multiplies everything equally preserves order and shares | Proved in this lesson |
| The moment to warn depends on each person's decision | A consequence of a plain model, with values you estimate |
| A result declared wrong goes on being used | Measured in thousands of biomedical papers |
| Warning by message leads to correction | One random trial: 9 corrections in 86; in science, and not in companies |
| Admitting the error preserves trust | There is a study in favour; a changed forecast cost a little in another |
| Checking by density catches more than the plain comparison | Shown in the table, for errors chosen by us |
| Reviewing data incidents reduces data incidents | We did not find anyone who had measured it |

## What is in dispute today
::: debate Whose duty is it to carry the correction forward?
**The publisher's.** Only they know that they got it wrong and what changed. The Brazilian personal data law goes this way, with an exception for disproportionate effort [@lgpd, art. 18, § 6].

**The user's.** Whoever copied it into a spreadsheet created a copy nobody else can see. The publisher cannot chase each one.

**Where the lesson stands.** The duty belongs to the publisher as far as the eye can see, and the banner on the data covers part of the rest. Whoever copies takes on another, smaller obligation: keeping where it came from and when. A copy with a date and an origin can be corrected. One with nothing cannot.
:::

::: debate Correct in public or only for those affected?
**Only for those affected.** A general warning alarms people who have nothing to do and teaches them to ignore the next one.

**In public.** The list of those affected is always incomplete. The right people may be the ones you do not know.

**Where each is right.** The two channels do different jobs. The telephone call changes Ivone's decision. The banner finds whoever is not on the list. Leave aside the email to everyone, which does neither job well.
:::

::: debate Can a machine find who was affected?
**What it does well.** Walk along recorded links in seconds, read the query behind each board, search for the value 9,800 in a thousand documents, draft a warning for each use.

**What it does not reach.** What was said aloud, the rule someone adjusted in their head, the company on the other side. And it fills gaps with what is probable, which is the worst possible defect in a list of people who need to be warned.

**The lesson's position.** Ask it for the first list, with proof of each arrow. Then telephone.
:::

## Open questions, and how to investigate each
::: aberto What form of warning makes the correction happen?
**Why it is open:** Avenell and colleagues show that a direct message is not enough and propose marking the affected publications and changing reference systems. It is a proposal, not yet tested there [@avenell2022].
**Method:** the project in the "Your turn" section, or a comparison of periods before and after a company adopts the banner.
**Data:** decisions revised, and not messages opened.
**Threat:** whoever adopts the banner tends to change other things at the same time.
**What would change:** if the banner does not help, the effort should go to the telephone call and to blocking the data.
:::

::: aberto How much of the network of use stays off the sheet?
**Why it is open:** in the New York settlement, the number of people affected through one kind of inquiry was still unknown almost three years later [@nyag2025termo, p. 2]. The work on provenance that we read deals with what the system records; Brasileiro's, for example, is about machine learning steps [@brasileiro2025].
**Method:** choose ten tables, make the automatic sheet and, in parallel, interview users until no new name appears.
**Data:** the share of uses that only the interview revealed, by type of arrow.
**Threat:** people forget old uses and hide forbidden ones.
**What would change:** if the gap is small, telephone calls can be spared in mild cases.
:::

::: aberto Does saying that a number may change protect you when it changes?
**Why it is open:** in Kreps and Kriner's experiment, both the abrupt change and the wide range slightly lowered support for science [@kreps2020]. They did not test the sequence that matters here: warning of the uncertainty **and then** correcting.
**Method:** two groups read the same board, one with "subject to revision until Friday". In the second stage, both receive the correction.
**Data:** trust in and use of the next number.
**Threat:** the sentence, repeated on every board, becomes wallpaper.
**What would change:** if it does not protect, take it out and spend the space on the date of the next check.
:::

## What would make this lesson change its advice
If a good study showed that warnings with a confessed doubt lead to worse decisions than waiting for certainty, the lesson's threshold would have to rise. If marking the data on the board itself did not change its use, the first action at twenty past ten would be another. And if teams that keep both values had no less confusion months later, the second time stamp would be a cost without a return.

## Take this into Monday
Choose **one** number that someone uses to spend money. Before any incident, do five things.

1. **Draw the arrows** and call three people: "to whom do you pass this number?".
2. **Write a check** with something you know about the world: a physical range, a sum that has to close, a total that cannot halve from one day to the next.
3. **See whether you can find out** what value was on the screen last Tuesday. If not, start keeping the time each value is stored.
4. **Leave the banner ready**, with the text blank and the name of whoever may switch it on without asking permission.
5. **Agree the sentence** with management: "when someone finds an error, the first question will be 'who used it?'".

Go back to the bakery. The jars have labels now. What still needs to hang on the wall is the delivery notebook, open, with one more column: **what each person did with the bread**.
