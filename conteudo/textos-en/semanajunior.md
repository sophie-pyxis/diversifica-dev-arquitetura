# ideia
## A week has three tenses: moving, stuck and waiting
When someone asks "what did you do this week?", almost everybody mentions only what got finished. Iraê's sheet tells a different story: where the time went. Three words help in reading a sheet like that.

::: definicao Moving, stuck, waiting
Work is **moving** when it changes something: the code, the test or your understanding. It is **stuck** when nothing changes and nobody except you knows. It is **waiting** when nothing changes, someone already knows, and their answer is missing. The difference between the last two is one message.
:::

Reading code counts as moving. Many beginners feel they "haven't worked yet" while they read. If at 9 you did not know where the number 24 came from, and by 11 you do, the morning moved.

## What the studies measured, and with which ruler
Before comparing your week with a number, look at how the number was made. Four studies, four rulers.

| Study | Who | How they measured | What they found |
|---|---|---|---|
| Begel and Simon | 8 recent graduates in a huge company | someone sitting behind them, taking notes | most spend a large part of their time communicating |
| Xia and colleagues | 78 professionals, 7 projects, two companies in China | a program recording computer use | 58% of the time spent understanding programs |
| Beller and colleagues | 2,443 people, over two and a half years | a recorder inside the code editor | a quarter of the time on tests, not half |
| Alaboudi and LaToza | 11 people who program live, on video | watching and marking each action | almost half of the session finding and fixing defects |

The numbers seem to disagree. They are not measuring the same thing. The recorder on the computer cannot see a chat in the corridor: Xia and colleagues left out time away from the machine and meetings [@xia2018, section 3.1]. The observer in the chair behind sees the chat and has only a few hours of each person, between 6.5 and 11.25 [@begelsimon2008, figure 1]. And people who program live chose to be watched [@alaboudi2021, sections 3 and 4].

What remains is the part on which all of them agree: writing new lines is a slice, not the cake.

## The newer you are to the profession, the more you read
The study in China separated people by years of experience. Those with under three years spent, on average, 66.37% of their time understanding programs. Between three and five years, 55.97%. Over five, 44.43% [@xia2018, section 4.4].

```svg alt="Bars of time spent understanding programs: 66% under three years, 56% from three to five and 44% above five" legenda="The whole bar would be all the time at the computer. Averages from Xia and colleagues, 78 people in two technology companies in China. What is left is not all writing: it includes navigating and editing."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="600">share of time spent understanding programs</text><text x="20" y="64" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">under 3 years in the profession</text><rect x="20" y="72" width="360" height="24" rx="4" fill="#0f1419" stroke="#475569" stroke-width="1"/><rect x="20" y="72" width="238.932" height="24" rx="4" fill="#1b2f4a" stroke="#f472b6" stroke-width="2"/><text x="250.932" y="89" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">66%</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">3 to 5 years</text><rect x="20" y="134" width="360" height="24" rx="4" fill="#0f1419" stroke="#475569" stroke-width="1"/><rect x="20" y="134" width="201.492" height="24" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="213.492" y="151" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">56%</text><text x="20" y="188" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">over 5 years</text><rect x="20" y="196" width="360" height="24" rx="4" fill="#0f1419" stroke="#475569" stroke-width="1"/><rect x="20" y="196" width="159.948" height="24" rx="4" fill="#1b2f4a" stroke="#34d399" stroke-width="2"/><text x="171.948" y="213" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">44%</text></svg>
```

Take this drawing slowly, because it can comfort and it can mislead. It comforts: if you read more than the colleague beside you, that is to be expected. It misleads anyone who concludes that waiting for time to pass is enough. Nobody was followed for five years. These are three different groups, photographed in the same fortnight. Those who stayed in the profession for more than five years may already have been different from those who left. And people who have been there longer may be given tasks in parts they already know.

## What belongs to the neighbouring lessons
How to protect a block of concentration is the subject of [aula:tempofoco]. What it costs to do two things at once is in [aula:multitarefa]. Investigating a defect with a method is in [aula:depurar]. Reporting to managers, with colour and risk, is in [aula:status]. The weeks of the rungs on either side are in [aula:semanaestagio] and [aula:semanapleno].

# imagine
## What the bicycle shows and what it hides
The afternoon of deliveries is right to count what nobody sees. No one says thank you for finding the other building, and without that the parcel never arrives.

It hides one difference. A person delivering knows, minute by minute, whether they are pedalling or standing at the gate. In front of a screen, the two have the same posture, the same noise of keys and the same look of concentration. That is why the sheet of hours is needed more here than on the street.

# preveja
## We predict that we spend half our time testing
Ask someone who programs how much of their time goes on tests. The people followed by Beller and colleagues thought it was half. The record showed a quarter. And half of them did no testing at all during the period [@beller2019, abstract].

This is not lying. It is memory. A test that fails is annoying and stays in the mind. A test nobody wrote leaves no mark. If you want to know how much you test, don't ask yourself. Count.

## We predict that a defect is a break in the work
Beginners often plan like this: "I'll write on Monday and Tuesday, and if a defect turns up I'll deal with it". In the sessions studied by Alaboudi and LaToza, people creating something new stopped to fix what they had themselves broken, on average, after eight minutes of writing. That took 40% of the time in those sessions [@alaboudi2021, section 4.1].

The good news comes with it. A defect you have only now created is cheap. One that somebody else finds later is expensive.

```svg alt="A short bar of 6 minutes for a defect the person has only now created and a long bar of 51 minutes for a defect reported by someone else" legenda="Length is the average number of minutes. The spread is wide: a reported defect may take ten minutes or two hours. Numbers from Alaboudi and LaToza."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="600">minutes per defect, on average</text><text x="20" y="64" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">one the person has only now created</text><rect x="20" y="74" width="38.4" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="68.4" y="95" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">6 min</text><text x="20" y="134" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">one that someone else reported</text><rect x="20" y="144" width="326.4" height="30" rx="4" fill="#3d3517" stroke="#facc15" stroke-width="2"/><text x="336.4" y="165" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">51 min</text><text x="20" y="206" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">15 recorded sessions, 11 people</text></svg>
```

Six minutes against 51 are averages with a very wide spread, and these people were experienced. Those who chose to fix a reported defect had also, almost always, chosen a hard case. Even with those caveats, the comparison supports a habit: run the test after each small piece, not at the end of the afternoon. At 9:08 you still remember what changed at 9:00.

# rodar
## The whole sheet, with numbers that add up
Here is Iraê's week, in hours. The numbers are invented and add up correctly, so that you can check them.

| Kind of work | Mon | Tue | Wed | Thu | Fri | Total |
|---|---|---|---|---|---|---|
| Reading and understanding | 3.5 | 2 | 1 | 1.5 | 1 | **9** |
| Testing and finding defects | 1 | 1 | 2 | 2 | 1.5 | **7.5** |
| Writing code | 1.5 | 1 | 2.5 | 1 | 1 | **7** |
| Talking and visiting | 1.5 | 1 | 2 | 1 | 1.5 | **7** |
| Stuck or waiting | 0 | 3 | 0 | 0 | 1 | **4** |
| Review, on both sides | 0 | 0 | 0.5 | 2 | 1 | **3.5** |
| Notes and learning | 0.5 | 0 | 0 | 0.5 | 1 | **2** |
| **Day** | **8** | **8** | **8** | **8** | **8** | **40** |

Three readings come out of it, and none came out of the sentence "it was a normal week".

The first: reading, testing and writing add up to 23.5 hours, almost 59% of the week. That is the work Iraê imagined she would be doing all the time. The second: of the four hours stopped, three can be repaired by her, and one depends on the access team. The third: on Wednesday, the day she wrote most, she also left the building. The two can live together when the rest of the day is not chopped up.

## The same week, seen by five people
Ask five people to describe Iraê's week. All five will tell the truth, and no two will describe the same week.

| Who | What they saw | What they had no way of seeing |
|---|---|---|
| Otoniel | a question on Tuesday, decent code on Thursday | the two hours before the question |
| Lindalva | a young woman who asked, and asked permission | that her request joined the team's list |
| Guiomar | the screen finished on Friday, except for one piece | why that piece was missing |
| the intern | two kind comments on his code | that they were the first she had ever made |
| Iraê | everything, and embarrassed about Tuesday | that Otoniel thought it was a good question |

What nobody saw was Monday's map, the word *display* on her list, and the two hours on Tuesday. Notice that the list mixes good things and bad. Invisible work is not only hidden merit. It is also hidden trouble, and both vanish in the same way.

The last row of the table deserves attention. Iraê spent the rest of Tuesday thinking she had shown herself up. That same day Otoniel mentioned to Guiomar that the question came "with what she had already tried, which is why it took ten minutes". He did not say so to her. It would have cost nothing. Anyone who reviews or guides someone can do it today: say out loud that the question was a good one.

## Seven ways of being stuck
"I'm stuck" sounds like one thing. A research group asked ten advanced students to change a system they did not know, half with help from artificial intelligence and half without. Nine got stuck at least once. Watching the recordings, the authors told seven situations apart [@anderson2026, section 4.2]. Beside each one we placed an example from Iraê's week and the way out that tends to work. The examples and the ways out are this lesson's own.

| Situation | In Iraê's week | Way out |
|---|---|---|
| I understand almost nothing | Monday, 9 am | draw the path of the data before touching anything |
| I understood wrongly and don't know it | Tuesday: 24 units read as 24 boxes | tell someone what you **think** it is |
| The plan doesn't fit | sending depends on access that has not come | go back to whoever agreed the route |
| I know what, not how | "I need to store the count, and I don't know where" | look inside the system for a place where someone did the same |
| I did it right, with a silly slip | one symbol swapped | read the whole error message, out loud |
| I didn't stop to look | change, run, change back | the agreed clock |
| I looked at everything and it makes no sense | the test passes, the screen doesn't | shrink it to the smallest case that still fails |

The second row is the most treacherous. Someone who has understood wrongly does not feel lost but nearly there. That is what held Iraê for three hours. She was looking for a defect in the calculation, and the calculation was right. What was wrong was the word.

No test of hers would find that. A sentence said out loud would: "I have 24 boxes here". Otoniel knew the word. This is why "what I think is happening" is the most important part of a request for help. It lets the other person see your map.

## Lindalva's piece of paper
On Wednesday Iraê discovered something nobody had asked her to discover. Lindalva counts the boxes on paper, because the screen wipes everything when a customer calls. The paper is what makes returns work. And the chain's rule says that counting has to be done on the screen.

Telling the team seems the right thing to do. Only there are people inside this piece of information.

- **Lindalva** solved a real problem with no help from anyone. If the story arrives bent, she becomes "the assistant who doesn't follow the rule".
- **The shop manager** signs to say that the count is done on the screen. He may not know about the paper, or he may know and have preferred not to say.
- **Otoniel** promised the screen for Friday. News on Wednesday moves the date.
- **Iraê** has been there four months and went "only to have a look".

There are at least three paths, and each charges for something. She can say nothing and deliver what was asked: the screen ships on Friday, and the paper stays. She can write to the whole group that the shop uses paper: the problem shows up fast, and Lindalva pays for it. Or she can describe the **problem** without pointing at the **person**, after asking her.

Before leaving, Iraê asked: "may I tell the team about this? I'll say the screen loses the count, without naming the shop". Lindalva thought for a moment. "You can say it was me. I've complained twice, and nobody listened." The answer changed what Iraê was carrying. The paper was not a hidden shortcut. It was an old request that had got lost.

In the team channel she wrote: "I visited the Heliópolis shop. If a customer calls in the middle of a count, the screen loses everything, so they count on paper. Lindalva has reported it twice and said I could use her name. This wasn't in the task. Does it go in now, and the date moves, or does it wait for the next one?".

Look at the last sentence. Iraê did not decide on her own to make the task bigger, which is the classic beginner's mistake. Nor did she swallow what she found. She put the price next to it and handed the choice to the person who had promised the date.

## How to visit the people who use what you make
Two hours in a shop changed the screen more than the two hours of review did. Not every team lets a junior leave the desk, and asking is already a good move. If you can go, prepare the visit like this.

1. **Tell whoever runs the shop, and give the true reason.** "I want to see how returns are done before I change the screen." People who get a visit without a reason think of an inspection.
2. **Ask to see, not to hear.** "How do you do it?" brings the official version. "Could you do one now, while I'm here?" brings the piece of paper.
3. **Stay quiet for the first ten minutes.** The urge to explain the new screen is strong. If you explain, the person starts agreeing.
4. **Note what the person does before and after the screen.** Almost all the work lives there: setting aside, counting out loud, serving someone, coming back.
5. **Ask what they have already requested.** Quite often the defect you "discovered" is two years old.
6. **Before leaving, agree on what may be told.** With a name or without. The person showed you how they really work, and that may cost them dearly.
7. **Go back.** A message a week later, "it's on the list, no date yet", is worth more than it seems. Lindalva had met with silence twice.

And be careful with the size of the discovery. You saw one shop, one person and one morning. Write to the team "in the Heliópolis shop, with Lindalva", not "the assistants don't use the screen". The other 37 shops may do it differently.

## The first review you give
On Friday, while waiting for access, Iraê read the intern's code and left two comments. She almost didn't. "Who am I to review anyone?"

A study in two universities in Paraíba, in north-eastern Brazil, with 225 students on their first programming course, helps to answer. In one of the degrees, 68% of the students gave tips that the lecturers considered useful. They did best when pointing at code that was more complicated than it needed to be [@andrade2018, p. 5 to 7]. The lecturers complained about something else: tips that were badly explained or used the wrong technical word [@andrade2018, p. 35].

Know the size of this. They are students, commenting on classroom exercises, and "useful" was the lecturers' opinion. The code did improve after the tips, without enough data to be sure it was not chance [@andrade2018, abstract].

Even so, there is a path here for a junior. You do not need to know more than the other person to say "I read this three times and didn't understand this line". That is a fact, only you can give it, and it tends to mark a place where the next person will also trip. What the research asks is that you say where and why.

# linhas
## Inside Thursday: seven comments, one by one
Two hours to answer a review looks like a lot. See where they went.

| Otoniel's comment | What Iraê did | Minutes |
|---|---|---|
| "The empty list case is missing" | wrote the test, which failed, and fixed it | 30 |
| "`qty` of what?" | changed the name to `units` | 5 |
| "This calculation already exists elsewhere" | searched, found it and used the existing one | 25 |
| "Split this function in two" | split it | 15 |
| "An error message for whoever reads it at the counter, please" | rewrote it with the sentence Lindalva would use | 10 |
| "Careful with the time zone here" | did not understand, and asked | 10 |
| "I'd take out this confirmation step" | disagreed | 25 |

The seventh deserves the full story. Otoniel thought that confirming before closing the note was one click too many. The day before, Iraê had watched Lindalva being called away three times during one count. She wrote: "In the shop, people get interrupted halfway. Without the confirmation, a stray touch closes the note with half the count, and the distributor already has it. Can you see another way to avoid that?". He replied: "I hadn't thought about the shop. Leave it in".

Disagreeing with someone who knows more is frightening, and sometimes it is right to be afraid of being wrong. What held the reply up was not courage. It was a fact only she had, told with its consequence, and an open question at the end. If Otoniel had answered "you can undo it with one touch, look here", she would have changed her mind and lost nothing. When you have no new fact, do what the review asks and ask for the reason afterwards.

## How to log a week without creating another job
Iraê's sheet took less than ten minutes a day. This is how she does it:

1. **A piece of paper beside the keyboard.** Each time she changes activity, the time and one word: "9:00 read", "10:15 meeting".
2. **Seven fixed words.** Read, test, write, talk, stopped, review, notes. With twenty categories, nobody lasts until Wednesday.
3. **A mark for the last new idea.** A tick whenever she tries something she had not tried before. When the clock passes 40 minutes without a tick, it is time to write to someone.
4. **Add up only on Friday.** Adding up every day tempts you to tidy the numbers.
5. **One question at the end:** what would I do differently on Tuesday?

Do this for a week or two, and stop. The aim is to see, not to live with a stopwatch. If a week is very odd, with a public holiday, a house move or a system down, log it all the same and write beside it what happened. Odd weeks also come round every month.

## What a sheet says when it repeats
One week is a snapshot. Three similar weeks are a warning. These are patterns that show up on beginners' sheets, and who is worth talking to. This is experience gathered for the lesson, not a research result.

| What repeats | What it may be | First conversation |
|---|---|---|
| reading takes up almost everything for over a month | the tasks have no clear start, or nobody has shown you the map | with your reviewer: "where would you begin?" |
| stuck goes over five hours a week | the questions go out late, or business words are missing | with yourself, then with someone who knows the business |
| waiting goes over five hours | access and reviews are slow | with your manager, bringing dates |
| talking goes over half | you are invited to everything, or you are the bridge in someone else's conflict | with whoever invites you: "do I need to be in this one?" |
| review is zero | nobody reads what you do | with your manager, this week |
| notes and learning is zero | nothing is left for next month | with whoever sets the size of the tasks |

The review row is the most serious, and the one that bothers people least, because it does not hurt. A junior without review delivers fast and learns slowly. If two weeks go by without a comment, ask: "could you be stricter this time? I want to know what you would change".

The five-hour limits are a starting point for the conversation, chosen by us. Replace them with whatever makes sense in your team.

## Reading other people's code has an order
Researchers who interviewed people early in their careers heard from almost all of them that dealing with old programs was painful, and that university had done little to prepare them [@craig2018, p. 142 to 144]. An order helps. This one is the lesson's proposal, not the result of an experiment.

1. **Start with what you can see.** Open the screen, press the button, note what went in and what came out.
2. **Follow a single piece of data.** Choose one batch and go after it. Don't try to understand the program: try to understand that batch's path.
3. **Look for the tests.** If they exist, they tell you what someone expected. They are often the best documentation there is.
4. **Write down the words, not only the functions.** "Display", "batch", "note". The strange name in the code is, almost always, a common name in some shop.
5. **Write three lines for the next person.** Monday's map goes where the team keeps its documents. It was the only product of that day, and the new intern used it the following week.

The fourth tip would have saved Tuesday morning. "Display" had been on the list of unknown words since Monday. Iraê wrote it down, and did not ask.

## What your question costs the person who answers
Beginners tend to imagine this cost in the dark, and they imagine it high. It is worth doing the sum calmly, on both sides.

A question like Tuesday's cost Otoniel ten minutes, plus the time to get back to what he was doing. The silence cost Iraê two hours. One of the people observed by Begel and Simon said something similar: five minutes of conversation reveal what would take a day of reading code and documents [@begelsimon2008, section 5.1].

That does not make every question a good one. Five scattered messages in one morning break someone's attention five times. Three precautions change the sum:

- **Gather what can wait.** Questions that block nothing go on a list and leave together, at the agreed time.
- **Send the one that blocks you when it blocks you.** That one does not go on the list.
- **Write it so that the answer fits on one line.** "Is 24 boxes or units?" can be answered while walking. "I don't understand returns" calls for a meeting.

And there is the other side, which is not yours. If the only person who knows the answers is always in meetings, the problem belongs to whoever organises the team. Say it as a fact: "this week, three questions waited more than a day. Is there someone else I can ask?".

## The team meeting: what to bring in thirty seconds
In a study of people who changed teams inside a large company, 78% of those who answered the survey agreed that short team meetings help newcomers see the big picture [@ju2021, table III]. Some of those interviewed used that moment to ask questions. Others found the amount of information too much.

For a junior, three sentences will do: what changed since yesterday, what has stopped, who I need. The second is the one everybody skips. If it feels embarrassing to say "I'm stuck", try the neutral form: "the count has been stopped since 11, and I've asked Otoniel". Subject of the sentence: the count. It is not you that is broken.

And there is a fourth sentence, to use once a month: "one thing I don't understand is why we do it this way". Newcomers still find things strange. After a year, nobody sees Lindalva's paper any more.

## Waiting well
In that same study, one person described working with other teams and not getting their reviews in time. The authors noted that waiting wore down the motivation and confidence of people who had recently arrived [@ju2021, section III.A.3]. It is not only the lost time. It is wondering whether the fault is yours.

Three things can be done. **Ask sooner:** Friday's access could have been requested on Monday, when the task was agreed, with one question: "what will this task depend on that isn't ours?". **Ask with a date:** "I need it by Thursday noon to test on Friday; if that isn't possible, who else can I go to?". **Keep a short queue of small things:** a missing test, a help text, some code to read. Do not start another big task to fill one hour.

# quebre
## What this invented week does not show
A week chosen for a lesson comes out tidy. Yours will have things that did not fit here: the morning when the shops' system goes down and everybody drops what they are doing, the whole week of training, the day with no task at all. Begel and Simon saw people with almost opposite weeks in the same company: one spent the time reading documents, another closed defects one after the other [@begelsimon2008, section 4.1].

So do not use Iraê's table as a grade. "I only wrote for five hours" does not mean you are doing worse than she is. It means you have a question to ask: what filled the rest?

## The following week was different
So that you do not keep only one week in mind, here is the next one, also invented. On Monday the shops' system slowed down, and the whole team stopped to help. On Wednesday and Thursday there was training.

| Kind of work | First week | Following week |
|---|---|---|
| Reading and understanding | 9 | 5 |
| Testing and finding defects | 7.5 | 8 |
| Writing code | 7 | 2.5 |
| Talking and visiting | 7 | 7.5 |
| Stuck or waiting | 4 | 2 |
| Review, on both sides | 3.5 | 2 |
| Notes and learning | 2 | 13 |
| **Total** | **40** | **40** |

Anyone measuring Iraê by code would say she fell to about a third. That same week she helped to find the cause of the slowness, reading records out loud while Otoniel tested, and learned a tool she would use all year.

If your team works remotely, expect another difference. The visit to the shop becomes a call, the question in the corridor becomes a written message, and nobody sees the face of someone who has been stuck for two hours. The message has to be earlier and clearer, because it is the only signal. The lesson [aula:remoto] deals with this.

## The sheet of hours in the wrong hands
Iraê made the sheet for herself. The following Monday Guiomar, who leads the team, saw the paper and liked it. "What if everyone did this, and sent it to me on Fridays?"

The idea looks good and changes everything. A note to yourself can bear the truth: "Tuesday, three hours stopped". A note that goes to your manager needs a defence. In the first week, "stopped" becomes "investigation". By the third, the row vanishes. The sheet is still filled in, and no longer measures anything.

Guiomar does not want to spy on anyone. She wants to know why the returns screen was late, and she has that right. What Iraê proposed was to separate the two things: "the sheet is mine, because if I have to send it I'll tidy it up. But I can tell the team, every Friday, one thing that got me stuck and what would have helped". Guiomar agreed, and Iraê asked her, as the manager, to go first. On the first Friday, Guiomar said she had spent two days stuck on a budget spreadsheet.

If logging hours is compulsory where you work, by contract or in order to bill a client, fill it in honestly and keep your own separately. They are two documents with two uses. On measuring one person's work with numbers, see [aula:prodindividual].

## The helper that answers at any hour
Many newcomers ask an artificial intelligence first. There are good reasons: it does not get tired, it is not in a meeting and it does not pull a face. In a study with ten juniors, one of them recalled being told by a mentor, in other words, that there was an answer to everything on the internet, and took it to mean "why do you ask me so much?" [@feng2026, section 4.3.1].

Would it have helped Iraê on Tuesday? Probably not. If you write "I have 24 boxes and should have 2", the answer will look for a defect in the calculation, because that is what you told it. The group that studied the seven ways of getting stuck saw this happen: one person with a wrong understanding passed that understanding to the tool, which gave it back reinforced. Another was held for an hour by an assumption the tool itself had made [@anderson2026, section 4.2]. The opposite happened too, with the tool insisting on the right answer until the person noticed.

A rule that fits on one line: **a question about the language, the machine tends to know. A question about the pharmacy, only the pharmacy knows.** "What does this error mean?" goes to the tool. "What is a *display* here?" goes to a person. And before pasting code or data into a tool, check whether the company allows it. Customers' data and prescriptions do not leave the building to settle a doubt.

## The hours that never made it on to the sheet
The sheet adds up to 40. On Thursday evening Iraê stayed until ten going over Otoniel's comments. She did not write it down.

Among the people who answered Zhao and Tsuboi's survey, some would rather spend a great deal of time outside working hours than bother colleagues with questions [@zhao2024, section 7.1]. The cost of that choice becomes invisible to everyone. The manager sees the finished task and concludes that it fitted into the week. The next one arrives the same size.

An evening now and then, because you want to, is part of life for someone who enjoys the work. Every Thursday, in silence, is false information handed to the team. Say it: "I've finished, and it took four hours beyond my working day. Next time either the task is smaller, or I start with help". The rules on working hours in Brazil, and what to do when they are not followed, are in [aula:sustentavel].

## How far we read
Of the ten works in this lesson, three were read in full, six in part and one only as an abstract. The two strongest measurements, Xia's and Beller's, saw the computer and not the conversation. The two video studies have ten and eleven people. None followed someone in a first job for months, in Brazil. What can be taken away with confidence: writing is a smaller slice than it seems, reading weighs more at the start, and people who are stuck tend to be slow to say so.

# agora
## Exercises
::: exercicio 1. Stuck or waiting?
Sort these: (a) you asked for access two days ago and nobody has replied; (b) you have been on the same error for an hour and have told no one; (c) your code has been with Otoniel for review since yesterday; (d) you have read the same file three times. Give the next step for each.
:::

::: solucao
(a) Waiting. Ask again, with the date you need it by and who else could solve it. (b) Stuck. Write the message now. (c) Waiting. Tell him what the delay is holding up and offer to read it together for ten minutes. (d) It depends, and that is the right answer: if you are still finding things out on the third reading, you are moving. If not, you are stuck. The tick for the last new idea decides.
:::

::: exercicio 2. Redo the sum
The following week, Iraê starts asking after 40 minutes without a new idea. Suppose she gets stuck twice, with 20 minutes of useful trying before the 40, and that the answer takes 30 minutes, during which she does something else. How many hours go on the "stuck" row? Compare with Tuesday.
:::

::: solucao
Only the 40 minutes without a new idea go on the "stuck" row, because the 20 before them were moving and the 30 of waiting were used. That is $2 \times 40 = 80$ minutes, or 1h20. On Tuesday a single stoppage took 3 hours: about one hour of trying and two of repeating. The sum supposes that someone answers within half an hour. If an answer takes a day in your team, the missing change is not yours, and this sum is worth showing to whoever leads it.
:::

::: exercicio 3. Rewrite Friday
Iraê said "it was a normal week". Write what she could say in up to four sentences, with no drama and nothing hidden. Then swap with someone and give each other marks.
:::

::: solucao
**One possible answer.** "The returns screen is finished and tested, except for sending, which depends on access. I was stopped for three hours on Tuesday because I read 24 units as 24 boxes: the word *display* isn't explained anywhere, and I've now written three lines about it. In the shop we found that the screen loses the count, and that goes into the next round. For the next task, I'd like to request access on the first day." **Marking, from 0 to 5.** One point for what is finished; one for what is missing, with a reason; one for the stoppage with a cause and not an excuse; one for something the team gains from the story; one for fitting into four sentences. Take a point off for blaming whoever wrote the old code.
:::

::: exercicio 4. A request that is not in the task
You visit a shop and the manager says: "since you're here, could you take the birthday discount off the screen? Nobody uses it". What do you answer, and what do you do afterwards? Write the lines.
:::

::: solucao
**One possible answer.** To the manager: "I can't decide that alone, because the other 37 shops use the same screen. What happens here when it comes up?". After listening: "I'll take what you've told me to the team, if you agree, and by Friday I'll tell you who is looking at it". To the team: the request, the reason he gave, the shop, and the question of who decides on discounts. **Marking, from 0 to 5.** One point for not promising; one for not refusing with "not my job" and turning away; one for asking the reason, which may be a different problem; one for agreeing to come back with a date; one for taking it to the right person. "Nobody uses it" is one shop's opinion. Someone has to check in the others.
:::

## A small study that fits in two months
**Question.** Do people in their first year in the profession judge correctly how much time they spend writing code? **Method.** Thirty people say on Monday what share of the week they think will go on writing. Then they log their hours for five days, with the seven words from this lesson. **Measure.** The difference between the prediction and the log. **Threats.** Logging changes behaviour; those who agree to take part may be tidier than most; and the word "read" may mean different things, so two people should sort the same examples before starting. **Ethics.** No manager sees a sheet with a name on it, and this is said in writing beforehand.

# lembrar
## One rung up
**Someone at mid-level** would look at Iraê's sheet and see the dependency: access to the distributor could be foreseen on Monday. On that rung, finding out what the task depends on becomes part of the task.

**Whoever runs** the chain reads the same sheet and should be bothered by two lines. One word from the business, *display*, cost a newcomer three hours, and it will cost the next person the same, because it was never written down. And Lindalva complained twice without anything coming back to her. Neither failure belongs to Iraê or to Otoniel. They are paths the company did not build: a place for the words of the house, and a way for a shop's request to reach the people who make the screen. The question for the board is about money and people: how many hours a month do we pay for newcomers to discover alone what someone here already knows?

## What is still open
::: aberto How long alone is good for learning?
Asking early saves hours. Trying alone also teaches, and nobody can say where the right trade lies for people starting out in software. In our search we did not find an experiment inside a company. **How to investigate:** draw the limit at random (20, 40 or 90 minutes) for each task and, three weeks later, measure who solves a similar task without help. **Threat:** the similar task may be less difficult than the first.
:::

::: aberto Does the record on the computer see the work?
The large studies count what passes across the screen. Wednesday's visit would appear in none of them, and it was the hour that changed the product most. **How to investigate:** combine, for the same people, the automatic record and a short diary. **What would change this lesson:** finding that hours away from the screen predict nothing about the quality of what comes out.
:::

## For Monday
- One piece of paper, seven words, five days. Add up on Friday.
- Make a tick for each new idea. Forty minutes without one: write to someone.
- On the first day of a task, ask what it depends on that is not your team's, and request it then.
- Ask the meaning of one word you wrote down and let pass.
- On Friday, tell the team one thing that got you stuck and what would have helped.
