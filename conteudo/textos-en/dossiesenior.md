# ideia
## The decision is made in a room you are not in
At some point, four or five people will talk about Noemi for ten minutes. Some have never seen Lookout. One remembers July. Solange will speak for her, with whatever she has in her hand and whatever she manages to recall.

The file exists for that room. It has one job: to make the conversation be about facts that anyone there can check.

::: definicao Checkable proof
A claim about your work that comes with three things: **where** the record is, **who** can confirm it and **what would make it false**. If the third is missing, you have written praise.
:::

The definition is this lesson's, and it has relatives in older trades.

## What auditing knows about believing paper
Those who audit companies make a living by deciding what to believe. The Brazilian standard on audit evidence says that reliability depends on the source, the nature and the circumstances, and warns that every general rule has exceptions. With that said, it gives a useful order. What comes from an independent source is worth more than what comes from inside. What the person saw is worth more than what they were told. The written is worth more than the spoken, and the original more than the copy [@nbcta500, p. 290-291].

The standard deals with accounts, and not with careers. The translation is this lesson's:

| Weaker | Stronger | In Noemi's file |
|---|---|---|
| I say so | Someone else says so | Celeste writes what changed at the Emergency Centre |
| My spreadsheet | A dashboard another area keeps | The dashboard of reports belongs to the Centre |
| I tell how it went | The person sees it happen | An invitation to watch the next rehearsal of the way back |
| Memory of a meeting | The minutes made that day | July's public note |

Notice that the middle column gives work to other people. That is a real limit. Ask for little, and ask for what the person can do in five minutes.

## The three signs of this step
To move on from senior, this course's ladder looks at three things. All three speak of the system and the team, and none speaks of how much you know.

1. **Your system has a target, a measure and a way back.** Proof: the figure, the source and the last time someone saw it come back.
2. **You explain the cloud bill to the person who pays it.** Proof: a decision the other person made because they understood.
3. **After the incident, the team is better, not quieter.** Proof: what changed, and someone who began to tell what they would once have hidden.

The next step, specialist or tech lead, will ask for something else: that the team decides well when you are away. So, in Noemi's file, the lines in which someone else is at the keyboard count double.

## What stays with the neighbouring lessons
How to separate what you did from what the team did, in [aula:impacto]. The plan for building the proofs still missing, in [aula:carreira] and [aula:pdi]. How a rubric is made, in [aula:rubrica]. The bias of those who assess, with the figures, in [aula:viesavaliar]. Who speaks for you, in [aula:patrocinar]. What stays here is the file of someone who answers for a system: what goes in, what comes out and what to do with the worst day of the year.

# imagine
## The buyer wants to know about the leak
**Where it holds.** The repair invoice proves three things at once: there was a problem, someone noticed and someone solved it. The photograph of the tile from below is better than the one of the front, because it shows the place where the fault would be.

**Where it misleads.** A house buyer can visit twenty others. Whoever decides a promotion compares two or three people, in a hurry, and hardly ever opens the whole file. The first page carries the weight.

**What it hides.** The seller gains from the sale. You gain from the file too, and the reader knows it. That is the reason for including what counts against you: not out of nobility, but because a file with nothing but good news is read as advertising.

# preveja
## "Good work speaks for itself"
The work of this step has a disadvantage when it comes to speaking: when it goes well, nothing happens. Nelson Repenning and John Sterman studied improvement programmes from the inside in more than a dozen companies. As an organisation comes to live by putting out fires, it rewards and promotes those who save the project at the last minute. The work that would have prevented the crisis is left with no owner and no applause. Someone in the car industry summed up the situation in the sentence that became the title of the article: nobody gets credit for fixing a problem that did not happen [@repenning2001, p. 80-81].

They describe a circle. In time, the top comes to be made up of those who rose by fighting fires, and these people see worth in those who resemble them [@repenning2001, p. 81]. These are case studies in industries of the 1990s. If your company is like that, the file has to translate. "Calls in the small hours fell from 31 to 12" is the way to show a fire that did not take place.

## "The figure is good, so it proves it"
The next part does the sum for the nine late reports. It brings good news and a caveat that Noemi would rather not write.

## "If I tell the mistake, I am out"
It may happen. The same article tells of companies where engineers hid serious faults for fear of punishment. In one of them, the weekly progress meeting was nicknamed the liars' club [@repenning2001, p. 80]. In a place like that, whoever tells first pays alone.

So the question comes before the file: what happened to the last person here who told a mistake? If you do not know, ask Solange. In Pedra Mansa, the answer was Lívia, who two months earlier had announced that she had deleted the wrong test table, and the next day was teaching the team how to avoid it.

## "My proofs are clear to any reader"
Rufino read the first line and asked whether nine late was a lot. For Noemi, the answer was in the line: the target was 1 in 1,000. She had been doing the division in her head for a year. Writers are unable to read their own text without knowing what they know. Only someone else can do the cold read, and they need to come from outside.

# rodar
## Nine late in 14,600: what can be said
The target accepts 1 late in every 1,000 reports. In the year there were 9 in 14,600, or 0.62 per thousand. The target was met. The next question, which a careful person would ask, is another: could a system whose true rate was worse than the target have had a year like this by luck?

The program looks for the true rates that fit nine late reports. It uses the Poisson distribution, which counts rare and independent events, and finds the two ends by trial, halving the doubt at each step.

```python rodar
from math import exp


def up_to(k, mean):
    term = total = exp(-mean)
    for i in range(1, k + 1):
        term *= mean / i
        total += term
    return total


def search(condition, low=0.0, high=60.0):
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if condition(mid) else (low, mid)
    return low


late, thousands = 9, 14.6
lowest = search(lambda m: 1 - up_to(late - 1, m) < 0.025)
highest = search(lambda m: up_to(late, m) > 0.025)

print(f"measured: {late / thousands:.2f} per thousand")
print(f"95% range: {lowest / thousands:.2f} to {highest / thousands:.2f}")
```

The range runs from 0.28 to 1.17 per thousand. The point is within the target, and the upper end goes past it.

```svg alt="A scale of late reports per thousand. The green band runs from 0 to 1, the target. The point is at 0.62, inside it. The yellow bar runs from 0.28 to 1.17 and goes a little past the limit" legenda="The point is what was measured; the bar, the true rates that fit that measurement. Notice that the right-hand end leaves the green area. The target was met in the year, and the future is not yet proved."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">what 9 late in 14,600 lets you say</text><rect x="40" y="70" width="220" height="64" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="48" y="62" font-size="15" text-anchor="start" fill="#34d399" font-weight="600">within the target</text><path d="M102 102H297" fill="none" stroke="#facc15" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="176" cy="102" r="10" fill="#facc15"/><text x="175.52" y="126" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">0.62</text><path d="M40 146H370.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M40 141v10" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="40" y="168" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">0</text><path d="M150.0 141v10" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="150.0" y="168" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">0.5</text><path d="M260 141v10" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="260" y="168" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">1</text><path d="M370.0 141v10" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="370.0" y="168" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">1.5</text><text x="200" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">late per thousand reports</text><rect x="40" y="206" width="14" height="14" rx="7" fill="#facc15"/><text x="62" y="218" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">bar: from 0.28 to 1.17, 95% range</text></svg>
```

The two sentences below are both tempting, and only one fits in the file without a caveat:

- "In the past year, Lookout met the target." That is a fact about what happened.
- "Lookout is a system that meets the target." That is a claim about the future, and nine late reports are not yet enough to hold it up.

::: limite The sum assumes independence, and July was not independent
Six of the nine late reports came on the same day. Events in a block make the true range **wider** than the one calculated. The honest reading is to separate them: three late reports scattered over 364 days, and one bad day with six. They are two stories, with two repairs.
:::

Noemi put the second reading in the file: "9 late, 6 of them on a single day, told below". Rufino liked that line better than the first. It shows that someone looked at the nine, one by one.

## From 18 to 14.5: how much of the fall is mine?
The bill fell by 3.5 thousand a month between March and October. Rufino, who has read invoices for twenty years, wanted to know where from. It is the question that knocks down most proofs of cost, and it is worth answering first. Noemi opened the difference into parts, all invented for the lesson.

| What changed | Per month | Who decided |
|---|---|---|
| Records kept for one year instead of two | down 1.9 thousand | Celeste |
| Test environment off at night | down 1.1 thousand | Tobias and Noemi |
| Copy of the database every 30 minutes | up 0.9 thousand | Celeste |
| The map supplier cut its price | down 1.4 thousand | Nobody here |
| **Total** | **down 3.5 thousand** | |

Three things appear. The supplier accounts for 1.4 thousand, and that would have happened without anyone leaving their chair. The new copy **raised** the bill, and was a good decision. And the part that came from the team's choices is 3 thousand saved, with 0.9 thousand spent on safety.

The sentence that went into the file: "The bill fell by 3.5 thousand a month. Of that, 1.4 was the supplier's discount. The rest is three decisions, one of them to spend more so as to lose fewer reports". It grew longer and lost 1.4 thousand of its shine. It won over Rufino, who began to quote it in other meetings as an example of a bill explained.

## From a list of 84 items to three proofs
Noemi's history had 84 entries. Almost all were true, and together they said nothing. She put each one through three questions, in this order.

1. **Does it speak of the system or of the team?** Those that spoke only of her fell. 31 were left.
2. **Can an outsider check it?** 14 were left.
3. **Does it show one of the three signs?** 6 were left. Two told the same thing.

Of what fell, part went to another list, hers alone: things she is proud of. It is worth keeping. A file is a narrow portrait, and whoever confuses it with their own worth suffers twice on hearing a no.

## Rufino's eight minutes: how a cold read is done
Noemi asked Rufino for something hard: to read without her explaining anything. The rules fit in four lines, and the third is for the writer.

1. The reader comes from another area and owes no favour.
2. There is a clock on the table. Ten minutes, at most.
3. The writer stays silent and notes where the person **stopped**, went back or frowned.
4. At the end, a single question: "what would you say about me to someone else, tomorrow?".

Rufino stopped at "9 late", went back at "path without maps" and laughed at "action turned down". When he heard the question, he answered: "that you look after the emergency system, that it went down once and that more people know how to get it up again. Oh, and that you don't hide things".

It was almost what she wanted. The cloud bill was missing: it took up a third of the page and had not stayed in his memory, and he was the person from finance. Noemi shortened that passage and moved it to the beginning.

Notice that she did not ask "did you like it?". The answer would have been yes, and it would have been of no use.

# linhas
## The sheet, filled in
One page. The rest is an annex, for whoever wants to open it.

| Sign | What changed, before and after | My part | Other people's part | Where to check, and who confirms |
|---|---|---|---|---|
| Target, measure, way back | From "nobody measures" to 9 late in 14,600 (target: 14). From nobody who knew how to restore the database to four people. Back in 50 minutes | I switched the measure on; I wrote the script for the way back | Lívia, Tobias and Elói did the rehearsals; Celeste set how much can be lost | The Centre's dashboard; record of the three rehearsals. Celeste, Elói |
| Bill explained | From 18 to 14.5 thousand a month | I built the table by use | Celeste cut the two-year record to one; Tobias switched the test environment off at night | Invoices for March and October; Celeste's email. Rufino |
| After the incident | 47 minutes in July. 7 actions: 6 done, 1 turned down. Since then, five small faults were reported by those who made them | I approved the change that caused the outage. I told the Centre 9 minutes late. I led the conversation afterwards | Lívia proposed the most useful action; Tobias wrote the note | Public note; list of actions. Lívia, Celeste |

The fourth column often frightens people: "if I give the credit away, what is left for me?". The third is left, and now it is credible. And so is a sign that, with you, people get seen.

The last row of the sheet has a proof hardly anyone thinks of. "Five faults reported by those who made them" is the most direct measure that the team did not fall silent. Noemi had not planned it. She found it on rereading the messages from August to December.

## What to say about July, and in what order
The version that went into the file has six sentences.

"On 14 July, at 7.12 pm, Lookout stopped for 47 minutes. Six reports arrived late, the longest by 11 minutes. Nobody was hurt. The cause was a change to the map service that I approved without testing the path without maps. I told the Emergency Centre at 7.21, 9 minutes later than I should have, because I began by looking for the fault. We agreed seven actions: six are done, and we turned one down, with the reason in writing."

The order is: what happened, who suffered, why, my part, what changed. The supplier's name does not appear, and its failure is in the full note. Notice that the sentence about her own part comes whole, with a figure, no "unfortunately" and no adjective.

The action turned down deserves a line: someone proposed requiring two approvals for every change. The team decided not to, because July's change **had** two approvals and neither person ran the test. They chose to require the test. Turning something down with a reason shows more than complying.

The conversation after the outage has support in studies too. A synthesis of 46 samples found performance about 25% better, on average, in groups that held well-run reviews of what had happened [@tannenbaum2012]. These are military, health and other teams, and "well-run" carries much of the result. The way through that conversation is in [aula:posmortem].

## The rubric: 0 to 5 for each sign
Use it to assess yourself and ask someone else to do the same without seeing your mark. The gap between the two is the conversation that matters.

| Mark | Target, measure and way back | Bill explained | Team after the incident |
|---|---|---|---|
| 0 | I do not know the target | I have never seen the bill | We did not speak of what happened |
| 1 | I know the target; nobody measures | I know the total | We wrote a note; nobody reread it |
| 2 | We measure; nobody has tested the way back | I know what weighs most, and only I understand it | There are actions written down, most of them open |
| 3 | We measure, and I have seen the system come back | Whoever pays understood and asked a good question | Most of the actions were done |
| 4 | Someone else brought it back without me | Whoever pays made a decision with the table | The team turned one action down with a reason, and the fault has not come back |
| 5 | The target changed a priority of the team or the area | The decision still held months later, without me in the conversation | Someone reported a fault of their own before it was found |

Noemi gave herself 5, 4 and 5. Lívia gave her 4, 4 and 5, and explained: "the target has not yet made us give anything up". Noemi thought of arguing. Then she changed the mark and wrote Lívia's sentence in the file, as something to do.

A 3 in one of the three rules nobody out. Each company's cut-off is its own, when there is one. Ask.

## The same proof in three sizes
Those who decide read in layers, and almost everyone stops at the first. Write all three.

**A sentence**, for Solange to say in the room. "When Lookout goes down, four people know how to bring it back in 50 minutes; before, nobody did."

**A paragraph**, for the page. "The way back from the copy had never been tested. The first rehearsal took 4h10 and failed at two steps. The third took 50 minutes, with someone else at the keyboard. The greatest loss fell from 24 hours to 30 minutes of reports, by decision of the Emergency Centre."

**An annex**, for whoever doubts it: the record of the three rehearsals, with the time of each step.

Write from the bottom up. First gather the annex, then sum it up. Whoever begins with the fine sentence ends up looking for proof of it, and always finds some.

## The file is made on Fridays, and not the night before
Noemi took three weeks because she put it all together at once. Half of the time went on remembering. If she did it again, she would use five minutes a week, at the end of the Friday note that appears in [aula:semanasenior]:

- one thing that changed, with its value from before;
- who else was there;
- where it was recorded.

The value from **before** is the one most often lost. Once the alarm stops ringing, nobody can say how many times it used to ring. If you are going to repair something on Monday, write down today how it is.

## What does not count, and why it is tempting
- **Hours and weekends.** They count the price. If they were needed, the system has a problem for you to solve.
- **Years of service.** They say how long you stayed.
- **Tools and certificates.** They say what you may be able to use. The file shows what you used, and for what.
- **Praise with no fact.** "The best person I have worked with" warms the heart and does not help those who decide. Ask whoever praised you for a day and an example.
- **Proof only you can open.** A dashboard behind your password is your word with a chart.
- **The team's result with your name on it.** Someone from the team will read it.
- **What was going to happen anyway.** If the bill fell because the supplier cut its price, say so. Rufino knows.

## Asking someone to confirm is asking a favour
Noemi wrote to three people. The message to Celeste: "I am applying for the tech lead post. One of the proofs is the change to the bill in October. Would you confirm, if anyone asks, what you decided and why? If you would rather not get into this, I will use only the invoice, and that is quite all right".

The last sentence is what makes the request honest. Without it, someone who depends on Lookout every day would find it hard to refuse. Notice what Noemi did **not** ask: that Celeste praise her, or agree an answer with her.

# quebre
## A file also shows who taught you to write it
A well-made file may reflect the work, and may reflect a good mentor. Erik Driessen and colleagues reviewed 30 studies on files of evidence in medical training. They worked better where the goals were clear, there was mentoring and the time asked for was reasonable. Agreement between assessors was moderately good, and improved with global criteria and discussion among them [@driessen2007].

Turn that round and the unfairness appears. Where there are no clear goals and no mentoring, whoever already knew how to write the file wins. In Pedra Mansa, Noemi had Solange to cross out 78 lines. The other candidate, Ivan, who gave her the advice about July, had a manager on holiday.

If you have been through this, the most useful contribution is to show your file to those coming behind. Another review from the same field lists what the evidence needs to be: sufficient, valid, current and authentic [@wilkinson2002]. Four words on a sheet of paper, given to everybody on the same date, are worth more than advice given to those who have lunch with the managers.

## The same sentence is worth more in some mouths
Shelley Correll and colleagues read written assessments in a large technology company. Men and women were described as technically able in equal proportion. But "taking charge" went with the highest marks for him, and not for her [@correll2020].

One person's file does not repair this. It takes away a little of the space in which judgement runs loose, because it swaps "is she firm?" for "did the way back take 50 minutes?". The people with the most power to repair it are those who assess: criteria written beforehand, the same question for everyone and somebody in the room with the task of noticing when an adjective appears for only one of the people. The studies on this are in [aula:viesavaliar].

There is a caution for the writer. If you tend to shrink what you did, ask someone to circle the sentences in which you hid. Lívia circled three in Noemi's file. All of them said "I helped".

## What must not go in the file, even if it is good proof
Whoever answers for a system has access to things the file must not carry. It will travel by email, end up in shared folders and, at times, leave the company with those who read it.

- **Customers' data.** Not even one address to illustrate July's six reports. The number is enough.
- **A security flaw still open.** "I found out that portal X accepts any password" proves competence and opens the door. Talk to Mirtes, and write the proof after the repair, without the way in.
- **A colleague's mistake with her name on it.** That goes for Lívia, who told her own mistake trusting the team. The row in the sheet says "five faults", with no names.
- **A private conversation.** Celeste's praise in the corridor goes in only if she wants to write it.

The test is to imagine the page on the desk of somebody you did not choose.

## When the person who should carry the file does not want to
Solange helped. Many people have no Solange. A manager may disagree that you are ready, may be afraid of losing whoever holds the system up, or may not care. From outside, the three situations look alike.

Ask with a choice inside the question: "would you put my name forward today? If not, what is missing?". An answer with a fact in it is disagreement, and disagreement can be worked on. "You are too important where you are" is the second situation. It has a way out that is in your hands: showing that the system runs without you, with names and dates. The line about the four who can restore the database answers this as well.

If it is the third, or if what you hear changes every month, find out what your company's formal route is and use it openly: "I am going to ask human resources how applications work, and I wanted you to hear it from me". Going over someone's head in secret tends to cost more than the no. What sponsoring means, and how to ask for it, is in [aula:patrocinar].

## Sponsorship, politics and the meeting you do not attend
On Tuesday, Solange and four other managers will decide. There are two names. In September, Ivan delivered the customers' new app, with a party and a cake. The commercial director was in the photograph. Lookout had no photograph.

Three moves are legitimate, and all three have a price.

- **Give Solange a sentence that survives the room.** Not the whole page: one sentence. "When it goes down, four people know the way back, and before nobody did." The price is choosing only one.
- **Ask those who gained from the work to tell it.** Celeste has lunch with the operations manager. If she tells what changed at the Centre, she tells it in her own voice. The price is that you do not control what she will say.
- **Talk to Ivan.** Both of them want the same post, and they will go on working together on Wednesday. Noemi went to him: "I want you to hear from me that I am applying. I will not speak about your work in my conversation with Solange". The price is an uncomfortable conversation.

What goes beyond the limit: belittling Ivan's work "out of concern", spreading word that his app was late, promising a manager support in return for a vote. The test is the usual one: would you do it if the person were reading?

There is one more reading Noemi had to do alone. Perhaps Ivan is the better choice. The app has two hundred thousand people using it, and he trained two others along the way.

## The answer was no
Solange called Noemi in on Thursday. The post went to Ivan. The reason given: this year, the company needed someone with experience of systems aimed at customers.

What one feels at that moment obeys no rubric. And what one thinks of it changes over time. Maureen Ambrose and Russell Cropanzano followed university staff before and after tenure and promotion decisions, for two years. Close to the decision, the fairness of the **procedure** weighed more. A year later, the fairness of the **outcome** did [@ambrose2003]. To those who decide, this is a warning that a good conversation helps now and does not settle the debt for ever. To those who heard the no, it is a warning that hurt may grow within a year without anything new having happened.

A Brazilian study shows the other side of procedure. Ramiro Sumar surveyed 84 people in a real gas distributor, in the state of Ceará, about its performance assessment. Pedra Mansa is invented and has no connection with it. On a scale from 1 to 7, the average mark for the fairness of the rules was 2.75. The lowest item of all was the part played by those assessed in making the rules: 2.04 [@sumar2023, p. 47-48]. Those who saw the rules as fairer also reported more energy at work. It is one company, one moment and an association, and not a proven cause.

Noemi took four questions to the conversation with Solange:

1. What in my work counted in favour, and what counted against?
2. Was the reason this year's post, or something missing in me?
3. If I show X by such a date, does that change the conversation? Who else needs to agree?
4. When do we talk about this again?

The second is the one that decides what to do. If something is missing, there is a plan. If it was the post, working harder on Lookout changes nothing, and the way may be another system, another team or another company. Leave the conversation without deciding. A week later, write down what you heard and send it to Solange for her to correct.

And Noemi did one thing that cost her something: she wrote to Ivan the same day. "Congratulations. I would like to pass on what I learnt from July, because your app uses the same map service."

::: debate Should the file be compulsory?
**Yes.** Without it, those who are remembered move up. The file gives a chance to people who work far from the managers, at night or in another town.

**No.** It charges hours to those who have fewest, rewards those who write well and may become an industry of proof, in which work is chosen for how it will look in the file.

Both are true, and the way out lies in the dose and the help. One page, with the same questions for all, working time to write it and someone to read it first. If the company asks for twenty pages and offers no hours, it is assessing something else.
:::

# agora
## Exercises
::: exercicio What would make this false?
For each sentence, write the fact that would knock it down. If you find none, rewrite it until you do. (a) "I improved the stability of the system." (b) "I am the team's reference on security." (c) "The copy of the database is guaranteed."
:::

::: solucao
**(a)** Nothing knocks it down, because it does not say how much or when. Version: "the system went down 6 times in 2025 and 2 in 2026". It falls if the record shows another count. **(b)** Nothing either. Version: "from March to June, three people from other teams called me in to review access; the names are alongside". It falls if one of them says no. **(c)** The most dangerous one: it looks like a fact. Version: "the last restore was on 12 October, in 50 minutes, with Tobias at the keyboard". It falls if there is no record for the 12th. Give yourself one point per sentence that can be knocked down, and two more if the fact is somewhere you do not control.
:::

::: exercicio The neighbour's range
Ivan's system had 2 failures in 1,000 bookings. Noemi's, 9 in 14,600. The target of both is 1 per thousand. A manager concludes: "Ivan's is three times worse". Use the 95% range for 2 events, which runs from 0.24 to 7.22, and reply.
:::

::: solucao
Measured: Ivan, 2 per thousand; Noemi, 0.62 per thousand. The ratio is 3.2, and the manager's sum is right. The conclusion is not. Ivan's range runs from 0.24 to 7.22 per thousand; Noemi's, from 0.28 to 1.17. Ivan's contains the whole of Noemi's. With a thousand bookings, there is no telling whether his system is better or worse.

What to do: wait for more data, or compare what was done after the two failures. If you are Noemi, this is the time to speak up for Ivan. A mistaken sum that benefits her is still a mistake, and she is the person in the room who knows it.
:::

::: exercicio The message after the no
Write the message Noemi sends to Solange a week after the answer, in up to seven lines. It sums up what she understood and asks for one thing.
:::

::: solucao
From 0 to 5, one point per item: (1) it records the reason heard, in Solange's words, with no irony; (2) it separates what depends on her from what does not; (3) it proposes one concrete proof with a date; (4) it asks who else takes part in the decision; (5) it neither threatens to leave nor promises that all is well.

One version: "Solange, to check that I understood. The post asked for experience with customer systems, and that weighed more than the rest. On my side, what was missing was showing a decision the team took without me. I propose that Tobias lead the change of map service by March, with me only reviewing. If that happens, does it go into the next conversation? And who else needs to see it? Could we talk about this in the first week of April?". If you wrote that you were sad, excellent, as long as it is in one sentence and asks for no comfort.
:::

::: exercicio Qualifying case: two files and one chair
You are on the committee. **Dora** maintains the billing system of a fictional school: no outages in a year, no proof of a way back, the best written file you have ever read. **Téo** maintains the enrolment system: three outages, all reported, fifteen actions done, a muddled file with a mistake in a sum. The school has one tech lead post. What do you ask each of them before voting, and what must not count?
:::

::: solucao
**What to notice (up to 2 points).** No outages does not say whether Dora can bring the system back: she may have an excellent system, or luck. Téo's file proves the third sign and leaves the doubt about why it went down three times. The quality of the writing favours Dora and is not one of the signs.

**The questions (up to 2 points).** To Dora: "if the database is lost today, what happens at 2 pm? Has anyone ever seen it?". If she says "we have never tested it" straight out, that counts in her favour. To Téo: "of the three outages, which had the same cause?". To both, the same one: "what decision did the team take well without you?".

**What must not count (up to 1 point).** Who writes better, whom the committee knows, who worked more weekends. And Téo's mistake in the sum should be pointed out to him, and not remarked on among yourselves. Either vote can be defended. What cannot be defended is voting without having asked both the same question.
:::

## A small study, for those who look after promotions
**Question.** Does asking for the worst incident of the year improve the decision? **Method.** In a promotion round, half of the people, by lot, receive a template with the question about the worst day; the other half, the old template. **Data.** How far the assessors agree with one another in each group, and whether the list of those promoted would change. **Threats.** The draw touches the careers of real people, so the ethical version compares the two ways of **reading** the same files, without changing the decision. And one round has few people.

# lembrar
## What is firm and what is a bet
**Firmer.** Evidence from an independent source, written at the time, is worth more than one's own account; that is settled practice in auditing. Well-run reviews after an event help performance, on average. Written assessments may value the same behaviour differently depending on the person.

**Reasonable.** That clear criteria and a mentor improve files of evidence in software too. The studies come from medicine.

**This lesson's bet.** The levels of the rubric, the order of the six sentences about July and the idea that telling the worst day helps. We did not find in this search a study that tested the last one in promotions, and in some companies it does harm.

**How far we read.** Of the eight works in this lesson, five were read only as abstracts: Driessen, Wilkinson, Tannenbaum, Correll and Ambrose. That is more than we would like. What we say about them is what the abstract says.

## Moving up is not compulsory
Putting the file together may help you discover that you do not want the post. A tech lead spends more time on other people's work than on their own system. Elói read Noemi's and remarked: "lovely. And I still do not want it". He made his own all the same, for the yearly conversation about pay and the rota. Checkable proof serves those who stay.

## One step up
**A specialist or tech lead** reads the same sheet and looks at the fourth column. Her file will have another question at its centre: what did the team decide well without me? See [aula:dossieespecialista].

**Those who run the company** should worry about September's party. The app had a cake, and the night Lookout came back in 50 minutes did not have so much as an email. Nobody meant any harm. But that is how a gas company teaches its people that launching is worth more than maintaining. Three years of that, and the people who know how to maintain will be somewhere else. The question for the next board meeting is short: of the last ten people we promoted, how many moved up for something that did **not** happen?

## The blank sheet, for Monday
| Sign | Before and after | My part | Other people's part | Where to check, and who confirms |
|---|---|---|---|---|
| Target, measure and way back | | | | |
| Bill explained | | | | |
| Team after the incident | | | | |

Fill it in today, even if there is no post. The empty lines are your plan for the coming months. Then hand the page to someone from another area, with an eight-minute clock, and stay silent until the first question.
