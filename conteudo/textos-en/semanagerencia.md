# ideia
## The week is invented, and the questions it answers are not
Nazaré Quirino is in her fifth month as manager of the editorial tools team at Pitombeira, the fictional publisher from [aula:chegargerencia]. There are seven people, one vacancy and a science book printed with the wrong caption under a figure. This lesson opens her diary, Monday to Friday, with the hours, the conversations and what slipped.

No week is typical. Yours will have other proportions, and so will hers next time. What you can take from here is four questions that work for any manager's diary:

1. What kind of work did the time go to?
2. What was finished because of it, and who will see it?
3. What took hours and will not show to anyone?
4. What was left out, and who noticed?

::: definicao Three loads in one diary
Researchers who study work separate three things that the word "load" blurs together.

- **Prescribed:** what is expected of you, on paper and by custom.
- **Real:** what you actually did, with the day's detours.
- **Perceived:** how heavy it felt, and why.

Boucher and colleagues used this division with 61 managers in a health service in Quebec [@boucher2024]. A diary shows the first. The fourth question on the list tries to reach the other two.
:::

The distinction settles a common quarrel. "She has few meetings" speaks of the prescribed load. "She didn't stop for a minute" speaks of the real one. "She came out of a twenty-minute conversation exhausted" speaks of the perceived one. All three can be true on the same day.

## What has changed since she wrote code
In her old job, Nazaré's week had a main line and interruptions. Now the interruptions are part of the main line. New managers tend to take a while to accept that, and spend months waiting for "the week when I'll be able to work".

The doctors who became managers, in Selma Loch's research, tell of the same surprise. The routine was one small problem after another, and no time was left for their own priorities [@loch2009, p. 270]. Of everything they tried to introduce, continuous planning was what succeeded least and frustrated them most [@loch2009, p. 272].

## What this lesson leaves to its neighbours
Preparing and holding the one-to-one is in [aula:umaum] and [aula:roteiro11]. Meetings that decide are in [aula:reuniao]. The cost of switching tasks and the protection of focus are in [aula:multitarefa] and [aula:tempofoco]. How much unblocking a team is worth, in hours, is the sum in [aula:gestor]. And working hours, with Brazilian law and the limits of posts of trust, are in [aula:sustentavel]. Here we look at the whole week at once.

# imagine
## What the caretaker knows and the residents' committee does not
The caretaker works as an image because the job is made of small things that prevent large ones. Anyone walking past the front desk sees a person sitting down. There is no record of what did not happen.

It is also right about the rhythm. Nobody makes an appointment for the wrong parcel, the leak and the visitor who forgot the resident's name. A caretaker who complained about each interruption would be complaining about the job.

It misleads in three ways.

**The caretaker does not choose the order of the queue.** A manager does, and the choice is a large part of what she is worth. Dealing with things in order of arrival is a decision too, taken by whoever shouted first.

**The caretaker's shift ends.** Someone else takes over and reads the log book. Few managers have anyone to take over, and almost none has the book.

**The caretaker does not assess the residents.** Nazaré's conversations carry marks, pay and permanence. A question asked in the corridor weighs differently when the person asking signs your assessment.

# preveja
## Five guesses about your own diary
### "I spend my week in meetings"
Before looking, Nazaré bet on 60%. The count came to 21% in group meetings and 19% in conversations with one person. The guess adds the two together, and then lends the tiredness of the hard conversations to the hours of the gentle ones.

In a Swedish study, ten first- and second-line health managers were observed for three and a half or four days each. Nearly half of their time went to meetings. Less than 1% was spent alone with their own boss. And the difference between one person and another was large [@arman2009]. That last sentence is the most useful: the average does not describe you.

### "If I get organised, the interruptions will stop"
Gonzalez and Mark observed analysts, programmers and managers. In all three roles, people spent about three minutes on a task before switching, and some twelve minutes on one subject before moving to another. Each dealt with ten subjects on average [@gonzalez2004]. Management did not invent fragmentation.

Getting organised helps to protect a few blocks. It does not turn the job into a different one. When half the interruptions come from the same place, the remedy lies in the place, and not in the diary.

### "This Tuesday was normal"
Many studies ask people to describe the most typical day of their week. It is a serious method, which takes care to lead memory through the day in order. In the research by Teodorovicz and colleagues, 973 managers in the United States filled in a diary like that, and the authors warn that recollection can fail [@teodorovicz2021, p. 15-19].

The problem grows when you judge your own week by a single day. The section "Watch it unfold" shows that, in Nazaré's diary, the share of unplanned work runs from 10% to 24% depending on the day chosen.

### "I'd get more done at home"
For some things, yes. When work went home in 2020, the day of the managers in that research stretched by about an hour between the first activity and the last. Activities grew in number and shrank in length [@teodorovicz2021, p. 21-23]. These are two different samples of people, before and during a pandemic. They do not allow the conclusion that home causes this in ordinary times.

### "People who work well needn't say what they did"
They need to, if the work leaves no mark. Go back to the third question at the start. An expensive part of Nazaré's week will exist for other people only if somebody names it, and what has no name is the first thing to be cut when staff are short.

# rodar
## The 37 hours, sorted
Every evening Nazaré wrote down what she had done in blocks of fifteen minutes, with one word from a set of five: one to one, meeting, unplanned, hiring, alone. Lunch and breaks were left out. The numbers are invented.

```python rodar
week = {
    "Monday": [90, 90, 75, 75, 150],
    "Tuesday": [90, 90, 45, 150, 75],
    "Wednesday": [90, 105, 105, 0, 135],
    "Thursday": [75, 60, 90, 90, 120],
    "Friday": [75, 120, 45, 30, 150],
}
kinds = ["one to one", "meeting", "unplanned", "hiring", "alone"]
total = sum(map(sum, week.values()))
print(f"total: {total / 60:.0f} h")
for i, kind in enumerate(kinds):
    part = sum(day[i] for day in week.values())
    by_day = [100 * day[i] / sum(day) for day in week.values()]
    print(
        f"{kind:15} {part / 60:5.2f} h {100 * part / total:3.0f}%"
        f"  by day: {min(by_day):.0f}% to {max(by_day):.0f}%"
    )
```

Read the last column before the first. If she picked Tuesday as a typical day, she would say she spends a third of her time hiring. If she picked Wednesday, she would say she hires nobody. One day is a sample of size one.

::: limite What the table cannot see
It measures hours, and an hour does not measure importance. The conversation with Jandira took 45 minutes and changed the quarter. Clearing messages took more than four hours in the week, and nobody would miss half of it. The sorting also belongs to the person writing: a conversation about something unplanned could fall under two words. What matters is using the same rule every week.
:::

```svg alt="Five bars, one for each day, split into five kinds of time. Tuesday has the largest share of hiring; Wednesday has none and has the largest share of unplanned work" legenda="Each bar is a day, and the number inside gives the kind of time. Look for kind 4, hiring: it takes a third of Tuesday and vanishes on Wednesday. An invented week."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="44" y="35" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Mon</text><rect x="52.0" y="16" width="54.8" height="27" rx="3" fill="#6aaeff"/><text x="80.1" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="108.2" y="16" width="54.8" height="27" rx="3" fill="#c084fc"/><text x="136.4" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="164.5" y="16" width="45.4" height="27" rx="3" fill="#fb8b8b"/><text x="187.9" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="211.4" y="16" width="45.4" height="27" rx="3" fill="#facc15"/><text x="234.8" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><rect x="258.2" y="16" width="92.2" height="27" rx="3" fill="#34d399"/><text x="305.1" y="35" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="358.0" y="35" font-size="14" fill="#a9b7c6">8 h</text><text x="44" y="73" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Tue</text><rect x="52.0" y="54" width="54.8" height="27" rx="3" fill="#6aaeff"/><text x="80.1" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="108.2" y="54" width="54.8" height="27" rx="3" fill="#c084fc"/><text x="136.4" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="164.5" y="54" width="26.6" height="27" rx="3" fill="#fb8b8b"/><text x="178.6" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="192.6" y="54" width="92.2" height="27" rx="3" fill="#facc15"/><text x="239.5" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><rect x="286.4" y="54" width="45.4" height="27" rx="3" fill="#34d399"/><text x="309.8" y="73" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="339.2" y="73" font-size="14" fill="#a9b7c6">7.5 h</text><text x="44" y="111" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Wed</text><rect x="52.0" y="92" width="54.8" height="27" rx="3" fill="#6aaeff"/><text x="80.1" y="111" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="108.2" y="92" width="64.1" height="27" rx="3" fill="#c084fc"/><text x="141.1" y="111" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="173.9" y="92" width="64.1" height="27" rx="3" fill="#fb8b8b"/><text x="206.7" y="111" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="239.5" y="92" width="82.9" height="27" rx="3" fill="#34d399"/><text x="281.7" y="111" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="329.9" y="111" font-size="14" fill="#a9b7c6">7.25 h</text><text x="44" y="149" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Thu</text><rect x="52.0" y="130" width="45.4" height="27" rx="3" fill="#6aaeff"/><text x="75.4" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="98.9" y="130" width="36.0" height="27" rx="3" fill="#c084fc"/><text x="117.6" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="136.4" y="130" width="54.8" height="27" rx="3" fill="#fb8b8b"/><text x="164.5" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="192.6" y="130" width="54.8" height="27" rx="3" fill="#facc15"/><text x="220.8" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><rect x="248.9" y="130" width="73.5" height="27" rx="3" fill="#34d399"/><text x="286.4" y="149" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="329.9" y="149" font-size="14" fill="#a9b7c6">7.25 h</text><text x="44" y="187" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Fri</text><rect x="52.0" y="168" width="45.4" height="27" rx="3" fill="#6aaeff"/><text x="75.4" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><rect x="98.9" y="168" width="73.5" height="27" rx="3" fill="#c084fc"/><text x="136.4" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><rect x="173.9" y="168" width="26.6" height="27" rx="3" fill="#fb8b8b"/><text x="187.9" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><rect x="202.0" y="168" width="17.2" height="27" rx="3" fill="#facc15"/><text x="211.4" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><rect x="220.8" y="168" width="92.2" height="27" rx="3" fill="#34d399"/><text x="267.6" y="187" font-size="15" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="320.5" y="187" font-size="14" fill="#a9b7c6">7 h</text><rect x="20" y="212" width="18" height="18" rx="3" fill="#6aaeff"/><text x="29" y="226" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">1</text><text x="44" y="226" font-size="15" fill="#e6edf3">one to one</text><rect x="150" y="212" width="18" height="18" rx="3" fill="#c084fc"/><text x="159" y="226" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">2</text><text x="174" y="226" font-size="15" fill="#e6edf3">meeting</text><rect x="280" y="212" width="18" height="18" rx="3" fill="#fb8b8b"/><text x="289" y="226" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">3</text><text x="304" y="226" font-size="15" fill="#e6edf3">unplanned</text><rect x="20" y="242" width="18" height="18" rx="3" fill="#facc15"/><text x="29" y="256" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">4</text><text x="44" y="256" font-size="15" fill="#e6edf3">hiring</text><rect x="150" y="242" width="18" height="18" rx="3" fill="#34d399"/><text x="159" y="256" font-size="14" text-anchor="middle" fill="#0b1220" font-weight="700">5</text><text x="174" y="256" font-size="15" fill="#e6edf3">alone</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">length is time in the day</text></svg>
```

## What ninety minutes with the door closed are worth
There were 14 unplanned events in 37 hours, one every 2 hours and 40 minutes or so. Suppose they fall at random, with no favourite time, at a rate of $\lambda$ an hour. The chance that a block of $h$ hours passes without any is

$$ P(\text{clear block}) = e^{-\lambda h} $$

With $\lambda = 14/37 \approx 0.38$, a 45-minute block stays clear 75% of the time. A 90-minute one, 57%. A three-hour one, 32%. Doubling the block does not double the loss: it squares the chance, because $e^{-2\lambda h} = (e^{-\lambda h})^2$, and the square of a number below 1 is smaller than the number.

Two consequences for the diary. Booking three hours in a row and expecting silence is betting against your own week; two blocks of 90 minutes, on different days, give an 81% chance that at least one stays clear. And lowering the rate helps more than lengthening the block. If the six questions somebody else could have answered disappear, $\lambda$ falls to $8/37$, and the 90-minute block goes from 57% to 72%.

::: limite Chance is a simplification
Unplanned events do not fall at random. They gather near the printer's deadline and pull one another along. The sum is good for comparing arrangements, and not for predicting Tuesday. Nor is a closed door a wall: in the sum, something that could have waited counts the same as something that could not.
:::

## Monday to Friday, as it was
**Monday, 8 hours.** It begins with half an hour of messages and half an hour with the whole team. At 10.15, in the middle of the planned morning, the printer returns a file whose font will not open. Nazaré does not fix it; she finds out who can and tells those who are waiting. Before lunch, an hour with the five heads of editing to put fourteen requests in order. They leave with six in order and eight with a date for an answer. In the afternoon she writes the job advert in pieces, because Ciro stops at her door. From 4 to 5.30 pm, the budget, with the door closed.

**Tuesday, 7 and a half hours.** Two interviews with candidates, with the same questions and the same scale, and half an hour to compare marks given separately. A one-to-one with Tomás. The directors' meeting with the managers. At 4 pm, the conversation she has put off for two weeks: Jandira wanted her job and has been answering in monosyllables.

**Wednesday, 7 and a quarter hours.** Ninety minutes without meetings to write the plan for the quarter. Then she tells Evaristo, the commercial director, in person that a project of his is going to stop. She tells the team straight afterwards, before the corridor does. At 3.30 pm Tomás appears, white in the face: the caption of a figure in the science book is wrong, and the book has already been printed.

**Thursday, 7 and a quarter hours.** Rosaura, the director, hears about it at 8.40 am, from Nazaré herself. An hour with the editors to choose between an erratum and a reprint. The erratum wins, because the figure does not change what will be examined. The rest of the day is odds and ends, and the last hour goes on writing down what is known and what is not.

**Friday, 7 hours.** The team reviews the mistake without looking for a culprit, and finds that checking captions had never been anyone's job. The offer goes to the candidate. Half an hour of coffee with the print manager, with no agenda. The week's report, half a page, leaves at 4 pm. She spends the last hour looking at the following week.

## What was finished, and for whom
| result | who sees it | her hours | who really did it |
|---|---|---|---|
| six requests in order, eight with a date | heads of editing | 1 | the five heads, together |
| offer sent to a candidate | candidate, team, HR | 5 h 45 | the interviewers, two team members among them |
| project closed, with warning | Evaristo and the team | 1 h 30 | the decision was hers, with Rosaura |
| erratum decided within a day | schools, editors | 3 | Tomás, who told; the editors, who decided |
| caption check with an owner | nobody, for now | 1 | Mirela, who volunteered |

No row says "Nazaré produced". The fourth column is there so she does not forget, and so that Friday's report names those who did the work.

## What took hours and did not show
- **The conversation with Jandira.** Seventy-five minutes, with the preparation. The effect, if there is one, will be a person who does not resign in March. Nobody will know.
- **Telling Evaristo before the announcement.** Forty-five minutes so that he did not find out in public.
- **Coffee with the print manager.** It will pay off on the day she needs a favour at ten to six.
- **The six refusals written with a reason.** Three minutes each to keep them from becoming six grudges.

For decades the sociology of work has studied this kind of effort, noticed only when it is missing; [aula:capacidade] deals with it in teams. The manager's question is practical: which of these do you want to go on happening when you are not here? That one has to be told.

# linhas
## Compare with those who measured, and distrust the comparison
| study | who and how much | what was seen | what cannot be concluded |
|---|---|---|---|
| [@arman2009] | ten health managers, Sweden, 3.5 and 4 days each | many activities of under nine minutes; nearly half in meetings; 16% on administration; little that was openly strategic | that this is the right division |
| [@gonzalez2004] | analysts, programmers and managers | three minutes a task, twelve a subject, ten subjects | that managers are interrupted more than others |
| [@teodorovicz2021] | 973 managers, United States, a one-day diary | in 2020, a longer day, with more and shorter activities | that working at home always causes this |
| [@cruz2008] | 14 heads of degree courses at a private Brazilian university | 40% of the activities named are dealing with people; 31%, paperwork; 5%, the course itself | how many hours each one takes |

In three of the four, the work appears in pieces. The right-hand column blocks the next step, which many talks take: from "this is how it is" to "this is how it should be".

The fourth study needs explaining. Regina Cruz asked 14 people who ran degree courses what they did as a matter of routine. She counted 94 mentions, and not minutes [@cruz2008, p. 47]. The teaching plan, which is the reason the post exists, appeared in 5 of the 94. That does not prove they gave it little time. It shows that, when they spoke of routine, it did not come to mind.

Take the same test: ask yourself, without looking at the diary, for the list of what you did this week. Where on it does the reason your post exists appear?

## A school teaches you to look at the kind of hour
Pitombeira sells to schools, and it is in schools that a leader's time has been tied most closely to results. Two studies by the same group observed head teachers in a large American district.

In the first, with secondary heads, time spent organising the school went along with better results. Time spent on the daily business of teaching had little or no link with pupils' performance, and often a negative link with what teachers and families thought [@horng2010].

The second, with about a hundred heads observed over three school years, separated things more finely. Total hours connected with teaching did not predict progress. Three uses did: coaching teachers, assessing them and developing the school's programme. Quick visits to classrooms, which look like the portrait of a leader who is present, went along with *less* progress. The suggested explanation is that many visits were not part of any plan [@grissom2013].

Translate this to Nazaré's team with care. Going from desk to desk asking "all right?" fills an afternoon and feels like presence. Sitting for forty minutes with Otávio to go over how he decided a case is something else. Both are "time with the team". The studies show association, in one place; we read the abstracts. They serve as a warning about how to add up hours, and not as a recipe.

## Where interruptions come from
During the week, Nazaré put a letter beside each unplanned event. She counted 14.

| origin | times | what it calls for |
|---|---|---|
| a question someone else could answer | 6 | say in public who answers |
| a decision only she could give | 3 | give a criterion, so three become two |
| something broke | 3 | deal with it, then find the cause |
| someone needed to talk | 2 | deal with it, and say thank you |

The first row has an echo in Brazilian research. Two of the course heads who complained about their workplace said that anyone could walk in at any time. Most of the interruptions were requests for information that somebody else could have given [@cruz2008, p. 111].

The last row is of another kind. If she treated those two conversations like the other twelve, she would remove the source of bad news. Tomás turned up at her door on Wednesday only because, in some other week, someone else had, and was well received.

## Messages, the task with no owner
One of the managers interviewed in Quebec received between 50 and 75 emails a day. Among the ways out that group used were booking time alone, agreeing criteria for priority beforehand, cutting the channels through which they could be reached and answering in two lines. Several of these pushed work into the evening, and people could see the cost [@boucher2024].

Notice that three of them change the arrangement and the last changes the life of the person working. One question separates the two families: does this reduce the work, or change the hour at which it catches up with me?

At a large Brazilian steelmaker, Magnus Emmendoerfer's research recorded a sister case: meetings that ran over and stretched the manager's day, until arriving early or leaving late became customary [@emmendoerfer2004, p. 123]. No rule required it. Custom was enough.

## Whose court is the ball in?
Nazaré's to-do list had 34 items, all looking alike. In the author's practice, the first tidying is not by deadline or by importance. It is a question: **who has to make the next move?** Each item is with one person only. What is waiting for you goes on one side; what you are waiting for from somebody goes on the other.

```svg alt="Two columns. Waits for you: Rosaura, priority; Bruna, a time; HR, the job grade. You wait for: the printer, the date; Evaristo, a reply; Ciro, acceptance. A ball passes between the two" legenda="Each item sits on one side only. The ball changes hands when somebody writes, not when somebody thinks about it."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="182" height="232" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(24 24) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="56" y="42" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">waits for you</text><rect x="22" y="62" width="162" height="44" rx="9" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="32" y="89" font-size="15" fill="#e6edf3" text-anchor="start">Rosaura: priority</text><rect x="22" y="120" width="162" height="44" rx="9" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="32" y="147" font-size="15" fill="#e6edf3" text-anchor="start">Bruna: a time</text><rect x="22" y="178" width="162" height="44" rx="9" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="32" y="205" font-size="15" fill="#e6edf3" text-anchor="start">HR: the job grade</text><rect x="206" y="12" width="182" height="232" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(218 24) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="250" y="42" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">you wait for</text><rect x="216" y="62" width="162" height="44" rx="9" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="226" y="89" font-size="15" fill="#e6edf3" text-anchor="start">printer: the date</text><rect x="216" y="120" width="162" height="44" rx="9" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="226" y="147" font-size="15" fill="#e6edf3" text-anchor="start">Evaristo: a reply</text><rect x="216" y="178" width="162" height="44" rx="9" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="226" y="205" font-size="15" fill="#e6edf3" text-anchor="start">Ciro: acceptance</text><circle class="pulso" r="7" fill="#facc15"><animateMotion dur="1.6s" begin="0s" repeatCount="indefinite" path="M188 128H212"/></circle><text x="12" y="274" font-size="15" fill="#fb8b8b" text-anchor="start">On the left: answer today, or say when.</text><text x="12" y="300" font-size="15" fill="#6aaeff" text-anchor="start">On the right: remind them on the agreed day.</text></svg>
```

The split removes a false weight. Of the 34 items, only nine depended on a move by her. The others were not her delay; they were things to remember on the right day. "Can you tell me by Thursday?" sends the ball across with a date.

The start of the day uses the same list. Three actions, in this order: the one that frees somebody else, the one due today, the one only you can do. Each has its first two-minute step written beside it. "Sort out the priority" does not get started. "Open Rosaura's message and answer A or B" does.

**The price.** Ten minutes a day, and the embarrassment of seeing how many items are stuck on your side. **When not to use it.** A matter that two people need to think through together has no ball; it has a booked time.

## Who answers when the door is closed
Wednesday's ninety-minute block worked because Mirela took the questions. The agreement fits into five rows, and serves for a morning or for two weeks' holiday.

| Question | Wednesday morning | Yours |
|---|---|---|
| Who answers for me? | Mirela, from 8.30 to 10 | |
| What does she decide without calling me? | The order between two requests; who repairs what | |
| What waits? | Hiring and money | |
| What makes me open the door? | A book on its way to the printer with a mistake; a person at risk | |
| Where is what she will need? | The list of who looks after each system, on the first page of the board | |

The second row is the one that makes the difference. Without it, the stand-in becomes a switchboard: she writes everything down and hands it back at 10.01. And there is a sum to do with Mirela. If it is always her, Nazaré's closed door costs somebody else's morning. Take turns, and put the hours in the plan.

## Who received your hours
Nazaré did one more sum, and it was the only one that embarrassed her. For each person on the team, she added up the minutes of one-to-one conversation over four weeks.

| person | minutes in four weeks | what she could say about them without thinking |
|---|---|---|
| Otávio | 260 | the project, this week's doubt, what he wants to learn |
| Mirela | 210 | the project and one complaint |
| Tomás | 160 | the project |
| Jandira | 45 | that she was quiet |
| Caio | 90 | the project |
| Abel | 75 | that "everything's fine" |
| Bruna | 20 | hardly anything |

The numbers are invented, and the pattern is common. Time goes to those who start conversations, to those who look after what the manager knows about and to those who are doing well. Nobody chose this.

Equal minutes are not the goal. Someone who arrived a month ago needs more, and some people prefer less. The useful question is whether the difference has a reason you would state out loud. "Otávio took on the most delicate program" is a reason. "Bruna didn't ask" is a description of the problem, because the people who most need to ask are often the ones who ask least.

Two weeks later, the right-hand column had changed more than the middle one. With twenty extra minutes, Nazaré found out that Abel had wanted to come off the Friday rota for a year, and had never said so because nobody had asked.

# quebre
## The conversation that always gives way
Three weeks running, Evaristo Nóbrega, the commercial director, booked a meeting on top of Bruna's slot. Bruna is the newest person on the team and does not complain. All three times, Nazaré sent a kind message and rearranged. The third time, the new slot fell on a public holiday.

Bruna drew two conclusions, and only one was wrong. The wrong one: "she doesn't like my work". The right one: "my slot is the cheapest to cancel".

Look at the interests. **Evaristo** sells to schools that decide within a few weeks of the year. He books wherever there is a gap and does not know the gap had a name, because the open diary said "busy". **Bruna** wants ten minutes to say she did not understand a rule and is ashamed to ask in the group. **Nazaré** wants the directors to see her as a partner. Saying no to a director still makes her stomach turn, and saying no to Bruna does not. That is how she decided, three times, without noticing she was deciding.

A manager's diary is a map of power. With no rule, what gives way is always the appointment with the person who has least of it.

What she could do:

**Leave things as they are and make it up to Bruna later.** It avoids friction with Evaristo. Bruna learns not to count on the slot and keeps her doubts to herself, where they turn into mistakes.

**Block everything and refuse Evaristo.** It protects Bruna. It also shuts out the news that he needs her, and makes her known as the manager who does not answer.

**Change the rule, and not the meeting.** She writes to Evaristo: "Tuesday at 10 is Bruna's one-to-one, and I have cancelled it three times. I can do 11.30 today, or Wednesday at 9. If it won't keep for an hour, ring me and I'll step out". It costs her the message, the discomfort and the chance that he will mind. It costs him an hour and a half.

She sent the third. Evaristo replied "11.30, no problem", and she realised she had spent three weeks paying a price nobody was charging. It might have gone otherwise. Had he insisted, the next conversation would have been with Rosaura, about which of the two things the company prefers her to protect.

Research helps to weigh the case without settling it. In the Swedish study, managers spent most of their time with their own teams and less than 1% alone with their boss [@arman2009]. Bruna's absence from the diary is visible to Bruna; too little time with Rosaura also has a price, and Nazaré does not always see it.

**Your turn to write.** The request now comes from Rosaura, her own director, for the same Tuesday at 10, with no explanation of the subject. Write Nazaré's reply in up to four lines and, beside it, in what case she would cancel Bruna without discussion. It earns 5 if the reply says what the appointment is, offers a time close by, asks how urgent it is without irony, and if the exception is concrete. Take off two if she hides the reason ("I have a conflict"). Take off two if she uses Bruna as a shield for some unease with her boss.

**One step up.** Those at the top see a full diary and conclude that someone is disorganised. Something else is usually missing: nobody has agreed what may be cancelled. Rosaura could say out loud that a one-to-one falls only for an emergency, including when she is the one asking. A sentence like that is worth more than a course in time management, because it changes the price of saying no to people below.

## Six diaries that look good
**The full and proud diary.** Everything has a place, except chance. On Wednesday at 3.30 pm, Tomás finds nobody.

**The diary that is empty on principle.** "My door is always open." The people who use the door are those who already felt at ease. Bruna does not go.

**The inherited diary.** Half the meetings were set up by whoever held the post before. Nobody remembers why, and cancelling feels rude. The test is to ask what decision came out of the last three.

**The specialist's diary.** Four blocks of three hours for "real work". The bill arrives on Friday, in the queue of those who waited.

**The diary for show.** Visits, drop-ins, presence. Remember what was seen in the schools: the visit without a plan went along with less progress.

**The night diary.** The day is for other people, and work with a beginning and an end is left until after 8 pm. It is the most praised of all. In Quebec, some managers booked an extra eight hours from time to time to catch up with the queue [@boucher2024]. When it becomes a habit, the team copies it. The subject is in [aula:burnout].

## They added to the pile and took nothing away
One sentence in that study sums up the most repeated complaint: new tasks are added and nothing comes off the plate. One of the firmest replies came from there too. A manager had 150 projects on the list and said he could manage 20. He agreed criteria with his boss, put them in order and drew a line. When someone protested about a project below the line, he asked which of those above it should go [@boucher2024].

The scene shows what a priority list is. While every item fits, nobody has prioritised. The line exists only when something a person likes ends up on the lower side.

There is a limit the account does not hide: he was experienced and had someone to negotiate with. A manager in her fifth month may be told "make it fit". In that case the way out is to write down what will not be done, to the person who asked, with a date. How much work fits is worked out in [aula:cargatrabalho].

## The queue that grew without anyone complaining
Two months after the week of the book, Nazaré's team was given an artificial intelligence assistant that writes code. In four weeks, deliveries almost doubled. Evaristo sent congratulations. The number nobody was looking at was a different one.

The case is fictional, with invented numbers.

**The situation.** Before the assistant, 12 review requests came in each week. Each takes 35 minutes of careful reading: seven hours. Otávio has five hours a week for this, and Mirela, four. There was room to spare. Now 26 come in. That is fifteen hours of reading for the same nine.

```svg alt="Two pipes. In the first, 12 requests go in and 12 come out. In the second, 26 go in through a wide part, review is still narrow, 15 come out and 11 stay" legenda="Compare the narrow part of the two pipes: it is the same. The tool widened the writing, and the reading stayed the size it was."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="12" y="28" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Before: 12 requests a week</text><path d="M12 67.0H150L200 67H300V97H200L150 97.0H12Z" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="24" y="88" font-size="15" fill="#e6edf3" text-anchor="start">writing</text><text x="250" y="87" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">review</text><text x="350" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">12 out</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="0s" repeatCount="indefinite" path="M90 82H212"/></circle><text x="12" y="130" font-size="15" fill="#a9b7c6" text-anchor="start">nothing stays behind</text><text x="12" y="166" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">With the assistant: 26 a week</text><path d="M12 187.0H150L200 205H300V235H200L150 253.0H12Z" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="24" y="226" font-size="15" fill="#e6edf3" text-anchor="start">writing</text><text x="250" y="225" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">review</text><text x="350" y="226" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">15 out</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M90 220H212"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2s" begin="0s" repeatCount="indefinite" path="M90 202H146"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2s" begin="-0.7s" repeatCount="indefinite" path="M90 238H146"/></circle><text x="12" y="278" font-size="15" fill="#fb8b8b" text-anchor="start">11 stay behind each week, silently</text><text x="12" y="308" font-size="15" fill="#a9b7c6" text-anchor="start">The middle pipe is the same size.</text></svg>
```

With nine hours, 15 requests come out. Eleven stay behind, every week. Nobody complained, because each person saw only their own request waiting. At the end of the fourth week, there were 44.

```python rodar
queue = 0
for week in range(1, 8):
    if week <= 4:
        arrive, hours, minutes = 26, 9, 35
    else:
        arrive, hours, minutes = 11, 11, 30
    leave = min(queue + arrive, hours * 60 // minutes)
    queue += arrive - leave
    print(f"week {week}: {arrive} arrive, {leave} leave, {queue} wait")
```

Swap the numbers for your own team's before going on. The third is the one almost nobody can tell you: how many minutes it takes to read a request with care.

**How she noticed.** It was not the dashboard. It was the clock. Otávio's approvals were going out between 9 and 11 at night, because his day was already full. She asked. He said: "I'm coping". Mirela, the same afternoon, said something else: "I read the beginning and the end".

**What research shows.** Feiyang Xu and colleagues studied Microsoft's open projects between 2020 and 2022, before and after a coding assistant. People with less experience began to deliver more. The most experienced group, the quarter who had contributed most before, reviewed 6.5% more and wrote 19% less code of their own [@xu2025, p. 1, 10-14]. It is a manuscript, about open source software and a tool much simpler than today's. The shape matches Otávio's: output rises in one place, and the bill arrives in another.

The way out that everybody suggests is to have the machine review as well. The same group studied that with the arrival of an automatic reviewer, in 2025. Those who looked after the projects found themselves handling about 10% **more** requests and 14% more comments per request. Requests from people went in slightly faster; those from bots took longer [@xu2026, p. 14-17]. The authors conclude that the automatic reviewer helps with each request and weighs on the whole, because it attracts more requests. In another study, with developers at a large company, what people said helped was time and support for reviewing [@newman2026, abstract]. [aula:restricao] deals with the bottleneck as a matter of flow; here we look at the week of the person in charge.

**What was said in the room.** Nazaré opened the meeting with the queue, not with a person.

"We have 44 requests waiting. At today's pace, the last one in the queue waits three weeks."

"Then we need to review faster", says Abel, who had eleven of the 44.

"I can read it in twenty minutes if you like", says Otávio. "I can't promise I saw it."

Caio asks: "What if we wrote less?".

The room laughs. Nazaré does not. "For how long?"

**The options.**

| Way out | What it gains | What it makes worse |
|---|---|---|
| Ask Otávio and Mirela to speed up | No difficult conversation | Reading turns into a rubber stamp, and the mistake reaches the printer |
| Let the automatic reviewer approve what looks small | The queue is gone in days | Nobody has read it; and a small thing, in a school book, may be an answer key |
| Hire another reviewer | Solves it for longer | Takes months; teaching uses the hours of the same two people |
| Write less until the queue falls, put review in the plan and train a third pair of eyes | Fits the team as it is | Three weeks of smaller deliveries; promises to Evaristo slip |

**The decision.** The fourth, with four rules and a date for looking at them again.

1. One request goes in for every two that come out, until the queue is down to 11.
2. What has a right answer, such as format and a missing test, is checked by a program first. Reading fell from 35 to 30 minutes.
3. Caio learns to review, with two hours a week in his plan, not on top of it.
4. Whoever sends a request can explain any line, including the ones the machine wrote.

```svg alt="A line that rises from 0 to 44 requests in four weeks and falls from 44 to 11 in the next three, after the new rule" legenda="The climb and the descent have the same slope. It took four weeks to fill and three to get back to 11, with the whole team writing less."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Requests waiting for review</text><path d="M52 230H380" fill="none" stroke="#334155" stroke-width="1"/><text x="44" y="235" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><path d="M52 146H380" fill="none" stroke="#334155" stroke-width="1"/><text x="44" y="151" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><path d="M52 62H380" fill="none" stroke="#334155" stroke-width="1"/><text x="44" y="67" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><path d="M52 230L98 184L144 138L190 91L236 45" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M236 45L282 91L328 138L374 184" fill="none" stroke="#34d399" stroke-width="4"/><circle cx="52" cy="230" r="5" fill="#fb8b8b"/><text x="52" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><circle cx="98" cy="184" r="5" fill="#fb8b8b"/><text x="98" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><circle cx="144" cy="138" r="5" fill="#fb8b8b"/><text x="144" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><circle cx="190" cy="91" r="5" fill="#fb8b8b"/><text x="190" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><circle cx="236" cy="45" r="5" fill="#fb8b8b"/><text x="236" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><circle cx="282" cy="91" r="5" fill="#34d399"/><text x="282" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><circle cx="328" cy="138" r="5" fill="#34d399"/><text x="328" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><circle cx="374" cy="184" r="5" fill="#34d399"/><text x="374" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="236" y="38" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">44</text><text x="344" y="206" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">11</text><text x="62" y="100" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">+11 a</text><text x="62" y="119" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">week</text><text x="316" y="96" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">new</text><text x="316" y="115" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">rule</text><text x="216" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">weeks</text><text x="12" y="304" font-size="15" fill="#34d399" text-anchor="start">One went in for every two that came out.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" begin="0s" repeatCount="indefinite" path="M52 230L98 184L144 138L190 91L236 45L282 91L328 138L374 184"/></circle></svg>
```

**Who won and who lost.** Otávio got his evenings back. Evaristo lost three weeks on two features he had already announced; Nazaré told him the day before, with the sum in hand. Abel, who had been delivering most, felt the rule as distrust. The conversation with him began with the queue: "it was at 44, and you had no way of seeing it". He spent part of the three weeks writing the examples that the program now checks. Bruna gained something nobody had planned: with less hurry about, she started asking questions again.

**What nobody foresaw.** When review began to move, the waiting changed address. The commissioning editors, who gave the final acceptance, started to receive 22 changes a week and could look at only 14. The squeeze had not gone. It had left the team and landed on people who were not at the meeting. Ciro was only called in the sixth week, and said, rightly, that it should have been the first.

**What was left in writing.** Half a page: the four rules; a ceiling of 20 requests a week from then on; who looks at it again, and on what day; and the sentence Rosaura asked them to keep: "review is work in the plan, with hours and with a name".

**The sign that it is time to change.** Two weeks in a row with more requests going in than coming out, at any stage. Acceptance counts too.

::: limite A ceiling gets it wrong as well
Limiting requests protects those who read and may punish the urgent repair. Nazaré's rule has a door: a mistake that is in a printed book goes to the front, and whoever sends it there writes down why. If the door is used every week, it has become the main entrance.
:::

## A stuck request has a time to go up
The four rules deal with what comes in. What was missing was the request nobody looks at. The team agreed on a clock: **one working day without a reply, and the request passes to the next person on the list; two, and it reaches Nazaré.** The alert is automatic and says the same sentence to everybody.

The agreement works because it was made beforehand. When Bruna, the newest, passes on a request stuck with Otávio, she is following the rule, not complaining about him. Without the clock, she would wait three days and apologise for bothering him.

The price is one more alert, and the risk that Nazaré becomes the next queue. If more than two requests a week reach her, the problem is about hours again, and the sheet in the next section shows where.

### Closing is not delivering
During those three weeks, the board showed a record: 31 items completed. Nineteen were old leftovers, closed as housekeeping. In the author's practice, the report separates the two: **12 delivered, 19 closed without delivery, with a reason.** The smaller number is the one Rosaura can repeat to somebody. The other is good news too, as long as it appears under the right name.

## The load against the hours that exist
The queue grew because the review hours had never been added up. They were inside Otávio's kindness. In the author's practice, the manager does this sum every week, before accepting anything new: **hours asked for, by person, against hours that exist.**

```svg alt="Bars for five people with project, review and support hours. Otávio adds up to 36, above the line at 32; Mirela 31, Caio 30, Abel 30 and Bruna 28" legenda="Only the first bar crosses the line. Look for its yellow part: that is review, which was in nobody's plan."
<svg viewBox="0 0 400 360" font-family="system-ui"><rect width="400" height="360" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Hours asked for in the week, by person</text><path d="M293 34V274" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="72" y="64" font-size="15" fill="#e6edf3" text-anchor="end">Otávio</text><rect x="82.0" y="44" width="130.5" height="28" rx="3" fill="#6aaeff"/><text x="147" y="64" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">20</text><rect x="214.0" y="44" width="64.5" height="28" rx="3" fill="#facc15"/><text x="246" y="64" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">10</text><rect x="280.0" y="44" width="38.1" height="28" rx="3" fill="#94a3b8"/><text x="299" y="64" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">6</text><text x="386" y="64" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">36</text><text x="72" y="110" font-size="15" fill="#e6edf3" text-anchor="end">Mirela</text><rect x="82.0" y="90" width="143.7" height="28" rx="3" fill="#6aaeff"/><text x="154" y="110" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">22</text><rect x="227.2" y="90" width="31.5" height="28" rx="3" fill="#facc15"/><text x="243" y="110" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">5</text><rect x="260.2" y="90" width="24.9" height="28" rx="3" fill="#94a3b8"/><text x="273" y="110" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">4</text><text x="386" y="110" font-size="16" fill="#a9b7c6" text-anchor="end" font-weight="700">31</text><text x="72" y="156" font-size="15" fill="#e6edf3" text-anchor="end">Caio</text><rect x="82.0" y="136" width="156.9" height="28" rx="3" fill="#6aaeff"/><text x="160" y="156" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">24</text><rect x="240.4" y="136" width="38.1" height="28" rx="3" fill="#94a3b8"/><text x="259" y="156" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">6</text><text x="386" y="156" font-size="16" fill="#a9b7c6" text-anchor="end" font-weight="700">30</text><text x="72" y="202" font-size="15" fill="#e6edf3" text-anchor="end">Abel</text><rect x="82.0" y="182" width="196.5" height="28" rx="3" fill="#6aaeff"/><text x="180" y="202" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">30</text><text x="386" y="202" font-size="16" fill="#a9b7c6" text-anchor="end" font-weight="700">30</text><text x="72" y="248" font-size="15" fill="#e6edf3" text-anchor="end">Bruna</text><rect x="82.0" y="228" width="170.1" height="28" rx="3" fill="#6aaeff"/><text x="167" y="248" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">26</text><rect x="253.6" y="228" width="11.7" height="28" rx="3" fill="#94a3b8"/><text x="259" y="248" font-size="15" fill="#0b1220" text-anchor="middle" font-weight="700">2</text><text x="386" y="248" font-size="16" fill="#a9b7c6" text-anchor="end" font-weight="700">28</text><text x="293" y="291" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">32 hours</text><rect class="move" x="80" y="42" width="239.6" height="32" rx="5" fill="none" stroke="#fb8b8b" stroke-width="4" opacity="0.35"><animate attributeName="opacity" values="0.1;0.6;0.1" dur="3s" repeatCount="indefinite"/></rect><rect x="12" y="310" width="18" height="18" rx="3" fill="#6aaeff"/><text x="37" y="325" font-size="15" fill="#e6edf3" text-anchor="start">project</text><rect x="134" y="310" width="18" height="18" rx="3" fill="#facc15"/><text x="159" y="325" font-size="15" fill="#e6edf3" text-anchor="start">review</text><rect x="256" y="310" width="18" height="18" rx="3" fill="#94a3b8"/><text x="281" y="325" font-size="15" fill="#e6edf3" text-anchor="start">support</text><text x="12" y="350" font-size="15" fill="#a9b7c6" text-anchor="start">Only one bar crosses the line.</text></svg>
```

The sheet for the fourth week, with five of the seven people:

| Person | Project | Review | Support | Asked for | Exist | Difference |
|---|---|---|---|---|---|---|
| Otávio | 20 | 10 | 6 | 36 | 32 | −4 |
| Mirela | 22 | 5 | 4 | 31 | 32 | 1 |
| Caio | 24 | 0 | 6 | 30 | 32 | 2 |
| Abel | 30 | 0 | 0 | 30 | 32 | 2 |
| Bruna | 26 | 0 | 2 | 28 | 32 | 4 |

The team's total fits: 155 hours asked for out of 160. That is why the dashboard was green. The trouble lives in one row, and the average hides it.

Faced with a negative difference, there are three questions, to be asked **before** the week begins: what goes, what waits, what becomes a request to somebody else? The fourth answer, "he'll manage somehow", is the one given in silence.

The blank sheet, for you to copy:

| Person | Project | Review | Support | Meetings | Exist | Difference | What goes, waits or becomes a request |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |

**The price.** Twenty minutes on Friday, and one conversation a week that nobody wanted. **When not to use it.** Never to compare people: Bruna's 28 hours are not slack, they are the share of somebody who is learning. The sum of how much work fits in a team is in [aula:cargatrabalho].

## The same queue, seen from three chairs
| | Principal | Manager | Director |
|---|---|---|---|
| **Asks** | "What can a machine check on its own, and what needs a person?" | "Who is reading all this, and at what time of day?" | "We paid for the writing. Who paid for the reading?" |
| **Does** | Separates what is a rule from what is judgement; defines where somebody signs | Adds up the load, limits what goes in, trains one more person, tells those who lose | Funds review and testing; stops celebrating volume alone |
| **Does not do for the others** | Does not decide who on the team reviews | Does not choose alone what can skip a human reader | Does not order review to be cut to save the date |

Rosaura had sent congratulations on the volume, along with Evaristo. When she saw the queue, she asked what she should have asked before: "has a person read this?". It is the cheapest question a director can ask about artificial intelligence.

## The assistant in the manager's week
Nazaré uses the assistant too, and her rule fits on one line: **it drafts, and she answers for every sentence that goes out.**

| Task | What it prepares | What she decides | How she checks |
|---|---|---|---|
| Friday's report | Gathers what was closed, with a link to the proof | What is news, what is being asked for | Opens the proof behind every line that says "done" |
| Load sheet | Adds up the board and points out who is over | What goes | Redoes one row by hand, with the person beside her |
| Messages | Sorts them into "waits for you" and "you wait for" | The order and the reply | Rereads the ones it called unimportant, once a week |
| Risk | Lists what has not changed for ten days | What deserves a conversation | Asks before writing that it is stuck |
| One-to-one | Nothing | Everything | What somebody told her does not go into the tool |

The mistake that taught the first row was a small one. The draft said "caption check completed". The record said "caption check: agreed with Mirela". One word changed, and Rosaura would have told the schools about a safeguard that did not exist yet.

Since then, the report has had three parts, and the third is the one most people leave out.

```svg alt="A sheet with three parts. Done, with proof: correction in all 31 schools, 31 receipts. Owed, with a date: caption check, agreed, starts on the 12th. I have not looked: the March books, which use the same routine" legenda="Read it from the bottom up. “I have not looked” is the part that makes Rosaura trust the other two."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><rect x="28" y="8" width="344" height="356" rx="12" fill="#131b25" stroke="#475569" stroke-width="2"/><text x="48" y="38" font-size="18" fill="#e6edf3" text-anchor="start" font-weight="700">Friday's report</text><g transform="translate(332 18) scale(1.08)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><rect x="44" y="54" width="312" height="88" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(56 80) scale(1.42)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="106" y="78" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Done, with proof</text><text x="106" y="103" font-size="15" fill="#e6edf3" text-anchor="start">correction in all 31 schools:</text><text x="106" y="125" font-size="15" fill="#e6edf3" text-anchor="start">31 receipts</text><rect x="44" y="154" width="312" height="88" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(56 180) scale(1.42)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="106" y="178" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Owed, with a date</text><text x="106" y="203" font-size="15" fill="#e6edf3" text-anchor="start">caption check:</text><text x="106" y="225" font-size="15" fill="#e6edf3" text-anchor="start">agreed, starts on the 12th</text><rect x="44" y="254" width="312" height="88" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(56 280) scale(1.42)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="106" y="278" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">I have not looked</text><text x="106" y="303" font-size="15" fill="#e6edf3" text-anchor="start">the March books, which</text><text x="106" y="325" font-size="15" fill="#e6edf3" text-anchor="start">use the same routine</text><rect class="move" x="44" y="254" width="312" height="88" rx="9" fill="none" stroke="#fb8b8b" stroke-width="4" opacity="0.35"><animate attributeName="opacity" values="0.1;0.6;0.1" dur="3s" repeatCount="indefinite"/></rect></svg>
```

**The price.** Rosaura read "I have not looked" and asked why not. The answer was a choice in plain sight: looking at the March books costs two days of Tomás's time. She chose to pay. **When not to use it.** If your boss punishes people who show a hole, agree with her first, in private, what the three parts mean.

## The other week, the one that went wrong
So as not to sell you a model diary, here is Nazaré's previous week. She answered everything the same day. She accepted three "quick" meetings that were not hers. She wrote the job advert on Sunday. She cancelled Bruna. By Friday her inbox was empty and no decision had been taken.

That week's report said "very productive". The sign that it had not been came on Monday, when the heads of editing asked, for the second time, in what order their requests would be done. She did not know. Nobody had complained, because each of them had received a polite answer.

Answering everyone quickly and deciding little go very well together. The first hides the second for about two weeks.

## Who pays for a manager's week
**The team**, when the manager becomes the only route to an answer. **The home**, because the evening has other people in it. The research with former university leaders records families asking for more time together [@silva2011, p. 232]. **Those who care for someone**, women or men, and cannot move to 9 pm the part of the work that needs silence. If the promotion requires that evening, it selects who can go up, without anyone having written the rule.

## When not to measure the week
Do not keep a record in a month of crisis: the numbers will only confirm what you already know. Do not use the table to compare managers, because different teams call for different weeks, and people who are compared begin to write things down so as to look good. And do not ask the team to do the same. Recording your own day for two weeks is a tool; being made to is surveillance, the subject of [aula:metricaspessoas].

# agora
## The two-week notebook
Use one sheet. Write at the end of each half-day, and not after each task.

| time | what it was | kind | who it came from | could someone else have? |
|---|---|---|---|---|
| 10.15 | printer returned a file | unplanned | printer | yes, Mirela |
| 14.00 | text of the job advert | hiring | me | no |
| | | | | |

On the Friday of the second week, answer the four questions from the start. Then choose **one** change. Two already compete with each other, and you will not know which one worked.

## The following week, in minutes
| Day | What to do | Minutes | What remains |
|---|---|---|---|
| Monday | Split the list into "waits for you" and "you wait for" | 25 | Two columns, with dates in the second |
| Tuesday | Count what is waiting for review or acceptance, and for how long | 20 | Two numbers: how many go in and how many come out |
| Wednesday | Sit with the person who reviews most and time one reading | 35 | The minutes per request, measured |
| Thursday | Make next week's load sheet | 25 | One decision about what goes |
| Friday | The report in three parts | 20 | Done, owed, I have not looked |

That is 125 minutes. Wednesday teaches the most, because it shows the reading from the inside. Do not bring the stopwatch as an inspector would: ask the person to hold it.

## Exercises
::: exercicio 1. Sort it, and be suspicious
A manager recorded one Wednesday: 2 hours of meetings, 3 of unplanned work, 1 alone, 1 of one-to-one conversation. She concludes: "43% of my week is unplanned". a) What is wrong with the sentence? b) How many days would you ask for before accepting a figure? c) What would you do with the information if it were true?
:::

::: solucao
a) The sum for the day is right: 3 hours out of 7 is 43%. The wrong word is *week*. It is one day, and perhaps chosen because it was a bad one.

b) There is no magic number. Two weeks cover the weekly and fortnightly rituals, and show how much one day differs from another. If the work has seasons, such as the closing of a book, compare a closing week with an ordinary one.

c) I would ask where they come from. Three hours of "who knows about this?" call for a published name. Three hours of a system breaking call for a different conversation.
:::

::: exercicio 2. The invisible work that deserves a name
From the list below, choose two items that should go into Friday's report to the director, one that should be told only to the person concerned and one that should not be written anywhere. Give a line of reasoning for each.

a) The difficult conversation with Jandira. b) The agreement that the printer takes files until 5 pm. c) What Bruna said about a family problem. d) The caption check, which now has an owner.
:::

::: solucao
**Report:** b and d. They are changes that go on holding without Nazaré, and other areas depend on them.

**Only with the person:** a. Rosaura may know that the conversation took place, if she decided the vacancy. What was said belongs to the two of them.

**Nowhere:** c. It is Bruna's life. What may be written is the effect agreed, with her consent, without the cause: "Bruna leaves at 4 pm for the next three weeks". What to keep from a one-to-one is in [aula:roteiro11].
:::

::: exercicio 3. The black line
The team has 160 free hours a month. The requests, in order of priority, take 60, 45, 40, 30 and 25 hours. a) Where does the line fall? b) The director wants the fifth to go in. What do you ask? c) A colleague suggests skipping the fourth and fitting in something of 15 hours from further down. When is that good?
:::

::: solucao
a) The first three add up to 145. The fourth would take it to 175, above 160. The line falls after the third, with 15 hours of slack.

b) "Which of the three above should go?" Removing the second, of 45, frees 60 hours, and the fifth fits with 35 to spare; removing the third, of 40, works too. The choice is hers, and the sum is in plain sight.

c) It is good when the small item is worth doing for itself and the slack really exists. Be suspicious when it becomes routine: the list starts to reward whatever is small, and the fourth item, large and important, never arrives. Nor is slack a waste: 16% of Nazaré's week was unplanned.
:::

::: exercicio 4. Rewrite the report
"Tough week. We had a problem with the science book, but it's sorted now. We also made progress on hiring and priorities." Rewrite it in up to five lines, for Rosaura.
:::

::: solucao
One example: "The science book went out with the wrong caption on figure 12. Tomás found it after printing; the editors chose an erratum, which reaches schools by the 20th. Checking captions had no owner, and is now Mirela's. We sent an offer to a candidate, with an answer due by Wednesday. We stopped Evaristo's project, having told him first. I need one thing from you: confirmation that a one-to-one falls only for an emergency."

Compare them. The second says which mistake, who found it, what was decided, what changed in the system, what stopped and what is being asked for. It does not say the week was tough.
:::

::: exercicio Ivete's queue
Ivete's team, at a dairy cooperative, receives 30 review requests a week. Two people review, with six hours each, and each reading takes 40 minutes. a) How many stay behind each week? b) The director proposes that the automatic reviewer should approve requests of up to ten lines, which are 12 of the 30. Does the queue go away? What do you ask before accepting? c) Write the message to the team, in up to five lines, without naming the person who writes most.
:::

::: solucao
a) That is twelve hours, or 720 minutes: 18 readings. Twelve stay behind each week.

b) The sum works out: 30 minus 12 is 18, which is what the two people can read. The question is a different one: what can a ten-line request spoil? One line can change a price or an expiry date. Ask for the list of the last twenty small requests and see how many touched something that reaches people outside. And agree on what to do if the automatic reviewer attracts more requests, as in the study cited [@xu2026, p. 14-17].

c) An example: "Thirty requests come in each week and we can read 18. Nobody did anything wrong: writing got faster, and reading did not. Until the 20th, one request goes in for every two that come out. Anyone with free hours, come and see me, because there are test examples to write. On the 20th, we look at the number together."

**Marking, from 0 to 5.** Correct sum (1). Notices that the proposal balances the sum and still needs examining (1). Chooses by the possible harm, not by the size (1). The message talks about the queue, not about a person (1). It has a rule and a date for looking again (1).
:::

## A qualifying case: whose week is wrong?
::: exercicio 5. Two managers and a number
Pitombeira's directors have received a survey based on a month of diaries. Nazaré has 21% of her time in meetings. Lourdes, who manages print production with 22 people on two shifts, has 48%. The consultant recommends that Lourdes "adopt Nazaré's model" and cut meetings by half.

Other data: Lourdes's team lost one person this year, Nazaré's lost two. Half of Lourdes's meetings are ten-minute gatherings at the change of shift. The diary does not record corridor conversations. Nazaré logs conversations with one person as "conversation"; Lourdes, as "meeting".

Write an opinion of up to one page: what the data allow you to say, what they do not, and what you recommend.
:::

::: solucao A defensible answer, with comments
**What the data do not allow.** Comparing 21% with 48%. The two use the word "meeting" for different things: adding meetings and conversations with one person, Nazaré reaches 40%. Lourdes's figure also mixes the change of shift, which is operations, with meetings that decide. And a diary shows what was booked, not what took place.

**What they suggest, with caution.** One departure out of 22 and two out of seven point the opposite way from the consultant. It is too little to conclude from: with numbers this small, a single person moving to another city changes everything.

**What really is different.** Lourdes manages two shifts. Cutting the ten-minute handover may save an hour of her week and cost a machine error. The kind of hour matters more than the total, as in the schools studied by Grissom and colleagues [@grissom2013].

**Recommendation.** Do not make the cut. Ask both for two weeks of records with the same list of kinds. Ask each team which meetings would be missed. Look again at the ones that decide, where there is more likely to be waste. And ask whoever commissioned the survey what problem they wanted to solve.

**Another defensible answer** accepts an experimental cut in some of Lourdes's meetings, chosen by her, for a month, with a sign agreed in advance for going back.

**Marking, from 0 to 5.** One point for noticing that the word was used in two ways; one for redoing the sum; one for not treating departures as proof; one for separating the change of shift; one for recommending something that can be undone and that listens to the managers. Zero for anyone who picks "the better manager".
:::

## For use on Monday
1. Write the name of the appointment in the diary, and not "busy". Whoever books over it will know what they are knocking down.
2. Agree with your boss a list of what may be cancelled without asking.
3. Find the inherited meeting that has decided nothing the last three times and propose ending it, with a date.
4. For two days, count how many questions someone else could have answered.
5. On Friday, write half a page: what was finished, who did it, what changed, what stopped and one request.

## A small piece of research that fits in a term
**Question.** In Brazilian technology teams, what share of a manager's unplanned work could have been handled by someone else, and does it change once a list of who answers for what is published?

**Method.** Twenty managers record unplanned events for three weeks. Half of them, chosen by lot, then publish a list of who answers for each subject; the other half publish later. They record for another three weeks.

**Threats.** Recording already changes behaviour, which is why the waiting group records too. With twenty people, only a large effect will show. People who volunteer for the study already care about the subject.

# lembrar
## What is firm, what is a bet and what is ours
**Firm.** A manager's day is broken up, full of people and short of continuous time. This shows up in direct observation, diaries and interviews, in different countries and sectors.

**Reasonable.** The kind of hour matters more than the total. The evidence we read comes from schools in one American district, by association.

**Open to dispute.** That fragmentation is a defect. Part of it is the job. The new manager's mistake is to try to remove both parts at once, the part that is the job and the part that comes from things nobody agreed.

**Ours.** Nazaré's whole week, with all its numbers, the table of where interruptions come from and the six diaries. They are material to compare with your own, and not data.

**The author's practice.** The ball on one side only, the load against the hours, the sheet on who answers in your absence and the report in three parts. The case of the queue is invented. What is measured in it are the two studies of open projects, not yet peer reviewed.

**How far we read.** Of the fourteen works in this lesson, four were read only in the abstract: the two on schools, the Swedish one and the one that observed an office. They are the very ones that measured time closely. Anyone using a number from them in a decision should open the paper.

## What is still argued about
::: debate Protect the diary or stay available?
**Protect.** Work that needs concentration does not get done in pieces of twelve minutes, and part of management is like that: assessing, budgeting, writing a decision. Those who do not set time aside do it at night.

**Stay available.** A recent review gathered 49 studies on people who combine patient care with nursing management. When meetings and travel took the manager away from the unit, support for people declined [@siwan2026]. Someone who vanishes does not get the news early.

The two are compatible if availability has a known place and time. What does not work is to promise an open door and live behind a closed one.
:::

## Three open questions
::: aberto What division of the week does a team good?
There are portraits of how time is divided and little proof of which division helps. One route would be to pick by lot, among willing managers, a small change such as a weekly hour reviewing decisions with one team member, and measure what happens over six months.
:::

::: aberto What happens to the week when an AI assistant summarises, replies and books?
The diaries in the studies cited came before these tools. They may cut the hour of messages. They may also increase their number, now that writing has become cheap. An honest measure would count the messages the team receives, and not only the manager's time.
:::

::: aberto Does managing people at a distance call for a different week?
The 2020 samples come from an emergency. What is missing is observation of teams that chose to work this way, with years of practice. [aula:remoto] deals with what to agree while the answer does not come.
:::

## What would make this lesson change its advice
Research showing, by random allocation, that managers with a fully open diary have better teams than managers with protected blocks. Or the opposite, with a large effect. For now the advice is modest: know where your time goes before deciding where it ought to go.

## Take this with you
At the end of the week, the question "what did I produce?" will yield very little. Swap it for this one: what moved, who moved it, and what would have stopped if I had not been here? The third answer is the one you need to shrink.
