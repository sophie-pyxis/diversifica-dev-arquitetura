# ideia
## The system was already running on Friday, and on Monday it was given a name
Between Noemi's Friday and her Monday, not one line of Lookout changed. The copy of the database was still untested, five accounts of people who had left were still open, and on-call still rested on one person. What changed was the field "who answers for it". That is the promotion to senior, in one line of a form.

It remains to say what the verb means. In job adverts, "being responsible for" sits next to "supporting" and "assisting", as if it were one more word for working. Here it has a narrower sense.

::: definicao Answering for a system
A person answers for a system when three things are true at the same time. She **knows** what state it is in, or can say what she does not know. She is **able to act**: she has access, time, a budget and someone to call. And she **tells** those affected what is happening, early and before being asked.
:::

The definition is this lesson's. Notice what was left out. Answering does not mean having caused it, nor doing everything with your own hands, nor paying personally when it goes wrong. Whoever uses the word in those senses is handing out blame, and the effect is well known: people begin to hide things. That is the subject of [aula:heroi] and [aula:segpsico].

```svg alt="Three boxes linked to the phrase answering for a system: knowing, with target and measure; being able to act, with access, time and money; telling, early and to those affected" legenda="Each box is one strand of the responsibility. Read from top to bottom. If a strand breaks, the other two do not hold: whoever knows and cannot act only watches, and whoever acts and does not tell leaves the others in the dark."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">answering for a system</text><path d="M200 42V62H70V84" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M200 42V62H70V84"/></circle><rect x="8" y="86" width="124" height="150" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="70" y="112" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">knowing</text><text x="70" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">target, measure</text><text x="70" y="164" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">who depends</text><text x="70" y="186" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">who touches it</text><text x="70" y="208" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">what I lack</text><path d="M200 42V84" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M200 42V84"/></circle><rect x="138" y="86" width="124" height="150" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="112" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">able to act</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">access</text><text x="200" y="164" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">time</text><text x="200" y="186" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">money</text><text x="200" y="208" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">cover at night</text><path d="M200 42V62H330V84" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M200 42V62H330V84"/></circle><rect x="268" y="86" width="124" height="150" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="330" y="112" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">telling</text><text x="330" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">early</text><text x="330" y="164" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">those affected</text><text x="330" y="186" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">no culprit</text><text x="330" y="208" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">with a date</text></svg>
```

The test of the three strands also helps you to refuse. If your manager offers the name in the field and offers no access, no time and nobody to share the night with, what is on the table is a label. We return to this in "Break it on purpose".

## What becomes yours, what stops being yours and what never was
| Matter | When you were mid-level | Now |
|---|---|---|
| A new screen | You make it, from start to finish | You agree it, review it and care about what it changes in the system |
| The target | You have heard of it | You know last week's figure and what to do if it falls |
| The cloud bill | Belongs to the infrastructure team | You explain to whoever pays why it went up |
| The copy of the database | It exists, it should work | You have seen one come back, with date and time written down |
| Access | You ask when you need it | You know who has it, and notice when there is too much |
| The night | You help if called | You are on the rota, and see to it that the rota is bearable |
| What changes another area's life | Somebody decides | You take the choice, ready to be made, to whoever decides |

The last line is the one most often confused. A gas system has targets that touch people's safety. If keeping the one-minute promise costs twice as much, the choice between paying and relaxing belongs to the area that lives with the consequence. Noemi brings the data, the price and her recommendation. Settling on her own what belongs to several teams is still outside this step, and it is good that it should be.

## "Owner" mixes three things that can be measured separately
In software, the word "owner" usually has three senses. Who **wrote** most of it. Who **knows** it today. Who **answers** when it fails. In Lookout, the first is Noemi, the second is split between her and Elói, and the third, until Friday, did not exist.

Research has mostly measured the first sense. A famous Microsoft study saw more failures in parts of Windows with no clear main contributor. Michaela Greiler and colleagues asked the question again in four products of the same company and confirmed the association. With refined measures, their model recognised files with a defect with a median precision of 0.74 and a median recall of 0.38 [@greiler2015]. To translate the second measure: it missed more than half of the files with a problem.

These are studies of association, in one company, about authorship of code. They do not show that putting a name on a form improves a system. That part is a reasonable bet, and the rest of this lesson is about making it pay.

## The loss nobody mentions at the party
There is a particular pleasure in finishing something well and seeing it work the same day. Whoever becomes a senior loses a good part of it. The return on the new work is slow, scattered and at times invisible: the night with no call, the bill that did not rise, the person who solved it without asking you.

There is another loss, a more delicate one. Until Friday, Noemi was the best on the team at one thing that everybody could see. On Monday she is a beginner at four. Missing the keyboard at 6 pm is no sign that the promotion was a mistake. It is the price of trading an old skill for one that has yet to arrive.

What has been measured about this is modest. A survey of 2,681 people in Australia followed 1,985 promotions of every kind. Satisfaction rises and then returns close to where it was. Control over the work, stress and hours stay higher for longer. Mental health gets a little worse after two years [@johnston2013]. That is the average of many occupations, and the change of role there almost always came with managing people or with pay. The figures, with their cautions, are in [aula:trilhas2].

## What stays with the neighbouring lessons
How senior is defined, with the studies on what sets that person apart, belongs to [aula:senioridade]. The levels and their criteria, to [aula:competencias]. Where to go next, through management or through technique, to [aula:trilhas2]. The first ninety days on this step are in [aula:diassenior], and the ordinary days in [aula:semanasenior]. What stays here is the turn: what changes on your Monday, and why the temptation to carry on as before is so strong.

# imagine
## The cook with the key must learn to look at the ceiling
**Where it holds.** The hall had its leak before she was given the key. The problem was not born with the responsibility; it only lost its excuse for staying anonymous. And cooking, the work she has mastered, is exactly what keeps her from seeing the bucket fill.

**Where it misleads.** The hall has one leak and one bucket. A system has dozens of things that have not dripped yet, and many make no noise: the open account, the copy that does not come back. Looking at the ceiling does not solve it. You need a list of what to check, with dates.

**What it hides.** Someone gave her the key. The story does not say whether they also gave her money for the roof, an evening off from the kitchen and the number of somebody with a ladder. Without these, the next party ends with an excellent cook apologising for the rain.

# preveja
## "I have prepared, so it will go smoothly"
The best research on beginning to answer for something dangerous is not in software. It is in hospitals, where the passage from learning to answering has a date, and where a mistake is costly.

Sue Kilminster and colleagues followed doctors in transition in six English hospitals, with 37 interviews, 11 half days of observation and 13 conversations with people who worked around them [@kilminster2011, p. 5-7 of the manuscript]. The conclusion is in the title: being prepared is not enough. What the person manages to do depends on her **and** on the place: on who is around, on the time of day, on what is already written down. That is why nobody arrives fully ready [@kilminster2011, p. 14-15 of the manuscript]. The authors propose treating the transition as a period of intense and critical learning, which the organisation either recognises or ignores.

Two findings of the study could have been written for Pedra Mansa. There were people starting in a new hospital on the night shift, with little experienced supervision. And it was common to borrow a colleague's password, because one's own had not been created yet [@kilminster2011, p. 13-14 of the manuscript]. One of Lookout's five accounts may have that story behind it. The rule existed; the place did not let people follow it.

## "Whoever has mastered the technique decides well in doubt"
Christine Roten and colleagues listened to 35 professionals from 12 Swiss hospitals about the passage to answering for the ward. Almost all began by saying that clinical knowledge is indispensable. The difficulties they described were others: bringing together the opinions of specialists who disagree, deciding without certainty, watching over the patient while letting the resident learn, coordinating people who do not report to you [@roten2022].

One head of department describes people who were technically up to date and suffered when deciding, for lack of confidence in their own judgement. And a resident tells the other side: the hard thing was working with someone who changed their mind all the time [@roten2022]. Deciding badly and deciding differently every hour are separate faults, and those below feel the second one more.

The translation to Lookout is this lesson's. When two signals disagree at three in the morning, the senior says: "I am going to do this for twenty minutes; if it does not improve, I will do that". The sentence carries the decision, the time limit and the condition for changing. Whoever is alongside is able to help.

## "A change of people is a detail on the organisation chart"
In many hospitals, all the trainees change at the same time of year. John Young and colleagues reviewed 39 studies on what happens to patients at that moment. The 13 of better quality, and the larger ones, more often showed a rise in deaths and a fall in efficiency during the changeover. On complications and errors, the studies were weak and contradicted one another [@young2011].

That is a mass changeover, in a hospital, and not one promotion in the middle of the year. The honest use of the result is small: passing responsibility on is a moment of risk, and deserves to be treated as a change to the system. In Noemi's case, it means her first week is a good subject for the notice board at the Emergency Centre, with the number of whom to call.

## "If nobody complained, we are meeting the target"
This prediction has a calculation behind it, and the calculation surprises. It takes up the next part.

# rodar
## A week with nothing late proves very little
On Thursday Noemi switches the measurement on. The target allows 1 late report in every 1,000. Lookout receives about 40 reports a day, an invented figure. A week goes by and none is late. Celeste asks: "so we are meeting it?".

Suppose the real system is worse than the target and is late with 2 in every 1,000. If late reports fall at random, the chance of a clean week is the chance of 280 reports going through, one after another. The program works this out for three different systems and then asks how many clean days would be needed to claim that the target is met.

```python rodar
from math import ceil, log

per_day = 40
rates = {"meets the target": 0.001, "twice as bad": 0.002, "five times as bad": 0.005}

for name, rate in rates.items():
    week = (1 - rate) ** (7 * per_day)
    month = (1 - rate) ** (30 * per_day)
    print(f"{name}: clean week {week:.0%}, clean month {month:.0%}")

reports = ceil(log(0.05) / log(1 - 0.001))
print(f"reports in a row with none late: {reports}")
print(f"days of measuring: {reports / per_day:.0f}")
```

A system twice as bad as promised goes a week with nothing late 57% of the time. The clean week hardly separates the two. To say "we meet it", with the usual 5% risk of being wrong, you would need 2,995 reports in a row with none late, close to 75 days.

```svg alt="Three curves that fall with the days. The one for 5 late in a thousand falls to almost zero in a month. The one for 2 in a thousand reaches 9 per cent at 30 days. The one for 1 in a thousand crosses 5 per cent only near day 75" legenda="Each curve is a system with a true rate of late reports. The height is the chance that the measurement shows no late report at all. Where the curve is still high, silence proves nothing."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">chance of seeing no late report</text><path d="M60 210H380" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 210V44" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 50L71 68L81 84L92 98L103 111L113 122L124 132L135 141L145 149L156 156L167 162L177 167L188 172L199 176L209 180L220 184L231 187L241 189L252 192L263 194L273 196L284 197L295 199L305 200L316 201L327 202L337 203L348 204L359 204L369 205L380 206" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 50L71 84L81 111L92 132L103 149L113 162L124 172L135 180L145 187L156 192L167 196L177 199L188 201L199 203L209 204L220 206L231 207L241 207L252 208L263 208L273 209L284 209L295 209L305 209L316 209L327 210L337 210L348 210L359 210L369 210L380 210" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 50L71 122L81 162L92 184L103 196L113 202L124 206L135 208L145 209L156 209L167 210L177 210L188 210L199 210L209 210L220 210L231 210L241 210L252 210L263 210L273 210L284 210L295 210L305 210L316 210L327 210L337 210L348 210L359 210L369 210L380 210" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 202H380" fill="none" stroke="#a9b7c6" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 5"/><text x="64" y="196.0" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">5%</text><path d="M252 58h28" fill="none" stroke="#34d399" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><text x="290" y="63" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">1 in 1,000</text><path d="M252 82h28" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><text x="290" y="87" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">2 in 1,000</text><path d="M252 106h28" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><text x="290" y="111" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">5 in 1,000</text><text x="60.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">0</text><text x="166.66666666666669" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">30</text><text x="273.33333333333337" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">60</text><text x="380.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">90</text><text x="220" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">days of measuring, at 40 reports a day</text></svg>
```

This changes the answer to Celeste. "Yes" is too early, and "I do not know" is too little. The honest sentence fits in two lines: "We have measured for seven days, with nothing late. It is too soon to vouch for the target; we can already say we are not ten times worse". Check the second part: at 10 late in 1,000, a clean week would have a 6% chance.

::: limite What the calculation assumes
It treats each report as an independent draw. Real failure comes in blocks: Lookout goes down, and thirty reports are late together. With failures in blocks, the clean days say even less than they seem to. The way to targets, measures and room for error is in [aula:slo]; the case of saying "it never happened again" at the right size, in [aula:historiaserro].
:::

Notice the part the calculation played. It did not make Lookout faster. It changed what Noemi **is able to claim**. Much of the new work is this: knowing how far your knowledge reaches.

# linhas
## The week the name goes on the sheet, in five moves
The sheet Solange handed over is the first document of this step. If nobody gives you one, write your own. Each move below produces a line.

1. **Say what it is for.** One sentence naming who suffers when the system stops. If you cannot write it, ask those who use it, and not those who programmed it.
2. **Ask what each figure is.** Target, measure, bill, time to come back. Write "nobody knows" where that is so, with the date. A gap admitted is information.
3. **Shut what is open now.** A present risk, a quick repair, someone with authority. That was the case of the accounts.
4. **Set the date for what needs preparation.** The test of the copy is given a day and a pair of people.
5. **Hand something to someone else.** Without this move, the other four happen at night.

The fifth is the one most often skipped.

There is a sixth, for the first three months: **call someone before you need to.** Google's workbook tells how a new team took over three services. They spent two months shadowing the on-call shifts of those who were leaving. In the third month the team began to answer first, with the old one as backup. Asking for help made nobody look smaller in the eyes of the others [@cook2018]. It is the company's own account, with people and time that Pedra Mansa does not have. The shape fits anywhere: in her first week of nights, Noemi answers, and Elói knows he may be woken.

## Five accounts, and why one came back
The case of the accounts has a lesson inside it. Noemi knew what to do and could have deleted all five herself, because she still had that power in the system. She asked Mirtes, who **blocked** instead of deleting, one at a time, watching what happened between one and the next. At the fourth, the Emergency Centre's report stopped.

What prevented a bad day was the method: a reversible step, a pause to see the effect, and the right person with a hand on the control. It is the same care as for any change in production, the subject of [aula:reversivel]. The reopened account was given a limit of two days, because an exception with no date turns into a rule.

There is a better question than "why did nobody close these accounts?". It is "how should security have found out?". A person's departure is known to human resources, to the manager and to whoever shared a desk with them. Nobody had agreed who would tell. Noemi and Mirtes agreed it.

## Passing the screen on without abandoning or hovering
In the Swiss research, a person new to the post says that delegating was extremely hard: when she did it herself, she was sure it was done. The authors say that newcomers tend to lean towards safety and hold on to the work, and let go little by little, with experience [@roten2022]. On the other side, those who were learning valued hearing something like "I would have done it differently, and this works too".

This is how Noemi passed the screen to Tobias.

- **What must be true at the end.** "The street crew confirms arrival with one tap, in gloves, in the rain."
- **What must not happen.** "If the tablet loses signal, the report must not vanish."
- **What is his to choose.** The design of the code, the order of the work, the names.
- **When she looks.** On Wednesday, the first ugly version. Before it goes live, the case of the lost signal.
- **What she will not do.** Rewrite it at night.

The last line was said out loud, and Tobias laughed. Every team knows someone who gives other people's work back redone the next morning. What people learn from that is to hand in less.

The conversation with the street crew fitted into three sentences: the new date, the reason and what stays the same until then. Adão, who uses the tablet in the cold, replied with a request: "then let me see it before it is ready". It was the best review the screen had.

## The first night with your name on it
In the second week, at 2.10 on a Wednesday morning, the phone rings. Lookout is receiving reports and not delivering them to the tablets. Noemi opens her laptop in the kitchen. Her first urge is to hunt for the defect, because she wrote that part. It is the old work calling again.

The three strands give another order.

- **2.10, tell.** She rings the Emergency Centre: "Reports are coming in and not going out. Call the crews by phone, starting now, until I ring you back". It takes twenty seconds. Gas does not wait for a diagnosis.
- **2.12, know.** How many reports are stuck? Four, since 1.55. She reads the addresses to the Centre, one by one, and waits for each crew to confirm.
- **2.20, act.** A change went live at 11 pm. She undoes it, without being certain that it is the cause, because undoing it is safe and takes three minutes. Reports begin to go out again.
- **2.31, tell again.** "It is back. Stay on the phone for another fifteen minutes, and I will confirm at 2.50."
- **2.50, stop.** She confirms, writes down the times and leaves the defect for daylight.

Notice what was left for later: finding out why. At two in the morning, the question that matters is who is without help. Google's workbook puts things in the same order in its guide for people on call: first reduce the effect on users, then fix the matter in full [@cook2018].

Notice too what she did not say. Noemi wrote the part that failed, and someone else put the change live. Neither fact helped the four addresses. In the morning, both enter the conversation as facts, along with what made them possible. How to run the whole night is in [aula:incidente], and how to write about it afterwards, in [aula:aposincidente].

## Eighteen thousand a month: explain the bill before arguing about it
Celeste receives the cloud invoice every month, with one figure and forty lines of service names. She pays without understanding it, and Noemi had never thought about that. Now the explanation is hers to give.

The first version of the email, which stayed in drafts, had the names of the services and a comment: "a good part is records kept for nothing because of an old choice". The old choice was Elói's. The sentence was accurate and would have had two readers: Celeste, who would gain nothing from it, and Elói, who would learn of the mistake from the Centre.

The version she sent has four lines, with invented amounts that add up to the 18 thousand:

| What it is for | Per month | What happens if we cut it |
|---|---|---|
| Receiving and delivering the reports | 7 thousand | Lookout stops |
| Map and route for the crews | 5 thousand | The crew goes back to a spoken address |
| Keeping the record of everything for two years | 4 thousand | We lose the history beyond the period Celeste chooses |
| Test environment, on day and night | 2 thousand | Nothing at night; by day, the team stops |

And one sentence: "The last two can come down. I will deal with the test one this week. The records depend on you: for how long does the Centre need to look up an old report?".

The table swapped service names for uses. It separated what Noemi decides from what Celeste decides. And the past became a question about the future. Before sending it, she showed the text to Elói, who corrected one amount and told her why two years: in 2023, a lawsuit asked for a record twenty months old. The waste had a history. Showing a cost without humiliating anyone begins with hearing that history from whoever was there.

## Elói said no, and the team needs him
Solange offered the post to Elói first. He turned it down. In the corridors the readings came quickly: no ambition, fear, too comfortable. None of them had asked him anything.

What Elói told Noemi was more straightforward. He likes solving what breaks. He does not like budget meetings. He has a life arranged around a timetable. And he was tired of doing alone something that should be done by three.

Research on people who stop climbing tends to treat the matter as a problem, and the very name, plateau, already does so. Theresa Smith-Ruig interviewed 52 people in accounting in Australia and found a more varied picture. For some, the end of the climb was frustration. Others used it to change the direction of their career. The meaning depended on what each of them called success, and staying in a post did not mean wanting to stop learning [@smithruig2009].

Whoever stays needs three things, and the person who has moved up is the right one to defend them:

- **Work that is still interesting.** Elói now chooses, every quarter, one deep repair.
- **A rota that does not rely on his goodwill.** Noemi's name went on it, and a third was being sought. In a study with 157 people from several occupations, what went with fatigue was the stress of not knowing whether they would be called, and not the number of hours on standby [@ziebertz2015]. A night agreed in advance is already a change.
- **A no that does not expire.** Nobody comes back every six months to ask "and now, would you?". If he changes his mind, he knows whom to talk to.

There is a caution on the other side. "He prefers it that way" may be true, and may be a team's excuse for leaving the nights to the same person. The difference shows when something else is offered in earnest. Ask in private, and write down what is agreed. As for what is known about being on call and what Brazilian law says, see [aula:projeto7] and [aula:heroi].

# quebre
## The work of the old step goes well, and that is why it is hard to let go
The summary of the 30 tickets is the most common stumble in this passage. It has a logic of its own. The old work has an end, an audience and praise. The new work begins with questions nobody can answer, and its first result is finding out that things are worse than people thought.

Six signs that you have gone back to the previous step, written to be checked on a Friday:

| Sign | What to ask |
|---|---|
| Every hard task ends up with you | Who else on the team could do it, with three hours of mine? |
| Your list only has things to finish | Which line of the system's sheet changed this week? |
| You heard of an outage in the corridor | Why did the alert not reach me? |
| You redid someone's work at night | What did I leave unsaid when I passed it on? |
| You do not know the amount of the last bill | To whom do I owe that explanation? |
| Nobody has brought you bad news for a month | Is all well, or are they sparing me? |

One sign alone means nothing. There are weeks when the senior does need to take the hard task, and a small team sometimes has no one else. What should worry you is the sheet standing still.

## Answering without being able to act does harm, and effort does not fix it
Go back to the second strand. Imagine the same sheet with another reply from Solange: "You answer for Lookout. Access sits with infrastructure, there is no money, and the rota stays as it is". Noemi now has the risk and no lever.

The literature on stress at work has an old and much tested model for this. High demand with little control is the combination linked to the worst outcomes in well-being, and a review cited by David Johnston and Wang-Sheng Lee found considerable support for the idea [@johnston2013, p. 2-3]. We read the model in their description, and not in the original source.

What to do is a conversation, and it goes better with the sheet in your hand. Noemi might say this:

"I accept answering for Lookout. For that I need three things I do not have today: access to restore the copy, a third name on the rota and four hours a week away from tickets. If any of them is not possible now, I need us to write down which part I do not answer for yet."

The last sentence is the one that protects both of them. It turns a "we cannot" into a known limit. If Solange is unable to give anything, the information goes up a floor: the company has an emergency system with nobody answering for it, and a name on the form.

::: exemplo When the title arrives alone
In some companies "senior" is a way of recognising someone without touching pay or work. It may be a sincere gesture. Read the whole package: what becomes mine, what leaves my desk, what changes in pay and on-call, when we review it. A new title with all of the old work is the same job, with more people able to ring you.
:::

## Whoever wrote the system needs someone else to inspect it
Noemi has a rare advantage: she knows Lookout from the inside. The same advantage creates a blind spot. When a figure on the sheet looks bad, she knows the reason, and the reason sounds like an answer. "Delivery is slow because the map is slow" explains the delay, and the delay is still there.

Three defences against yourself, all of them cheap:

- **Someone else reads the measure.** Celeste gets the week's figure straight from the screen, without passing through Noemi's explanation.
- **Someone else restores the copy.** If only the author can follow the script, the script does not exist yet.
- **Criticism of the old design has a set time.** Once a quarter, Tobias and Elói list what they would change in Lookout. Noemi writes it down and does not reply on the spot.

The third is the hardest to keep to. The first time, she explained every item, and the list stopped at the fourth. The second time she stayed quiet, and eleven came. This is experience of the trade and this lesson's inference. Do not take a figure from it.

## Yesterday's colleagues are the part nobody rehearses
On Friday, Noemi had lunch with the team and complained about the rota. On Monday, the rota is her business. She did not become anyone's manager. Even so, her opinion weighs more now, and those who talk to her know it before she does.

Two small scenes show the change. In a review, Noemi writes "I might do this differently". Months earlier, that opened a conversation. Now Tobias redoes everything without asking. In another, someone mentions a fault at the lunch table and adds: "but this needn't go on the sheet, right?".

In the first, she learns to mark the weight of what she says: "this is my taste, feel free to ignore it" or "this I need changed, because of the lost signal". In the second, there is a choice with a cost. If she keeps the secret, the sheet lies. If she takes the fault to the meeting with the name of the person who told her, it is the last news she hears at lunch. The middle way is to speak there and then: "the fault has to go on the sheet; who mentioned it does not. Do you want to write it with me?".

Some distance remains, and there is no use pretending otherwise. What can be offered in return is predictability: people know what she does with what she hears.

::: debate One name on the sheet, or the whole team?
**One name.** When everybody answers, each person assumes that another is looking. A name creates someone who notices the untested copy and the open account.

**The team.** A name creates a single point of failure with holidays, flu and job offers. And it may teach the others not to look.

Both positions are right about different parts. **Noticing and telling** work better with one name. **Knowing and acting** need several people. On Lookout's sheet, the field "who answers" has Noemi, and the lines for the night, the way back and the access always have two names. If one day every line has only hers, the company has swapped Elói for Noemi and called it a promotion.
:::

## What the comparison with hospitals does not support
This lesson leaned on medicine because that is where the passage has been studied. Three differences weigh against it.

- **The preparation is different.** A doctor spends years in supervised training, with stages and exams. In software, the passage is often an email.
- **The mistake is different.** Not every system puts people at risk. Lookout does, and was chosen for that. In a system for booking rooms, half of this lesson's urgency is exaggeration.
- **The studies describe, and few of them measure.** The Swiss and the English ones are made of interviews and observation, with dozens of people. They show how the passage is lived, and not how much each measure helps. The suggestion of pairing newcomers with an experienced person appears in them as a request from those who lived it, still to be tested [@roten2022].

A Dutch interview study with 14 professionals reaches a similar outline: new elements that disrupt, the way the person perceives them and acts, and the development that follows [@westerman2010]. Three countries and similar designs say something about the shape of the passage. About software, we did not find in this search a study that followed people becoming seniors, before and after.

# agora
## Exercises
::: exercicio The sheet for your own system
Choose a system you use or maintain, even a small one: the residents' association spreadsheet, the school website, a service at work. Write the eight lines of Noemi's sheet. Where you do not know, write "nobody knows" or "I do not know", which are different things.
:::

::: solucao
There is no single answer. A good result has these marks: the first line names a **person** who suffers when the system stops; at least one line says "I do not know"; the line about the copy gives the date of a restore, and not of the latest copy; and the last line is work of yours that you enjoy. If every line was filled in within five minutes, be suspicious of the third and the fifth.
:::

::: exercicio How many days before you can claim it?
Another of the company's systems, the one that books meter readings, promises at most 5 failures in every 1,000 bookings and receives 200 a day. How many bookings in a row with no failure would be needed to claim that the promise is kept, with a 5% risk of being wrong? How many days? Why is the answer so much smaller than Lookout's?
:::

::: solucao
You need $(1-0.005)^n \le 0.05$. Hence $n \ge \ln 0.05 / \ln 0.995 \approx 597.6$, that is, 598 bookings, which take 3 days. Two things shorten the wait: the promise is five times looser, and the volume is five times larger. Together they give close to 25 times, the ratio between 75 and 3 days. A tight promise in a system with little traffic is the hardest to prove, and that is the case of almost every emergency system.
:::

::: exercicio The message to the team
Write the message, of up to eight lines, in which Noemi tells the team that the screen has passed to Tobias, that the date has changed and that Elói did not get the post because he did not want it. It will be read by Tobias, by Elói and by the street crew.
:::

::: solucao
Give 0 to 5, one point per item: (1) the new date appears in the first or second sentence; (2) Tobias appears as the person doing it, and not as a helper; (3) the reason for the delay is a choice of Noemi's, and not slowness of his; (4) nothing is said about Elói's decision that he has not agreed to, which usually means **leaving the matter alone**; (5) there is a request or a next step.

Item 4 is the trap in the wording. The refusal is his, and telling it in public, even with affection, takes from him the choice of who knows. A possible version: "The street crew's screen goes out on Tuesday the 14th, and not on Friday. Tobias is leading it. The change is my choice: this week I am building the measure of the reports with the Emergency Centre. Adão will see the first version on Wednesday. If you want to look at it with him, talk to Tobias. If the date causes trouble for a shift, ring me today".
:::

::: exercicio Qualifying case: accept or not
Raul works at a fictional water company. His manager offers him a senior post with a 6% rise. He would begin to answer for the system that handles water outages. The present rota has two people, and he would be one of them, on alternate weeks. Access to production stays with another team, which works office hours. In the past year there were nine calls at night. The manager says "we will sort it out later". Write what he should ask, what you would recommend and what would change your mind.
:::

::: solucao
**What a good answer notices (up to 2 points).** The second strand is missing: at night Raul answers and is unable to act, because those with access are asleep. And a rota of two people puts each of them on standby for half the year, however few the nine calls may seem.

**The questions (up to 1 point).** What is done today at three in the morning? What does the contract say about time on standby, and who in the legal area confirms it? Does "later" have a date?

**The recommendation (up to 1 point).** More than one can be defended. Accept with written conditions and a review in 60 days. Accept the daytime part and state in writing that the night still has nobody answering for it. Turn it down for now. Accepting with nothing agreed is the weakest, because it turns the company's problem into a personal failing.

**What would change your mind (up to 1 point).** Emergency access that leaves a record, a third person with a name, or the decision that at night an automatic notice will do and nobody answers until seven.
:::

## A small study, possible in one semester
**Question.** Does the eight-line sheet, handed over on the first day, change what newly promoted seniors do in the first month? **Method.** In a company with a few dozen promotions a year, draw lots for who receives the sheet and who has the usual conversation. **Data.** How many lines went from "I do not know" to an answer in 30 days, judged by someone who does not know who received what. **Threats.** Few people; talk between the groups; and the greatest risk, which is measuring how the sheet is filled in instead of the health of the system. A second measure, such as the time a restore takes on day 60, helps.

# lembrar
## What is firm and what is a bet
**Firmer.** People who begin to answer for something find decision, coordination and supervision hard, besides technique; this appears in studies from three countries, with similar methods. Performance on arrival depends on the place as well. Mass changeovers of people in hospitals coincide with worse results in some measures.

**Reasonable.** That the same happens in software. That the sheet helps. That handing work to someone else is the move that makes room for the others.

**Unproven.** That there are six signs of slipping back to the old step. The list is this lesson's, written to start a conversation.

**How far we read.** Of the nine works in this lesson, four were read only as abstracts: Westerman, Young, Smith-Ruig and Greiler. What we attribute to them is what the abstract says.

## One step up
**A specialist or tech lead** looks at the same Monday and asks about the next Lookout. How many of the company's systems have the field "who answers for it" blank, and what does the team agree so that the next name does not receive the sheet after the post? That person's answer shows in other people's work: Tobias decides well when Noemi is away. See [aula:chegarespecialista].

**Those who run the company** tend to read the story as one of a promotion well or badly chosen. It is worth reading another way. The company promised the public a call-out within a minute for three years, without measuring, with one person covering every night. Neither was Noemi's decision. If the directors ask "who is responsible for Lookout?" only after the outage, they teach everyone that answering is a risk with nothing in return, and the next Elói will say no as well.

## For Monday
Copy it, fill in what you know and write "nobody knows" in the rest.

| Line | Your answer | Date |
|---|---|---|
| What it is for, and who suffers if it stops | | |
| The target, and the latest measure | | |
| The month's bill, and who pays it | | |
| The last restore somebody saw succeed | | |
| Who has full access | | |
| Who answers at night, and who steps in | | |
| What I used to do and will pass on | | |
| What is missing for me to be able to answer | | |

The last line is the most important one to take to your next conversation with your manager. It is the difference between a name on a form and a person who is able to answer.
