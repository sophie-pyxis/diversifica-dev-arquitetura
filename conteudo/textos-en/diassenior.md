# ideia
## Ninety days with a system that was already there
There are two ways of counting ninety days in a new post. The first asks how **you** are: do you know the people, do you know what is expected, have you been accepted. That is the one in [aula:noventastaff], which also explains where the number ninety came from and why there is nothing magical about it. The second asks how **the system** is, and it is the one in this lesson.

Noemi has worked on Lookout for four years. People know her. What she does not know is whether the system survives a bad night. So her test for day 90 fits in one sentence: which risk in this system became smaller, and how would someone outside notice?

::: definicao Safety net, in this lesson
The smallest set of things that lets you make a mistake with no permanent harm: a copy that someone has already seen come back, a way of undoing the latest change, a measure that warns when something gets worse, and more than one person who knows how to use all three.
:::

The order of the ninety days comes from there. First find out whether the net exists. Then mend it. Only then climb on to the trapeze.

## The question a famous company answered late
On 31 January 2017, GitLab was down for about 18 hours. Someone trying to repair the database replica deleted the folder on the wrong server. The team went to fetch the copies. The daily copy did not exist: the program that made it was of a version incompatible with the database, and it had been failing without anyone knowing. The failure notices went out by email, and the mail server rejected them. The way back used a copy from six hours earlier, made by hand for another reason. Six hours of data were lost, with something like 5 thousand projects and 700 new accounts [@gitlab2017].

The company published the whole investigation. In its chain of questions, the last one is why nobody was testing the copy. The answer is the shortest in the document: nobody answered for it [@gitlab2017].

That is the chair Noemi now sits in. The account does not speak of a lack of skill. It speaks of a blank field. Other lessons use the same case to discuss replicas ([aula:replica]) and how to write a report ([aula:aposincidente]). Here it serves for one thing: to show that "we have a copy" is a sentence about the past, and "the copy comes back" is a sentence about the future.

## A change of people is a risk to the system, and the data suggest so
Audris Mockus studied a large software project and saw that closeness to an organisational change went with a loss of quality. Recent departures of people went with more defects reported by customers [@mockus2010]. Peter Rigby and colleagues measured the knowledge that goes away with those who leave, in two projects. Losses could be more than five times larger than expected. Having a named successor reduced the expected loss by up to 15% [@rigby2016].

These are associations, in a few projects, and in both studies the change is larger than one promotion. The practical use fits in the scene of step 4. Someone left and took a key along. Nobody decided that. Knowledge drains away without a sound, and somebody's first ninety days are an excellent occasion for finding out where.

## What stays with the neighbouring lessons
The four levels of recovery and what each costs are in [aula:dr]. Testing the copy, from the inside, in [aula:backuprestaura]. Targets and room for error, in [aula:slo]. What changes in the role, in [aula:chegarsenior]. What stays here is the plan: what comes first, whom to talk to, what not to touch and how to know it is going badly.

# imagine
## The stuck stopcock teaches the order, and the paint is partly right
**Where it holds.** A stopcock nobody has turned for ten years gets stuck. The fault shows on no visit to the house. It shows only when someone tries. Copies, keys and emergency numbers behave like that.

**Where it misleads.** Turning a stopcock takes a minute and bothers nobody. Restoring a database asks for a machine, hours, permission and care with customers' data. Anyone who says "you only have to test it" has never booked a rehearsal.

**What it hides.** The paint is not nonsense. The people who live in the house see the wall every day. A team that spends three months on stopcocks alone loses heart, and its managers stop understanding what that person is for. The plan needs some colour.

# preveja
## "If there is a copy, we can get back"
The prediction is so natural that hardly anyone says it aloud. Google's chapter on data integrity turns it inside out: what matters is the restore, and the copy is only a means. If you discover that the way back is broken **before** you need it, you can still act; hence the advice to test continuously and automatically, because a test that depends on a big event becomes a chore done badly [@blum2016].

The same chapter lists what the test must confirm. Is the copy complete, or empty? Are there enough machines? Is the total time acceptable? Can you follow its progress? Does the way back depend on something you do not control [@blum2016]? Noemi's step 4 is the last question. The key was with someone who no longer worked there.

## "The script is written, so it is right"
Lookout's script had nine steps, and two did not work. Is that a lot or a little? The next part brings the calculation. The result goes against intuition: even a script with few defects almost never comes out clean the first time.

## "We have had an incident like that, we learnt"
Jonathan Sillito and Matt Pope read 13 public incident reports and talked to seven people who work with them. Of the 50 lessons listed in the reports, 29 had at least one action attached [@sillito2024, p. 4]. Those interviewed said that planned actions compete with what had already been agreed and lose strength over time. Writing the lesson down does not mean that the organisation has learnt it [@sillito2024, p. 5]. These are preliminary results, described as such by the authors.

For a newcomer, this is a treasure map. Take the last three reports for your system and ask of each action: was it done? Those that were not, and still make sense, are candidates for a first delivery. They have already been discussed, have a former owner and a reason nobody disputes.

## "First I will understand everything"
The opposite is a mistake too. Noemi could have spent ninety days reading code and writing documents. Google's chapter on preparing people for on-call criticises both extremes. On one side, throwing the person at the calls and hoping they learn. On the other, training only with scripts and checklists. The recommendation mixes reading old reports, exercises with a simulated failure, shadowing on-call and a small, real project [@widdowson2016]. It is advice from one company, and the chapter itself says that no format suits everybody.

Rehearsing the way back brings almost all of this together in one day.

# rodar
## Days 1 to 17: three questions for five people
Noemi made her list of whom to hear by thinking of who suffers, and not of the organisation chart.

| Person | Why this one | What they said |
|---|---|---|
| Elói, on-call | Is alone with the system at night | "If the database is lost, I do not know the way back" |
| Celeste, Emergency Centre | Answers the callers | Does not know whether reports already closed survive an outage |
| Adão, street crew | Lives with the result | One day the tablet came back empty, and he went home not knowing |
| Mirtes, security | Sees what the team does not | Old keys that nobody claims |
| Rufino, finance | Pays | "You keep a lot of things. Why?" |

There were three questions, the same for everyone: what frightens you most in this system, what has been tried and what must not change. The third brought the least expected answer. Adão asked them never to remove the tablet's sound, which Noemi's team thought irritating. In a helmet, in the rain, the sound is what tells him.

Notice that nobody mentioned the part that chooses crews, which Tobias wants to rewrite. That does not prove it is good. It shows that the discomfort lives with those who program, and not with those who run the service. It is information for day 90.

## Three nights beside Elói
Noemi shared on-call with him for three nights of the first month. The rule was that he acted and she took notes. Google's chapter suggests something similar for those about to join a rota: receiving a copy of the calls and comparing notes with whoever is answering [@widdowson2016].

What she saw was in no document. Elói does not look at the dashboard first: he rings the Emergency Centre, because the voice of whoever answers tells him sooner whether it is serious. He has a sheet stuck on a cupboard with four phone numbers, two of them out of date. He restarts one service every Friday night, to be on the safe side, since a fault in 2023 that has long been corrected.

Each of these asks for a different answer. The first is wisdom, and it went into the night script. The second is a five-minute repair. The third is an orphaned habit, and Noemi asked before suggesting he stop: "what do you fear will happen if you don't restart it?". They stopped for three Fridays, watching. Nothing happened.

## Day 18: a rehearsal has rules
Before starting, Noemi wrote four lines and asked Mirtes to approve them.

- **Where.** On a separate machine, with no link to the tablets. The worst rehearsal possible is one that sends real crews to yesterday's addresses.
- **With which data.** The copy has customers' addresses and phone numbers. It stays on that machine, only three people have access, and it is wiped at the end of the day.
- **Who watches the clock.** Tobias writes down the time of each step and does not help.
- **When to stop.** At 5 pm, finished or not. A rehearsal that runs into the night is no longer a rehearsal.

At every stumble, the same question: in the small hours, who would solve this? At step 4 the answer was "nobody". That "nobody" was the find of the day, and it was worth more than the four hours and ten minutes.

## How many rehearsals until one comes out clean?
The script has nine steps. Suppose each hides a defect with a chance of one in five, because of a password, an old name, a version. That is this lesson's guess. Suppose too that each rehearsal stops at the first defect, which is repaired before the next. How many rehearsals until one reaches the end with no stumble?

If there are $k$ steps with a defect, there are $k$ interrupted rehearsals and one more that is clean. The number of defects follows the sum of the loaded coins, the binomial.

```python rodar
from math import comb

steps, chance = 9, 0.2


def with_defects(k):
    return comb(steps, k) * chance**k * (1 - chance) ** (steps - k)


print(f"clean first time: {with_defects(0):.0%}")
total = 0
for k in range(4):
    total += with_defects(k)
    print(f"clean by rehearsal {k + 1}: {total:.0%}")
print(f"on average: {1 + steps * chance:.1f} rehearsals")
```

First time, 13%. Within three rehearsals, 74%. On average, almost three. A script nobody has tried has, in this model, about seven chances in eight of failing at the hour it is used.

```svg alt="Bars: 13 per cent finish on the first rehearsal, 30 on the second, 30 on the third, 18 on the fourth, 7 on the fifth and 2 on the sixth or later" legenda="Each bar is the chance that the first rehearsal with no stumble is the one with that number, with nine steps and a hidden defect in one of every five, on average. Green: right first time. Notice how small it is."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">how many rehearsals until a clean one</text><rect x="26" y="137.04" width="46" height="58.96000000000001" rx="4" fill="#34d399"/><text x="49" y="131.04" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">13%</text><text x="49" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">1</text><rect x="86" y="63.120000000000005" width="46" height="132.88" rx="4" fill="#facc15"/><text x="109" y="57.120000000000005" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">30%</text><text x="109" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">2</text><rect x="146" y="63.120000000000005" width="46" height="132.88" rx="4" fill="#facc15"/><text x="169" y="57.120000000000005" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">30%</text><text x="169" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">3</text><rect x="206" y="118.55999999999999" width="46" height="77.44000000000001" rx="4" fill="#fb8b8b"/><text x="229" y="112.55999999999999" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">18%</text><text x="229" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">4</text><rect x="266" y="166.96" width="46" height="29.04" rx="4" fill="#fb8b8b"/><text x="289" y="160.96" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">7%</text><text x="289" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">5</text><rect x="326" y="187.2" width="46" height="8.8" rx="4" fill="#fb8b8b"/><text x="349" y="181.2" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2%</text><text x="349" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">6+</text><path d="M16 196H384" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">number of rehearsals</text></svg>
```

Two warnings about the model. On day 18, Noemi did not stop at the first defect: she repaired it and carried on, because the idea was to find them all. Whoever does that spends more hours on the first day and needs fewer rehearsals. And the defects come back. The script is right today; six months from now, somebody will have changed a name. That is why the rehearsal goes in the diary, instead of being filed as solved.

## How much is lost depends on the copy's clock
The second result of day 18 was the age of the data. If the copy is made every $h$ hours and the outage can come at any moment, the loss runs from zero to $h$, and the average is $h/2$. With 40 reports a day, the sum looks like this:

| Interval of the copy | Worst case | Reports lost in the worst case | On average |
|---|---|---|---|
| 24 hours | 24 h | 40 | 20 |
| 6 hours | 6 h | 10 | 5 |
| 30 minutes | 30 min | fewer than 1 | fewer than half |

Losing a report of a smell of gas is different from losing a booking. The person who decides how much the company can lose is Celeste, with the table in her hand, and she signed the third row. Noemi brought the price too: the frequent copy costs 900 a month more. Celeste's words were "why did nobody ask me this before?".

## Days 31 to 60: the first delivery was chosen by four tests
Three repairs were competing for the place: the frequent copy, a new dashboard for the Emergency Centre and a change of alarm tool. Noemi used four questions.

1. Did someone who runs the system ask for it?
2. Can it be undone in a day?
3. Does it fit in four weeks, with some slack?
4. If it works, does the next change become safer?

The copy passed all four. The dashboard failed the last. The alarm tool failed the second. Keep the fourth question: it is the one that puts equally good things in a queue.

The other half of the delivery was people. Lívia, who came from the meter-reading team, agreed to join the night rota. She shadowed Elói for two weeks, answered with him as backup for two more and redid the script for the way back with her own hands. She asked the question nobody had asked: "and if Elói is on a plane?".

## Days 61 to 90: measuring what changed
On day 60, the third restore took 50 minutes, with Tobias at the keyboard. On day 90, Noemi fills in the same table as in the first month.

| Question | Day 1 | Day 90 |
|---|---|---|
| How long does Lookout take to come back? | Nobody knows | 50 minutes, measured on day 60 |
| How much is lost in the worst case? | Nobody knows | 30 minutes of reports |
| How many people know the way back? | None | Four |
| How many cover the night? | One | Three |
| Is the 1-minute target met? | Nobody measures | Measured for 80 days, one late in about 3,200 reports |

The last row deserves care. One late in 3,200 is within the target of 1 in 1,000, and it is still too little observation to promise the year. The size of that "still" is in [aula:chegarsenior].

## Day 90: the meeting at which the rewrite lost and the idea won
Solange, Tobias, Noemi and Rufino, from finance, around the day 90 table. Tobias presents his proposal. It now has eleven rare cases, a plan for replacing things in four pieces and a sentence at the top: "what we gain: choosing the right crew in the 5 of every 100 reports where today we choose badly".

Rufino asks what it costs. Seven weeks of two people. Solange asks what happens if they stop halfway. Tobias replies: "the new piece stays, the others carry on in the old one, and we could live like that for a year".

The decision was to do the first piece and stop to look. Tobias wanted all four. So did Noemi, and she said so at the table. What she did not do was defend the proposal as if it were hers. The person who answered the questions was the one who had spent the day with Adão.

Compare it with day 31. The idea was the same, and the possible answer was yes or no. Two months later, there was a "one quarter, and then we shall see". What opened that option was the net: with a return in 50 minutes, the company could afford to try.

# linhas
## The plan, filled in
This is the plan Noemi handed to Solange on day 5 and corrected twice.

| | Days 1 to 30 | Days 31 to 60 | Days 61 to 90 |
|---|---|---|---|
| **Question of the period** | Does the system come back? | Which risk can be reduced now? | What comes next, and in what order? |
| **People** | Elói, Celeste, Adão, Mirtes, Rufino | Lívia (rota), Celeste (how much can be lost) | Solange, Tobias, the area that pays |
| **What I do** | Three nights shadowing on-call; two rehearsals of the way back; measure of the reports switched on | Copy every 30 minutes; third person on the rota; third rehearsal | Standby queue, begun a little earlier; list of what is missing |
| **What gets finished** | A script for the way back that someone else followed | The new copy, and Lívia answering | A written proposal, with price and order |
| **I go on only if** | Someone who did not write the script managed to use it | The new copy has been restored once | Solange and I write down the same three priorities |
| **I do not touch** | Choice of crews, database version, tablet sound | Choice of crews, alarm tool | Whatever is not in the proposal |

The fifth row is the one that makes the plan work. A date says when to stop trying. A test says when to go on. The copy every 30 minutes was "done" on day 47 and counted only on day 60, when someone restored one of them.

## The conversation of day 5: finding out what "going well" means
Noemi took the plan to Solange with a question she almost left out: "on day 90, what would make you say it had worked?".

Solange thought and said: "that I never heard about Lookout". It was a sincere answer and a dangerous one. A quarter of rehearsals, measures and questions was going to make Lookout appear a good deal, and partly with bad news.

"Then I need to warn you", Noemi replied. "In the first month you will hear more, and it will sound worse than before. The system will not have got worse. We are the ones who will have begun to look." The two of them agreed three things. Solange would know the result of each rehearsal the same day, from Noemi, before anyone else. The term used with the board would be "known risk", with a deadline beside it. And, on day 31, they would read the plan again together.

The agreement paid for itself on day 18. At 2 pm, Solange received the two bad figures. At 4 pm, her director asked in the corridor whether it was true that "Lookout does not come back". Solange already had the answer: "it came back in four hours today. The target is two. The next rehearsal is on day 26".

## The script for the way back, as it stood after the third rehearsal
The nine steps, for you to adapt. Those that changed since the first day are marked.

1. **Tell the Emergency Centre** that Lookout is down and that reports will go by phone. *Added after the first rehearsal; before that, the script began with the database.*
2. Choose the copy: the latest one from before the fault. Write down its time.
3. Create the empty database, with the name written here.
4. Open the copy with the key from the vault. *Before: "ask Júlio for the key".* Two people have access.
5. Check the previous day's total of reports against the figure on the dashboard.
6. Start Lookout pointing at the new database, still without the tablets.
7. Send a test report to the spare tablet. *Before: a server that no longer exists.*
8. Switch the tablets on, one district at a time.
9. **Read the time of the copy to the Centre.** Whatever came in after it is on the paper sheet and has to be typed in.

Steps 1 and 9 speak to people. They did not exist, because the script was written by those who think about the database. The person who asked for them was Celeste, who watched the second rehearsal and asked a single question: "and us, when do we find out?".

## The list of what not to touch needs a reason and a date
"Not yet" with no explanation sounds like "never". Noemi's list had three columns.

| I do not touch | Why | I come back to it on |
|---|---|---|
| Choice of crews | It has cases only Adão knows, and I do not know how to undo a change there | Day 90, with Tobias's proposal |
| Database version | I need two rehearsals of the way back first | Day 75 |
| Tablet sound | Adão explained | I do not come back, unless he asks |

The third row is different from the others. It is a decision, and not a postponement. Mixing the two leaves a team waiting for ever for something that has been settled.

## The readiness list, for copying
Google holds a review before a reliability team agrees to look after a service. People look at the design, the recent incidents and the pending actions, agree improvements in order of importance and only then take over. Training those who will look after it is part of the process [@cruz2016]. Noemi did not have the luxury of accepting or refusing. She can still do the review after being handed the key. Ten questions, written for this lesson:

1. Who suffers when it stops, and how soon?
2. What is the target, and what was the latest measure?
3. When was the last restore that someone saw succeed? Who did it?
4. How is the latest change undone?
5. What does the system depend on, and what happens when each dependency vanishes?
6. Who has full access?
7. Which alarms rang in the past month, and how many called for action?
8. Which actions from the last three reports are still open?
9. How much does it cost a month, and what weighs most?
10. Who answers if the person on the rota is unable to?

Mark each with one of three answers: I know and can show where, I think I know, I do not know. The "I think I know" ones are dangerous. Lookout's item 3 had been an "I think so" for three years.

An American standard on continuity uses the same ladder of rigour. For low-impact systems, a conversation around the table will do. From moderate impact upwards, it asks for a practical exercise that includes recovering from the copy [@nist80034, p. 30]. It is an obligation for that government's agencies. For a gas company in an invented town, it is a good argument in the budget meeting.

## Tobias, his idea and what to do with a two-month wait
On day 31, Tobias showed his proposal for a rewrite. It was good. Noemi said not now, and he replied: "then why was I asked for ideas?".

There is a real cost in that postponement, and it falls on the most enthusiastic person in the team. Three answers were reasonable.

- **Let Tobias begin in parallel.** It keeps the energy. It splits the team's attention at the very time the net has holes.
- **Say no and move on.** Quick. Tobias learns not to bring ideas, and the lesson reaches the others.
- **Give the idea a date, a test and an owner.** More work for Noemi. The proposal may still be turned down on day 90, with more expectation around it.

Noemi went for the third. She asked Tobias for two things by day 90: to spend a day with Adão, noting odd cases in the choice of crews, and to write how he would undo the rewrite halfway through. On the day with Adão he found eleven cases. Four would have broken the new design. He came back quiet and, the following week, with a better design.

The delay made the idea better, but that was not why Noemi had delayed it, and she told him so. Pretending it had all been a teaching plan would swap an honest disappointment for a friendly manipulation.

# quebre
## The rehearsal failed, and someone heard "it is your fault"
When step 4 stopped, Elói went silent. Then he said the sentence about the three years. Noemi heard a relieved colleague. Only the next day did she learn, from Lívia, that he had gone home thinking the rehearsal was an audit of him.

A rehearsal of the way back exposes what was left undone, and everything left undone has a past with people in it. Out of courtesy, the name is not spoken. Everyone knows which it is.

Noemi changed three things for the next rehearsal:

- **Before**, she told the team what she expected: "it will fail somewhere. If it does not, I will suspect the rehearsal".
- **During**, Elói had the part of the one who knows the night, and not of the one being tested. The person at the keyboard was Tobias.
- **After**, the first line of the note was what **she** and the company had failed to do: "the promise to be back in two hours was written three years ago, and nobody was given time to test it".

The third is true, and that is indispensable. Had Elói been given the task and left it aside, the conversation would be another one, in private, about what got in his way. Generosity does not ask you to lie about the facts.

## The rewrite calls because the old system has already shown its faults
The system in use displays every wrinkle. The new one, on paper, has not yet had a rainy day. Comparing the two is comparing a track record with a promise.

Whoever wrote Lookout feels this twice over. Noemi remembers every shortcut she took three years ago and wants to erase them. She is the person best able to rewrite it and, in the first quarter, the one least suited to decide whether it is worth it.

We did not find in this search a study that compared, across many projects, rewriting with repairing little by little. What this lesson offers is a set of questions for the day 90 proposal. What does the new design do that the old one is unable to? Which rare cases did the old one learn to handle, and where are they written? Can it be replaced one piece at a time, with the old one alongside? What happens if the money runs out halfway? The way of replacing by parts has its own lesson in [aula:strangler].

::: debate Listen first, or repair straight away?
**Listen first.** Whoever repairs in the first week repairs what bothers her. The tablet's sound would have gone.

**Repair straight away.** Whoever spends a month only asking uses up the goodwill of those who answer. And there are faults nobody needs to explain: the two dead numbers on Elói's cupboard.

The rule Noemi used sorts by reversal and by owner. If it can be undone in five minutes and the person affected is next to you, repair it now. If it changes the way someone works, ask first. If it cannot be undone, wait for the rehearsal of the way back. Most quarrels about "taking it slowly" vanish once people say which of the three kinds they mean.
:::

## A rehearsal can turn into theatre
After three successful returns a new temptation appears: always rehearsing the same thing, on the same day, with the same person, on the machine that is already prepared. The report turns green, and the company learns to do **that** rehearsal.

Signs that the rehearsal has become a ceremony:

| Sign | A question that makes it useful again |
|---|---|
| Nobody has learnt anything for two rounds | What would be hard if it were the small hours? |
| Always the same person at the keyboard | Who has never done it? |
| The rehearsal machine is left on, waiting | How long would it take from scratch? |
| The account has only the total time | At which step did they hesitate? |
| The date is known a month ahead | And if it were on Tuesday, unannounced, in working hours? |

The last one needs agreement with the Emergency Centre and with those on the street. Surprise without prior agreement is a way of harming people in the name of their safety.

## How to tell, halfway through, that it is going badly
A ninety-day plan usually dies around day 40, of natural causes: incidents, requests, holidays. Some signs appear earlier.

- **You have not yet heard anything that went against you.** Either the system is excellent, or people are being polite.
- **The rehearsal has been moved twice.** It will never be urgent. Without a firm date, it does not happen.
- **The list of what not to touch is growing.** You have stopped deciding.
- **Only you can explain the plan.** Ask Elói to tell it in his own words.
- **Solange asks about something that is not in the plan.** You have two plans.

Faced with the first sign, look for someone who loses by what you propose. Faced with the last, stop and go back to the conversation of day 5. The worst use of the ninety days is to finish them neatly, in the wrong direction.

## What not to carry over from this lesson
Lookout is an emergency system, with forty reports a day, in a company that had never rehearsed anything. Three changes in the situation change the plan.

If the system is **small and rebuilt in an afternoon**, the rehearsal of the way back is the installation itself, and the ninety days can begin with measuring its use. If there is already an **automatic rehearsal every night**, check the latest results in an hour and go on to cost or access. If you have come to a team **in which everybody is exhausted**, the first repair is the rota. Nobody listens to a plan at three in the morning.

And there are companies where ninety days with nothing new to show will cost you the post. That may be unfair and still be true. Find out in the first week, by asking your manager what they need to show, and to whom.

# agora
## Exercises
::: exercicio Three answers for ten questions
Apply the readiness list to a system you know, at work or at home (the family photographs count). Mark each item: I know and can show where, I think I know, I do not know. Choose **one** "I think I know" and check it this week.
:::

::: solucao
The useful answer is the one from checking. Write down what you expected, what you found and how long it took. For the photographs: does the copy exist, in another house, and does it open on another device? Many people discover that the copy was from the old phone. If everything was confirmed, choose the item at which you hesitated most while marking and repeat. Ten "I know and can show" in five minutes call for suspicion.
:::

::: exercicio A shorter script or a more reliable step?
Go back to the model of the rehearsals. The script has nine steps, each with a 1 in 5 chance of hiding a defect. Compare two improvements: (a) merging steps and ending up with six, with the same chance; (b) keeping nine and bringing the chance down to 1 in 10. Which raises the chance of a clean first run more? What would each ask of you in practice?
:::

::: solucao
Today: $0.8^9 \approx 13\%$. Option (a): $0.8^6 \approx 26\%$. Option (b): $0.9^9 \approx 39\%$. The second helps more.

In practice, (a) asks for automation: three steps done by hand become one command. The chance of a defect in the automated step is not the same, and may be higher at first; the model ignores that. Option (b) asks for rehearsal, because it is in rehearsing that defects come out. The two complete each other: rehearse to find what to automate. If you answered (a) because "fewer steps are better", the sum shows under what condition that stops being true.
:::

::: exercicio The note after the rehearsal
Write the note Noemi sends to the team and to Solange after day 18, in up to eight lines. Elói will read it. Solange will forward it to the board.
:::

::: solucao
From 0 to 5, one point per item: (1) it brings the two figures and the two promises, with no adjective; (2) it says what failed in the script, and not who; (3) it says what has been repaired and what has not; (4) it gives the date of the next rehearsal and who will be at the keyboard; (5) it makes clear to the board that the risk **already existed** and is now known.

One version: "Today we rehearsed Lookout's way back for the first time, on a separate machine. The promise is to be back in 2 hours, losing up to 1 hour of reports. It took us 4h10, and the copy was 7 hours old. Two steps of the script were out of date; both were repaired today. The interval of the copy was not: proposal by day 30. This risk has existed since the promise was written, three years ago, with no time set aside to test it. Elói and Mirtes solved both stumbles. Next rehearsal on day 26, with Tobias at the keyboard".
:::

::: exercicio Qualifying case: two months and a public exam
Caio has taken on, as a senior, the system that registers candidates for public exams at a fictional foundation. A large exam opens on day 45. On day 10 he discovers that the copy has never been restored; that the system went down at the last two openings because of too many people; that his manager wants a new screen "before the exam"; and that the only person who knows the payment part goes on holiday on day 40. Write a plan up to day 45: what he does, what he does not do and which conversation comes first.
:::

::: solucao
**What a good answer notices (up to 2 points).** Day 45 rules, and not day 90. The outages from too many people are the likeliest risk, and the way back from the copy is the gravest. The holiday turns the payment part into a risk with a date on it.

**The order (up to 1 point).** One that can be defended: a conversation with his manager this week; a rehearsal of the way back by day 17; two weeks on the load, with a test on day 30; the handover of the payment part **before** day 35, with someone else doing it and the one who knows watching; no change after day 40.

**The conversation and the refusal (up to 1 point).** The screen does not come out before the exam. The argument is the two outages, with the number of people affected, and the offer is a date afterwards. Asking someone to put off a holiday is the weak way out: it solves day 45 and repeats the problem.

**What would change the plan (up to 1 point).** Finding out that the foundation accepts extending the registration period if there is an outage. That greatly reduces the cost of going down and may free time for something else. Hardly anyone asks.
:::

## A small study, for a curious team
**Question.** Do scripts rehearsed by people who did not write them improve more than scripts reviewed by reading? **Method.** In a company with several systems, draw lots so that half of the scripts are rehearsed and half are read closely by a colleague. **Data.** Defects found, and the time of a restore done three months later by a third person. **Threats.** Few systems; a rehearsal costs more hours, so compare findings per hour as well; and a reader may ask to try a step, which mixes the groups.

# lembrar
## What is firm and what is a bet
**Firmer.** A copy nobody restores may be broken without anyone knowing. There are detailed public cases, and the recommendation to test appears in a standard and in a company's manual.

**Reasonable.** That changes of people raise the system's risk. The studies cited show association in a few projects.

**This lesson's bet.** The order listen, rehearse, repair, propose. The four tests for the first delivery. The 1 in 5 chance per step, which helps you think and was not measured.

**How far we read.** Of the eight works in this lesson, two were read only as abstracts: Mockus and Rigby.

## One step up
**A specialist or tech lead** would look at the lost key and think of the other systems. If one of them had one, how many do? Instead of rehearsing them all, she would agree with the team a standard that asks the question by itself every month. Her result shows when a system she has never touched comes back without anyone ringing her. The ninety days of that step are in [aula:diasespecialista].

**Those who run the company** signed, three years ago, a promise of two hours. They did not set aside a day to test it, nor did they ask afterwards. The promise went round in reports as if it were a fact. The question directors can ask of every system fits in one line, and the answer accepts no adjective: "when did someone last see this one come back, and how long did it take?". It is worth asking in a tone that leaves room to hear "never". The first person to answer with the truth will be watched by all the others.

## The blank plan, for Monday
| | Days 1 to 30 | Days 31 to 60 | Days 61 to 90 |
|---|---|---|---|
| Question of the period | | | |
| People to hear | | | |
| What I do | | | |
| What gets finished, and who checks it | | | |
| I go on only if | | | |
| I do not touch, why, until when | | | |

Start with the last row. Then put in your diary, today, the date of the first rehearsal of the way back. It is the only thing in the plan that will never look urgent.
