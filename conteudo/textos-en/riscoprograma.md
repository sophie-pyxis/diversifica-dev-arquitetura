# ideia
## The question on the sheet is a thought experiment with a hidden rule
"If we deliver everything on time and as requested, does this risk still exist?" The question asks you to imagine a world that has not happened yet and compare it with today's. Statisticians call that a **counterfactual**. A counterfactual only has an answer once you have said what changes and **what stays the same**.

That is where the question can mislead. There are two ways to imagine the festival opening on the right day. In the first, the work fitted into the time. In the second, it did not, and the team skipped the tests. Both worlds meet the date. In the first, the chance of selling the same seat twice is what it always was. In the second, it is far higher. Anyone who answers "the delay disappears" without saying which world they mean may be swapping one risk for another.

::: definicao Product risk and programme risk, in this lesson
Call **clean delivery** the world in which everything arrives on the date, with the agreed scope and **with the work that was planned, testing included**. **Product risk** is the loss you still expect in the clean delivery. **Programme risk** is the difference between the loss you expect today and that one. The two parts add up to the total, because the second is defined as whatever is missing to reach it.
:::

The words "testing included" are this lesson's addition to the question from the first pass. Without them, the separation rewards whoever cuts. With them, the cut shows up in the right place: a programme action that **increases** product risk. The sums are in "Watch it unfold".

## A defence manual separates by nature and by control, and we separate by disappearance
The United States Department of Defense publishes a risk guide for its acquisition programmes. The 2023 edition divides risks into three groups [@rio2023, p. 12-13].

- **Technical**: may stop the end item from working as intended. It comes from requirements, engineering, integration, testing, manufacturing, training.
- **Programmatic**: not technical, and generally within the control or influence of whoever runs the programme. It comes from estimates, planning, execution, communication and contract design.
- **Business, or external**: not technical, and born outside the programme office or beyond its control. It comes from dependencies, funding, priorities, regulation and markets.

Compare that with Marta's sheet. "Selling the same seat twice" is technical in both systems. "New requests every week" is programmatic if the person in charge can refuse them, and external if not. "The payment team running late" is external in the guide, because it depends on another team. In our question, the last two fall into the same box.

The guide uses two criteria at once: the **nature** of the problem and the **control** over it. Our question uses one: what happens to the risk when the delivery comes out clean. The control criterion tells you **whom to escalate to**. The disappearance criterion tells you **what kind of action works**. Neither replaces the other, and a good sheet has both columns.

The guide itself warns that the border leaks. A risk often spans categories: the cause may be technical, and the technical deficiency creates cost and schedule risks [@rio2023, p. 13]. This lesson goes further and shows the return journey: the schedule creates technical risk too. The families of architecture risk, including the classic taxonomy from the Software Engineering Institute, are in [aula:riscoarq].

## The separation came out of an argument about success
Before they could separate risks, project scholars had to separate **successes**. If there is only one success, there is only one risk.

In 1988, Anton de Wit argued that the success of a project and the success of managing it are different things. We read the argument in Gabriel Fernandes's thesis, which summarises it: the best measure would be the objectives, which are many and change with the person involved, the phase and the level of management [@fernandes2022, p. 46]. In 1999, David Baccarini gave the idea the shape it kept. He starts from the logical framework, a method that arranges objectives on four floors: goal, purpose, output and input. **Product success** deals with the top two. **Project management success** deals with the bottom two [@baccarini1999]. We read the abstract of his paper.

The four floors help you read the festival's sheet.

| Floor | Question | At the festival | Typical risk |
|---|---|---|---|
| Goal | What is all this for? | More people at the theatre | The audience vanishes even with a perfect system |
| Purpose | What does the delivery make possible? | Buying without queueing | The screen confuses |
| Output | What gets finished? | The ticketing system | Payment runs late |
| Input | What gets spent? | People, time, money | The team loses someone |

The placing of the examples is ours. Look at the first row. The system can arrive on the day, work as requested and bring nobody to the theatre. That risk also survives the clean delivery. So the lesson leaves it on the product side, with a warning: a confusing screen is treated by the people who design, and a wrong goal by whoever decided to build the system. A third question separates the two: **"if it works as requested, whose life gets better?"**. The answer in money belongs to [aula:valor].

Fernandes's thesis shows that the separation is still unsettled. He examined the field's journals and concluded that the most used scales put the question about success to project managers. The other dimensions are acknowledged in the text and not measured directly [@fernandes2022, p. 6]. The person who answers for the date is also the one who says whether it went well.

## Software research reached the same division by another road
In the 1990s, Sarma Nidumolu studied 64 software projects, in banking and elsewhere. He proposed a middle piece, **residual performance risk**: how hard it is to estimate, already in the later stages, how the project will turn out. Project uncertainty raised that risk, and both made performance worse. Vertical coordination, done by people with authority such as managers and committees, reduced both [@nidumolu1995]. We read the abstract. The idea that matters here: the doubt left **near the end** is a quantity of its own, and not a remnant of the doubt at the start.

In 2004, Linda Wallace, Mark Keil and Arun Rai measured six dimensions of risk in software projects. They grouped them into a social subsystem, a technical subsystem and project management. Their model found an order: social risk influences technical risk, which influences management risk, which influences performance [@wallace2004]. It is an exploratory model, and we read only the abstract. Even so, it goes against a habit. A risk sheet tends to treat the schedule as an **origin**. In this study, management risk appears as the last link before the result.

Janne Ropponen and Kalle Lyytinen surveyed managers and extracted six components of risk. The first is scheduling. Then come functionality, subcontracting, requirements, resource usage with performance, and personnel. Systematic attention to risk was linked to the scheduling, requirements and personnel components [@ropponen2000]. The abstract does not say the same of the other three. One possible reading, and it is the lesson's: risk management, as practised, protects the delivery better than the thing delivered.

And Henri Barki, Suzanne Rivard and Jean Talbot followed 75 projects over time. The best way to run a risky project depended **on what was being called success**. When the criterion was meeting the budget, the risky projects that did well had a lot of internal integration and a lot of formal planning. When the criterion was system quality, they had a lot of user participation [@barki2001]. Here, with data, is the reason to separate the two risks: **they call for different remedies**. Better planning does not mend the screen. Showing the screen does not mend the plan.

## Brazilian law already has a name for each one
If you commission a building and receive it late, you have one problem. If you receive it on the date with a defect, you have another. The law does not confuse them.

Delay is called *mora*. A party is in *mora* when it fails to perform at the agreed time, place and form (article 394 of Brazil's Civil Code). A hidden defect is called *vício redibitório*: the thing received can be refused when a concealed defect makes it unfit for its use or lowers its value (article 441) [@cc2002]. They are different chapters with different rules.

There is a bridge between them, and it explains the festival. If, because of the delay, the performance **becomes useless** to the party awaiting it, that party may refuse it and claim damages (article 395, sole paragraph) [@cc2002]. A ticketing system finished after the festival is the textbook example. The delay stopped being delay and became uselessness. In a programme with a set day, there is a date after which programme risk **consumes** the whole product. Find that date before you discuss any other.

Brazil's procurement law puts the separation inside the act of delivery. Works and services are received twice. First provisionally, by whoever supervises, once the technical requirements are checked. Then definitively, with a document showing that what the contract demanded is there. And receiving does not absolve: liability for soundness and safety continues (Law 14,133, article 140, items and § 2) [@lei14133]. The design works outside government as well. "It arrived" is one act. "It serves" is another, with a different person and a different date.

None of this is legal advice. If there is a contract and a loss on the table, call a lawyer.

## Project, programme and the words that get in the way
In Portuguese the same word covers a program and a programme, and English teams mix the ideas too. Here a programme is **the temporary organisation that produces the delivery**, whether one large project or a set of them. A "fault in the program" may be a defect in the code or a failure of coordination. Write "system" for one and "delivery" for the other, and half of Friday's confusion is gone.

Six neighbours deserve some distance.

- **Estimate uncertainty** is not knowing how long something takes. It is raw material for programme risk, and it has its lessons in [aula:cone] and [aula:faixa].
- **Optimism** is one of the causes of delay. The rival explanations are in [aula:atraso].
- **Dependency** is waiting for another team. How to find it is in [aula:dependencia].
- **Growing scope** is treated as a boundary in [aula:naoescopo]. Here it comes in through its effect: what is left undone to make room.
- **An issue** has already happened. The difference is in [aula:raid].
- **Priority between risks** is another question. The tool most often used to answer it, and what it gets wrong, are in [aula:matrizrisco].

What stays with this lesson: **where the border between the two risks runs, how one turns into the other, when it is worth opening with defects and who needs the right to postpone.**

# imagine
## The kitchen and the road are not that separate
**Where it is right.** The taste of the cake and its arrival time call for different people and different remedies. Changing the recipe does not clear the traffic. Agreeing a time does not improve the batter.

**Where it misleads.** The picture suggests two worlds that never touch. They touch in the oven. If the flour came late and the party is at four, someone takes the cake out early. It arrives on time and raw. Whoever watches the clock records a success. Whoever cuts a slice finds out where the delay went.

**What it hides.** Someone is missing from the story: the person who can say "the party starts at five". If nobody in the family can move the time, the baker has two ways out, hiding the delay or baking less. Neither appears on the invitation. The last part of this lesson comes back to that person.

# preveja
## "Under pressure, quality drops": the prediction is good and incomplete
Almost everyone predicts that squeezing the schedule makes the product worse. The best review we found confirms the direction and complicates the rest. Miikka Kuutila and colleagues examined 5,414 sources and kept 102 papers on time pressure in software. Most of the higher-quality studies report more productivity and less quality under pressure [@kuutila2020, p. 1].

"Most" hides disagreements. In the table that sums up the effects, a study of 991 company projects found no increase in defects on expedited schedules. Another, with 530 projects, saw client satisfaction fall. In a study of 66 projects, schedule pressure is associated with more defects and budget pressure with fewer, in correlations that do not control for other factors [@kuutila2020, p. 45, 47]. The authors treat the sentence "pressure improves efficiency and reduces quality" as a generalisation: it depends on how much pressure there is, on the kind of task and on how the team feels it [@kuutila2020, p. 50]. Tasks heavy with algorithmic reasoning suffer more.

One finding in that review is worth more than the average. Pressure shows up above all **in testing**. The reason is position: testing is the last phase before delivery and inherits the delays of all the earlier ones [@kuutila2020, p. 51]. Hold on to that. It is the pipe through which programme risk enters the product.

## "Give them slack and quality comes back"
The second prediction looks like a consequence of the first. Robert Austin contradicted it with a model. In it, the people who write software care about quality and fear what a missed deadline does to their career. Under strain, they may take a **shortcut**, which does not show at the time. The model shows that adding slack to deadlines does **not always** preserve quality. And that shortcuts can even disappear with aggressive deadlines [@austin2001].

The result sounds absurd, and the abstract does not spell out the mechanism. The lesson's reading is this: when almost nobody can meet the deadline, missing it stops saying anything about the person. With no shame to hide, there is no reason to hide. If so, the variable that matters is not the size of the slack. It is **how much it costs someone to say it did not work out**. The model is theory, not measurement. Nobody should walk away from it setting impossible dates. The abstract itself offers a kinder way out: let the **estimate** and the **deadline** be different numbers. The difference between the two is the subject of [aula:estimativa].

## "Near the date, debt always grows"
Joshua Edbert, Zadia Codabux and Roberto Verdecchia went to check in open source. They analysed 12.3 thousand changes and 371 versions of eight projects with a fixed release calendar. In some, technical debt, as measured by a code analysis tool, grew as the date approached: that was so in 56.3% of the windows for Home Assistant and in 50% for GitLab [@edbert2025, p. 1, 6]. In Django, which also releases at a fixed pace, the commonest pattern was another, with a peak in mid-interval and no final rush. The more mature projects showed no clear build-up [@edbert2025, p. 6, 9].

The authors are direct: they found no definitive pattern and no evidence of cause [@edbert2025, p. 8]. For this lesson, the variation is the news. The same kind of date has different effects on different teams. The deadline does not determine the cut. **Some practice between the deadline and the code** decides.

## "If the team gets faster, we ship sooner"
It looks like a sum about speed. Morris Cohen, Jehoshua Eliashberg and Teck-Hua Ho built a model of development in stages, in which each week improves the product and postpones the sale. One of the results: raising the speed of improvement does **not necessarily lead to an earlier launch**. It always leads to a better product [@cohen1996]. A team that becomes more productive starts to gain more from each week, and staying longer may pay.

It is a model of a firm that seeks profit, and we read the abstract. The translation for the sheet is useful. A tool that speeds up the team does not on its own reduce programme risk. The organisation decides what to do with the time it freed, and the custom is to spend it on more scope. If the intention was to protect the date, that needs saying before the tool arrives.

## "The dashboard says 98.7%"
The next prediction is about whoever reads the report. Before an airport opened in 1998, its management told the government that one system, taken as a whole, was 98.7% reliable. The commission that investigated the case classed the information as a misstatement and recorded that the government committee was in fact misled. It did not find enough evidence of intent [@hk1999, p. IX]. The full case is in "Break it on purpose".

The number seemed to answer "is the system ready?". A reliability measured under certain conditions says nothing about full load, untrained operators and other systems failing at the same time. Before accepting a readiness percentage, ask three things: **a percentage of what, measured under what load, and by whom**. If the answer is "of completed tasks", the number speaks about the programme. The opening will test the product.

## Those who steer see what they steer
Ask the people who manage projects what goes wrong and the answer will have a side. Alexsandro Silva surveyed 129 technology project managers linked to the professional association in Ceará, in north-eastern Brazil. The problem named most often was constant change of scope, at 69.8%. Right behind came missed deadlines, at 69%. Rework caused by poor product quality had 22.5% [@silva2024, p. 70-71].

It is tempting to read that quality bothers people three times less. The sample comes from one association, in one state, and the question went to those who answer for the deadline. In another chair, that of the people who serve the public after delivery, the order might be different. The study did not ask, and we do not know. Use the figure as a reminder: **a sheet written only by those who run the delivery will hold almost only delivery risk**.

# rodar
## Seventy-eight thousand of risk, in two parts
Marta's sheet separates risks by name. Now we will separate **money**. The figures are invented, in thousands.

If the festival opens its sales late, it loses 120. If it opens with the defect that sells a seat twice, it loses 300, in refunds, arguments at the door and press. The chance of being late is 40%. The chance of the defect reaching the public, with the planned tests, is 10%, late or not.

- **Today**, the expected loss is $0.4 \times 120 + 0.1 \times 300 = 48 + 30 = 78$.
- **In the clean delivery**, the delay is gone and the testing stays: $0.1 \times 300 = 30$. That is the product risk.
- **What disappeared** was $78 - 30 = 48$. That is the programme risk.

The larger part sits in the programme. A director who saw 48 against 30 would tell everyone to look after the date. She would be right, and the danger lies in how.

## The shortcut wipes out one risk and worsens the total
Two weeks of work are missing and the deadline is fixed. Someone suggests cutting the load rehearsal and the review of the seat rule. The date is guaranteed. The chance of the defect goes from 10% to 45%.

The expected loss becomes $0.45 \times 300 = 135$. Programme risk fell from 48 to zero. The total rose from 78 to 135.

```svg alt="Three bars: today, 30 from the product and 48 from the programme; in the clean delivery, 30; with the shortcut, 135, all from the product" legenda="Length is expected loss, in thousands. The dashed line marks today's total. The shortcut wipes out the green part and leaves a bar that crosses the line."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="14" y="36" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">today</text><rect x="14" y="46" width="78.0" height="40" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><rect x="95.0" y="46" width="124.80000000000001" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="53.0" y="71" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">30</text><text x="157.4" y="71" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">programme 48</text><text x="14" y="122" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">clean delivery</text><rect x="14" y="132" width="78.0" height="40" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="53.0" y="157" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">30</text><text x="102" y="157" font-size="15" fill="#a9b7c6" text-anchor="start">only product</text><text x="14" y="208" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">with the shortcut</text><rect x="14" y="218" width="351.0" height="40" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="26" y="243" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">product 135</text><path d="M217 100V268" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="216.8" y="286" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">78</text><text x="200" y="310" font-size="15" fill="#e6edf3" text-anchor="middle">the total rose from 78 to 135</text></svg>
```

When would the shortcut pay? When the new chance of a defect, times 300, stayed below 78. The limit is $78 / 300 = 26\%$. A cut that takes the defect from 10% to 20% would still be worth it, on these figures. **The cut is not a sin. It is a trade with a price, and the schedule dashboard shows only its good side.** Ask whoever proposes the cut for a number on the other side, even if it is a range.

So Friday's sheet is missing a column. Next to "what we will do about this risk", write: **"which risk on the other side does this action increase?"**. If the answer is "none", the action is either good or not thought through.

## Opening with defects is sometimes the right choice
There is an exaggeration opposite to the shortcut, and it is waiting for the perfect product. Since the late 1970s, research in software reliability has treated the release date as a calculation. The best-known model, by Amrit Goel and Kazu Okumoto, assumes that faults are found quickly at first and then more and more slowly. If there are $a$ faults to find and the rate is $b$, the expected number found by time $t$ is $a(1 - e^{-bt})$ [@nagaraju2020, p. 2].

Fixing before release costs $c_1$ per fault. Fixing afterwards costs $c_2$, which is larger. Each week of testing costs $c_3$. The total cost is [@nagaraju2020, p. 3]:

$$ c(t) = c_1\, a(1 - e^{-bt}) + c_2\, a e^{-bt} + c_3 t $$

Postponing too much spends weeks to find almost nothing. Postponing too little lets expensive faults out. In between there is a best point, and its proof is in "Line by line":

$$ t^{*} = \frac{1}{b} \ln\!\left( \frac{ab\,(c_2 - c_1)}{c_3} \right) $$

The program below compares two deliveries with the same 60 faults. Only the price of an escaped fault changes.

```python rodar
from math import exp, log

FAULTS, FIND, BEFORE, WEEK = 60, 0.25, 1, 15


def cost(t, after):
    left = FAULTS * exp(-FIND * t)
    found = FAULTS - left
    return BEFORE * found + after * left + WEEK * t


def best(after):
    x = FAULTS * FIND * (after - BEFORE) / WEEK
    return log(x) / FIND if x > 1 else 0


for after in (6, 20):
    t = best(after)
    loss = cost(4, after) - cost(t, after)
    print(f"each escaped fault costs {after} thousand")
    print(f"  best date: {t:.1f} weeks of testing")
    print(f"  faults that escape: {FAULTS * exp(-FIND * t):.0f}")
    print(f"  opening in week 4 costs {loss:.0f} thousand more")
```

With cheap faults, opening in week 4 costs 14 thousand more than waiting for the ideal point. If being late costs more than that, **open in week 4**, with 22 faults loose and a team ready to fix them. With faults at 20 thousand, opening early costs 243 thousand more, and almost no poster date is worth that.

The deciding question is no longer "is it ready?". It has become: **how much does an escaped fault cost, compared with a week?** A recipe website and an airport runway give opposite answers.

```svg alt="Two valley-shaped cost curves; the cheap-fault one bottoms out at 6.4 weeks and is almost flat; the dear-fault one bottoms out at 11.8 and is very high in week 4" legenda="The dot marks each curve's best date. On the yellow line, the green curve is near its floor and the red one is far from it. The same date is reasonable for one delivery and expensive for the other."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><path d="M48 40V250H390" fill="none" stroke="#475569" stroke-width="2"/><path d="M48.0 188.8L53.2 191.3L58.5 193.5L63.8 195.6L69.0 197.5L74.2 199.3L79.5 200.9L84.8 202.4L90.0 203.8L95.2 205.0L100.5 206.1L105.8 207.1L111.0 208.1L116.2 208.9L121.5 209.6L126.8 210.3L132.0 210.8L137.2 211.3L142.5 211.8L147.8 212.1L153.0 212.4L158.2 212.7L163.5 212.9L168.8 213.0L174.0 213.1L179.2 213.2L184.5 213.2L189.8 213.2L195.0 213.1L200.2 213.0L205.5 212.9L210.8 212.7L216.0 212.5L221.2 212.3L226.5 212.0L231.8 211.8L237.0 211.5L242.2 211.2L247.5 210.8L252.8 210.5L258.0 210.1L263.2 209.7L268.5 209.3L273.8 208.9L279.0 208.5L284.2 208.0L289.5 207.6L294.8 207.1L300.0 206.7L305.2 206.2L310.5 205.7L315.8 205.2L321.0 204.7L326.2 204.2L331.5 203.6L336.8 203.1L342.0 202.6L347.2 202.0L352.5 201.5L357.8 200.9L363.0 200.4L368.2 199.8L373.5 199.2L378.8 198.6L384.0 198.1" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="183.2" cy="213.2" r="6" fill="#34d399" stroke="#0f1419" stroke-width="2"/><path d="M48.0 46.0L53.2 57.1L58.5 67.5L63.8 77.2L69.0 86.3L74.2 94.8L79.5 102.8L84.8 110.2L90.0 117.2L95.2 123.6L100.5 129.7L105.8 135.3L111.0 140.6L116.2 145.5L121.5 150.1L126.8 154.3L132.0 158.3L137.2 162.0L142.5 165.4L147.8 168.6L153.0 171.5L158.2 174.3L163.5 176.8L168.8 179.1L174.0 181.3L179.2 183.2L184.5 185.1L189.8 186.7L195.0 188.3L200.2 189.7L205.5 191.0L210.8 192.1L216.0 193.2L221.2 194.1L226.5 195.0L231.8 195.7L237.0 196.4L242.2 197.0L247.5 197.5L252.8 198.0L258.0 198.4L263.2 198.7L268.5 199.0L273.8 199.2L279.0 199.4L284.2 199.5L289.5 199.5L294.8 199.6L300.0 199.6L305.2 199.5L310.5 199.4L315.8 199.3L321.0 199.1L326.2 199.0L331.5 198.7L336.8 198.5L342.0 198.2L347.2 198.0L352.5 197.7L357.8 197.3L363.0 197.0L368.2 196.6L373.5 196.3L378.8 195.9L384.0 195.5" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="295.3" cy="199.6" r="6" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><path d="M132 60V250" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="138" y="58" font-size="15" fill="#facc15" text-anchor="start">poster: week 4</text><text x="262" y="150" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">faults at 20k</text><text x="140" y="238" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">faults at 6k: 6.4</text><text x="295.38" y="186" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">11.8</text><text x="48" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="132" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="216" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="300" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="384" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="220" y="292" font-size="15" fill="#a9b7c6" text-anchor="middle">weeks of testing</text><text x="14" y="30" font-size="15" fill="#a9b7c6" text-anchor="start">total cost</text></svg>
```

::: limite What the model hides
It assumes that every fault costs the same, that fixing creates no new fault and that $a$ and $b$ are known. Vidhyashree Nagaraju and Lance Fiondella tested real use of the formula on a classic data set. Anyone obeying the first recommendation to release would pay 1.208 times the optimal cost. Waiting until the recommendation had been repeated many times brought the excess below 1% [@nagaraju2020, p. 4]. It is a single data set. The practical lesson is cheap: **do not release on the first day the sum says yes**.
:::

## The last in line pays for everyone's delays
Where does the cut in testing come from, if nobody proposed it? From the calendar. Building comes first, testing comes later, and the final date is printed. Every week of delay in building comes out of testing, with no vote.

Suppose six weeks of testing in the plan. Building is late by zero, two, four or six weeks, with chances of 40%, 30%, 20% and 10%. On average, four weeks of testing are left. How many faults escape?

```python rodar
from math import exp

TEST = 6
DELAYS = {0: 0.4, 2: 0.3, 4: 0.2, 6: 0.1}


def left(weeks):
    return 60 * exp(-0.25 * weeks)


mean = sum(p * (TEST - d) for d, p in DELAYS.items())
right = sum(p * left(TEST - d) for d, p in DELAYS.items())

print(f"testing planned: {TEST} weeks")
print(f"testing left, on average: {mean:.0f} weeks")
print(f"faults escaping in the plan: {left(TEST):.1f}")
print(f"faults escaping at the average test: {left(mean):.1f}")
print(f"faults escaping, on average: {right:.1f}")
```

The plan promised 13 loose faults. Whoever does the sum with the average testing time expects 22. The correct expected value is 25, almost twice the plan. The average time misleads because the damage is **not a straight line**: losing the last two weeks of testing hurts less than losing the first two. The bad month, with no testing left at all, lets out 60 faults and drags the average.

This is the exact form of a vague sentence. Programme risk turns into product risk, and **the variation** in the schedule is enough to worsen the product, even when the average delay is acceptable.

## The table that puts both risks on the same sheet
James Cusick, who ran testing at a software company, described how he negotiated cuts. Instead of arguing for "more testing", he brought a table. At the top, five levels of testing, with people and weeks. At the bottom, a row the meeting did not usually see: **the defects that would reach the public** [@cusick2007, p. 2-4].

His example starts from 800 defects predicted in a product of 100 thousand lines [@cusick2007, p. 6].

| Level of testing | Calendar weeks | Defects removed | Defects delivered |
|---|---|---|---|
| Minimal | 3 | 10% | 720 |
| Low | 6 | 30% | 560 |
| Medium | 8 | 60% | 320 |
| High | 12 | 85% | 120 |
| Extensive | 16 | 95% | 40 |

They are estimates for illustration, using industry averages, and the account comes from the person who created the tool. The value lies in the form. Whoever asks to "cut from twelve weeks to eight" sees, on the same row, 200 more defects. Nobody needs to accuse anybody. The person asking for the cut comes to **sign** both numbers.

## An indicator that warns before the dashboard
The schedule dashboard says whether the date still stands. It does not say what was used to hold it up. You can build a warning with three numbers every team already has.

$$ \text{testing margin} = \frac{\text{weeks of testing time left}}{\text{weeks of testing still to do}} $$

At 1 or more, the testing still fits. Suppose the plan asked for six weeks, one has been done, and four remain before the date. The margin is $4/5 = 0.8$. If the following week building still occupies everyone, it becomes $3/5 = 0.6$. **The date did not move, and product risk grew in front of everybody.**

The indicator is this lesson's and has not been validated by a study. What supports it is testing's place at the end of the line. It has two known flaws. Someone can shrink the denominator by saying "now we only need two weeks of testing". So a change in the denominator needs a name and a date beside it. And it does not work for teams that test as they build: for them, count what has not been tested yet, instead of weeks.

## Friday's sheet with two more columns
A forty-minute meeting is enough. The timings are this lesson's suggestion.

1. **Define the clean delivery (5 min).** Write the date, the scope and the planned testing. Without the third item, the question does not work.
2. **Collect from both sides (10 min).** Half the list comes from those who run the delivery. The other half comes from those who use, operate or answer the phone afterwards. Silva's study, in "Predict", shows why.
3. **Ask the question (10 min).** Does it disappear or stay? If the answer is "it depends", there are two risks. Write both.
4. **Give a remedy of the right kind (10 min).** Product asks for tests, prototypes, design. Programme asks for swaps, sequence, agreements, money.
5. **Fill in the other-side column (5 min).** Which risk does this action increase?

| Risk | Gone in the clean delivery? | Remedy | What the remedy increases | Owner |
|---|---|---|---|---|
| Seat sold twice | No | Rehearsal with 500 people at once | One week of schedule | Igor |
| Payment runs late | Yes | Box office sales for two weeks | Queues, and people who live far away are left out | Marta |
| Confusing screen | No | Five people from the queue try it | May produce a new request | Igor |
| Requests every week | Yes | One in, one out | Zuleica may remove what the audience wanted | Zuleica |

The last row is a surprise. The remedy for scope has an effect on the product, and the person choosing what goes out is the one who asks most. That is why the swap needs someone who speaks for the audience in the same conversation.

::: experimento Measure where your delays went
Take your team's last five deliveries. For each, note four numbers: weeks of testing planned, weeks of testing done, items that left the scope and defects reported in the first month. Make two totals. How many weeks of delay became **a new date**, and how many became **less testing**? Five deliveries prove nothing. They do tend to show, though, which valve the team opens without noticing.
:::

# linhas
## The first risk comes in two ages
"Selling the same seat twice" can be two things. It can be a defect the team **already knows** and has not fixed. Or one nobody has seen and that may exist. Both are still standing in the clean delivery, and the treatment differs.

The known one asks for a **decision**: fix it, open with it or do not open. The unknown one asks for a **search**: which test would find it? A list of open defects speaks only of the first. When the list is short, the team tends to conclude that the product is doing well. A short list also appears when nobody has tested. Always read the two numbers together: open defects **and** hours of testing in the last two weeks.

## The second risk belongs to the programme only while the other team delivers what it promised
The payment delay disappears in the clean delivery. But the same payment team carries a second risk: delivering, on the day, a service that charges the wrong amount. That one does not disappear.

The phrase "the payment team" hides both. It is the commonest case of a risk with a side in each answer, and the rule is the one from the first pass: write two. A mould helps:

- **Delivery side:** "[who] may arrive after [date]; then [what does not happen]".
- **Product side:** "even on the date, [what] may [fail in what way]; then [who] suffers [what]".

Filled in: "the payment team may arrive after 3 May; then online sales do not open". And "even on the date, a payment may be confirmed without reserving the seat; then two people arrive at the same place". The first sentence goes to Marta. The second goes to Igor. The full form of a risk statement, with cause, event and consequence, is the subject of [aula:risco].

## The third risk can only be seen by someone outside the room
The confusing screen is a product risk that no internal test finds. The system does exactly what the text asked for. The text was wrong about people.

Barki, Rivard and Talbot hint at the remedy: among the risky projects that ended with good quality, the mark was user participation [@barki2001]. Showing it to five people in the queue is the right size for the festival. The question for your case is another: **who, outside this room, would be the first to notice?** Invite that person before, and not after.

## The fourth risk looks like quantity and is about rights
Seven requests came in and none went out. The temptation is to measure their size. What is missing is something else: **nobody had the right to say which one goes out**. Zuleica asked, Marta noted, and the total belonged to no one.

Growing scope has its own lesson in [aula:naoescopo], including the sums for the schedule. For this lesson's border, one observation will do. A request accepted without a swap is paid for by someone. If the date is fixed and the team is the same, two currencies remain: another item of scope, or testing. When nobody chooses, the currency is testing, because it comes last.

## The contract chooses which of the two risks shows
Between the dependency and the new request there is a document that almost never reaches Friday's meeting. If the payment team's contract fixes price, date and scope, one thing is left for it to vary: **whatever nobody measures on delivery day**. Programme risk looks solved on paper and comes back as a defect.

If the contract pays by the hour, the opposite happens. The supplier has no reason to cut the testing, and the date is no longer its problem. Neither form removes risk. Each decides which side it lands on. The choice between them, with the theory, is in [aula:orcaproduto].

Article 140 of the Brazilian procurement law suggests a remedy that serves both cases: separate "it arrived" from "it was accepted", with different people and different evidence [@lei14133]. For that to work, the second act needs time in the calendar. An acceptance scheduled for the eve of the opening cannot refuse anything.

## Why the separation closes the sum
The fifth line is the question. It is worth writing with symbols once, to see what it guarantees and what it does not.

Let $D$ be 1 when the delivery is late and 0 when it is not. Let $X_d$ be the state of the product in the world where $D$ equals $d$, with the planned testing. $L(d, x)$ is the loss. Today the expected loss is $R = \mathbb{E}[L(D, X_D)]$.

::: teorema Two parts, nothing left over
Define $R_{\text{prod}} = \mathbb{E}[L(0, X_0)]$ and $R_{\text{prog}} = R - R_{\text{prod}}$. Then the parts add up to $R$. And if $L(1, x) \ge L(0, x)$ for every $x$ and the delay does not alter the product ($X_1 = X_0$), then $R_{\text{prog}} \ge 0$.
:::

::: demonstracao
The sum holds by definition. For the sign, call the common state $X$. When $D = 0$, the loss is $L(0, X)$. When $D = 1$, it is $L(1, X) \ge L(0, X)$. In every case, $L(D, X) \ge L(0, X)$. Taking the average, $R \ge R_{\text{prod}}$.
:::

The condition $X_1 = X_0$ deserves attention, because it can fail. If the delay gives **more** time for testing, the product improves with it, and programme risk can turn negative: being late would do good. The sum has not broken. It is saying the date was too early.

::: teorema The shortcut
Let $X_c$ be the state of the product when the date is met by cutting work. The shortcut improves the total if, and only if, $\mathbb{E}[L(0, X_c)] - \mathbb{E}[L(0, X_0)] < R_{\text{prog}}$.
:::

::: demonstracao
With the shortcut, the expected loss is $\mathbb{E}[L(0, X_c)]$. It improves the total when that value is below $R = R_{\text{prod}} + R_{\text{prog}}$. Subtract $R_{\text{prod}} = \mathbb{E}[L(0, X_0)]$ from both sides.
:::

In plain words: **the cut is worth it when the product risk it creates is smaller than the programme risk it removes**. At the festival, $135 - 30 = 105$, against 48. It is not. The schedule dashboard shows only the 48.

## Where the best date comes from
::: demonstracao The point of lowest cost
Collect the terms: $c(t) = c_1 a + (c_2 - c_1)\, a e^{-bt} + c_3 t$. The derivative is $c'(t) = -(c_2 - c_1)\, a b e^{-bt} + c_3$. It is zero when $e^{-bt} = \dfrac{c_3}{ab(c_2 - c_1)}$, which gives the $t^{*}$ of the previous part. The second derivative, $(c_2 - c_1)\, a b^2 e^{-bt}$, is positive because $c_2 > c_1$. So the point is a minimum, and it is unique. If $ab(c_2 - c_1) \le c_3$, the derivative is already positive for any $t > 0$, and it is best not to test any further.
:::

The condition at the best point has a reading that needs no formula. $ab e^{-bt}$ is the number of faults found per week at that moment. Multiplied by $c_2 - c_1$, it is what a week of testing saves. **Stop testing when what the next week saves drops below what it costs.** To use this on Monday, note how many serious faults testing found in each of the last three weeks. If it was 9, 8 and 9, there is still a lot to find. If it was 9, 4 and 1, the question of the date has become honest.

The sentence holds with real testing. If the team stopped testing because it is putting out fires, the count falls too, and the reading is the opposite.

## Why variation in the delay worsens the product
::: teorema The squeezed test
Let $r(s)$ be the expected number of faults that escape with $s$ weeks of testing, with $r$ convex and decreasing. If the testing left is a variable $S$ with mean $m$, then $\mathbb{E}[r(S)] \ge r(m)$.
:::

::: demonstracao
A convex function lies above any line that touches it. Take the line that touches $r$ at $m$: $r(s) \ge r(m) + k(s - m)$, for some $k$. Replace $s$ with $S$ and take the average. The term $k(\mathbb{E}[S] - m)$ is zero. What is left is $\mathbb{E}[r(S)] \ge r(m)$. This is Jensen's inequality.
:::

$r(s) = a e^{-bs}$ is convex and decreasing, and the program in the previous part shows the distance: 25 against 22. The consequence for whoever runs the delivery is direct. **Reducing the variation in the delay improves the product even without reducing the average delay.** Removing an uncertain dependency protects quality, and it is almost never defended with that argument.

## The cancelled project hides the defect it would have had
We want to know which risk is greater in our organisation, and we look at the past. Of 100 fictional projects, 30 were cancelled and 70 delivered. Of the 70, 14 caused trouble for the public. The ready-made conclusion is: "product risk is 14 in 70, or 20%".

Nobody knows what defects the 30 cancelled ones would have had. Medicine knows this knot as **competing risks**. Someone who dies of one cause can no longer die of the other. Anastasios Tsiatis proved in 1975 that observed data are not enough to find the chance of each cause on its own. You have to assume something that cannot be checked directly, that the causes are independent. He gives an example in which the assumption leads to a result bearing no resemblance to reality [@tsiatis1975].

What can be said without assuming anything is a range. If none of the cancelled ones would have had a defect, product risk would be $14/100 = 14\%$. If all of them would, $44/100 = 44\%$. The truth lies between the two, and the 20% is a guess dressed as a measurement. Borrowing the idea for projects is this lesson's doing.

The practical effect: **an organisation that cancels a lot appears to have good products**. The worst ones never reached the public. Before comparing two departments by number of defects, ask how many projects each one stopped, and at what point. Stopping early can be a virtue, and is the subject of [aula:matar].

## The missing sheet: who can postpone, and on what signal
The previous parts lead to a one-page document. It is written **beforehand**, when nobody is tired or embarrassed. The example is the festival's.

| Field | Filled in |
|---|---|
| Date and reason | 3 May. It is on the posters. After 20 May, the system is of no use for this year's festival |
| Clean delivery | Online sales, choice of section, payment. Two weeks of rehearsal with the whole system |
| Signal 1 | The whole system stayed up, unchanged, for five days in a row by 26 April |
| Signal 2 | 500 purchases at once, with no repeated seat |
| Signal 3 | Three people from the box office resolved a failure without help from the team |
| If a signal fails | Open at the box office on 3 May. Online joins when all three pass |
| Who decides | Zuleica, by noon on 27 April, with Marta and Igor in the room |
| Who may ask to postpone | Anyone on the team, in writing, without having to offer a solution |

Three choices on that sheet have a reason. The signals speak about the **product**, although the decision is about the date. The way out has a **halfway house** ready, so that "postpone" is not the only alternative to "open". And the last row gives someone without rank the right to raise a hand. The case that follows shows what happens when all three are missing. Stopping conditions in general, and the temptation to waive them, are in [aula:marcos].

# quebre
## Three teams with the same supplier are not three coins
The report in the first pass multiplied 0.8 three times and reached 51%. The sum assumes independent delays. What happens when they have a common cause?

Imagine that all three teams use the same cloud service. With a 10% chance it fails, and everyone is late. In the other 90%, each one makes it with a chance of 88.9%, with no link between them. Each team still has $0.9 \times 0.889 = 80\%$. The report does not change by a comma. The chance of all three making it rises to $0.9 \times 0.889^3 \approx 63\%$.

Good news? Look at the other end. The chance of **all three being late together** was $0.2^3 = 0.8\%$. Now it is about 10%. If plan B for payment is "the entrance takes cash", it assumes the entrance is ready. With a common cause, plan B falls together with plan A.

::: teorema What is known without assuming anything
If three teams each meet the deadline with a chance of 80%, the chance of all three making it lies between 40% and 80%.
:::

::: demonstracao
All three together cannot be more likely than one of them: at most 80%. The chance of at least one failing is at most the sum of the failures: $0.2 \times 3 = 60\%$. At least 40% is left.
:::

A range from 40% to 80% looks useless. It warns you that the 51% came from an assumption, and not from the teams. The question that narrows the range is: **what would make all three late in the same week?** A risk like that belongs to the programme and to none of the projects. If each team has its own sheet, it will be on no sheet at all.

## Hong Kong, 1998: everything arrived on the date, and the date arrived too soon
On 6 July 1998, Hong Kong changed airports in one night. The new one, at Chek Lap Kok, opened on the Monday set six months before. By the schedule question, it was a success.

Within hours, the displays showed wrong or incomplete flights. Passengers did not know their gate, crews did not know where the plane would park, and the apron was full by about noon. A third of the public telephones worked [@hk1999, p. A-B]. At the cargo terminal, an automated system broke down, and piles of goods were left outside. The flight displays recovered in about a week. Cargo took six [@hk1999, p. C].

The government ordered an investigation by a commission, which reported in January 1999. The legislature held its own. The income lost through cargo was first estimated at 4.63 billion Hong Kong dollars. Months later the estimate fell to 2.90 billion, or 0.22% of gross domestic product, because cargo recovered faster than foreseen [@hklegco1999, p. 177]. The second figure is the one worth quoting.

### The decision about the date was good
Here the case surprises. The airport authority wanted to open in April. The government committee refused and chose July, to wait for the railway that would link the airport to the city. As a bonus, it would give the works two months of float. The commission found the choice proper and wise, and saw no political motive [@hk1999, p. III, 116].

So the problem was not "politics imposed the date". It was what happened to the float.

### The rehearsal shrank without anyone cutting it
In the plan, there would be three months of trials with the finished system. In April 1997, the division that would run the airport protested in writing against a reduction to two months. In September, that division and the office monitoring the works agreed on a minimum of six weeks. The person directing the works described the three months as something that evaporated over the year [@hk1999, p. 340]. In the end, a central part of the system only became usable in the last three or four days [@hk1999, p. 339].

```svg alt="Four shrinking bars showing clear trial time: 3 months in the plan, 2 months in April 1997, 6 weeks in September 1997, 3 to 4 days in July 1998" legenda="Each bar is the trial time with a finished system, as it appears in the commission's report. The first three are plans and requests. The last is when a central part became usable."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="14" y="34" font-size="15" fill="#e6edf3" text-anchor="start">plan</text><rect x="14" y="42" width="234" height="22" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="258" y="59" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">3 months</text><text x="14" y="92" font-size="15" fill="#e6edf3" text-anchor="start">April 1997</text><rect x="14" y="100" width="156.6" height="22" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="180.6" y="117" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2 months</text><text x="14" y="150" font-size="15" fill="#e6edf3" text-anchor="start">September 1997</text><rect x="14" y="158" width="108" height="22" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="132" y="175" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">6 weeks</text><text x="14" y="208" font-size="15" fill="#e6edf3" text-anchor="start">July 1998</text><rect x="14" y="216" width="9.9" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="33.9" y="233" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3 to 4 days</text><text x="200" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">the opening date stayed where it was</text></svg>
```

The oldest cause lay at the beginning. The requirements of the people who would operate the airport were gathered late, the contract text was ambiguous, and the software had to be written again. That cost 14 months [@hk1999, p. 338, 340]. The delay of the first phase was paid by the last. It is the pipe Kuutila describes, with names and dates.

The load test also went, at the last moment. The commission heard that time was short and that the priority was keeping the system stable. Its experts said the test would probably have shown the slowness that hampered the opening. But the commission was honest about the limit: it is not certain that a rushed test on a system full of defects would have saved the day [@hk1999, p. 325].

### Everyone knew a piece, and nobody asked to postpone
This is the finding most useful to other organisations. The commission concluded that postponing by about two months would have avoided the chaos. And that **nobody proposed it** [@hk1999, p. XI]. People worked with dedication towards a date.

There were signs. The flight system crashed at the first general trial, on 18 January [@hk1999, p. 321]. The second trial went badly too. The monitoring office had warned that overlapping works and preparation in that way was perhaps without precedent among large airports [@hk1999, p. 82].

Why the silence? The report allows three answers, and they do not exclude one another.

- **Overconfidence.** This is the commission's answer. The cargo operator, for instance, promised 75% of capacity, more than requested, and seemed proud of the system it had created [@hk1999, p. 115-116].
- **The word.** In the 1997 discussions, the head of the committee wrote that the date, once chosen, would be "irreversible". She later explained that she wanted commitment, and would have postponed for a strong reason. She gave examples: a typhoon on its way, the control tower on fire [@hk1999, p. 114-115]. Another witness mentioned the lack of an aerodrome licence. Read the list again. None of the examples is "the system failed at the trial". The observation is this lesson's. People learn what counts as a reason from the examples they hear.
- **The contract.** The cargo operator had a contract to finish by 18 August, not 6 July [@hk1999, p. 406]. It claimed that the date was decided without consulting it. The commission replied that, once the date was chosen, the operator itself kept promising to be ready.

There was a reserve plan for the displays: a second flight system, successfully trialled on 30 June according to the airport authority [@hk1999, p. 104]. The commission noticed what was missing. Nobody had thought about the whole situation: if the main system fell and the crews moved to the reserve and to whiteboards, would the radios and telephones cope with spreading the information? [@hk1999, p. 75] They did not. A plan B for each component is not a plan B for the opening.

There was also a way out through the middle. In 1995 the operator had suggested keeping part of the cargo at the old airport for a while. The government answered that it would consider the request sympathetically. It never came back to the table [@hk1999, p. 115]. The way out was there, with no owner.

::: limite What the case does not prove
The commission judged after the disaster, with time and the power to summon witnesses. Those who lived through the earlier months had mixed signals, and an airport always opens with some defect. "Two months would have solved it" is an estimate by experts, not an experiment. A third point for caution: postponing would also have been expensive, for airlines, shops and contracts. We did not find in the report a calculation comparing the two costs.
:::

## The 2014 World Cup: the date stayed, and half the list left
Brazil offers the opposite case, in which the valve that opened was **scope**. The World Cup had a starting day. Neither the match nor the team's plane would wait for a bus corridor.

The control instrument was called the Matrix of Responsibilities: a public list of works, with amounts and people responsible. The Federal Court of Accounts, Brazil's national audit court, ordered it to exist because of the difficulties of the Pan American Games in Rio. The first version had 94 projects and added up to 23.8 billion reais [@tcu2014, p. 109].

In June 2014, with the World Cup already under way, the court ruled on the balance, drawn up with data from early in the year. About half of the urban transport projects in the first versions had been **removed from the list**, because the governments were certain they would not be ready. They moved to another federal programme. Among them were light rail in Brasília and Salvador and eight projects in Porto Alegre [@tcu2014, p. 33, 71].

```svg alt="Forty-nine small squares: 35 solid ones stayed on the World Cup list and 14 dashed ones moved to another programme" legenda="Each square is an urban transport project, using the audit court's count of 49. Leaving the list removed the risk from the World Cup. The need of the people who live there stayed the same size."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="110" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">World Cup list</text><text x="312" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">another programme</text><rect x="24" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="42" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="24" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="67" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="24" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="92" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="24" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="117" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="24" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="49" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="74" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="99" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="149" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="174" y="142" width="18" height="18" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="262" y="42" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="287" y="42" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="312" y="42" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="337" y="42" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="262" y="67" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="287" y="67" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="312" y="67" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="337" y="67" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="262" y="92" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="287" y="92" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="312" y="92" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="337" y="92" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="262" y="117" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><rect x="287" y="117" width="18" height="18" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><path d="M206 100L242.0 100.0" stroke="#facc15" stroke-width="2.5"/><path d="M250 100L239.0 106.0L239.0 94.0z" fill="#facc15"/><text x="110" y="192" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">35 stayed</text><text x="312" y="162" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">14 left</text><text x="110" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">tied to match day</text><text x="312" y="186" font-size="15" fill="#a9b7c6" text-anchor="middle">without the date</text><rect x="14" y="236" width="372" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="200" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">people who live in the city</text><text x="200" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">were counting on all 49</text></svg>
```

The same document contains another count: of 49 urban transport works, 14 left and 35 stayed [@tcu2014, p. 74]. That is 29%, not half. The two sentences can live together if "first versions" refers to an older, longer list. The text does not explain. Record the discrepancy when you quote, as we do here.

From the point of view of the programme called "World Cup", removing them was sensible. The risk disappeared, because the work was no longer a condition for opening. It is the choice the festival made in the first pass. The missing question is **for whom the risk disappeared**.

The tourist reached the stadium some other way. The woman in Porto Alegre who would have used the bus corridor for thirty years was still without it. For her, the project lost its date, its shop window and its inspector. The court treated the investments in transport and airports as an important legacy for the country [@tcu2014, p. 71]. **Taking an item out of scope moves programme risk outside the programme.** It does not vanish from the world. Next to each item cut, write who was counting on it and when that person will find out.

The opinion attached to the balance contains one more warning that seems written for the festival. Work finished on the eve carries other risks: assembly defects, rework and **not enough time to train the people who will operate it** [@tcu2014, p. 113]. Hong Kong, sixteen years earlier, in other words.

## TSB, 2018: the date announced nine days after admitting the plan would not do
Twenty years later, a bank repeated the sequence with different technology. The migration of the British bank TSB has already appeared in [aula:tradeoff], from the side of the options, and in [aula:bancocanais], from the side of customer service. Here only the path of the delay matters. The narrator is the regulator, in a document that justifies a fine and that the bank accepted in a settlement.

The master plan of March 2016 was born months behind and aimed to migrate by the end of 2017. An internal presentation said candidly that it had been built **from right to left**: from the end date backwards [@fcatsb2022, p. 4, 24]. Building that way is not wrong. It is how you find out what the date would require. The mistake is stopping there. The opposite path, adding up the work from left to right, tells you whether the date is possible.

On 20 September 2017, the bank admitted it needed to replan. **Nine days later**, before finishing the new plan, it told the public it would migrate in the first quarter of 2018. The new plan also fell behind quickly. The date was met with three currencies: functions deferred until after the migration, manual workarounds and testing [@fcatsb2022, p. 4]. The types of testing, designed to run in sequence, came to run together or changed in scope. The last one finished on the eve of the decision to migrate.

The regulator records a detail worth a whole course. At the end of February, someone reduced an important test outside the forum that should have decided. The risk considered was that the test might disturb services already live. The risk of **not testing** was neither identified nor reported [@fcatsb2022, p. 5]. It is the column that was missing from the sheet: "which risk on the other side does this action increase?".

| | Hong Kong, 1998 | World Cup, 2014 | TSB, 2018 |
|---|---|---|---|
| The date | Well chosen, with float | Fixed, from outside | Announced before the plan |
| What gave way | Trials and training | Scope | Testing and part of the scope |
| Who paid | Passengers and exporters | Residents of the cities | The bank's customers |
| What was missing | Someone to propose postponing | Telling those who lost the project | Counting the risk of not testing |

The table is this lesson's reading. The three cases were chosen because they are well documented, and documents like these only exist when something goes wrong. Dates met without damage do not produce an inquiry. A project that met its date and went well is in [aula:atraso].

## A Brazilian bank: the register speaks almost only of delivery
What do teams write when someone asks them to record risks? Marco Terlizzi studied a large private Brazilian bank, which he called Bank Alfa. He read the 1,540 recorded risks one by one and classified them by the Software Engineering Institute's taxonomy [@terlizzi2014, p. 201].

| Group | Risks | Share |
|---|---|---|
| What is built (requirements, design, code, integration) | 568 | 36.9% |
| How it is built (process, method, management, culture) | 699 | 45.4% |
| What constrains it from outside (resources, contract, interfaces) | 273 | 17.7% |

The group totals are ours. Within the first group, 361 risks concern requirements. Code and unit testing add up to **5**. Terlizzi notes that the teams expressed little concern about that part [@terlizzi2014, p. 202].

The author himself reads the number as a sign that the team knew its technical environment well [@terlizzi2014, p. 231]. That is one possible reading, and the count does not prove it. Five in 1,540 may also mean that code defects have another list, the defect list, and that nobody calls them risks. Or that the people filling in the register do not write code. On any of those readings, someone looking only at the register would see a bank with no code risk. And the register covered little: 328 of the 5,036 active projects, 6.5%, had any risk noted in the official tool [@terlizzi2014, p. 179-180]. The rest may have been in spreadsheets. What makes a register live or die is the subject of [aula:registrorisco].

## "We ship and fix it later" has a price that someone pays
The internet changed the sums on the date. Fixing a thousand copies of a program costs almost the same as fixing one. Ashish Arora, Jonathan Caulkins and Rahul Telang modelled it. Because the fix is a fixed cost, a firm with a large market has an incentive to release earlier, with more defects, and correct later. The least expected result of the model: compared with what would be best for society, the monopolist releases **too late**, and with too few defects [@arora2003, p. 5].

It is a serious argument for opening early, and many people use it without knowing the assumptions. The authors declare them: buyers know the quality and the capacity to fix, and the firm keeps its promise to fix [@arora2003, p. 5]. At the festival, whoever bought the repeated seat did not know. In a hospital, the defect happens once to each person.

Before using the phrase, go through three questions. **Does the fix reach those already hit?** An ugly screen, yes. A wasted journey, no. **Did the people using it know it was a first version?** **Is there a team set aside for the fix, with names and weeks marked?** If the team is already promised to the next project, "later" does not exist.

## When separating the two risks does harm
The separation is a conversation tool, and it turns into a wall quickly.

**"That is product risk, talk to Igor."** The person running the delivery knows the testing has shrunk. If the sheet says defects belong to the other side, she does not speak. In Hong Kong, the commission pointed to poor coordination between the works division and the division that would run the airport as an important cause of the system's delays [@hk1999, p. VIII]. Both were right, each within its own piece.

**Two lists, two committees.** The risk born on one side that surfaces on the other enters neither. The remedy is cheap: a single sheet, with the column "which risk on the other side does this increase?".

**Classifying instead of treating.** If the argument about the right box takes more than two minutes, write it in both and move on. The classification exists to choose the remedy.

**The programme whose product is discovery.** In research, at the start of a business or in a prototype, nobody knows what the clean delivery would be. The question has no ground to stand on. In those cases, work with hypotheses and the price of each test, as in [aula:opcoes].

## Who loses when the date rules
Three groups pay for the date without being in the meeting. **Those who test and those who operate** receive the work at the end, with less time, and answer for what went wrong. **Those who use it** find the defect in place of the test. And **whoever gave the warning** may come out as a pessimist if it goes well and as an accomplice if it goes badly, since the minutes say that "everyone agreed".

Rodrigo de Almeida, of the Federal University of Paraíba, with Christoph Treude and Uirá Kulesza, asked 71 experienced practitioners, 59% of them in Brazil, how business contributes to technical debt. Tight deadlines were the management cause named most often, and 30% described them as a **consequence** of other problems: market pressure, promises made without consulting the builders, ignorance of the effort [@almeida2021, p. 2]. It is the opinion of people at the technical end, in a sample the authors do not generalise. It changes Friday's conversation. When someone says "the deadline is the risk", ask **who chose the deadline, with what information, and who could change it**.

# agora
## Exercises, from the question to the proof
::: exercicio 1. Gone or still there?
A cooperative is about to launch a delivery app. Classify each risk with the question on the sheet and rewrite those that are two: (a) the app store taking a long time to approve; (b) addresses in rural areas not being found; (c) the contracted map; (d) the couriers thinking that jobs are shared out unfairly; (e) the only person who knows the map going on holiday.
:::

::: solucao
(a) **Programme**: in the clean delivery, approval has come. (b) **Product**: the app comes out on the day and the house is still off the map. (c) This is not a risk, it is a topic. It becomes two: "the map contract may run late" and "the map may be wrong on dirt roads". (d) **Product**, on the purpose floor: everything works as requested, and the request was wrong about what is fair. It is for the cooperative to treat in assembly, not for those who write the software.

(e) It looks like programme, because the absence causes delay. It has a second side: after delivery, nobody will know how to repair the map. There are two risks. Concentrated knowledge has its own lesson, [aula:pessoachave].
:::

::: exercicio 2. The price of a cut
Being late costs 200 thousand and has a 30% chance. A serious defect costs 900 thousand and has a 5% chance with the planned testing. Cutting the testing guarantees the date and takes the defect to 14%. Work out the two parts of the risk, decide and find the limit.
:::

::: solucao
Today: $0.3 \times 200 + 0.05 \times 900 = 60 + 45 = 105$ thousand. Product risk: 45. Programme risk: 60. With the cut: $0.14 \times 900 = 126$ thousand. Worse than 105, so do not cut.

The limit is $105 / 900 \approx 11.7\%$. The decision depends on a number nobody measured, the 14%. If the team says "between 8% and 20%", the honest answer is that you do not know. The next action is to narrow that range, for example with a day of testing on the riskiest stretch. Note also what the sum leaves out: the people who suffer the defect are not the ones who gain from the date.
:::

::: exercicio 3. The fault count
In the last four weeks of testing, team A found 12, 7, 4 and 2 serious faults. Team B found 5, 5, 6 and 5. Testing hours were equal and constant. Both have 20 open faults. Who is closer to opening? What information would change your mind?
:::

::: solucao
A, by the trend. Each week finds little more than half of the one before, and the next week will save little. In B, the rate is not falling: there is no sign that the stock is running out. The number of open faults, equal in both, does not help.

These would change the answer: finding out that A always tested the same screens; that A's last two weeks were only repetition; or that B's faults are all in one module that can be left out of the opening.
:::

::: exercicio 4. The delay that does good
Being late costs 40 thousand and has a 50% chance. If the deadline is met, the defect, which costs 400 thousand, appears with a 20% chance. If it slips, testing gains time and the chance falls to 5%. Work out the programme risk and interpret the sign.
:::

::: solucao
$R = 0.5 \times 40 + (0.5 \times 0.20 + 0.5 \times 0.05) \times 400 = 20 + 50 = 70$ thousand. Product risk is $0.20 \times 400 = 80$ thousand. Programme risk is $70 - 80 = -10$ thousand.

The negative sign says that, on average, being late helps. The date was set too early for the price of the defect. The right conversation is not "how do we avoid the delay?" but "why did we not choose the later date?". Postponing on purpose would cost 40 and leave $0.05 \times 400 = 20$: a total of 60, better than 70 and than 80.
:::

::: exercicio 5. Two departments and the cancelled projects
Department North started 50 projects, cancelled 5 and had 9 deliveries with a serious defect. Department South started 50, cancelled 25 and had 3. The board wants to reward South. Work out the rate among those delivered, the range without assumptions, and say what can be concluded.
:::

::: solucao
Among those delivered: North, $9/45 = 20\%$; South, $3/25 = 12\%$. Assuming nothing about the cancelled ones: North lies between $9/50 = 18\%$ and $14/50 = 28\%$; South, between $3/50 = 6\%$ and $28/50 = 56\%$.

The ranges overlap. You cannot say who makes better products. South may have a good filter or may give up too much. The deciding data are the reasons for the 25 cancellations, and the month in which each one happened. Rewarding the 12% rate would teach both departments to cancel whatever is in trouble on the eve of delivery.
:::

::: exercicio 6. How far the date can be brought forward
Use the model in the text: 60 faults, a rate of 0.25 per week, 1 thousand to fix before release, 6 thousand after, and 15 thousand per week of testing. Going past the poster date costs a one-off 20 thousand. (a) Show that, before the best point $t^{*}$, the loss from opening early shrinks as the date approaches it. (b) Find the earliest poster date still worth meeting.
:::

::: solucao
(a) The loss is $c(T) - c(t^{*})$. For $T < t^{*}$, the derivative $c'(T)$ is negative, because $c'$ is increasing and equals zero at $t^{*}$. So $c(T)$ falls as $T$ rises towards $t^{*}$, and so does the loss.

(b) Meeting the date is worth it when $c(T) - c(t^{*}) \le 20$. With $t^{*} = 6.44$ and $c(t^{*}) = 216.6$, try some values: at $T = 4$ the loss is 13.8; at $T = 3$, it is 30.1. Equality comes near $T = 3.6$ weeks. A poster date before that should be broken; after that, met with whatever faults there are.

The number depends on $c_2$. At 20 thousand per loose fault, already in week 4 the loss would be 243 thousand. **Whoever does not know the price of a fault cannot defend the date or the postponement.**
:::

::: exercicio 7. Rewrite the examples
A director tells the team: "the date is firm, but of course we will postpone if there is a strong reason, for example if the building catches fire". Explain the likely effect of the sentence and write a better one.
:::

::: solucao
The example teaches the size of reason that is accepted. Someone who sees the system fall over in rehearsal compares it with a fire and keeps quiet. The airport case has examples of the same kind.

A better version: "The date is firm. We will postpone if the whole system falls over in the rehearsal on 26 April, if the box office cannot resolve a failure on its own, or if something of that size happens. Whoever notices writes to me the same day, even without a solution. If nobody writes, I will ask each of you." The last sentence matters: it turns silence into something someone checks.
:::

## A message that asks for a decision about the date
Copy it, change the content and delete what does not fit. The example is the festival's.

- **Subject:** 3 May opening: decision by 27 April.
- **What I need:** a choice between opening online, or opening at the box office and going online later.
- **What I know:** sales work; with 500 people at once, 3 seats came out repeated yesterday.
- **What I do not know:** whether today's fix solves it. The next rehearsal is on the 26th.
- **If we open online with the defect:** about 3 arguments at the door for every 500 purchases, going by the rehearsal.
- **If we open at the box office:** queues, and people who live far away wait two weeks.
- **What I recommend:** deciding after the rehearsal, with the rule already written: zero repeated, open; one or more, box office.
- **Who disagrees, and why:** Igor prefers the box office from now, because he would sleep better.

The line "what I do not know" is often cut in review. Keep it. It is the difference between informing and reassuring.

## A qualifying case: applications for the entrance exam
The University of Vale Claro, fictional, has replaced its system for entrance exam applications. The published rules promise to open on 1 August. Today is 4 July. The vice-chancellor's office asks for a one-page recommendation. The data come from different places.

- The project office reports **92% of tasks completed** and "no critical risk".
- Of the 60 days of testing planned, 22 were done. Serious faults found in the last three weeks were 6, 7 and 7.
- The load rehearsal went up to 300 people at once. Last year, the final day peaked at 2,100.
- The version for screen readers **left the scope** in May. The note says "back in September". Applications close on 31 August. Last year, 140 people asked for special arrangements.
- The fee waiver request works, according to the supplier. Nobody at the university has tested it. A third of applicants ask for a waiver.
- None of the 9 people on the help desk has been trained.
- The old system works. It requires every waiver to be checked by hand, work that took 6 people five weeks.
- The legal team says that changing the published date is possible, with prior notice, and that the marking calendar can absorb **two weeks**, and no more.

**Task.** Separate the risks, say what the "92%" tells you, compare at least three options, recommend one, write the signals that would change the recommendation and point out who would be left out under each option.

::: solucao
**What the numbers say.** The 92% measures tasks, and speaks about the programme. The fault rate is not falling: 6, 7, 7. By the stopping rule, testing is far from the end. The rehearsal covered a seventh of the peak. "No critical risk" and "nobody trained" do not go together.

**The separation.** Programme: the date, the training, the 38 days of testing still missing. Product: a collapse on the last day, a wrong waiver, the exclusion of people who use screen readers. One item deserves two entries. Cutting the screen reader solved a programme risk and created a product one, with the note "back in September", **after** applications close. For those people, the function was not delayed. It ceased to exist.

**Defensible options.**
1. *Open on 1 August with the new system.* Defensible only with a rehearsal at 2,100 people passed and the waiver tested by 25 July. At the current pace, unlikely.
2. *Postpone two weeks.* Gives time for the rehearsal and the training. Uses up all the slack in marking: if it fails again, there is no second postponement.
3. *Open on the date with the old system.* Known risk, known cost of 30 person-weeks of work, and the change waits for next year. It keeps the published rules.
4. *Split.* Applications without a waiver in the new system, waivers in the old. It looks clever, and it creates two queues. People with less money get the slower path. If chosen, it needs the same deadline for both.

**One possible recommendation.** Option 3, with the new system taking a small share of applications at the end of August as a live rehearsal. Another examiner may prefer 2, if they trust the team's pace. Both are acceptable. Option 1 without conditions is not.

**Marking criteria (10 points).** Notices that 92% does not answer the question (1). Uses the trend 6, 7, 7 (1). Compares rehearsed load with peak (1). Notices that "September" comes after the close (2). Separates programme risk from product risk and shows at least one transfer from one to the other (2). Puts a cost or limit on each option (1). Writes a signal with a date (1). Says who is left out (1). Loses 2 points for recommending "close monitoring" without saying what would change the decision.
:::

## A research project that fits in one semester
**Question.** Do versions released by fixed date arrive with more defects than versions released when ready, within the same project?

**Method.** Edbert and colleagues compared moments within projects that already had a fixed calendar. Look for open source projects that **changed** their rule: they released by content and moved to releasing by date, or the reverse. Compare defects reported in the 30 days after each version, before and after the change, with similar projects that did not change.

**Data.** Public history of versions and of reported problems. Between 6 and 10 projects are enough for a pilot, with 200 reports read by hand to separate defects from requests.

**Threats.** A project that changes its rule usually changes other things as well. Versions by date are smaller, so compare defects per change included, and not per version. More people using it generates more reports without the product getting worse. And a project that abandoned the new rule drops out of the sample.

**What would answer "no".** Similar rates after adjusting for the size of the version. It would be good news for anyone with a set date, and a reason to look for the cause elsewhere.

# lembrar
## What is firm, what is reasonable and what is missing
**Firm.** The sum of the two parts, the condition for the shortcut, the date of lowest cost and the effect of variation are deductions. They hold if the assumptions hold. Brazilian law treats delay and defect with separate rules.

**Reasonable.** Time pressure tends to reduce quality, with exceptions, in a review of 102 papers. Testing inherits the delays of the earlier phases. The best way to run a risky project depends on the success criterion.

**Weak or absent.** In this search we did not find a study comparing teams that separate the two risks with teams that do not. The separation rests on logic, on cases and on neighbouring studies. Say so to anyone who sells it as proven practice.

## What is still debated
**Separate or integrate?** The defence guide separates the categories and warns that one risk spans several. Wallace, Keil and Rai find a current running between them. Those who separate gain clear owners. Those who integrate see the passage from one side to the other. This lesson's position: separate to **choose the remedy** and join to **decide the date**.

**Does a fixed date help or hinder?** On one side, it forces choices, cuts discussion and coordinates many people. The Hong Kong commission recognises that value: an uncertain date also has a cost for those who depend on it. On the other, it turns delay into silent cutting. Both happen together. What changes the outcome is having, in writing, a valve other than testing.

**Release early or release ready?** Arora's model favours early when fixing is cheap and buyers know what they are getting. This lesson's sum favours late when an escaped fault is expensive. There is no general answer. There is a price per fault, and almost nobody writes it down.

## Three open questions and how to investigate each
**What, inside a team, stops a deadline from turning into debt?** Edbert and colleagues found projects with the same cadence and opposite patterns, and did not find the cause [@edbert2025, p. 8-9]. *Method:* compare two projects with opposite patterns in depth, with interviews and a reading of the rules for accepting code. *Data:* public. *Threat:* two cases generate hypotheses, not proof. *It would change the conclusion:* finding that the difference vanishes once the age of the project is adjusted for.

**How do we measure success without asking only the person in charge?** Fernandes points out that the scales listen almost only to managers [@fernandes2022, p. 6]. *Method:* put the same scale to those who ran it, those who operate it and those who use it, at delivery and a year later. *Threat:* users do not know what was promised. *It would change the conclusion:* high agreement between the three groups.

**Are postponement rules written beforehand actually used?** We have cases in which they were missing, and that does not show they would work. *Method:* follow a set of launches with a written rule and record how often the signal failed and what was done. *Threat:* those who agree to take part are already careful. *It would change the conclusion:* signals that fail and are almost always waived.

## Take this to Monday
1. On the next risk sheet, write the **clean delivery** at the top: date, scope and planned testing.
2. Add a column: **which risk on the other side does this action increase?**
3. Count the weeks of testing left and compare them with the plan. If they have shrunk, say aloud who decided.
4. Ask for a price per escaped fault. A range will do.
5. Write three signals that postpone the date, and the halfway house that takes its place. Show them to whoever has least power in the room and ask: "would you feel comfortable using these?".
6. For each item cut, note who was counting on it and when that person will find out.

## When not to use it
In small, reversible and frequent deliveries, a sheet with two columns costs more than it protects. Fix it and carry on. In discovery work, there is no clean delivery to imagine. And in decisions that involve people's safety, the sum in money authorises nothing: there are limits that are not traded for a date, a subject for [aula:apetite] and [aula:alcada].

**What would make this lesson change its mind.** A study with an honest comparison in which teams using a single list, without separating, transfer less delay into testing. Or evidence that postponement rules written beforehand make teams postpone for any reason, with a loss greater than the chaos they avoid.
