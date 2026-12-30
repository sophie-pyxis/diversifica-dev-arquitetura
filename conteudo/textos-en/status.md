# ideia
## A colour is a measurement that has lost almost all its digits
The first pass asked for a criterion written beforehand and a measurement alongside. Here the question is what happens to the information on its way from Samir's 15 days to the word "red".

A status report has four layers, and almost every argument about the colour comes from mixing up two of them.

- **The state.** The delay that exists, whether anyone measures it or not.
- **The measurement.** The 15 days Samir counted. It may be wrong or out of date.
- **The yardstick.** The rule that turns the measurement into a colour: above 10, red.
- **The colour.** What the director sees first and, in many cases, the only thing she sees.

The coordinator who asked for amber was not disputing the state or the measurement. She wanted to swap the colour without touching the yardstick. Had she said "the 10-day limit is wrong for notices", the conversation would have been legitimate, and it would have belonged in March, when the yardstick was agreed.

::: definicao Honest status report, in this lesson
A report in which another person, with the same measurement and the same yardstick, arrives at the same colour, and in which everything that does not come out of that sum appears as judgement, with the date and the name of whoever judged.
:::

The definition is the lesson's own, and it has two consequences. First, honest does not mean correct. Samir may have miscounted. Whoever checks will find out, because the working is on show. Second, the definition says nothing about character. A person of integrity without a yardstick produces a report that nobody can check.

## Two traditions: the calculated colour and the judged colour
There are two ways to arrive at a colour, and serious organisations defend each of them.

The United States government has used both on the same screen. Its public information technology dashboard, created in 2009, calculated the colours for cost and for schedule: a variance above 30% was red, from 10% to 30% yellow, below 10% green. Beside them came a third colour, assigned by each agency's chief information officer, from 1 to 5, on their best judgement of the risk [@gao2016, p. 4-5].

The United Kingdom chose judgement. The rating of its largest projects measures confidence in delivery, and the guide for reviewers warns that it is **not a calculation**. The team may score each element informally, and the final colour comes from the whole [@ipaguia, p. 2]. The guide has a good example: if the project can be saved only by an extraordinary effort that nobody has planned, the colour is red [@ipaguia, p. 3].

Brazil had a case in between. In the federal Growth Acceleration Programme, known as PAC, each public work received green, amber or red. All three had written criteria. An official at the Federal Court of Accounts, the TCU, noticed where the slack was: the borders between the colours were fluid, and the final classification rested on the judgement of each situation room [@victer2011, p. 79].

| | Calculated colour | Judged colour |
|---|---|---|
| Question it answers | Did the number pass the limit? | Is this going to work? |
| Who can check it | Anyone with the measurement | Only those who saw the evidence |
| What it sees | What was measured | Also what has no number |
| How it fails | Measures the wrong thing well | Yields to pressure and leaves no trace |
| What to ask for alongside | The measurement and the yardstick | The reason, the name and the date |

A third family combines the two. The British weather service gives yellow, amber or red from two judgements: the impact the weather may have and the likelihood of that impact occurring. So the same yellow covers two opposite situations: a moderate disruption that is almost certain, and serious damage that is unlikely. The service itself says you need to read the text to know which one it is, and shows the matrix with the box ticked [@metoffice2026]. It is the colour with its yardstick and measurement alongside, from people who speak to millions.

No column wins every time. The law that is going to change in May does not show up in any count of days late. And a judgement with no written reason is the coordinator asking for amber. The lesson recommends the calculated colour with a **separate** field for judgement, because keeping them apart preserves both questions. That is a design choice, defended in the next sections, and not a proven result.

## Where are we, or where will we end up?
There is a second difference, less often discussed. Samir's colour speaks of today: 15 days. The British colour speaks of the end: the likelihood of delivering what was promised, to time and cost, if today's risks stay as they are [@nista2026, section 8].

A project can be on time and doomed. The team has met everything so far, and the supplier for the next stage went bankrupt yesterday. It can also be 15 days late and comfortable, with three months of slack ahead. The same word, "red", would describe one of them on a yardstick of state and the other on a yardstick of forecast.

The practical rule is to write the tense of the verb. "Notices **is** 15 days late" is a measurement. "Notices **should deliver** on 20 June" is a forecast, and calls for a chance alongside. How to state that chance is the subject of [aula:probabilidade]; how to calculate it, of [aula:previsao] and [aula:faixa].

## Why would anyone throw information away on purpose?
If Samir knows it is 15, why send only "red"? The obvious answer is that readers are in a hurry. The economics of information found two others, and they change how the report should be designed.

**When interests differ, the message has to be coarse to be believed.** Vincent Crawford and Joel Sobel studied an informed person who sends a signal to someone who decides. The two want similar things, but not the same. In equilibrium, the one who knows does not reveal the exact value: they divide the scale into bands and say which band it is in. The closer the interests, the more informative the message can be [@crawford1982]. We read the abstract. Applying it to reports is this lesson's step: three colours between a team and a board that watch each other may be the most detail the board will believe. If the two trust each other, there is room for the number.

**A coarse grade attracts those who would run from an exact one.** Rick Harbaugh and Eric Rasmusen asked why quality labels say "pass" when the certifier knows it was 73. Their explanation is participation. Those in the middle agree to be assessed if they can sit in the same group as the best, and the gain from having more people assessed makes up for the lost detail [@harbaugh2018]. But the argument holds for **voluntary** assessment. When a government can compel, the reason disappears. In their data, the five mandatory labels were fine or exact, and of 174 voluntary ones only 5 gave exact grades or more than a few levels [@harbaugh2018, p. 212].

Put the two together. The status report is mandatory: Samir cannot decline to send it. The participation argument does not apply. If the council shows only the colour, it is paying the price of a coarse grade without the benefit. So the advice in the first pass rests on something deeper than it seems: **the colour is there to find the line, and the number beside it is what the line says**.

::: debate Would the number alone not be better, then?
In favour of the number: nothing is lost, and the yardstick does not become a target. Against: twenty workstreams with four numbers each make eighty numbers, and the director has ten minutes. The lesson's way out is to use the colour as an index. The index of a book also throws almost everything away, and nobody reads it instead of the chapter. The risk begins when there is no chapter.
:::

## Six neighbours of this subject
**The executive dashboard** picks a few numbers for a board and puts a price on each limit. It is in [aula:execpainel], with the proof of how much an average can hide.

**Bad news** has to get past people. Why they keep quiet, and how much is lost at each level, is in [aula:mamensageiro]. Here we assume that someone is willing to speak, and ask what the format does to what was said.

**Renegotiation** begins once the promise is broken: [aula:renegociar].

**The risk list** holds what may happen: [aula:raid]. The status report says what can already be measured.

**The control chart** separates wobble from change: [aula:controle].

**Goodhart's law** describes what happens to a measure that becomes a target: [aula:goodhart]. The colour report is one of the places where it operates, and we will see three cases.

# imagine
## What the beach flag gets right and what it hides
**Where it is right.** The rule is public and comes before the wave. Anyone arriving at the beach can look at the sea, look at the flag and complain if they do not match. And the colour leads to a known action: on red, nobody goes in. A report in which red changes nothing anyone does has lost the most useful part of the comparison.

**Where it misleads.** The sea does not read the flag. A two-metre wave does not shrink to escape red, nor ask for its height to be counted from another point. A project does both. The team can change the promised date, and the same work is "on time" again. The section "Break it on purpose" shows this with real public works.

**What it hides.** The lifeguard did not build the beach. Samir built the notices workstream, and the coordinator answers for it. On the beach, whoever measures has no fear of the measurement.

There is also a detail about time. The flag is changed on the spot. Friday's colour speaks of Thursday's measurement and will be read on Monday. At sea, three days are enough for the weather to turn; in a project, for a delay to double.

# preveja
## We expect red to shout, and the most direct experiment found something else
It seems right that painting a bad number red makes the reader harsher. Kai Bauch tested this with 585 people with management experience in the United States. Each played the part of someone running a pizza chain and received a report on a new strategy. The numbers were ambiguous and, on the whole, unfavourable: customers were coming back more, and the margin had not improved. Half saw the report in black and white. The other half saw the same numbers in green, yellow and red [@bauch2026, section 3].

The author's hypothesis was probably yours: colour would stop people pretending they had not seen the bad part. The result went the other way. Those who saw the coloured report rated the strategy **higher**. Among those who had not chosen the strategy, the mean score rose from 66.7 to 70.3 out of 100. Among those who had, from 71.9 to 74.6. And the colour did not narrow the gap between the two groups: those who had chosen remained more generous towards their own choice [@bauch2026, tables 1 and 2].

The effect is small, around 1% of the variation in scores. It came back in a second experiment, with 392 people and shades of grey in place of colours. The author suggests an explanation and warns that it is exploratory: a painted report looks more organised, it is more comfortable to read, and the comfort carries over into the judgement [@bauch2026, sections 4.2.2 and 4.3].

::: limite An imaginary pizza chain
It was a fifteen-minute scenario, with people recruited online and a decision without consequences. There was always green and red together. The study does not say what happens when red stands alone at the top, with a request. The author himself notes that other work found gains from colour in other judgements. What he takes off the table is the certainty that painting corrects.
:::

For the council, the lesson is modest and useful. The colour does not do the measurement's work, and does not protect against someone who is rooting for the project. Whoever chose the supplier should not be the only person reading the report on it.

## We expect readers of the summary to read the rest too
"The colour is only the way in; the detail is right below." Lisa Hohensinn, Jurgen Willems, Bert George and Steven Van de Walle measured where the eyes go. They asked 153 students in Hamburg to compare universities over seven rounds, with a device that records gaze. All of them received the same four scores per university. Some also received the position in a ranking.

With the ranking on the sheet, the time spent looking at the scores that made it up fell by about a fifth: 21% in one format and 19% in the other. The total time did not change. Attention was **moved** from the detail to the summary [@hohensinn2025, p. 12-16].

A ranking is not a colour, and students are not a board. The mechanism, though, is what matters for a report: adding a summary does not add reading. The authors point out that this may be good, if the summary is faithful to what lies beneath. That is exactly the condition the yardstick has to guarantee.

## We expect 9 and 11 to look like neighbours
On the council's yardstick, 9 days is amber and 11 is red. The difference between them is two days. Between 11 and 60 days the difference is seven weeks, and the two colours are the same.

Matthew Fisher and Frank Keil gave this distortion a name: **binary bias**. In studies with 1,851 participants in total, people summed up continuous evidence by dropping it into two bins and comparing the bins. They got the direction right and weighed the strength badly. The effect also appeared with common charts and in decisions about health, money and public policy [@fisher2018]. We read the abstract.

If we do this on our own, with the numbers in front of us, a three-colour yardstick does it for us, officially. The defence is the same: write down the 11 and the 60. And sort the red lines by measurement, so that the worst does not sit in the middle.

## Before anyone dresses it up, someone has already been mistaken
When a report is wrong, the first suspicion is usually bad faith. Andrew Snow and Mark Keil built a model with two stages. In the first, the person managing **perceives** the situation, and may be wrong. In the second, they **report** what they perceived, and may slant it. What reaches the top carries both errors.

They fed the model with estimates from five experts on projects reported in green, amber and red. The result: those who manage tend to perceive the situation as better than it is, and those in charge receive a picture quite different from reality, the more so the greater the project's risk and the gloss applied. Their conclusion is that executives should be sceptical above all of favourable news [@snow2002].

::: limite A model with opinion inside
We read the abstract. The numbers came from five experts, not from measured projects. The study shows how two errors combine. It does not measure how much each one weighs in your organisation.
:::

The separation changes the remedy. Against gloss, trust and a second route help. Against an honest mistake, neither is any use: the person is saying what they believe. What helps is a measurement that does not pass through their opinion, such as a count of the notices that actually went out.

## We are also wrong about when the news will come
ChongWoo Park studied, in his doctoral thesis, what makes someone say that a software project has a serious defect. In one of the experiments, with 159 students, he varied two things: whose fault it was, and how long was left before delivery, one month or twelve. People were more willing to report when the fault could be placed on a supplier. And they were more likely to judge that the situation **ought** to be reported when the deadline was close [@park2007, p. 60-72].

The second part is uncomfortable for those in charge. With twelve months ahead there is time to act, and that is when speaking up seems least necessary. With one month, everyone speaks up, and little can be done. A report that asks only "are you late?" gets its answer late. The question that pulls the news forward is "what do you already know today that could delay the June delivery?".

# rodar
## Samir's Friday, rebuilt as a procedure
In the first pass, the colour nearly changed twice. What held it was not courage. It was the March sheet. The steps any team can repeat are worth separating.

1. **Freeze the measurement.** State the day and the source: "Thursday, 6 pm, count of notices issued". After that, the measurement changes only for a counting error, and the correction is written down.
2. **Apply the yardstick without looking at who will read it.** Preferably, someone else does this, or a spreadsheet.
3. **Tell the person responsible before publishing.** They may correct the measurement. They may not correct the colour.
4. **Write the judgement in its own field.** "I believe we will recover 10 days by the end of the month. Lígia, 12 June."
5. **Write the request.** Who needs to do what, by when.
6. **Publish to every level at the same time.**

Step 3 is the one that avoids most quarrels. A coordinator who discovers the red in the meeting defends herself. One who discovers it the day before helps to write the request. Step 4 gives optimism a place: it no longer has to hide inside the colour. And a month from now you can check whether Lígia's forecast held.

## With many workstreams, the top is red almost all the time
"The worst colour goes up" works with three workstreams. The board likes the rule and applies it to the whole council. What happens?

Suppose each workstream has a chance $q$ of being red in any given week, and none depends on another. The top escapes only if none of them is:
$$ \Pr[\text{red at the top}] = 1-(1-q)^n $$

| Workstreams | Each red in 2% of weeks | in 5% | in 10% |
|---|---|---|---|
| 1 | 2% | 5% | 10% |
| 3 | 6% | 14% | 27% |
| 5 | 10% | 23% | 41% |
| 10 | 18% | 40% | 65% |
| 20 | 33% | 64% | 88% |

Read the last row. Twenty well-run workstreams, each in the red only one week in twenty, leave the top red for almost two thirds of the year. The colour at the top is right every time and has stopped informing. Nobody gets up for an alarm that rings on 64% of days.

```svg alt="Three curves rising with the number of workstreams; at twenty they reach 88, 64 and 33 per cent" legenda="Each line is a type of workstream, from one that is red in 10% of weeks to one that is red in 2%. Even the amber line, for well-run workstreams, passes one half before twenty."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M56 40V222H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="227" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="50" y="137.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><path d="M56 132H380" stroke="#2b3a4a"/><text x="50" y="47" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M56 42H380" stroke="#2b3a4a"/><path d="M56 204L72 188L88 173L105 160L121 148L137 138L153 128L169 119L186 112L202 105L218 98L234 93L250 88L267 83L283 79L299 75L315 72L331 69L348 66L364 64" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="364" cy="64" r="5" fill="#fb8b8b"/><path d="M56 213L72 204L88 196L105 189L121 181L137 174L153 168L169 161L186 155L202 150L218 144L234 139L250 134L267 130L283 125L299 121L315 117L331 113L348 110L364 107" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="364" cy="107" r="5" fill="#facc15"/><path d="M56 218L72 215L88 211L105 208L121 205L137 201L153 198L169 195L186 192L202 189L218 186L234 183L250 180L267 178L283 175L299 172L315 170L331 167L348 165L364 162" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="364" cy="162" r="5" fill="#34d399"/><text x="300" y="58" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">10% each</text><text x="372" y="148" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">5% each</text><text x="372" y="194" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">2% each</text><text x="56.0" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="120.8" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="201.79999999999998" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="363.8" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="218" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">number of workstreams</text><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Chance of the top showing red</text></svg>
```

Going back to the average would swap one defect for another. The way out is to change what the top shows when there are many workstreams: **how many are red, which ones and for how long**. "2 of 20 red: notices (15 days, third week) and payments (12 days, new)". The worst colour still applies inside each small programme, where one person can act on all the workstreams.

Independence is an assumption, and usually a false one. If all the workstreams depend on the same supplier, they turn red together. The top lights up less often, and each time it is more serious. In that case, the report should have a line for the supplier.

## At the limit, the colour flickers
Booking is around 10 days late. One week they measure 9, the next 11, then 10, then 12. Nothing has changed in the work. The colour changes almost every week, and the board learns that it means nothing.

In engineering the problem has an old name and remedy: the thermostat that switches on at 18 degrees and off only at 20. Going up a colour and coming down use different rules. For the report, the version is: **turn red at once; stop being red only after $k$ good weeks in a row**.

::: teorema How much waiting calms the colour
Suppose that, with the work standing near the limit, each week passes it with chance $p$, independently of earlier ones, with $0<p<1$. With a wait of $k$ good weeks in a row, the mean number of colour changes per week is $2p(1-p)^k$, and the share of time in the red is $1-(1-p)^k$.
:::

::: demonstracao
Write $b=1-p$. The history of the colour alternates green and red spells, and each pair has two changes.

The green spell ends at the first bad week. The wait for it lasts $1/p$ weeks on average.

The red spell ends when $k$ good weeks in a row appear. Let $E_k$ be the mean wait for them. To complete $k$, you must complete $k-1$ and then try one more week: with chance $b$ it ends, with chance $p$ it starts again from zero. So $E_k = E_{k-1}+1+p\,E_k$, or $E_k = (E_{k-1}+1)/b$, with $E_0=0$. By induction, $E_k = \dfrac{1-b^k}{p\,b^k}$: for $k=0$ it gives zero, and substituting $E_{k-1}$ into the equality gives back $E_k$.

The whole cycle lasts on average $\dfrac{1}{p}+\dfrac{1-b^k}{p\,b^k}=\dfrac{1}{p\,b^k}$. There are two changes per cycle, which gives $2p\,b^k$ per week. The red share is $E_k$ divided by the cycle, that is, $1-b^k$.
:::

Each extra week of waiting multiplies the changes by $1-p$. The program checks this with a long draw, in the worst case, where passing the limit is heads or tails.

```python rodar
import random


def switches(p, wait, weeks=40_000):
    luck = random.Random(11)
    red, good, changed, total = False, 0, 0, 0
    for _ in range(weeks):
        over = luck.random() < p
        good = 0 if over else good + 1
        before = red
        if over:
            red = True
        elif good >= wait:
            red = False
        changed += before != red
        total += red
    return changed * 52 / weeks, total / weeks


print("  wait  switches/yr  formula  time in red")
for wait in (1, 2, 3):
    per_year, share = switches(0.5, wait)
    formula = 52 * 2 * 0.5 * 0.5**wait
    print(f"{wait:>6}{per_year:>12.1f}{formula:>9.1f}{share:>13.0%}")
```

With two weeks of confirmation, the changes fall from 26 to 13 a year. The last column shows the price: the workstream spends 75% of its time in the red, instead of 50%. **The calm of the colour is bought with red.** The board needs to know that price beforehand, or the first good week still painted red will look like persecution. It helps to write alongside: "red, 1st week within the limit; back to amber if confirmed".

If the colour still flickers, the problem is not in the colour. The wobble of the measurement is large near the limit, and that is a matter for the control chart in [aula:controle].

## A colour ages
In 2016, the audit office of the United States Congress, the GAO, redid the risk ratings of 95 technology investments. It used the agencies' own risk registers. It compared the result with the rating the chief information officer had published in April 2015. They matched in 22. In 60 cases the GAO saw more risk, and in 13 it saw less [@gao2016, p. 13].

One of the causes was mundane. Of the 95 ratings, 40 had not been updated that month. Among the updated ones, 17 of 55 matched the GAO, or 31%. Among the stale ones, 5 of 40, or 12.5% [@gao2016, p. 24]. The percentages are the lesson's sum. The difference sits at the edge of what is put down to chance ($p \approx 0.05$ in Fisher's exact test), and the agencies were not drawn at random: 25 of the 40 stale ratings belonged to the Department of Defense, which updated twice a year.

Think of what the reader sees. Today's colour and one from five months ago are the same green. Suppose a workstream's situation changes colour with a chance of 10% a week. The chance that it has not changed at all is 66% after four weeks, 25% after thirteen and 6% after twenty-six. The 10% is invented. The shape of the curve is not.

```svg alt="Curve falling from 100 per cent to 66 at four weeks, 25 at thirteen and 6 at twenty-six" legenda="The colour on the screen is the same all along the curve. What falls is the chance that it still holds. The rate of 10% a week is invented."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M56 40V222H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="227" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="50" y="137.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><path d="M56 132H380" stroke="#2b3a4a"/><text x="50" y="47" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M56 42H380" stroke="#2b3a4a"/><path d="M56 42L68 60L80 76L92 91L104 104L116 116L128 126L140 136L152 145L164 152L176 159L188 166L200 171L212 176L224 181L236 185L248 189L260 192L272 195L284 198L296 200L308 202L320 204L332 206L344 208L356 209L368 210" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="104" cy="104" r="6" fill="#facc15"/><text x="114" y="91.902" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">66%</text><text x="104" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><circle cx="212" cy="176" r="6" fill="#facc15"/><text x="222" y="164.246415090078" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">25%</text><text x="212" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">13</text><circle cx="368" cy="210" r="6" fill="#facc15"/><text x="366" y="198.37005259939198" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">6%</text><text x="368" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="56" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="218" y="266" font-size="15" fill="#a9b7c6" text-anchor="middle">weeks since the last measurement</text><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Chance that nothing has changed</text></svg>
```

The rule that follows costs one line: **every colour carries the date of its measurement, and an expired colour turns grey**. Grey accuses nobody. It says "we do not know", which is different from "it is fine".

One design detail passes for efficiency. One of the audited departments reviewed red ratings every month, yellow ones every three months and green ones every six [@gao2016, p. 12]. It makes sense to spend attention where the danger is. The side effect is that **green keeps the oldest information**. Anyone who wants that arrangement needs a warning that does not depend on the calendar, for the day a green one stops being green.

## Two people, the same yardstick
Before publishing for a whole month, run the test in the definition. Give two people the measurements of ten workstreams and the written yardstick, without the colours. Ask each of them to paint all ten without talking.

If the colours match, the yardstick is ready. If they differ, the discussion is about the wording of the yardstick, and not about the workstream. Is "10% over budget" of this year's budget or the total? Fifteen calendar days or working days? Does a delivery accepted with reservations count as done? Each difference is a sentence that was missing. How to measure agreement beyond chance is in [aula:capacidade].

The American case shows why the test is worth it. Each agency read the same factors in its own way. Six of them assessed whether the risk management process **existed**, and not which risks were active. For the 14 investments of those six, the rating matched the GAO's twice [@gao2016, p. 26]. Having an up-to-date risk register earned a good rating, whatever was written in it.

# linhas
## When the colour loses nothing
A colour throws information away. There is one case in which that loss costs nothing, and it tells you how to design the yardstick.

::: teorema The lossless yardstick
A person has to choose an action. The loss depends on the action and on the measurement $x$, which takes a finite number of values, all of them possible. Deciding on the colour alone is as good as deciding on $x$ **if, and only if**, for each colour there is one action that is the best for every value of $x$ with that colour.
:::

::: demonstracao
Let $m(x)$ be the smallest loss possible when the measurement is $x$. Whoever sees $x$ always achieves $m(x)$, and the mean loss is the mean of $m(x)$. Whoever sees only the colour uses the same action $a$ for every $x$ in it, and the loss at each one is at least $m(x)$.

If in each colour there is an action that is the best for every $x$ in it, use it: the loss is $m(x)$ everywhere, and the means are equal.

If the means are equal, the difference between the two losses is zero on average. It is never negative, and every $x$ has a positive chance. So it is zero at each $x$. The action used in each colour achieves $m(x)$ at every $x$ in it, which is the condition.
:::

In other words: **the limits should sit where the action changes**, and not at round numbers. Ask the board of Vale do Ipê what it would do at 6, 9, 12, 15 and 40 days late on notices. Suppose these answers, which are invented:

| Delay | What the board would do | Colour on the March yardstick |
|---|---|---|
| Up to 5 days | Nothing | Green |
| 6 to 12 days | Ask the team for a plan | Amber up to 10, red at 11 and 12 |
| 13 to 30 days | Keep the letters in parallel | Red |
| More than 30 | Change the supplier | Red |

The March yardstick is wrong in two places. It cuts between 10 and 11, where the action does not change. And it joins 15 and 40 days, where the action changes a great deal. With those answers, the limits would be 5, 12 and 30, and there would be four colours.

```svg alt="Two bands from 0 to 40 days. The upper one cuts at 5, 12 and 30; the lower one at 5 and 10" legenda="The numbers 1 to 4 are the actions. The dashed lines show two changes of action, at 12 and at 30 days, that fall in the middle of the lower red."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="30" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Where the action changes</text><rect x="30" y="34" width="40" height="34" rx="4" fill="#34d399"/><text x="50.25" y="57" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><rect x="72" y="34" width="58" height="34" rx="4" fill="#facc15"/><text x="101.25" y="57" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><rect x="132" y="34" width="151" height="34" rx="4" fill="#fb8b8b"/><text x="207.5" y="57" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><rect x="285" y="34" width="83" height="34" rx="4" fill="#c084fc"/><text x="326.5" y="57" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><text x="30" y="98" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Where the March yardstick cuts</text><rect x="30" y="108" width="40" height="34" rx="4" fill="#34d399"/><rect x="72" y="108" width="40" height="34" rx="4" fill="#facc15"/><rect x="115" y="108" width="253" height="34" rx="4" fill="#fb8b8b"/><text x="241.5" y="131" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">red</text><path d="M131 104V152" stroke="#e6edf3" stroke-width="2" stroke-dasharray="4 4"/><path d="M284 104V152" stroke="#e6edf3" stroke-width="2" stroke-dasharray="4 4"/><text x="30.0" y="172" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="72.5" y="172" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="132.0" y="172" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="285.0" y="172" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><text x="370.0" y="172" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="200" y="192" font-size="15" fill="#a9b7c6" text-anchor="middle">days late</text><rect x="30" y="208" width="14" height="14" rx="3" fill="#34d399"/><text x="52" y="220" font-size="15" fill="#a9b7c6" text-anchor="start">1. nothing</text><rect x="30" y="230" width="14" height="14" rx="3" fill="#facc15"/><text x="52" y="242" font-size="15" fill="#a9b7c6" text-anchor="start">2. ask for a plan</text><rect x="30" y="252" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="52" y="264" font-size="15" fill="#a9b7c6" text-anchor="start">3. keep the letters</text><rect x="30" y="274" width="14" height="14" rx="3" fill="#c084fc"/><text x="52" y="286" font-size="15" fill="#a9b7c6" text-anchor="start">4. change the supplier</text></svg>
```

The test also exposes a useless colour. If the board does nothing different between green and amber, amber is decoration. The best-known case is in the next section: an orange alert that did not say what to do.

Choosing where an action pays, when the measurement wobbles and each mistake has a price, is the sum in [aula:execpainel]. Here the measurement is taken as certain, and the choice is where to cut.

## Amber has to fit the time it takes to react
Red says it is late. Amber exists so that red does not happen. So the distance between the two limits is not a matter of looks: it is the time the team has.

::: teorema The slack in amber
Suppose the delay grows by at most $g$ days a week. The report comes out every $T$ weeks, with a measurement taken $a$ weeks earlier, and an action takes $r$ weeks to have an effect. If the amber limit is $A$ and the red one is $V$, amber guarantees that the action arrives before the delay passes $V$ whenever
$$ V - A \ge g\,(T+a+r) $$
And, if the inequality fails, there is a case in which it does not.
:::

::: demonstracao
The worst case is the workstream that stood at $A$, still green, in the measurement used by one report, and starts to slip at the maximum rate. That report comes out $a$ weeks after the measurement. The next comes out $T$ weeks later and already shows amber, because its measurement was taken after the slippage began. The action takes another $r$. Between the measurement at $A$ and the effect, $a+T+r$ weeks go by, and the delay reaches at most $A+g(T+a+r)$. That does not pass $V$ when the inequality holds. In the case described the value is reached, and so it cannot be loosened.
:::

Put in Vale do Ipê's numbers. Amber starts at 5, red at 10: a slack of 5 days. The report is weekly, the measurement is almost a week old when the board reads it, and moving someone between workstreams takes three weeks. That is $1+1+3=5$ weeks. The slack protects only against workstreams that slip by up to **one day a week**.

A workstream that has **stopped** loses five working days a week. It crosses the whole of amber between one report and the next. To protect it, amber would have to start 25 days before red. That is impossible with red at 10.

The conclusion is not to move the number. It is to recognise that a yardstick of days was not made for stoppages. **A stopped workstream is an event, and is reported on the day it happens**, without waiting for Friday. Brazil's procurement law reached the same idea, as we will see further on.

## Only one rule meets three reasonable demands
"Takes the worst case to the top" may sound like a preference. It can be shown to be more than that. Suppose the board accepts only three colours at the top and makes three demands:

1. **No hidden red.** If any workstream is red, the top is red.
2. **No hidden amber.** If any is amber and none is red, the top is not green.
3. **No invented alarm.** The top is never worse than the worst workstream.

::: teorema The worst colour is the only way out
The only rule that meets the three demands, for any combination of colours, is the one that takes the worst colour to the top.
:::

::: demonstracao
There are three cases. If there is a red workstream, demand 1 forces the top to be red, which is the worst colour. If there is no red and there is an amber, demand 2 rules out green and demand 3 rules out red; amber is left, which is the worst. If all are green, demand 3 forces green. In every case the top is the worst colour. And the worst colour meets all three, by construction.
:::

The average, the weighted sum and the vote each violate at least one of them. That does not make them wrong for everything. It makes clear what is lost by using them, and obliges whoever proposes the average to say **which demand they are willing to give up**.

The table in the section "Watch it unfold" showed the price of all three together: with twenty workstreams, the top lives in the red. The demands are reasonable for a programme and expensive for a portfolio. There, the best thing is to let go of the idea of a single colour.

## Medicine tested the worst-sign rule, and it proved expensive
In British hospitals, each patient receives an alert score that adds up points from several vital signs: breathing, pulse, blood pressure, temperature. There were two rules for calling the doctor. Under the first, the **sum** reaches 5. Under the second, **a single sign** reaches the extreme, 3 points, even with a low sum. The second is our worst colour.

Stuart Jarvis and colleagues compared the two with almost a million sets of measurements. Patients with one extreme sign and a sum of 3 or 4 were at much lower risk than patients with a sum of 5: the odds of a serious outcome were about a quarter and a half of theirs. Calling the doctor for any extreme sign would raise the workload by 40%, and the serious cases found would rise by only 3%. The authors fear alarm fatigue and ask for the rule to be reviewed [@jarvis2015].

Does that contradict the theorem? No, and the reason helps you decide. The theorem starts from demands, and one of them is that no red is hidden. The hospital found that, there, the demand cost more than it was worth. Two differences separate the cases.

- **What is being added.** Vital signs measure the same body. Each brings a clue about a single state, and putting clues together is what you should do. Samir's workstreams are different things. A register that is on time is no clue that the notices arrived.
- **What is lost.** If one bed raises too many alarms, a doctor is missing from another. At the council, three workstreams exhaust nobody.

A criterion follows. **If the lines are signs of the same thing, add them up. If they are deliveries that different people depend on, take the worst.** Cost, schedule and morale of one small team look like signs. Notices, booking and register are deliveries.

::: limite What we read of this study
We read the abstract, in excerpts shown by the search. The data come from one English hospital group. The transfer to projects is the lesson's own, and nobody has measured what a false alarm costs your board.
:::

## The baseline that walks
Every delay is a difference between two dates: the one expected today and the one that was promised. The second looks like a fact. It is a field, and fields can be edited.

::: teorema The vanishing delay
If the promised date is changed $k$ times, by additions of $\Delta_1, \dots, \Delta_k$ days, then
$$ \text{delay counted from the first promise} = \text{delay shown} + \sum_{i=1}^{k}\Delta_i $$
In particular, a team that swaps the promise for the forecast at every report shows zero delay for ever.
:::

::: demonstracao
Let $F$ be the current forecast, $B_0$ the first promise and $B_i$ the promise after change $i$, with $B_i = B_{i-1}+\Delta_i$. Then $B_k = B_0 + \sum \Delta_i$. The delay shown is $F - B_k$. So $F-B_0 = (F-B_k) + \sum\Delta_i$. If at every report $B_k = F$, the delay shown is zero, and all the delay is in the sum.
:::

The proof takes three lines because the idea is bookkeeping. What it gives is the shape of the remedy. **Do not forbid changing the date. Publish both parts.** Scope changes, laws change, and keeping an impossible promise misinforms too. A workstream that says "2 days late; date changed 3 times, 41 days in total" has told the whole story.

| Report | Forecast | Promise in force | Delay shown | Changes so far | Since the first promise |
|---|---|---|---|---|---|
| March | 1 June | 1 June | 0 | 0 | 0 |
| April | 13 June | 13 June | 0 | 12 | 12 |
| May | 30 June | 30 June | 0 | 29 | 29 |
| June | 14 July | 12 July | 2 | 41 | 43 |

The numbers are invented. Look only at the middle column: zero, zero, zero, two. That is the column most reports show.

## Colour cannot be the only signal
The first pass wrote the word "red" beside the colour. There is a reason for that beyond courtesy. Many people do not separate red from green well. And reports are printed in black and white, projected with the lights on and read aloud by software.

The international accessibility recommendation for the web says, in criterion 1.4.1, that colour may not be the only visual means of conveying information. It is at level A, the most basic of the three [@wcag22]. A red dot on its own does not comply. A dot with the word, or with different shapes, does. The test takes a minute: print in grey and ask someone to find the red workstream.

## Brazilian law asks for more than a colour
Those who write about public works or programmes in Brazil do not get to choose everything. The Access to Information Act guarantees the right to information that is "primary, complete, authentic and up to date", and also to information on the monitoring and results of programmes and projects, with targets and indicators [@lai2011, art. 7, IV and VII]. And it requires general data for following programmes, actions, projects and works to be published online, without waiting for anyone to ask [@lai2011, art. 8, § 1, V].

"Primary" means collected at the source, without modification. A colour is the opposite of primary. The reading is the lesson's: in a public body, the colour may open the page, and the measurement must be behind it.

The Public Procurement Act went further and designed a good red. When a public work is stopped by an order or an impediment for more than a month, the administration has to publish a notice, on its website and on a visible sign at the site. The notice states **the reason, who answers for the interruption and the expected date of return** [@lei14133, art. 115, § 6].

Compare it with Samir's sheet. The fact, the cause, a person and a date. Only the request is missing, and the sign does not need it, because its readers are the neighbours. To know what applies to a real contract, consult a lawyer.

## The report sheet, filled in
This is Vale do Ipê's Friday with everything the lesson has gathered.

| Field | What to write |
|---|---|
| Top | Programme red, because of notices: 15 days. 1 of 3 workstreams. Third week. |
| Measured on | Thursday 12 June, 6 pm. Notices issued, counted in the new system. |
| Yardstick | March version, unchanged. Red above 10 days or 10% of budget. |
| Notices | Red. 15 days, 1% over budget. Date changed 0 times. |
| Booking | Amber. 7 days, 4% over. Date changed once, 10 days. |
| Register | Green. 0 days, 2% over. Date changed 0 times. |
| Forecast | Notices back under 10 days by 30 June: 6 chances in 10. Lígia, 12 June. |
| No number | The town's customer service bill goes to a vote in July. It may change the wording of notices. Samir, 12 June. |
| Request | Board decides by Friday 20 June whether the letters continue. Continuing costs 4,000 a week. |
| Since the last request | "Release one person from the register": met on 5 June. |

It is ten lines, and the last is the one most often missing elsewhere. A report that makes requests and never says what became of them teaches people not to ask. The forecast line is the only one with a chance, and it will be checked at the end of the month.

## One line per workstream, the same on the sheet, aloud and in the message
Samir's sheet serves people who read. In the same week, the director asks for the position aloud, in one minute, and communications copies a passage to the town's website. That is how three versions of the same project start to circulate. In the author's practice, each workstream fits in **one line with four fields**, and the same line serves all three places.

| Workstream | Next milestone | End date | Status | Depends on |
|---|---|---|---|---|
| Notices | 500 test notices delivered, 24 June | 18 July | Red, 15 days | The board, about the letters |
| Booking | Two centres booking in the new system, 27 June | 31 July | Amber, 7 days | Networks, to open the link to the centres |
| Register | Final load checked, 20 June | 4 July | Green | Nobody outside |

The **next milestone** is the field most often missing from reports. The end date is too far away for anyone to act on, and the colour does not say what comes now. The milestone is the next thing another person can see happen. If the sheet and the speech disagree, correct the line, not one of the texts. When a workstream says that something is done, the word carries its rung: "done in test" and "done in production" are different news, as [aula:dod] shows.

### Who changes the colour when the wait belongs to another team
The March yardstick measures days and budget. The author also agrees a trigger for dependencies: a workstream needs attention when **its next milestone needs another team, and that team has not yet replied**. The criterion looks neutral. Watch what it does to people.

Noêmia leads booking. On Thursday she writes "amber, waiting for networks". Aldo, who looks after networks, discovers the sentence in the meeting, in front of his own manager. "Nobody told me it was for now."

Both are right about something. Noêmia asked eight days ago, and the line shows that the delay did not begin in her team. Aldo has thirty requests in the queue, and hers arrived without a date. For one of them, the colour is protection. For the other, it is a public accusation he cannot answer.

| Route | What is gained | What is lost |
|---|---|---|
| Take the networks team's name off the sheet | The meeting is calm | The board does not know where it can help |
| Write it without warning | Pressure unblocks things quickly | Aldo starts to answer out of fear, and to hide the queue |
| Write it, with notice the day before | Aldo arrives with a date or with a reason | A day's wait, and friction settled the day before that the board never sees |

The town hall takes the third and writes three rules before the next report. **The fact:** a request made with a date, a milestone within ten working days and no reply. **Who changes the colour:** the owner of the workstream, after telling the other team. **The words:** "reply pending since 5 June", and never "networks will not cooperate". To make up for the loss, Samir counts each month how many waits were settled the day before. If there are many, the problem is the queue, and it deserves a line of its own.

### Saying whose work it is
On Tuesday the link opens. The coordinator announces: "we unblocked the network". The sentence is kind, and it erases two people. The exact version fits in the same breath: "Aldo's team opened the link on Tuesday; Noêmia ran the test that showed where it was closed".

Hardly anyone exaggerates out of vanity. Juliana Schroeder, Eugene Caruso and Nicholas Epley showed that the shares people claim to have done add up to more than 100%, and that the excess grows with the group. It shrinks when people first think about what the others did [@schroeder2016]. We read the abstract, and the studies are of article authorship and study groups. The step to the report is this lesson's: before speaking, run down the "depends on" column and say one name per line.

Exactness also works in your favour. "I proposed four wordings for the notices" tells people more than "I helped with the wording". And each person speaks about what is theirs. If the director asks Samir about booking, he passes the floor to Noêmia. If she is away, he reads the line, gives its date and offers to take the question to her. Anyone who reports other people's work every week becomes, in the board's eyes, the person responsible for it.

::: exercicio The line that accuses
You lead a workstream. The next milestone, six working days away, depends on the legal team. The request was made nine days ago, without a date. Write the four-field line, the message to the legal team the day before, and the sentence you will say if the board asks "whose fault is it?".
:::
::: solucao
**Line:** "Contract signed, the 20th; ends on 15 August; amber; depends on the legal opinion, reply pending." **The day before:** "Sofia, the workstream will show as amber tomorrow, because the 20th depends on the opinion. I sent my request without a date, and that is my mistake. Do you have a forecast, or would you rather I took the question of priority to the board?" **In the room:** "The request went out without a deadline. Today's question is whether this opinion goes ahead of others."

**Marking, from 0 to 5.** The line has a milestone another person can see (1). The message arrives before the meeting and offers a way out (2). You own the date you left out (1). The answer hands the board a choice of priority, without naming a culprit (1).
:::

**One step up.** A principal notices that publishing other people's status gives power, and hands that power back: each owner writes their own line. A director reads the last column from top to bottom. If four workstreams are waiting for the same team, the sheet has not found a bad team. It has found a decision about capacity or priority that only the board can take, and that nobody has asked of it clearly. What she does not do is count ambers per team: the month after, nobody would write down whom they depend on.

# quebre
## The PAC stamp: late, change the date, adequate again
PAC published periodic progress reviews with a stamp on every project: "adequate", "attention" or "worrying". The TCU wanted to know whether the stamp mirrored reality. The teams auditing the works redid the classification, following the official method as faithfully as they could.

What came up was the baseline that walks. The end date of a work, which decides whether it is on time, could be altered for the purposes of the classification **even when the contract still carried the old date**. Each delay could be offset by an adjustment to the date, and the project stayed out of "attention" and "worrying". The author of the account, an official of the Court, concludes that the classification was undermined as a means of communicating with society [@victer2011, p. 81].

Notice what he does not say. He accuses nobody of lying. He says the method **allowed** it. A yardstick that allows the adjustment does not need bad faith to fail; it needs haste and an outdated date in the system.

The problem did not stay in the 2000s. In its 2019 diagnosis of stalled works, the same Court recorded that a work could go from "late" to "early" or "normal progress" after a revision of the schedule [@tcu1079, p. 7]. And in the United States, the GAO found an agency that reset the cost and schedule baselines of its investments every year, which raised the risk of a variance passing unseen [@gao2016, p. 7].

Two countries, two systems of oversight, the same failure. The identity in the previous section explains it better: with only one part on the sheet, the other disappears.

::: limite The source and where it stands
The account of PAC is by an official of the body that audited the programme, published in that body's own journal. It covers the period from 2007 to 2010. It does not say how many stamps would change under the contract date, and we did not find that number.
:::

## Whose difficulty it was to know
Magda de Jesus worked in the PAC situation room at the Caixa Econômica Federal, a state bank, and made it the subject of her master's dissertation. She interviewed eight people, coordinators and their deputies. She asked what most got in the way of obtaining information, on a scale from 1, "never happens", to 4, "always happens".

The most frequent obstacle was information that could not be had from whoever took the funds, usually town councils and states: a mean of 3.25. Next came the field left blank in the system: 3.0. Irrelevant information came last, at 1.88 [@jesus2010, p. 167-168].

It is eight people in one place, and the author was part of the team. Even so, the picture corrects a common image. The room imagined as a command centre spent much of its time **chasing the data**. Before discussing the colour, ask where the measurement comes from and who gains anything by filling it in.

## More than half the works had stopped, and then they had not
When is a public work "stalled"? In 2019 the TCU showed that nobody gave the same answer. It analysed 38,412 contracts from five sources and counted 14,403 stopped, 37.5% [@tcu1079, p. 7-8]. It recommended a single concept. Among the criteria suggested was a numerical one: more than 90 days without a new measurement of the work done [@tcu1079, p. 6].

The criterion entered a federal regulation in 2021. A work with no measurement report for 90 days began to count as stalled [@port17951, art. 2, sole paragraph, III]. By the standards of this lesson it is an exemplary yardstick: written beforehand, numerical, the same for everyone.

In April 2025, the Court's dashboard showed 11,469 stalled works out of 22,621, or 50.7% [@tcu2025]. And then the yardstick was challenged. According to a news report that spoke to officials at the Court, some of the works were still going on; what had stopped was the record. In remote places the report took time, and an inspection could take months. Other works had been abandoned for good by states and towns, and came to be classified as cancelled. Among the PAC works, the stalled share fell from 62.7% to 6.8% in a year. The news report is explicit: the fall does **not** mean that all of them were resumed [@icl2026].

In December 2025, the government revoked the 90-day criterion [@port10879, art. 2]. What remained were those that depend on someone declaring it: the agency, the contractor, whoever receives the funds, or a decision by a court or an oversight body [@port17951, art. 2, sole paragraph, III].

Who was right? Both sides, about different things.

- The numerical criterion confused **silence with stoppage**. It gave false alarms where record-keeping was poor. It is the expired colour from the section "Watch it unfold", only painted red instead of grey.
- The declared criterion swaps that error for another. The Court itself had already warned: there are works making tiny progress that are listed as under way, and the stoppage goes unrecorded [@tcu1079, p. 5]. Without the count of days, the one who reports is the one with a reason not to.

```svg alt="Table of two rows and two columns crossing work that goes on or has stopped with whether a report was filed" legenda="The 90-day criterion looks only at the column. It is right in two cells and wrong in the other two, one in each direction."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="148" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">report filed</text><text x="300" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">90 days, no report</text><text x="14" y="70" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Work</text><text x="14" y="88" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">goes on</text><rect x="84" y="38" width="146" height="72" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="157" y="70" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">in progress</text><text x="157" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">right</text><rect x="236" y="38" width="146" height="72" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="309" y="70" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">stalled</text><text x="309" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">false alarm</text><text x="14" y="154" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Work</text><text x="14" y="172" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">stopped</text><rect x="84" y="122" width="146" height="72" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="157" y="154" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">in progress</text><text x="157" y="175" font-size="15" fill="#e6edf3" text-anchor="middle">hidden stall</text><rect x="236" y="122" width="146" height="72" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="309" y="154" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">stalled</text><text x="309" y="175" font-size="15" fill="#e6edf3" text-anchor="middle">right</text><text x="200" y="226" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Proposal: “no news for 90 days”</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">a state for the right column, until someone goes to look</text></svg>
```

From this the lesson draws a design that, from what we read, neither side adopted in full. **Three states instead of two**: under way, stalled and **no news for 90 days**. The third does not accuse the work. It accuses the data, and leads to a phone call. And a change of yardstick calls for a line in the series: "from here on, another criterion; under the old one there would be so many". Without it, anyone can announce that the works are back, or that someone doctored the number, and nobody can show which of the two is true.

## The United Kingdom changed scale, and 63 projects changed colour because they had to
Until 2021, Britain's major projects were rated in five colours: green, amber/green, amber, amber/red and red. From the 2022 report on, there were three. The body responsible published how many projects went from each old colour to each new one [@ipa2022, p. 17].

The table counts 52 projects that "improved", 65 that stayed the same and 34 that "worsened". The text remarks that the average rating improved slightly [@ipa2022, p. 16-17]. It looks like good news. Redo the sum, separating where each project started.

| Colour in 2021 | Red in 2022 | Amber | Green | Could it stay the same? |
|---|---|---|---|---|
| Red | 2 | 5 | 0 | Yes |
| Amber/red | 9 | 31 | 1 | **No** |
| Amber | 5 | 63 | 8 | Yes |
| Amber/green | 1 | 16 | 7 | **No** |
| Green | 0 | 3 | 0 | Yes |

Projects in one of the two abolished colours were forced to change. There are 65 of them. Of these, one went from amber/green to red and another from amber/red to green, leaps that the scale alone does not explain. The other 63 went to one of the neighbouring colours, the only destination possible without a leap. Of the 86 colour changes published, **63 are in that group**. They may contain real improvement, real decline or neither, and the table cannot tell.

Now look only at the projects that could have stayed the same, which by coincidence also number 86: 13 improved, 8 worsened, 65 stayed. The gap between 13 and 8 is of the size that chance produces ($p \approx 0.38$ in a sign test).

```svg alt="Five boxes for 2021 joined to three for 2022 by bands of different widths" legenda="The width shows how many projects took that path. The coloured bands leave the two colours that ceased to exist: none of those 65 projects could stay the same. Only projects with a colour in both years."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="70" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2021</text><text x="330" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2022</text><path d="M134 53C200 53 200 78 270 78" fill="none" stroke="#64748b" stroke-width="1.5" stroke-opacity="0.45"/><path d="M134 53C200 53 200 153 270 153" fill="none" stroke="#64748b" stroke-width="1.5" stroke-opacity="0.45"/><path d="M134 103C200 103 200 78 270 78" fill="none" stroke="#fb923c" stroke-width="2.2" stroke-opacity="0.75"/><path d="M134 103C200 103 200 153 270 153" fill="none" stroke="#fb923c" stroke-width="7.8" stroke-opacity="0.75"/><path d="M134 103C200 103 200 228 270 228" fill="none" stroke="#fb923c" stroke-width="1.5" stroke-opacity="0.75"/><path d="M134 153C200 153 200 78 270 78" fill="none" stroke="#64748b" stroke-width="1.5" stroke-opacity="0.45"/><path d="M134 153C200 153 200 153 270 153" fill="none" stroke="#64748b" stroke-width="15.8" stroke-opacity="0.45"/><path d="M134 153C200 153 200 228 270 228" fill="none" stroke="#64748b" stroke-width="2.0" stroke-opacity="0.45"/><path d="M134 203C200 203 200 78 270 78" fill="none" stroke="#a3e635" stroke-width="1.5" stroke-opacity="0.75"/><path d="M134 203C200 203 200 153 270 153" fill="none" stroke="#a3e635" stroke-width="4.0" stroke-opacity="0.75"/><path d="M134 203C200 203 200 228 270 228" fill="none" stroke="#a3e635" stroke-width="1.8" stroke-opacity="0.75"/><path d="M134 253C200 253 200 153 270 153" fill="none" stroke="#64748b" stroke-width="1.5" stroke-opacity="0.45"/><rect x="8" y="34" width="126" height="38" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="71" y="51" font-size="15" fill="#e6edf3" text-anchor="middle">Red</text><text x="71" y="68" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">7</text><rect x="8" y="84" width="126" height="38" rx="6" fill="#17202c" stroke="#fb923c" stroke-width="2"/><text x="71" y="101" font-size="15" fill="#e6edf3" text-anchor="middle">Amber/Red</text><text x="71" y="118" font-size="15" fill="#fb923c" text-anchor="middle" font-weight="700">41</text><rect x="8" y="134" width="126" height="38" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="71" y="151" font-size="15" fill="#e6edf3" text-anchor="middle">Amber</text><text x="71" y="168" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">76</text><rect x="8" y="184" width="126" height="38" rx="6" fill="#17202c" stroke="#a3e635" stroke-width="2"/><text x="71" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">Amber/Green</text><text x="71" y="218" font-size="15" fill="#a3e635" text-anchor="middle" font-weight="700">24</text><rect x="8" y="234" width="126" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="71" y="251" font-size="15" fill="#e6edf3" text-anchor="middle">Green</text><text x="71" y="268" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3</text><rect x="270" y="59" width="122" height="38" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="331" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">Red</text><text x="331" y="93" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">17</text><rect x="270" y="134" width="122" height="38" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="331" y="151" font-size="15" fill="#e6edf3" text-anchor="middle">Amber</text><text x="331" y="168" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">118</text><rect x="270" y="209" width="122" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="331" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">Green</text><text x="331" y="243" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">16</text><text x="200" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">coloured: came from a colour that was dropped</text></svg>
```

The report deserves credit on two counts. It published the table that makes this sum possible. And it warned that the record number of red projects that year was mostly due to the change of scale [@ipa2022, p. 14]. The lesson is not that someone hid something. It is that **a series of colours does not survive a change of yardstick**, even with good will. If you need to change, rate the same projects on both scales for a period. It costs one round of work and saves the comparison.

## Red grew because green left
In March 2025, 31 of Britain's major projects were red. A year later, 34. Leaving out the exempt ones, the red share went from 31 in 196 to 34 in 172: from 15.8% to 19.8% [@nista2025, section 5; @nista2026, section 8].

Did the projects get worse? The portfolio lost 42: 3 red, 21 amber, 17 green and 1 exempt [@nista2026, section 8.5]. Projects that finish tend to finish well. If none of those that stayed had changed colour and nobody had joined, the red share would already have risen to 28 in 155, or 18.1%. More than half of the rise comes from departures alone. The report itself says the increase reflects the make-up of the portfolio more than a decline.

The same effect misleads in the other direction. A company that closes its bad projects sees its portfolio turn greener without any project improving. The antidote is to follow **the same projects** from one date to the other, and to count separately those that joined and those that left. And there is a warning for anyone who will use the series: in April 2026 the portfolio was cut to about 80 projects [@nista2026, foreword]. Next year's red share will change because of that.

## A whole state left black by decree
During the pandemic, the state of Rio Grande do Sul painted its regions every week with four flags, from yellow to black. There were 11 health indicators, and each colour came with rules for shops, schools and transport. It was a detailed, public yardstick.

Carlos Stavizki Junior, Carolina Faccin and Paulo da Silva followed 50 weeks of the model in the town of Santa Cruz do Sul. From February to April 2021 the state lived through its worst moment, with no free intensive care beds for almost the whole of March. The town was under the black flag from the 40th to the 49th week. In the 50th, it went back to red. The authors are direct: the return represented **a change in the indicators used by the government**, and not a direct reflection of fewer cases or more beds. It met requests to reopen schools and nurseries [@stavizki2022, p. 985-986].

The decision to reopen may have been defensible. Closing schools does harm too, and an elected government weighs one harm against the other. What was lost was the chance to say so clearly: "the risk is still extremely high, and we have decided to reopen schools for these reasons". By changing the colour instead of announcing the exception, the decision disguised itself as a measurement. The authors judge that the change tends to reduce people's trust in the model [@stavizki2022, p. 986].

It is the coordinator of Vale do Ipê with a whole state. **When the action tied to a colour becomes too expensive, all the pressure goes to the colour.** The heavier the automatic consequence, the stronger the temptation to move the yardstick. Whoever designs the report can ease this by creating a written exception, with an owner and an end date, as in [aula:apetite]. The colour stays where the measurement put it, and the exception owns what it decided.

## The orange that did not say what to do
In 2002, the United States created a terrorism alert in five colours. The GAO asked federal agencies and states what they did when the country went from yellow to orange. Most of the federal ones replied that they already worked at a high level of security and changed little. The states varied a great deal. The common ground was the complaint: in general, they received no specific information about the threat and no guidance on what to do [@gao2004, p. 5].

One of them said that, not knowing where the risk was, it applied measures at **every** facility, spreading the effort instead of concentrating it [@gao2004, p. 22].

By the theorem of the lossless yardstick, the failure has an address. The same colour covered situations that called for different actions, and the information that told them apart did not come with it. The report recommended what specialists in risk communication ask of a warning: more than one channel, in time, with the specific threat and what to do. Swap "threat" for "delay" and the list works for Friday.

A Swiss experiment supports that list. Philippe Weyrich and colleagues showed severe weather warnings with and without two pieces of information: the expected impact and the advice on what to do. Together, they improved understanding and the intention to act. On its own, the advice helped with both; the impact, only with the intention [@weyrich2018]. We read the abstract, and intention in a questionnaire is not action in the rain. Even so, it is the best evidence we found for the habit of ending the red line with a request.

## When almost everything is green
Between 2009 and March 2012, the United States Department of Defense did not rate any of its technology investments on the dashboard as high or moderately high risk [@gao2016, p. 6]. Later, it explained that everything it does is inherently risky and that its ratings measured risk **relative** to that baseline [@gao2016, p. 13-14].

The argument has a serious side. Comparing a satellite with a holiday booking system on the same yardstick is unfair. But the dashboard was public and shared by every agency. Anyone reading "green" had no way of knowing that there it meant "no riskier than what is normal for us". A yardstick of your own is legitimate. A yardstick of your own with everyone else's key misleads.

There is an opposite error, less often discussed. Officials at another department said that managers sometimes **exaggerated** the score of a risk to get the attention of management [@gao2016, p. 14]. Red became a call for help. That is a sign that the request has no field of its own, or that nobody answers what comes in it.

## Does publishing the colour spoil the colour?
People who run projects often say that, if the report is public, nobody will write the truth in it again. The claim went to court.

In 2012, one citizen asked for the risk and issues registers of Universal Credit, a British social benefits programme. Another asked for a review of the project. The department refused: for fear of disclosure, civil servants would soften what they write. The case went back and forth, and in 2016 the tribunal ordered the release of all three documents. It found the prediction of changed behaviour speculative. The department's own witness knew of no change after similar releases. And it counted in favour of disclosure that the official picture at the time was very different from what later came to light [@tribunal2016, paragraphs 32, 63 and 68].

A tribunal decides a case; it does not measure an effect. On the other side is the research by Mark Keil and colleagues on projects under scrutiny, in which auditing and defensive reporting fed each other [@keil2014]. Both may be right. What differs is what happens to the person who writes. The release, months later, of a working document is not the same as a weekly demand that threatens a job.

The British government adopted a middle way: it publishes the colours six months late, so that departments have time to act [@nao2014a, p. 8]. The price is that the public always looks at an old colour.

## Who pays
**Whoever writes the report.** Samir spends hours a week and gains nothing if the colour is right. If it is red, he gains a difficult meeting. Remove a field for every new field.

**The most visible workstream.** The yardstick sees what is counted. A team that answers the phone has a queue measured in seconds; one that negotiates with the union has no number at all. The first turns red more often for being more measurable.

**The resident waiting for the notice.** She is not on the sheet. The red on notices means that someone missed an appointment at the clinic. Write the effect in a sentence, at least on the red line: "about 900 people with no confirmed time this week". The number is invented, and the field ought to exist.

**The person behind the colour.** "Samir is red" is something people say in meetings. The workstream is red. Once the colour moves into the person, they learn to pick workstreams that stay green.

# agora
## Exercises, from the red line to the proof
::: exercicio 1. Separate the layers
Classify each sentence as measurement, yardstick, colour, forecast or judgement. (a) "Two of the five modules had been accepted by Tuesday." (b) "We are amber." (c) "More than three serious defects open is red." (d) "We close in August." (e) "The new head of department does not like the project."
:::

::: solucao
(a) Measurement, with a date. (b) Colour, with no measurement and no yardstick: nobody can check it. (c) Yardstick. (d) Forecast with no chance; it may also be a promise, and it is worth asking which. (e) Judgement. It may be the most important fact on the sheet. It goes in the field with no number, signed, written so that the head of department could read it: "the project's priority will be reviewed by the new administration".
:::

::: exercicio 2. How many workstreams can the rule bear?
The board accepts red at the top in up to 30% of weeks. Each workstream is red in 5% of them, independently. How many workstreams fit under the worst-colour rule?
:::

::: solucao
We need $1-0.95^n \le 0.30$, that is, $0.95^n \ge 0.70$. Since $0.95^6 \approx 0.735$ and $0.95^7 \approx 0.698$, **6** fit. With seven, the top passes 30% by a little. If the workstreams depend on each other, the sum changes: when reds come together, more workstreams fit, and each red at the top means more.
:::

::: exercicio 3. Find the date that walked
A report shows: January, 3 days late; February, 0; March, 4; April, 1. The footnotes say the promised date was put back 15 days in February and 20 days in April. What is the delay each month since the first promise? What did the board conclude, and what should it have concluded?
:::

::: solucao
Add the changes made up to each month. January: 3. February: $0+15=15$. March: $4+15=19$. April: $1+35=36$. The published column suggests a team that wavers near zero and recovers twice. The other shows a delay that never shrank and grew by more than a month in three. The two "recoveries" were changes of date. They may have had good reasons, and the reasons should be on the sheet.
:::

::: exercicio 4. Design the amber
The report is fortnightly. The measurement is a week old when it arrives. Hiring help takes four weeks. Workstreams slip by up to two days a week. Red is at 20 days. Where does amber start? And if the board insists on amber only from 12?
:::

::: solucao
The slack must be at least $g(T+a+r) = 2\,(2+1+4) = 14$ days. Amber starts at $20-14 = 6$ days. With amber at 12, the slack is 8, which gives $8/2 = 4$ weeks for three things that add up to seven. Three weeks have to go: a weekly report ($T=1$) saves one, a same-day measurement ($a \approx 0$) saves another, and a support contract signed in advance may cut the four to three. The board can have amber at 12, as long as it pays for those changes.
:::

::: exercicio 5. Did it improve or not?
In 2013, 122 major British projects had a rating in both consecutive years: 27 improved and 32 declined [@nao2014, p. 11]. The auditor wrote that the rating of ongoing projects declined slightly [@nao2014, p. 5]. Assess the sentence.
:::

::: solucao
$122-27-32 = 63$ stayed the same. Among the 59 that changed, if going up and going down were equally likely, an imbalance of 32 to 27 or greater would appear about 60% of the time (two-sided sign test). The sentence describes the count well and does not support a trend. The auditor, though, has a better argument a few pages later: projects that mature and receive support **should** improve, and they did not. The fair comparison is not with zero, but with what was expected.
:::

::: exercicio 6. Prove it: the average is never the worst case, except in one case
Let $x_1,\dots,x_n$ be the delays of the workstreams. Prove that the average is smaller than the largest delay, unless all are equal. Use this to show that no yardstick applied to the average meets the demand "no hidden red" without inventing alarms, when there are at least two workstreams and the smallest possible delay is zero.
:::

::: solucao
Let $M$ be the largest. Each $x_i \le M$, and the sum is at most $nM$, with equality only if all are $M$. So the average is at most $M$, with equality only in that case.

For the second part, let $V>0$ be the limit for red. Take one workstream with a delay of $V+e$, with $0<e<V$, and the other $n-1$ at zero. The average is $(V+e)/n \le (V+e)/2 < V$. There is a red workstream, and the average does not pass the limit.

And if the average used a lower limit, $V'$? With $n$ workstreams all at one value between $V'$ and $V$, the average would pass $V'$ with no red workstream, and the top would invent an alarm. Never to hide, $V'$ would have to be at most $V/n$. Never to invent, at least $V$. With $n \ge 2$ the two are incompatible.
:::

## A qualifying case: the portfolio that improved
::: exercicio The case
The fictional hospital network Água Clara has 24 projects. The board receives two sheets, one from January and one from July.

| | January | July |
|---|---|---|
| Projects | 24 | 20 |
| Red | 6 | 3 |
| Amber | 8 | 7 |
| Green | 10 | 10 |

The director of projects wrote: "We have cut the reds by half". In the annexes, the board finds the following.

- Four red projects were closed in March, for lack of funds. No new project joined.
- In April, the limit for red went from 10 to 15 days late.
- Two projects that are amber today are 12 and 13 days late. In January one of them was amber, at 9; the other was red, at 11.
- The electronic patient record is green. Its delivery date was put back twice in the half-year, 60 days in total.
- The pharmacy system is green, with a measurement from February.
- The head nurse sent an email in June: "the patient record will not work on the night shift, and nobody has answered me".

On Thursday the board decides whether to release the second half of the funds for the patient record. Write, in up to one page: what happened to the reds, the sheet the board should have received and the recommendation for Thursday.
:::

::: solucao A defensible answer, with comments
**What happened to the reds.** There were 6. Four left through closure, leaving 2. One of the two is the project that was at 11 days and is now at 13: on the old yardstick it would still be red, and it turned amber on the new one. That leaves 1 of January's reds. Today there are 3, so at least 2 turned red during the half-year. On January's yardstick, July's reds would be 5: today's 3 plus the ones at 12 and 13 days.

| | January, 10-day yardstick | July, 10-day yardstick |
|---|---|---|
| The same 20 projects, red | 2 | 5 |
| Closed in the half-year | | 4, all red |

The sentence "we have cut by half" is right as a total. Among the projects that continue, the reds went from 2 to 5. **Closing four projects may have been the best decision of the year**, and deserved to be told as a decision, and not as an improvement.

**The sheet.** At the top: "5 of 20 red on the old yardstick, 3 on the new; 4 closed for lack of funds". The patient record appears with both parts: delay shown, zero or whatever it is; date changed twice, 60 days. The pharmacy appears in grey, "no measurement since February". The email goes in the field with no number, with its date and the answer it receives.

**For Thursday.** Do not release blindly and do not veto blindly. Ask for three things by Wednesday: the head nurse in the room or a visit to the night shift, the cause of each postponement, and the current measurement of what has been accepted by those who use it. If none of that fits by Wednesday, releasing a small part, with a new date, costs less than deciding on the green.

**Where another good answer would differ.** Someone may defend the 15-day limit: 10 may have produced reds nobody acted on, and the theorem of the lossless yardstick supports changing it. The disagreement is good if it comes with the two counts side by side. Someone may prefer to veto the funds, because of the risk to patient safety at night; they then need to say what an idle team costs. What cannot be defended is releasing because it is green.
:::

::: exemplo Marking criteria
**Clear pass:** separates closure, new yardstick and real change, with the sums; deals with the grey; gives the email somewhere to go without treating it as proof; recognises the merit of closing. **Pass:** finds the change of yardstick and the date that walked, and recommends something the board can do by Thursday. **Not yet:** accuses the director of fraud, which no annex shows, or accepts the fall from 6 to 3 as an improvement.
:::

## A research project that fits in one semester
**Question.** Does showing the total of rescheduled days beside the delay change the decision of whoever reads it?

**Method.** An experiment with fictional reports. Half the people receive the sheet with the current delay. The other half receive the same sheet with the column "date changed". Everyone decides whether to release funds, ask for an explanation or visit the team. Also assign at random whether the person "chose" the project or inherited it, as in the pizza study.

**Data.** The choice, the reading time and one sentence with the reason. Register the plan before collecting. To find a difference between 50% and 65% with 80% power takes about 170 people per group.

**Threats to validity.** A scenario is not a meeting. People taking part in research read more carefully than someone with twelve reports in the queue. And the new column may change those who **write**, which this design does not measure. For that, an organisation would have to adopt the column in some of its teams, drawn at random.

# lembrar
## What is firm and what is still a bet
**Proven, within the premises.** The worst colour is the only rule that hides no red, hides no amber and invents no alarm. A yardstick loses nothing only when the action is the same within each colour. Swapping the promise for the forecast zeroes any delay shown. Each week of confirmation calms the colour and keeps it in the red for longer.

**Measured, in a narrow context.** Painting the report made managers slightly more generous in a fictional scenario. A summary at the top took about a fifth of the attention away from the detail, with students. Ratings given by those who answer for the investments were below the risk an auditor saw in 60 of 95 cases.

**Reported in official documents and articles.** The PAC stamp, the 90-day criterion, the British change of scale, the flags of Rio Grande do Sul. They are cases chosen because they teach something. They do not say how often these failures occur.

**The lesson's choice.** Separating the calculated colour from judgement, publishing both parts of the delay and painting grey what has expired. These are inferences from what is above. In this search we did not find a study that had tested the set.

## Three discussions that continue
**Calculate or judge.** Those who calculate give transparency and lose what has no number. Those who judge see more and are open to more pressure. The United Kingdom uses a mixed arrangement: the rating comes from whoever leads the project, unless it has had an independent review or active support from the central body in the previous six months; then the outside rating counts [@nista2026, section 8]. So the same table brings together ratings from two origins. Knowing which is which would help the reader.

**Should a machine give the colour?** The British body has begun to use an artificial intelligence tool that flags projects at risk of turning red, and says it has already proved helpful [@nista2026, section 8]. That is the assessment of those who built it, with no number published in the passage we read. The questions in [aula:goodhart] come back in full: what will teams do once they know which fields the machine looks at?

**Does better reporting improve the project?** Charalambos Iacovou, Ronald Thompson and Jeff Smith surveyed 561 project managers. Better reports went with better-performing projects, and a positive gloss worsened the quality of the report. The power of the recipient, trust in that person and the quality of their communication influenced how much gloss was applied [@iacovou2009]. We read the abstract. It is a questionnaire, at a single moment: a project that is going well is also more pleasant to report candidly.

## Open questions and how to investigate each one
::: aberto Does painting help when a request comes with it?
The 2026 study painted a whole table, with no request, and the author encourages more research on how such reports are designed [@bauch2026]. **Question:** does the favourable effect of colour vanish when only the bad line is painted and brings a decision to take? **Method:** repeat the scenario with those two variations. **Threat:** a small effect calls for a large sample; with hundreds of people it barely shows.
:::

::: aberto Is the lost detail missed?
The authors of the gaze study say there was no right answer in their task, and ask for new versions with other groups [@hohensinn2025, p. 16-17]. **Question:** do those who read the summary decide worse, or decide equally well with less effort? **Method:** build cases in which the detail changes the right answer, and measure how often people get it. **Threat:** if the detail matters in every case, people learn to look for it.
:::

::: aberto Which stoppage criterion makes fewer mistakes?
Brazil has had two criteria for the same work in five years. **Question:** among the works flagged for 90 days without a measurement, how many had actually stopped? **Data:** the public register, with a sample visited or photographed. **Threat:** a work that is being visited tends to gain people on the day of the visit.
:::

## What would make the lesson change its conclusion
If an experiment in real organisations showed that putting the measurement beside the colour changes no decision at all, the second column would be work without return. If teams that publish rescheduled days began to promise padded dates, the remedy would have created another disease, and the two would have to be weighed. And if boards decided better on the judgement of one experienced person than on the yardstick, the advice to separate the two fields would shrink to "use the yardstick only when there is no such person".

## For Monday
1. Take your team's latest report. Beside each colour, write the measurement and its date. Where you cannot, paint it grey.
2. Ask those who receive it: "what do you do differently when it is amber?". If the answer is "nothing", delete the amber or change the limit.
3. Create the column "date changed: times and days". Fill it in backwards as far as there are records.
4. Give the measurements and the yardstick to two people and compare the colours.
5. Choose an event that does not wait for Friday: a stopped workstream, a supplier that has left, exposed data.
6. Open the next report with what became of the previous request.

## When not to use colours
With two or three workstreams, write three sentences. In a crisis, the weekly sheet arrives late, and the subject belongs to [aula:primeirahora]. When the measurement does not exist yet, the colour pretends that it does: say "we do not know, and will know on such a day". And when red is going to be used to dismiss someone, the sheet will be lying within a few weeks. Mend that before choosing the limits.
