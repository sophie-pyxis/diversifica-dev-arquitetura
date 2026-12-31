# ideia
## The calendar is the role, written in hours
A job can be described on one page. The week shows whether the page is true. In the first pass, Damião and Iara had the same number of hours, and almost the same time with people. What separated them was the **shape** of the hours.

::: definicao Whole hours and chopped hours
A **whole hour** is a piece of time in which you can follow a line of thought to the end without anyone depending on you in the middle. A **chopped hour** is one you hand to others in slices. Both are work. One does not replace the other.
:::

The definition belongs to the lesson. It explains why the two roles do not fit well in one person, in one week. The tech lead is worth how fast others get moving again. The specialist is worth the question that can only be answered after three hours in a row.

| | Tech lead | Specialist |
|---|---|---|
| Unit of work | One person unblocked | One question answered |
| Typical piece | 15 to 60 minutes | 2 to 4 hours |
| What ruins the week | Not being there when needed | Always being there for everyone |
| When the result shows | In other people's week | Weeks later |
| What may vanish | Time beside someone | Time to study |

## What has been measured about a software day
André Meyer, Earl Barr, Christian Bird and Thomas Zimmermann gathered 5,971 responses from people who program at Microsoft. They described their previous working day. On average, reading and writing code took 84 minutes, meetings 85, reviews 25, and helping or mentoring someone 26 [@meyer2021, p. 8 to 11].

The average hides six types of day. Two matter here.

- The **collaborating day**, one in five: 121 minutes in meetings, 44 helping someone, 33 reviewing, 33 of interruptions and 37 of code. On it, 59% were senior people.
- The **meeting day**, one in twelve: more than four hours in meetings. On it, 71% were senior [@meyer2021, p. 11].

For comparison: across all the responses, 40.5% came from senior people [@meyer2021, p. 4].

The more experience, the more the week looks like Damião's. The study does not separate tech leads or specialists. It shows which way the wind blows.

Another figure, from questionnaires with open source developers and Microsoft staff: review takes 10% to 15% of the time, and the share grows with experience [@bosu2017]. At Google, measured from the tool's records, the average was 3.2 hours a week, with half of the people below 2.6 [@sadowski2018, p. 8]. Damião spent 8. He is above any of these averages, and that deserves a question: is it the role, or are there too few reviewers?

```svg alt="Four steps from top to bottom: show and tell, active help, passive help, supervision only" legenda="Four distances between the one who knows and the one who learns, used to assess surgical residents. Read from top to bottom. On Tuesday and Wednesday, Damião was on the third step."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="30" y="8" width="340" height="52" rx="12" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="30" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Show and tell</text><text x="200" y="50" font-size="15" text-anchor="middle" fill="#e6edf3">you do it, they watch</text><path d="M200 60v16" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="30" y="76" width="340" height="52" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="98" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Active help</text><text x="200" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">you guide the hand</text><path d="M200 128v16" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="30" y="144" width="340" height="52" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="166" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Passive help</text><text x="200" y="186" font-size="15" text-anchor="middle" fill="#e6edf3">you answer when called</text><path d="M200 196v16" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="30" y="212" width="340" height="52" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="234" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Supervision only</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">they lead, you watch</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M200 60V212"/></circle></svg>
```

## What stays with the neighbouring lessons
The sums on focus and interruption are in [aula:tempofoco]. A whole team's load is in [aula:cargatrabalho]. What a manager does with the week is in [aula:gestor]. Review as a relationship is in [aula:projeto5]. What stays here is the portrait: one week of each role, with what showed and what did not.

# imagine
## The garden shows invisible work and hides the agreement
**Where it is right.** Good watering leaves no mark. Nobody photographs the seedling that did not die. So it is with the review that prevented a bug, and with the conversation that prevented a resignation.

**Where it misleads.** In the story, the person with the graft works alone. Iara does not. The three basset hounds only became a discovery because Noemi looked at the image and said "this one could not wait". Her graft takes two pairs of hands.

**What it hides.** In the garden, someone decided who waters and who grafts. If it is always the same person watering, and if the graft is what goes on the sign at the gate, the garden has a problem that is not botanical. We will come back to it.

# preveja
## "I know where my time goes"
Before writing it down, Damião bet: "I program about 15 hours". It was 6. Iara bet that requests from other teams took "almost nothing". It was 5.

One week does not prove that nobody can estimate their own time. It supports a modest rule: before complaining about your calendar, or defending it, write one down. The Microsoft study itself depends on what people said about the day before, and gives a section to discussing how much that is worth [@meyer2021, section 4.3].

## "Interruption is always a loss"
In the study, a good day had about one interruption fewer than a bad day. That matches the general complaint. But the abstract adds a caution that "do not disturb" signs forget: meetings and interruptions get in the way during development, and are common and constructive when planning, specifying and releasing [@meyer2021, abstract].

For a tech lead, the consequence is direct. Quitéria's interruption on Wednesday **was** his work. For Iara, in the middle of an experiment, the same call would have cost the morning. The same phone rings in two ways.

## "A full day is a productive day"
Of the coding days, 74% were considered good. Of the meeting days, 48% [@meyer2021, table 4]. Someone who moves from senior to tech lead is therefore trading a kind of day that tends to satisfy for one that tends to satisfy less. Knowing this beforehand prevents a hasty conclusion, that you have got worse at your job.

# rodar
## Damião's week, hour by hour
The figures are invented and add up to 8 hours a day.

| Day | Reviews | Beside | Meetings | Writing | Code | Interruptions |
|---|---|---|---|---|---|---|
| Monday | 3 | 0 | 3 | 0 | 1 | 1 |
| Tuesday | 1 | 4 | 1 | 0 | 1 | 1 |
| Wednesday | 1 | 1 | 2 | 1 | 0 | 3 |
| Thursday | 1 | 2 | 1 | 1 | 3 | 0 |
| Friday | 2 | 0 | 2 | 2 | 1 | 1 |
| **Total** | **8** | **7** | **9** | **4** | **6** | **6** |

**Monday.** Seven reviews in the queue. He does not do all seven. He keeps the two that touch the dose calculation and the two from Otto, who is starting out, and passes three on. He tells Samara why he chose that one for her: "this changes the rule you wrote".

**Tuesday.** Four hours beside Otto. In the first half hour, Damião takes the keyboard twice. The third time, he notices, and changes chairs to be further from it. Otto takes 40 minutes to find what Damião saw in one. The next bug he finds alone.

**Wednesday.** The rabbit. Three hours of interruption, most of the afternoon. We return to it below.

**Thursday.** The only long piece of the week, three hours of code with one pause. It is a small tool that shows how long each review has been waiting. If it is late, nobody stops.

**Friday.** The argument in the review, the rule of the two windows and the message to Celeste.

## Iara's week, hour by hour
| Day | Experiments and study | Checking | Meetings | Writing | Requests | Interruptions |
|---|---|---|---|---|---|---|
| Monday | 6 | 0 | 1 | 0 | 0 | 1 |
| Tuesday | 2 | 4 | 1 | 0 | 1 | 0 |
| Wednesday | 6 | 0 | 0 | 1 | 1 | 0 |
| Thursday | 1 | 1 | 2 | 2 | 1 | 1 |
| Friday | 2 | 1 | 1 | 2 | 2 | 0 |
| **Total** | **17** | **6** | **5** | **5** | **5** | **2** |

**Monday.** The closed morning. She runs the model on last year's X-rays and separates the ones it sent to the back of the queue.

**Tuesday.** Four hours in the imaging room. Noemi reads, Iara takes notes. Three basset hounds, with the long body and short legs of the breed, appear at the back of the queue with a chest problem that could not wait. The literature had already warned of this risk: breeds and body types may be under-represented in the training data, and the user only finds out if someone tells or measures [@cohen2022, section 2].

**Wednesday.** She looks for how many long-bodied dogs there were in training. She does not find the information. She writes to the supplier. The lack of an answer is a result too.

**Thursday.** The party invitation. Much of the day goes on talking and preparing.

**Friday.** The page with the three cases, and the open hour, in which reception asks what to do when the model and the person disagree.

## How long a review waits
Damião proposed two review windows a day, at 10 am and 3 pm. Heitor asked why not one, or four. The question has an exact answer, with one assumption.

::: teorema Equal windows wait less
Suppose requests arrive evenly spread over $H$ working hours, and that whoever misses the day's last window waits for the next day's first, counting only working hours. If $k$ windows divide the day into gaps $g_1, \ldots, g_k$, the average wait is
$$ \frac{g_1^2 + \cdots + g_k^2}{2H} $$
It is as small as possible when the gaps are equal, and is then $H/(2k)$.
:::

::: demonstracao
A request falls in gap $g_i$ with chance $g_i/H$. Inside it, the wait until the window varies evenly between zero and $g_i$, with average $g_i/2$. Adding the cases, the average wait is $\sum (g_i/H)(g_i/2) = \sum g_i^2/(2H)$. Since the gaps add up to $H$, the Cauchy-Schwarz inequality gives $H^2 = (\sum g_i)^2 \le k \sum g_i^2$, with equality only when all are equal. So the sum of squares is at least $H^2/k$, and the wait at least $H/(2k)$.
:::

With 8 hours, from 9 am to 5 pm, Damião's windows leave a gap of 5 hours between 10 am and 3 pm and another of 3 hours that runs from one day into the next. The average wait is $(25 + 9)/16 = 2.125$ hours, or 2 hours and 8 minutes. At 11 am and 3 pm, with gaps of 4 and 4, it would be exactly 2 hours. Eight minutes. Damião preferred 10 am, because at 11 am the ward usually calls.

```svg alt="Bars of the average wait: one window a day, 4 hours; two at 10 am and 3 pm, 2 hours and 8 minutes; two evenly spaced, 2 hours; four windows, 1 hour" legenda="The second window cuts the wait in half. The third and fourth still help, and each breaks another piece of the day."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3">1 window a day</text><rect x="14" y="31" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="31" width="290" height="15" rx="7" fill="#fb8b8b"/><text x="386" y="44" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">4 h</text><text x="14" y="72" font-size="15" text-anchor="start" fill="#e6edf3">2 windows (10 am and 3 pm)</text><rect x="14" y="79" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="79" width="154" height="15" rx="7" fill="#facc15"/><text x="386" y="92" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2 h 08</text><text x="14" y="120" font-size="15" text-anchor="start" fill="#e6edf3">2 evenly spaced windows</text><rect x="14" y="127" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="127" width="145" height="15" rx="7" fill="#34d399"/><text x="386" y="140" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">2 h</text><text x="14" y="168" font-size="15" text-anchor="start" fill="#e6edf3">4 windows</text><rect x="14" y="175" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="175" width="72" height="15" rx="7" fill="#6aaeff"/><text x="386" y="188" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">1 h</text><text x="200" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">average wait for a review</text></svg>
```

Each extra window costs a break. People in the study said they took less than ten minutes, on average, to resume after an interruption, and other work speaks of about fifteen [@meyer2021, p. 12]. The larger price is not in those minutes. It is in never having a piece big enough for Thursday's tool.

::: limite What the sum assumes
It assumes that every review is finished in the window in which it is opened and that nobody asks for more than fits. If eight arrive a day and six fit, the queue grows for ever, whatever the times. Damião's day off is not in the sum either: that is why Quitéria and Samara review.
:::

## Three ways for a specialist to serve the hospital
Iara's 5 hours of requests have a format, chosen from three. Each changes the week.

| Format | What it is | Useful when | What it costs |
|---|---|---|---|
| Open hour | A fixed time each week, no booking | Questions are many and small | Anyone in a hurry waits |
| Lent to a team | Three or four weeks inside a single team | The subject has to enter that team's work | Other teams go without her |
| Written consultation | The person sends the case, she answers in two days | The question has data and consequences | Writing takes effort from whoever asks |

Iara uses the first for reception and the clinic, and the third for anything that changes a limit of the model. She is thinking of using the second with emergency in August, when the new residents arrive.

The format missing from the table is the most common: answering whoever writes, in the order they arrive, all day long. Nobody chose it. It moves in.

A rule of thumb, from this lesson: **the third time the same question arrives, it becomes text**. The first answer teaches one person. The second shows it was not only them. The third says a page is missing.

Formats need an ending too. Iara's open hour had 9 people in the first month and 2 in the third. She nearly cancelled it. First she asked the 7 who had vanished, and 6 said the page already answered them. The seventh had given up, because the time fell on the shift change. An empty room may be success or abandonment, and only asking tells you which.

## Damião's filter for interruptions
He does not want fewer interruptions. He wants the right ones. In the third week, he agreed three questions with the team, pinned to the channel:

1. **Is an animal or a person at risk?** Call, at any time.
2. **Have you been stuck for more than 30 minutes?** Call me over. Bring what you have tried.
3. **Neither?** Write, and I will look at 10 am or 3 pm.

The number 30 is arbitrary, and that is not a flaw. Without a number, each person invents their own. Those who arrived recently tend to choose a whole day, out of embarrassment.

The second question has two sides. It protects Damião from people who call too soon. And it authorises Otto to call, with a fixed time after which embarrassment is over.

**Whose turn is it?** This is a practice of the author's, not a research result: every open item sits with **one** person. On Monday, of the 7 review requests, 3 seemed to be waiting for Damião and were in fact waiting for an answer from whoever had sent them. Separating "waiting for me" from "I am waiting" shrank the queue without anyone reviewing anything.

## Which meetings stay
Damião had 9 hours of meetings in the good week and 27 in the bad one. To cut, he used one question per invitation: **what would I learn or decide there that does not reach me any other way?**

- Weekly talk with Celeste, 15 minutes: stays. It is where the boundary between the two roles is adjusted.
- Team meeting, three times a week: stays, with 15 minutes and three sentences each.
- University systems committee, 2 hours a month: Samara goes, because she wants to know that world. Damião asked first.
- Supplier presentation: goes. He asks for the material.
- Meeting "to stay in the loop": goes, and he asks for the minutes.

The specialist asks it differently: **is anyone going to decide about the model there?** If so, Iara goes, even if the subject looks like purchasing. Decisions about her subject seldom have her name on the invitation.

## Where the two weeks cross
On Thursday afternoon, Damião and Iara sit together for an hour. The model has to appear on the patient records screen, and the question is what the screen shows.

Iara wants to show the model's score, from 0 to 100, and a warning for breeds with little testing. Damião wants to show only the order of the queue. The ward screen already has 14 fields, and his team will maintain every one. Each is right about their own part.

| Question | Who knows most | Who decides |
|---|---|---|
| Does the number mislead the reader? | Iara | Iara |
| How many fields fit, and who maintains them? | Damião | Damião and the team |
| What does the shift need to see at 3 am? | Noemi and the ward | Whoever treats the animals |
| Does it go in this month? | Both give the cost | Celeste |

Reading the table aloud, they realise the argument was about the third line, and that nobody from the shift was in the room. The meeting ends in 20 minutes, with a question for the ward. The answer comes the next day and was neither of theirs: the shift wants one word, "check", beside the X-rays where the model is not reliable.

It is the best use of the pair. The specialist stops the team promising what the model does not do. The tech lead stops her care turning into a screen nobody reads. When one of the two always wins, the other has stopped speaking.

## The same person, in another week
No week is typical. Three that would change everything in Pedra Alta:

- **The week of an incident.** Damião drops code and windows, coordinates and listens. Iara may spend five days on a single question. Afterwards both need a lighter week, and it does not book itself.
- **The week new residents arrive.** Questions triple. Iara runs the open hour twice, and the experiment waits, with notice given.
- **The week of leave.** It is the most informative. What stopped while Damião was away shows what is still his by mistake. The lesson [aula:dossieespecialista] uses that week as evidence.

Look at a month before drawing conclusions. And be wary of comparisons with other professions. The review of nurse managers found everything: one study with half the time in care and half in leadership, another with 12% in direct care [@siwan2026, section 4.2]. Roles with the same name have very different weeks.

## What was finished, and who saw it
| Finished | Who saw it |
|---|---|
| Rule of the two windows | The team |
| Page with three model errors | Noemi, reception, Celeste |
| Otto found the second bug alone | Otto and Damião |
| Quitéria led on Wednesday | The ward thought "the system came back" |
| Three basset hounds seen in the right order | Nobody, until Friday's message |
| Samara and Heitor are talking again | The three in the room |

Only the first two lines look like deliveries. The other four are most of the week's value.

In Mayara Souza's study of a Brazilian team, the coordinator said they supported everyone who programmed, and most of those people did not mention depending on the coordinator [@souza2026, p. 87]. Telling the invisible has a practical reason beyond pride: whoever decides the size of the team and the promotions was not in the room. The form matters. "Quitéria led on Wednesday" tells what happened and gives credit to the person who did it. "I unblocked Wednesday" tells half the same story.

# linhas
## Wednesday, 3 pm: hands in the lap
The case, in more detail. A rabbit's weight shows as 2,100. A rabbit can weigh 2,100 grams, or 2.1 kilos. If someone reads 2,100 kilos, they notice the absurdity. The danger is the animal for which both numbers look possible. The field has no unit, and the dose comes from it. The weight rule had been written since the first week; that old screen did not follow it yet.

Quitéria is on duty. Damião knows the module by heart. What he does has three parts, and the order matters.

1. **He asks about the risk.** "Is anyone about to give something using this weight?" Nobody. The ward switches to paper and scales. The animal is protected, and the clock slows down.
2. **He gives back the lead.** "What would you do first?" Quitéria wants to change the screen. He does not say no. He asks what would happen to the weights already recorded.
3. **He agrees when he will step in.** "If in 40 minutes you don't know where the number comes from, I'll sit at the keyboard." She finds it in 25.

If the answer to the first question had been "yes, now", he would have taken over at once. Teaching while there is danger is vanity with a pretty name.

Surgery has long studied this gesture. One scale used to assess residents has four distances: show and tell, active help, passive help, supervision only. Karen Hesseldal and colleagues interviewed 19 surgeons in Denmark about how they decide to hand over the knife. Skill with the hands, they said, is the easiest part to judge. What weighed far more was knowing that the person **calls** on reaching their limit [@hesseldal2025]. The study describes what these people say they do, in one country.

From this comes the right praise for Friday. "You found it fast" rewards the hand. "After 20 minutes you told me what you still didn't know" rewards what makes it possible to leave her alone next time.

There is a dark side in the same study. Part of the trust came from liking someone, from extra shifts, from not leaving at 3:08 pm [@hesseldal2025]. Whoever looks after a child or a sick parent leaves at 3:08 pm. If Damião gives the good tasks to those who stay late, he builds a ladder on which only some feet fit. Share out in writing, and look at the list once a month.

## Thursday: how to say "not yet" to someone enthusiastic
Professor Anselmo is not a villain. He spent a year asking for money for the hospital. The model is the first thing the university has found beautiful. He wants to show it at the party.

Iara prepares the conversation on half a page:

- **What is true and good.** Of the 30 urgent X-rays among the 200 checked, the model put 27 at the front of the queue.
- **What is missing.** It left 3 behind, all from long-bodied dogs. We do not know how many of those dogs were in training.
- **What can be done on the day.** Noemi shows old X-rays, with the hits and the misses. No animal that week depends on the screen.
- **What would turn it into a yes.** Another 200 X-rays, 60 of them from these breeds, and a rule for when the person and the model disagree. Likely date: two months.
- **Who else thinks so.** Noemi signs with her.

"And if I say I want it anyway?" he asks. She had thought about that. "Then I ask for the decision to be recorded, with your name and with the three cases attached. And I go on helping the party go well."

Notice what that sentence does. It does not threaten. It says whose decision it is and puts the risk in view. A specialist does not have the power to forbid, and pretending otherwise usually ends badly. She has the power to stop anyone deciding without knowing.

Her reason holds outside Pedra Alta too. Cohen and Gordon recall two differences between medicine for people and for animals: in the United States, these systems can reach the veterinary market without prior approval, and a wrong result may lead to euthanasia [@cohen2022, section 4]. The Brazilian rule is another question, which this lesson does not answer: ask the professional council and the legal team.

## Friday: fourteen messages about a name
Samara called the field `weight_ref`. Heitor asked for `weight_grams`. She replied that the module had always used that pattern. He wrote "it has always been confusing". By the fourteenth message, neither was talking about the field.

Damião has a technical answer ready: `weight_grams`, because the unit in the name would have prevented Wednesday. If he writes it there, in front of everyone, he gets the name right and loses Samara.

He calls them both. Five minutes for the name. Then he asks Samara what bothered her. "That he said *always*," she answers. "I wrote that in one weekend, alone, because the hospital was going to stop." Heitor did not know. Nobody had told him.

**What each side was defending.** Heitor, the next shift. Samara, the story of work done under bad conditions. Both were right in what they said, and wrong in what they assumed about the other.

**The possible ways out, and the price.**

| Way out | What it settles | What it costs |
|---|---|---|
| Decide in writing and move on | The name, in a minute | Samara reads a public verdict against her work |
| Wait for them to work it out | Both people's autonomy | More messages, with the whole team watching |
| Call both, and then record only the technical decision | The name and the conversation | 15 minutes, and the risk of becoming judge of everything |

The lesson chooses the third, with a catch: next time, Damião asks the two to talk **before** calling him. A tech lead who arbitrates every difference teaches the team to fight for the audience.

There is a lesson from veterinary clinics here. Haidee Gray and colleagues interviewed 24 people from Australian clinics about speaking and being heard at work. Leaders wanted to listen, and constant load and pressure limited their capacity to respond well. Silence fed discouragement [@gray2026]. A week with no slack does not only steal code. It steals Friday's 15 minutes.

# quebre
## The heroic week is an alarm that looks like a medal
In the short part, the week with 27 hours of meetings ended with 11 reviews in the queue. Damião had never felt so useful. Three mechanisms explain why this fools both those who live it and those who praise it.

**Applause arrives through urgency.** Whoever gets an answer at 10 pm says thank you at 10 pm. Whoever has been waiting since Monday complains quietly, or not at all.

**What has no invitation falls first.** Otto asked for nothing. He went without company and without saying so. Only the following Friday did Damião discover he had spent two days on a ten-minute bug.

**The night hides the bill.** Six hours of code between 9 pm and 11 pm appear in no spreadsheet. Celeste looks at the delivery and concludes the role fits in 40 hours. Brazilian law deals with limits and rest, and the rules are changing: [aula:sustentavel] tells where they stand. Before the law comes arithmetic. A plan that only closes with the night does not close.

## Iara's week has its bad version too
Hers makes no noise. Imagine the week after the party. Everyone found the model interesting. Thirty-one messages arrive. She answers all of them, with care, and on Friday notices three things.

The experiment did not move. The answers were given with what she already knew in March. And in one of them she told emergency that the model "is usually right with cats", without having looked at cats. Nobody complained, because nobody had any way of knowing.

It is the role's own risk. A tech lead who goes wrong leaves people waiting, and people who wait complain. A specialist who goes wrong answers fast, with confidence, and is slightly out of date. Her error is silent.

That is why the page of limits carries a **date**, and why the sentence "I haven't looked at that yet" has to fit into the week without becoming an embarrassment. The lesson [aula:naosei] shows how to say it.

## The machine filled the review queue
There is a new reason for the queue to grow. In the study by Kaia Newman and colleagues, with 24 interviews and 2,590 responses, writing sped up with artificial intelligence and review became the tight spot. Among 322 people who compared before and after, 56% said they came out of review **more** drained, and 24% disagreed. And 62% felt it had become less like a chance to mentor someone [@newman2026, p. 12].

For Damião, this changes the sum of the 8 hours. If the team starts sending twice as many changes, he has four ways out, and none is called "review faster":

1. ask for smaller changes, with the intent written in two sentences;
2. share reviews out, including with beginners, as reading;
3. leave checks of form to the machine, and keep people for intent;
4. agree that whoever sends a change can explain any line they sent.

The study warns that strategies were **reported** as helpful, not tested [@newman2026, p. 20].

## The night shift does not fit your window
Damião's two windows, 10 am and 3 pm, were agreed with the people who work by day. The night nursing team heard about them from a poster.

A British survey of 835 veterinary nurses and student nurses asked how often 24 gestures of collaboration happened with the veterinary surgeons. Almost all did well. The winner was greeting each other every day. Last on the list was taking each other's **schedules** into account when planning a treatment, with a median of "sometimes" [@fontaine2026, table 1]. The study heard only one side, and it is about care, not software. The portrait is familiar all the same: friendly people who set the time without those who will suffer from it.

Correcting it cost little in Pedra Alta. Damião spent one evening a month on the shift, from 7 pm to 9 pm, in place of two afternoon hours. On the first, he found that the nurses had been writing the screen's faults in a green notebook for four months. Nobody had asked. There were 23 lines, and six had already been fixed by accident.

Iara did something else: she turned the open hour into written questions and answers. People who work at night read them at 3 am, which is when the doubt appears.

## Who always waters
Back to the garden. In the Pedra Alta week, who takes the minutes? Who welcomes Otto? Who remembers the birthday? If the answer is always Quitéria, her calendar is filling with the work that holds the team up and is hardly ever mentioned in a promotion.

In experiments and in data from a university, Linda Babcock and colleagues found that women volunteer more, are asked more and accept more of this kind of request than men [@babcock2017]. Do not conclude that it is a preference. In the abstract, the authors point to the **expectation** that women will say yes as an important driver.

The tech lead is the one who shares out. A written rota, with everyone's name on it, including his, does more than a thank-you. The subject is in [aula:arquetipos].

## What these numbers do not authorise
- **"My week is wrong because it does not look like the average."** The averages come from one company, from people who program, and from what they remembered.
- **"Specialists don't do meetings."** Iara did 5 hours, plus 6 with Noemi. Without them, there would be no basset hounds.
- **"I'll copy the two windows."** Copy the question: how long do people wait for me, and how much of my day is left whole?

## One rung up
Someone at **staff** level would look at Wednesday and see that the field without a unit also exists in the pharmacy and the laboratory. That rung's week has less of the team and more of the space between teams. It is in [aula:semanastaff].

Those who **lead** would look at their own Thursday. Professor Anselmo made a five-minute invitation and spent nine hours of other people's time, between preparing, talking and planning. Inviting is not wrong. What helps is asking along with it: "what will you drop to do this?". And there is an effect leaders rarely see. If the first person who said "not yet" is left out of the next meeting, the second will not say it.

# agora
## A script for Monday
1. **Write down one week**, half hour by half hour, in at most eight types. Change nothing yet.
2. **Add up three numbers:** hours with people, largest whole piece, what fell off.
3. **Book two things** that have no invitation: time beside someone and time to study.
4. **Choose your window** for answering, and tell the team what it is, with the emergency channel.
5. **On Friday, write three lines:** finished, prevented, worrying. Name the person who did it.

## The blank sheet
| | Hours | With whom | Finished? |
|---|---|---|---|
| Reviews or checking | | | |
| Beside someone | | | |
| Meetings | | | |
| Writing | | | |
| Code, experiment, study | | | |
| Requests from outside | | | |
| Interruptions | | | |
| **What fell off this week** | | | |

## Exercises
::: exercicio 1. Read someone else's calendar
A hospital's security specialist wrote down: study 4 h; serving teams 19 h; meetings 11 h; writing 2 h; interruptions 4 h. Largest whole piece: 50 minutes. She says it "comes with the job". What role does this calendar describe? What would you ask before suggesting any change?
:::
::: solucao
The total is 40. The calendar describes a help desk, not a specialist: four hours of study, in pieces of less than an hour.

Questions before suggesting: which three questions come back every week? Do people wait for a decision from her, or only for confirmation? Does she like serving teams? Is there an audit this month? If there is, the calendar may be right for a few weeks.

**Marking from 0 to 5.** One point: checked the total. One: pointed to the chopped study. One: did not call the service useless. Two: asked questions that would change the recommendation.
:::

::: exercicio 2. Choose the windows
A tech lead works from 8 am to 4 pm, not counting lunch, and wants three review windows. The team proposes 9 am, 10 am and 3 pm. Work out the average wait, in working hours, and find three better times.
:::
::: solucao
The gaps are: from 9 am to 10 am, 1 hour; from 10 am to 3 pm, 5 hours; from 3 pm to 9 am the next day, 1 hour until 4 pm plus 1 hour from 8 am, 2 hours. They add up to 8. The average wait is $(1 + 25 + 4)/16 = 1.875$ hours, or 1 hour and 52 minutes.

The minimum with three windows is $8/6 \approx 1.33$ hours. Something close and memorable: 9 am, noon and 2:30 pm give gaps of 3, 2.5 and 2.5, and the wait is $(9 + 6.25 + 6.25)/16 \approx 1.34$ hours.

An answer with only the sum earns half. The other half is asking what happens in the hospital at 2:30 pm.
:::

::: exercicio 3. Say "not yet" out loud
Record, in one minute, Iara's answer to Professor Anselmo. Listen and correct it. Then ask someone to play the director and insist twice.
:::
::: solucao
**Marking from 0 to 5.** One point for each: started with what is good and true; stated the limit with a number; offered something for his date; said what would turn the answer into a yes; kept the tone when the person insisted.

Signs of a weak answer: apologising three times; half a minute about method; saying "it isn't safe" without saying for whom. Sign of an excellent answer: the director can repeat, in his own words, what is missing.
:::

## Qualifying exercise
::: exercicio Two weeks and a cut
A municipal testing laboratory has a tech lead with 10 hours a week of reviews and a statistics specialist with 20 hours of service to teams. The health department says it will lose one person from the team. Data: the review queue waits 9 working hours on average; faulty reports fell from 12 to 5 a month since the specialist arrived, and in the same period a machine was replaced; three people on the team say, in interviews, that "the specialist never has time".

Write one page for the department: what can leave each person's week, what cannot, and what you do not know.
:::
::: solucao
A good answer does not credit the fall in errors to the specialist alone: the machine changed at the same time. It says the two effects cannot be separated and proposes looking at the errors by type, because the new machine would affect only some of them.

For the tech lead, sharing reviews and opening a second window reduces the wait without more hours. For the specialist, 20 hours of service coexist with the sentence "never has time": people arrive at the same moment, or come back with the same question. A page and a booked hour come before hiring or cutting.

**Criteria, from 0 to 5.** (1) Separates coincidence from cause in the reports. (2) Explains why a lot of service and a complaint coexist. (3) Proposes cuts with a name and with what is lost. (4) Says what cannot leave: checking the reports. (5) Uses one page, in words the department understands.
:::

## A research project that fits in a semester
**Question.** When a team adopts fixed review windows, does the wait fall, and what happens to the time beside people who are learning?

**Method.** Four teams, with the starting date chosen by lot. Six weeks before and six after. The wait comes from the tool's records; the time beside people, from a short diary.

**Threats.** Four teams are few. People change because they know they are being watched. A big deadline in the middle confuses everything. No comparing people by name in the report.

# lembrar
## What is firm, what is debated and what is this lesson's choice
**Firmer.** More experienced people spend a larger part of their days collaborating, in a large study of one company [@meyer2021]. Review grows with experience, in questionnaires from two settings [@bosu2017].

**Proved here, under assumptions.** The formula for waiting with windows, and that equal gaps are the best.

**Under debate.** What artificial intelligence does to review in the long run. The figures are perceptions, from the middle of 2026.

**The lesson's choice.** The two weeks, the rule of the two windows and the order of Damião's questions on Wednesday.

**How far we read.** Of the 11 works in this lesson, two were read only as abstracts, and the others in part.

## Three open questions
1. What does a tech lead's week look like when measured from records rather than memory? We did not find that study in this search. We have studies of people who program in general, and of managers.
2. How many whole hours a week does a specialist need so as not to live on what she already knew?
3. Does telling the invisible work change the appraisal, or only how the person feels?

## What would make this lesson change its advice
Measurements showing that tech leads who answer at once have teams that are faster **and** learn more. Or that a specialist's long hours do not change the quality of what she finds.

## To keep
- The tech lead hands out chopped hours; the specialist defends whole ones.
- Before the keyboard, the risk. If it is contained, the hands stay in the lap.
- "Not yet" comes with what is already true and with what would become a yes.
- Friday: finished, prevented, worrying. With the name of whoever did it.
