# ideia
## Three words the new job changes: answer, check, speak up
**Junior** is the name the market tends to give to the first permanent rung of a profession. There is no official list of what a junior does. Each company writes its own, and many never write one. In this lesson we use a definition that fits in one sentence and that you can check against your own day.

::: definicao Answering for a task
You **answer** for a task when three questions reach you first: "is it right?", "how do you know?" and "what is stuck?". Answering does not mean doing it alone, or knowing everything, or taking the blame. It means the reply is yours, even when it is "I don't know yet, I'll find out by 10".
:::

Notice what was left out. The person who answers for the task did not choose the route, did not decide that it mattered and did not promise the date to another department. Those stay with other people. An engineer interviewed in a recent study separated the rungs like this: juniors deliver clear tasks on their own, people on the middle rung handle what is complicated and guide others, and seniors solve hard problems with shorter solutions [@feng2026, section 4.2.2]. That is one person's opinion, and others in the same study warned that titles matter less than they seem to.

The word carrying the weight, then, is **clear**. A junior's task comes with the route agreed. Your work is to travel it well, and to speak up when the map does not match the ground.

## What becomes yours, and what still belongs to others

| Subject | As an intern | Now | Still with someone else |
|---|---|---|---|
| Checking | someone checks with you | you check before you show it | the second check |
| Testing | you learn to test | the task ends only when the test is there | saying which tests the house requires |
| Getting stuck | tell the person beside you | tell the team, the same day, with what you tried | unblocking what depends on access or a decision |
| Making mistakes | tell your guide | also tell whoever uses what came out wrong | deciding how the company repairs the damage |
| Dates | nobody expects one from you | you say early when the date is at risk | promising the date to another department |
| Design | you ask why | you give an opinion | choosing |

The last column protects you. Many people reach the new job believing they must know everything on the table. Half the table still belongs to other people, and that is as it should be.

## Four studies listened to people who were arriving
There is little research about juniors in software, and it is made of small studies. It helps to know the size of each one before believing the result.

- **Watching.** Andrew Begel and Beth Simon spent 85 hours sitting behind eight recent graduates, in their first six months at a very large company. They saw five kinds of difficulty: communication, group work, technical, organising what you learn, and orientation, which means knowing where things are [@begelsimon2008a].
- **Interviewing.** Michelle Craig and colleagues talked to 20 people with one to five years of experience, in 15 companies across four American states. The shock mentioned most often was working on old programs, written by people who had already left [@craig2018, p. 142 and 143].
- **Asking by questionnaire.** Xin Zhao and Narissa Tsuboi gathered 91 answers from people with up to five years in the profession. About 38% did not really know what they should be working on, and 18 people did not know who they reported to [@zhao2024, sections 5.2 and 5.3].
- **Asking in another country.** Jacqueline Whalley and colleagues heard from 30 graduates in New Zealand. Only 14 had been given someone to guide them in their first job [@whalley2024, section 4.3].

None of these groups was drawn at random. People who answer a questionnaire about a hard start may have had a harder start. So we cannot say "38% of the world's juniors". We can say something smaller and useful: four groups, in at least two countries, studied with different methods, told similar stories. The code was rarely the worst part.

## What belongs to the neighbouring lessons
The working week, hour by hour, is in [aula:semanajunior]. The plan for the first three months is in [aula:diasjunior]. Writing a good test is the subject of [aula:teste] and [aula:casos]. How a company ought to receive newcomers is in [aula:integrar]. Here we stay with one question: what changes in your head and on your desk on the day your job changes.

# imagine
## Where the bread teaches, and what it hides
The bakery picture is right about two things. Tasting comes before filling the basket. And the head baker still comes round, because the second check exists to protect the customer, not to humiliate the person who baked.

It misleads about two others. A bad loaf shows itself at the first bite. A mistake in a program can stay silent for weeks, like the one about day 30, until someone needs that day. And whoever tastes bread uses their own mouth. Whoever checks a program has to imagine other people's: the assistant in a hurry, the batch with no date, the pharmacy with slow internet.

# preveja
## We predict that the hard part will be the code
Almost everyone who arrives prepares for the technical side. Of the five kinds of difficulty Begel and Simon saw, only one was technical [@begelsimon2008a]. The people they watched said themselves that their preparation in programming had been more than enough. What was missing was knowing whom to ask, when, and in what words.

That does not make the code light work. Among the same people, most got into a tangle with the program that stores versions of the code, and three sent work for review without a real test, because they lacked the environment to run one [@begelsimon2008a]. Hold on to that detail. "I couldn't test this" is information the reviewer needs. Those three checked with their eyes and moved on.

## We predict that we will notice when we are stuck
You would think that a person who has stopped knows they have stopped. The study found the opposite, so often that the authors list it as a common misconception: "I know when I am stuck" [@begelsimon2008a]. One of the people observed said he often did not notice, and so kept pushing to the end [@begelsimon2008b, section 5.2].

The case of the person they call T shows how it happens. He had to repeat a defect in five steps and could not get through the first. He tried alone for 45 minutes. He asked a colleague, who saw it at once: the files he had copied were the wrong ones. He tried for another 12 minutes, went back, heard the full explanation, and tried for another 25. At the end, the first step still had not worked [@begelsimon2008b, section 3.4].

```svg alt="A bar of 45 minutes alone, a conversation, 12 minutes alone, another conversation and 25 minutes alone" legenda="The length of each blue strip is the number of minutes. The conversations have a fixed width, because the study does not say how long they took. Data on person T, from Begel and Simon."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="600">one graduate's minutes on one defect</text><rect x="20" y="52" width="162" height="44" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="101" y="80" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">45</text><rect x="185" y="44" width="16" height="60" rx="5" fill="#3d3517" stroke="#facc15" stroke-width="2"/><rect x="204" y="52" width="43.2" height="44" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="225.6" y="80" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><rect x="250.2" y="44" width="16" height="60" rx="5" fill="#3d3517" stroke="#facc15" stroke-width="2"/><rect x="269.2" y="52" width="90" height="44" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="314.2" y="80" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">25</text><rect x="20" y="126" width="18" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="48" y="140" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">trying alone</text><rect x="20" y="154" width="18" height="16" rx="3" fill="#3d3517" stroke="#facc15" stroke-width="2"/><text x="48" y="168" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">talking to a colleague</text><text x="20" y="200" font-size="15" text-anchor="start" fill="#facc15" font-weight="600">82 minutes alone, and step 1 not done</text></svg>
```

Do not read this story as laziness or lack of talent. T had a doctorate. A person who is stuck is busy, and being busy hides the fact that nothing is moving. So the message cannot depend on a feeling. It needs a clock, and a later part of the lesson shows one.

## We predict that asking will reveal we are not good enough
The authors sum up the newcomer's first misconception in one sentence: I must do everything myself so that I look good to my manager [@begelsimon2008a]. Waiting to ask was a way of hiding what the person thought they "should already know". The effect was the opposite of the plan: more hours lost and more confusion.

The fear is partly true. There are places where asking is expensive. In Zhao and Tsuboi's survey, some people would rather spend their own evenings than seem a nuisance [@zhao2024, section 7.1]. The honest conclusion has two halves. Asking early tends to be better for you. And when it is not, the problem belongs to the place and is not a flaw in you.

# rodar
## The checklist for a small task
Before writing "I've finished", Iraê began to fill in a sheet with five rows. The middle column forces a decision **before** running anything. Without it, the temptation is to look at what the program showed and agree with it.

| Case | What should appear | Who says it should be so |
|---|---|---|
| 31 days left | nothing | the task |
| 30 days left | the batch on the list | the task: "or fewer" |
| 0 days left, expires today | the batch on the list | the task, but worth confirming |
| expired yesterday | I don't know | ask Conceição |
| the batch has no date | I don't know | ask whoever looks after the records |

The value of the sheet is in the last two rows. A case with "I don't know" in the middle column cannot be solved with code. It is solved with a conversation, and the third column already says with whom. Many questions that arrive too late were sitting there, stuck in an "I don't know" that nobody wrote down.

The sheet takes five minutes and has a second use. Copied into the delivery message, it shows the reviewer what has already been thought through, and frees their attention for the sixth case, the one you did not imagine. That is the best service a second person can give. How to choose cases well is in [aula:casos]; what matters here is that the list exists before the answer, and that it is yours.

## The second mistake was hers, and nobody had seen it
Iraê's story did not end on Tuesday. By Thursday afternoon the screen was in use in all 38 shops. She was looking at the list out of curiosity when she saw a medicine that expired in "06/2027" marked with the date 1 June.

Many boxes of medicine carry only a month and a year. In Brazil, the labelling rule from Anvisa, the agency that looks after medicines, accepts both forms: month and year, or day, month and year [@anvisa768, art. 83]. The program needed a day. Since nobody had said which, the count that already existed in the system filled in the 1st.

```svg alt="The box says 06/2027. Read as 1 June, it leaves the shelf 29 days earlier than if it is read as 30 June" legenda="One label, two readings. The program picked the one on the left by itself. The distance between the circles is the number of days a good medicine would be off sale."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="600">what is printed on the box</text><rect x="120" y="40" width="160" height="44" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="69" font-size="22" text-anchor="middle" fill="#facc15" font-weight="700">06/2027</text><path d="M40 136H360" fill="none" stroke="#475569" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="70" cy="136" r="19" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="70" y="142" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">1</text><circle cx="330" cy="136" r="19" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="330" y="142" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">30</text><text x="200" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="600">29 days apart</text><text x="24" y="180" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">read as the 1st</text><text x="24" y="201" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">off sale too early</text><text x="376" y="180" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">read as the 30th</text><text x="376" y="201" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="400">the chain's rule</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M90 136H310"/></circle></svg>
```

A medicine that was good until the end of June would come off the shelf 29 days early. Nobody is put at risk by that, because the mistake falls on the cautious side. But the pharmacy throws away good boxes or, worse, the assistant notices that the screen gets things wrong and stops looking at it.

Who should have seen it? The count was old. The route had been agreed by Otoniel. Iraê used what she was told to use. She could say all of that, and it would be true. Only the screen was her task, and that afternoon she was the one person who knew.

## Three ways out, and the price of each

| What she can do | What it gains | What it costs |
|---|---|---|
| Fix it quietly on Friday | nobody hears about the mistake | the shops have already set boxes aside, and nobody will put them back |
| Choose the last day of the month, tell people and move on | solves it fast | she decides a medicines rule that is not hers |
| Tell the users today, ask the person who answers for the rule, and fix it after the reply | the boxes go back, and the rule has an owner | everyone knows the screen was wrong on its second day |

The second way out is the most tempting, because the guess is right. In this chain, that is indeed the rule. Iraê had no way of knowing it. A rule about expiry belongs to Conceição, the pharmacist. In this lesson we do not claim either that "good until the last day" is the law in every case: the rule we read says how the date is printed, and how to read the day is a question for someone qualified.

She chose the third. This was the message, at 3:20 pm:

"**The counter screen is taking medicines off the list too early.** When the box shows only month and year, it uses the 1st. A medicine marked 06/2027 shows as expired 29 days early. It started yesterday at 2 pm, in all 38 shops. No expired medicine stayed on sale because of this: the mistake goes the other way. Please do not throw away anything you have set aside since yesterday. Conceição, which day counts when the box doesn't give one? Once you answer, I'll fix and test it today."

Read what she did **not** write. She did not say "I used the function I was told to use". Nor did she say "I'm sorry, I'm new". The first sentence would start a quarrel about where it came from. The second would ask to be comforted. Both would delay the one urgent thing, which is not throwing boxes away. The parts of a message like this are explained, one by one, in [aula:projeto3].

Conceição answered in ten minutes. Zuleide, who looks after purchasing, answered badly: "so what I sorted this morning was for nothing". She was right. She had lost two hours because of the screen. Iraê wrote: "it was, and the screen was the cause. I'll send the list of what can go back within half an hour". She sent it in twenty-five minutes.

## Notice, weigh, tell: where the message tends to die
Bin Zhao and Fernando Olivera describe the reporting of a mistake in three phases: noticing that there was one, weighing the situation, and choosing what to do [@zhaoolivera2006, abstract]. The split is a good way to look at Iraê's afternoon, because each phase has its own way of failing.

- **Noticing.** She only saw it because she went back to the screen after handing it over. People who close a task and never look again do not reach this phase. Five minutes the next day, watching what you delivered being used, cost little.
- **Weighing.** This is where you talk to yourself. "Is it serious?" "Was it my fault?" "Someone must have seen it by now." All three questions look like prudence and work as delay. Only one helps: **who is acting right now on the wrong number?** If the answer is "nobody", it can wait until morning. If it is 38 shops setting boxes aside, it can't.
- **Choosing.** Anyone who gets this far already knows they will speak. What remains is to decide to whom, and in what order. First, whoever can stop the damage, which meant the shops. Then whoever answers for the rule. Last, whoever needs to know for the future, which is the team.

The model is a proposal by two authors, not a measured result. Its value is as a checklist.

# linhas
## The review: five comments, five different replies
The following week Otoniel left five comments on Iraê's code. People who are new tend to read all five with the same weight, and the stomach tightens equally at each. Sorting them is half the work.

| Comment | What kind it is | What to do |
|---|---|---|
| "If the list comes back empty, this breaks" | a fact you can check | run the case. If it breaks, test and fix. If not, reply with the test |
| "We write function names in Portuguese here" | a house rule | change it. Ask where the rule is written, so you don't miss it again |
| "I'd do this with two functions" | a preference, perhaps with a reason | ask: "is that for the test, or is it taste?" |
| "Why did you store the date as text?" | a real question | give the reason. "I didn't think about it" is an accepted reason |
| "This again?" | a remark about the person | reply to the part that can be checked and, if it repeats, talk away from the code |

The fourth kind is misleading. "Why did you do it this way?" sounds like an accusation to someone who is afraid, and often it is only curiosity. When in doubt, answer as if it were curiosity. If it was, you have gained a colleague. If it wasn't, you have lost nothing.

The third row deserves a number. A researcher in Campina Grande, Brazil, José Aldo da Costa, had 32 beginners read Java code with a device that follows the eyes. When one piece of the calculation was moved into a method with a name, the time fell by between 70% and 78.8% in two of the tasks, and the eyes went back to the same spot far less often [@costa2022, abstract]. So "I'd do this with two functions" may have a good reason. Notice that the strong reduction appeared in two tasks, not in all of them. Splitting helps sometimes. Ask whether this is one of the times.

## Receiving well is a set of gestures, and they can be practised
A team in England gathered 195 pieces of work published between 1985 and 2014 on what people do with feedback after they receive it. The conclusion changes the chair we sit in: the receiver acts too. The authors grouped what people try to develop into four processes: judging your own work with a sense of proportion, understanding what counts as good, choosing a goal, and being willing to use what you heard [@winstone2016, p. 23 to 25 of the manuscript]. They also warn that changing only the way feedback is worded may not work, because responsibility is shared between giver and receiver [@winstone2016, p. 42 of the manuscript].

The limit has to come along. Almost half of the work came from the United Kingdom, and the great majority studied universities. The bridge to a first job is this lesson's own. It needs care: a lecturer comments so that you learn, and a reviewer also comments because the code goes live today.

In practice the four processes become four short gestures.

1. **Before opening the review**, write one line on what you think it will point out. Compare afterwards. Over time the list of surprises shrinks, and you can see it happening.
2. **On the first reading, only sort.** Fact, rule, preference, question, person. Do not reply yet.
3. **Choose one comment to turn into a habit.** One a week. "Test with an empty list" joins your checklist and stays.
4. **Say what you did with each one.** "Done", "didn't, because", "didn't understand". A comment with no reply leaves the reviewer unsure whether it was read.

## The second check misses things too
There is one more reason for you to check first: reviewers let a lot through. Justin Middleton and colleagues showed code changes to 44 students who had been programming for four years on average and who knew that system. There was a single question: does this change alter what the program does?

| The change, in truth | How many got it right |
|---|---|
| three that did **not** alter anything | from 75.6% to 94.4% |
| three that did | from 8.3% to 16.7% |

When a change silently altered the program, hardly anyone saw it [@middleton2024, table 1]. The percentages leave out those who answered "I don't know". The request presented each one as a possible tidying of the code, and that steers the eye. Real life works the same way: you write "I only tidied the function", and the reviewer reads looking for tidiness.

These were students, with half an hour to spare. Otoniel would miss less. The direction of the mistake still matters. Reviewers tend to trust what you wrote about your own change. If you did not test day 30, say so. That sentence changes where the other person looks.

## The size of what you hand over
Senior people interviewed in another study complained about a beginner's habit: sending one enormous change at once [@feng2026, section 4.2.2]. They praised the opposite, small pieces, each with its own test [@feng2026, section 4.4.1]. The reason is about people, not about elegance. A change of 60 lines gets read between two meetings. One of 900 waits for a free afternoon, and the free afternoon never comes.

For Iraê, the expiry task became three deliveries: the list without a filter, the 30-day filter with its tests, and the warning colour. If the second one is wrong, the first is already useful to the shop.

## The clock that decides for you
Since being stuck gives no warning, agree a time before you start. The usual name is a *time-box*. One of the people in Zhao and Tsuboi's survey described the early career like this: a balance between putting a limit on your solo effort and going to colleagues so that the work gets done [@zhao2024, section 7.1].

How many minutes? We did not find a study that says. The lesson [aula:integrar] explains why the right number depends on what an hour of the helper's time costs and on how much you learn by trying. For this week a house rule will do, agreed out loud. In Iraê's team it is: 40 minutes without a new idea, and the question goes out. "Without a new idea" matters more than the 40. A person who still has something to try is working. A person repeating the same test and hoping is stuck.

And the message has four parts: what I wanted, what happened, what I have tried, what I think. The last part is the most embarrassing and the most helpful. A wrong guess shows the other person exactly where your map differs from the ground.

# quebre
## The loss nobody mentions
Congratulations tend to arrive without the hard part. As an intern you had permission not to know, and someone had the task of staying beside you. On the day of the change the permission shrinks, and the person beside you goes to look after someone else.

Iraê felt it in the second week. Otoniel started having lunch with the new intern. She realised she missed a small thing: hearing "that's right" several times a day. As a junior she went days without hearing anything, because silence, there, meant all was well. Nobody had told her.

Research shows both sides. In New Zealand, all 14 people who had a mentor spoke well of it. Among those who did not, some missed it, and one said they had gained more from learning with several people than they would have from only one [@whalley2024, section 4.3]. So what is lost can be repaired: swap one person for three. One for questions about code, one for questions about the business, one for how things work around there.

And ask for the feedback that used to come free. "I delivered two things this week. What would you change in the second?" fits in one message.

## The desk next to hers was empty
There were two interns. There was one post. Naiara left on the Friday Iraê was taken on, and by Monday someone else was using her computer. The team chat held nothing but congratulations.

Iraê spent days not knowing what to do about it. She thought of writing, and was afraid it would look like showing off. She thought of asking Guiomar, who leads the team, why there had not been two posts, and felt she had no right.

Each side there is right about something. Guiomar had money for one person and made a choice. Naiara worked as well as Iraê in almost everything, and has reason to feel it was unfair. Iraê took nothing from anyone, and even so she gained something the other woman lost.

Two ways out can be defended. Saying nothing spares everyone a bad moment and lets Naiara conclude that nobody cared. Writing opens a conversation that may hurt. Iraê wrote three lines, without mentioning the post: "I learned to debug with you. If you need someone to describe how you work, count on me. Coffee next week?". The answer took eleven days, and it came.

Do not promise what is not yours: "I'll talk to Guiomar so they call you" is a promise of a job made by someone who does not hire. Offering an honest account of the person's work is yours to give, and it is worth a great deal to someone looking for a job.

## The typical mistake: doing the old rung's work with great care
The short part showed one form of it: asking permission at every step. There are two more, and they look like virtues.

**Waiting for the next task.** Interns are given tasks. So are juniors, but a junior asks about the next one before finishing the current one and, if there is a written list, already has an eye on it.

**Fixing everything you see.** Begel and Simon call this one of the most common misconceptions: that every defect must be solved by whoever found it, at once and in the right way [@begelsimon2008a]. School teaches it, because there the work is yours from start to finish. In a company a defect has an owner, a queue and sometimes a reason. A good message is worth more than a hidden fix.

The authors also observed the reverse, which hardly anyone talks about: colleagues pushing work on to the newcomer, because the newcomer did not know it was possible to negotiate [@begelsimon2008a]. One of them stopped what he was doing to correct someone else's report. Later he learned to negotiate how much he would take on and when. In Iraê's words, that sounds like: "I can, and then my own task moves to tomorrow. Is that all right?".

## When a machine writes the code, checking becomes most of the work
Many people arriving today write code with the help of artificial intelligence. Among 75 people with up to two years in the profession, in several countries, 77.3% used the tool every day [@alencar2026, section V.B]. Only people who already used it could join the study, so the number does not speak for every junior.

Two researchers in Recife, Pedro Bastos and Danilo Ribeiro, interviewed thirteen Brazilian interns and juniors. What decided whether they used the tool was a question: can I check the result? One participant let the machine write a rule about money that he had not mastered. The client noticed the error, and the team had to undo operations [@bastos2026, section 4.1]. It is the expiry date story in different clothes.

They gave a name to the problem that remains. Learning fast and shallow gets in the way of the very ability to judge, which is what beginners are now asked to show [@bastos2026, section 5.5]. These are thirteen people, most of them from one region, talking about themselves. Even so, the practical consequence is direct: **code you cannot explain has not been checked**, whether it was written by you, by a colleague or by a machine.

There is also an effect beyond your desk. A study of the CVs of 62 million workers in the United States saw junior employment fall in companies that adopted these tools, compared with those that did not, and puts most of it down to hiring that slowed [@lichtinger2025, abstract]. We read only the abstract, and other researchers debate how much of this comes from artificial intelligence and how much from the economy. If your search for a first job is hard, part of the difficulty is not yours.

## "Here we throw people in and see who swims"
Some companies give the name of autonomy to what is really neglect. Zhao and Tsuboi describe this as a place where a newcomer's success or failure depends mostly on their own effort, with no organised help, and report what people felt: lost, anxious, failing [@zhao2024, sections 5.2 and 7.4]. Of the 35 who did not know what to do, 32 went to ask their manager or team. They took action. It was the place that was not ready.

Some signs separate a hard start from a place that receives nobody: there is no written task, no one can say who you report to, questions go unanswered for days, and the pressure comes all the same. One sign in a bad week is a bad week. All four, for a month, call for a conversation with your manager, with dates and examples. If the conversation changes nothing, looking for somewhere else is a professional decision and not a defeat.

## Those who do not want to move up
The next rung is called mid-level. Almost everything written about careers supposes that you already want to get there, and fast. You may not.

Genival, a colleague of Iraê's in another team, said so over coffee: "I do what I'm asked and do it well, I leave at five and I study music. That suits me". It is a legitimate choice. People who care for someone at home, who are studying something else, or who have only recently learned the craft and want firm footing have reasons that need no defence.

Two truths have to go with that choice. Some places expect juniors to change rung within a certain time, and they hardly ever write it down. Ask: "is there a deadline for leaving this level? What happens to people who stay?". And staying on the rung is not standing still: the screen changes, the rules change, and doing well what is asked next year will require things you do not know today. In this search we did not find a study that followed programmers who chose to remain juniors. What is known about careers that do not climb in a straight line is in [aula:carreira].

## Five signs that you are already doing the new job
Nobody tells you when the change is complete. Look for these signs in your own week. All of them can be seen in messages and in code, not in how you feel.

1. Your "I've finished" message says what has **not** been tested.
2. The reviewer asks about the business, and not about the case you forgot.
3. In the last ten days you reported at least one stoppage on the day it happened, or you never stopped.
4. Someone outside the team spoke to you about your task without going through your manager.
5. You turned down, or put off, something that was not yours.

If the second sign never shows, your checklist is too short. If the fifth never shows, you may be carrying other people's work. The signs are this lesson's proposal. Nobody has measured them.

## How far we read
This lesson cites fourteen pieces of research and one regulation. Six were read in full, six in part (the regulation among them) and three only as abstracts. All the studies of people starting in software use small groups of volunteers in few companies. Those from 2008 predate remote work and artificial intelligence. What repeats across them (slowness to ask, missing guidance, the shock of old code) looks solid. The percentages do not.

# agora
## Exercises
::: exercicio 1. Whose is it?
Say who keeps each item, in a team like Iraê's: (a) running the case of the empty list; (b) choosing whether the screen will be rebuilt with another technology; (c) saying that the date for your task is at risk; (d) promising the shops a date for the next version; (e) writing the test for the defect you caused.
:::

::: solucao
Yours: (a), (c) and (e). Other people's: (b) and (d). Item (c) confuses many people. You do not promise the date to the shops, but you are the first to know it has become tight, and whoever makes the promise depends on your message so as not to mislead anyone by accident.
:::

::: exercicio 2. The missing day
The screen must give a warning when there are 30 days **or fewer** left. A batch says only "02/2028". The chain's rule is that it is good until the last day of the month. On what day does the warning first appear? And on what day would it appear with the "1st of the month" mistake?
:::

::: solucao
2028 is a leap year, so February has 29 days and the batch is good until 29 February 2028. Thirty days before that is 30 January 2028: the first day of the warning. With the mistake, the expiry date would be 1 February 2028 and the warning would appear on 2 January 2028, 28 days earlier. This is a good test case, because it joins two edges: the short month and the leap year. If you answered 28 February, you forgot the leap year, which is precisely what the test should remember.
:::

::: exercicio 3. Sort and reply
You received three comments: "this name says nothing", "this fails with a negative number" and "in my day we tested before sending". Sort each one and write the reply, in one sentence.
:::

::: solucao
**One possible answer.** The first is a preference with a likely reason: "I changed `x` to `days_left`. Is it clear now?". The second is a fact you can check: "It did fail. I added a test with -1, and the screen now shows an error". The third is about the person, with a piece of truth inside: "I sent it without the test for negatives, and now it's there". **Marking, from 0 to 5.** One point for sorting all three; one for answering a fact with a fact; one for not explaining yourself beyond a sentence; one for showing what changed in the code; one for answering the third without returning the jab or swallowing something false. "Sorry, I'll do better" three times gets 1: it is polite and tells nobody anything.
:::

::: exercicio 4. The mistake that is yours and someone else's
You used a count that already existed, agreed by a senior colleague, and it was wrong. The result appeared on your screen and got in another department's way. Write the message, in up to six sentences. Then write, separately, what you would say to the colleague.
:::

::: solucao
The message to the department covers the effect, who is affected, what did not happen, what to stop doing now, and when you will be back. The origin stays out, because it does not help the department act. To the colleague, in private: "the day count we agreed on fills in the 1st when the day is missing. I've already told the shops. Who else uses that count?". **Marking, from 0 to 5.** One point for the effect in the first sentence; one for saying what did **not** happen; one for the request for action; one for the time of the next news; one for ending the conversation with the colleague on a useful question instead of a reproach. That last question is the most valuable: other screens may have the same defect. It is fair to take points off for naming the colleague in the message. Hiding from him that it was the count also loses points.
:::

## A small study that fits in two months
**Question.** Does agreeing a time before starting change when beginners ask for help? **Method.** Ask twenty people in a class to note, over six tasks, the time they started, the time of their last new idea and the time they asked for help. In three tasks drawn at random, they state a time limit beforehand. **Measure.** The minutes between the last new idea and the request. **Threats.** Taking notes already makes people notice that they have stopped, so the tasks without a limit may improve too; the hardest task could always land in the same group, which is why the draw is made per person; and twenty people only reveal large differences. **Ethics.** Nobody sees the times with names, and none of it counts towards a grade.

# lembrar
## One rung up
**Someone at mid-level** reads the expiry story and sees a whole part: the screen, the old count, the records and the rule. They ask who else uses that count before fixing only their own screen.

**Whoever runs** the chain should pause over something else. A person two weeks into the job said, in writing, that the screen was wrong in 38 shops. What happens to her next teaches the whole team. Van Dyck and colleagues asked managers in 65 Dutch companies how their firm deals with errors. Where errors were talked about, corrected quickly and learned from, the company's results were also better, and the same appeared in 47 German companies [@vandyck2005, abstract]. It is a link, reported by the people in charge, and not proof of cause. But the question it leaves is good for Monday: the last time someone here reported their own mistake, what came first, the repair or the culprit? The director also needs to look at her own signature: it was the company that took away the person beside Iraê without telling her what the silence meant.

## What is still open
::: aberto What actually changes in the week the job changes?
The studies we found observe people who **arrive from outside**. We did not find one that follows the same person from intern to junior in the same team. **How to investigate:** follow the questions, reviews and tests of twenty people for three months before and three after the change. **Data:** records of the work itself, with consent. **Threat:** those who are kept on were already different from those who were not. **What would change this lesson:** seeing that people ask less after the change and still make fewer mistakes.
:::

::: aberto Can you learn to check without having written?
The thirteen people interviewed in Recife fear losing the ability to judge because they write less [@bastos2026]. It is a well described worry and has not yet been measured in that group. **How to investigate:** two similar classes, one that writes and one that only checks ready-made code, and the same defect-finding test at the end. **Threat:** study time may differ between the classes.
:::

## For Monday
- When you type "I think", stop. Go and look, or write "I haven't tested it".
- Agree with your reviewer: how long alone, before asking?
- In the "I've finished" message, write what has not been tested.
- Found a defect that isn't yours? Five minutes for a message, then back to your task.
- Ask your manager what silence means there.
