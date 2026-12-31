# ideia
## A whole part has a beginning, gaps and an afterwards
The first pass told the story of one week. Now it is worth opening up the phrase Rosângela used: "from request to live". It covers six pieces of work, and until yesterday only one of them was Caetana's.

::: definicao A whole part, in this lesson
A **whole part** is a piece of the product that someone outside can use and someone inside can explain. Whoever answers for it looks after the request, the gaps the request left, what was agreed with other teams, the building and testing, going live, and what happens in the weeks that follow.
:::

"Going live" means working for the public, and not only on the computer of the person who made it. A "contract" here is not a signed paper. It is what two programs have agreed: what one asks, what the other answers, and what both do when something goes wrong. The lessons [aula:pr] and [aula:ci], in this module, and [aula:openapi], further on, teach the technical side of each piece. You need none of that to follow this lesson.

```svg alt="Six boxes in a path: request, gaps in the request, contract with the other team, build, going live and afterwards. The build is only the fourth" legenda="Follow the arrows. A junior is handed the build box ready to fill. At mid-level you are handed the first box and answer for all six."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">before, only the build box was yours</text><rect x="14" y="44" width="178" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="103.0" y="65.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Request</text><text x="103.0" y="84.5" font-size="15" text-anchor="middle" fill="#e6edf3">one sentence</text><rect x="208" y="44" width="178" height="52" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="297.0" y="65.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Gaps</text><text x="297.0" y="84.5" font-size="15" text-anchor="middle" fill="#e6edf3">what was left out</text><rect x="208" y="122" width="178" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="297.0" y="143.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Contract</text><text x="297.0" y="162.5" font-size="15" text-anchor="middle" fill="#e6edf3">with the other team</text><rect x="14" y="122" width="178" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="103.0" y="143.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Build</text><text x="103.0" y="162.5" font-size="15" text-anchor="middle" fill="#e6edf3">code and tests</text><rect x="14" y="200" width="178" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="103.0" y="221.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Live</text><text x="103.0" y="240.5" font-size="15" text-anchor="middle" fill="#e6edf3">switched on bit by bit</text><rect x="208" y="200" width="178" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297.0" y="221.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Afterwards</text><text x="297.0" y="240.5" font-size="15" text-anchor="middle" fill="#e6edf3">people use it and call</text><path d="M193 70L197.0 70.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M207 70L197.0 75.0L197.0 65.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M193 70L207 70"/></circle><path d="M297 97L297.0 111.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M297 121L292.0 111.0L302.0 111.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M297 97L297 121"/></circle><path d="M207 148L203.0 148.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M193 148L203.0 143.0L203.0 153.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M207 148L193 148"/></circle><path d="M103 175L103.0 189.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M103 199L98.0 189.0L108.0 189.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M103 175L103 199"/></circle><path d="M193 226L197.0 226.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M207 226L197.0 231.0L197.0 221.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M193 226L207 226"/></circle></svg>
```

The drawing helps to show the change from one level to the next. It does not lie in writing harder code. It lies in **how many boxes are yours**.

| Question | Junior | Mid-level | Senior |
|---|---|---|---|
| What reaches you? | a task with the way agreed | a part, with gaps | a system that already runs and already gives trouble |
| Who finds what the request left out? | whoever set the task | you | you, sometimes before there is a request |
| Who talks to the other team? | someone else | you | you, on behalf of the system |
| When does it end? | when the review approves it | when the public uses it and the first questions stop | it does not |

The table belongs to this course's ladder. Each company cuts it somewhere else, and many do not even use these names. If yours does, ask for its version in writing. If it does not, the third row tends to be the most revealing: who talks to the other teams about your work?

## Without supervision does not mean without anyone
The level is described as "delivering without supervision", and the phrase frightens people more than it should. Two different things go by that name.

::: definicao Supervision in the room and supervision on call
With **supervision in the room**, someone follows the work while it happens. With **supervision on call**, someone can be reached, and you decide when to reach them. Becoming mid-level swaps the first for the second. It does not take both away.
:::

Medicine has studied this swap with a care that technology lacked, because there a mistake hurts people. In a hospital in the United States, researchers compared the two arrangements for nine months. Twenty-two senior doctors worked under both, in random order. Under one, they joined the round of patients already admitted, together with the trainees. Under the other, they were available and did not join [@finn2018, abstract].

You might expect more supervision to bring fewer errors. The rate was 107.6 errors per thousand patient-days with supervision on call and 91.1 with supervision in the room. The difference was not statistically significant: the confidence intervals run from 85.8 to 133.7 and from 76.9 to 104.0 [@finn2018, abstract].

Read that carefully, because it is good practice. "Not significant" does not mean "the same". The figure with supervision in the room is lower, and a larger study might confirm an advantage. What the study allows is modest: in that hospital, with 1,259 patients, nobody could show that the presence reduced errors.

The other result is sharper, and it matters to anyone arriving. With the senior doctor on the round, first-year trainees spoke less, 55 minutes instead of 64. Their sense of autonomy fell as well: 72% felt autonomous when the senior was there, against 91% when not [@finn2018, abstract]. **The presence of someone who knows more changes who speaks.** Nobody is to blame for that, which is why it calls for an agreement rather than goodwill.

## Being allowed to decide and really deciding are separate things
Rosângela is the person with the right to set the rule on price differences. On Thursday, the person who set it was Caetana. Both sentences are true at once, and there is a theory for it.

Philippe Aghion and Jean Tirole call the first thing **formal authority**, the right to decide, and the second **real authority**, effective control over the decision. What separates them is information. Whoever holds the right can overturn a subordinate's choice, but refrains from doing so when the other person knows much more and wants roughly the same thing [@aghion1997, p. 2]. Someone who is overloaded and knows little ends up rubber-stamping whatever proposal arrives [@aghion1997, p. 3].

That is the position of almost every mid-level person. You look at the problem up close all day. The person running the team looks at eight problems from afar. Without anyone signing anything, a good share of the decisions becomes yours in practice.

The authors show both sides. Handing over a decision raises the initiative of the person who receives it, and costs the giver part of the control [@aghion1997, p. 1]. It is a mathematical model, with no company data in that passage, and its use here is to give things names. The useful name is this: **along with real authority comes a duty to say what you did with it**. Rosângela cannot overturn a choice she does not know exists.

## What stops being yours
Every arrival has a list of gains. The other list tends to have no owner.

- **The clean request.** Someone used to clear up the doubts before the task reached you. Now the doubts arrive with it.
- **The instant mark.** One approved task a day gave you three or four "very good"s a week. A whole part may take a month before anyone says anything.
- **The right not to know about the rest.** "That is for the other team" used to be a complete answer. It has become the start of a conversation.
- **The learner's seat.** People are still kind, and their patience with the same question grows shorter.

None of this is bad in itself. But someone who expects only gains will read the loss as a sign that they do not belong at this level. We will come back to that.

## This lesson's neighbours
The calendar of the first months is in [aula:diaspleno]. What fits into five days is in [aula:semanapleno]. How to show that you already work at the next level is in [aula:dossiepleno]. The view of the person who hands over the part, rather than the one who receives it, is in [aula:delegar].

# imagine
## The music school is right about the phone and wrong about the leak
The analogy gets the main point right: whoever receives the key also receives a limit, and a well-chosen call shows care, not weakness.

It misleads in two places. A leak announces itself. You look up and see the water. The gap about the price difference was not dripping anywhere: it showed only to someone who pictured a person swapping an £80 ticket for a £50 one. **Much of the new work is looking for leaks where the ceiling seems dry.**

And at the music school there is a next morning, when somebody opens the door and checks everything. In a team there may not be. The file goes in, the screen works, and the rule sits there for two years until someone asks who decided it. That is why the second column, "I decide and tell", is missing from the analogy and must not be missing from the work.

# preveja
## "If I ask, they will think they promoted me too soon"
This is the most common prediction among people who arrive, and part of it is right.

Tara Kennedy and colleagues followed teams in three teaching hospitals in Canada. There were 216 hours of observation, 65 short interviews and some long ones, with 124 people in all, both those who teach and those in training [@kennedy2009, methods]. The question was when a trainee calls for help. The answer was not "when the case is serious". Seriousness counted, and so did the mood and distance of the person who would be called, the wish to do it alone, and the assessment at the end of the placement [@kennedy2009, results].

At the centre of the story is **professional credibility**. People believed that asking for the right help raised their credibility, as a sign of someone who knows their own limits. Asking too often, or asking for something they should already know, lowered it [@kennedy2009, results]. Notice that the belief has two sides. Someone who remembers only the second keeps quiet about the leak.

They used four strategies to ask without losing credibility: showing why the case deserved attention, saving questions for a good moment, **arriving with a plan**, and first asking someone less powerful [@kennedy2009, results]. One of the senior doctors described the best trainee as the one who brings the information, their own impression and a plan, and asks for a check before acting. On the other side he placed two kinds: the one who acts and tells later, and the one who brings no plan at all [@kennedy2009, results]. Caetana was both in the same week.

Saving up questions carries a risk that the study caught. A trainee kept a doubt about one scan for a convenient time and, by the time she asked, the next scan had already been done, ahead of the decision that depended on the first [@kennedy2009, results]. Saving a cheap question is good manners. Saving a costly one is Caetana's Thursday.

::: limite What this study does not measure
These are accounts and observations in two specialities, in one large city. The group itself asks for caution about the effect of being observed and about other places [@kennedy2009, limitations]. It describes what people **fear**. Whether credibility really falls is another question.
:::

## The form of the request moves the rating more than the number of requests
That other question has a partial answer. Yihao Liu and colleagues separated two ways of asking for help. In the **autonomous** way, a person wants to learn how to solve something. In the **dependent** way, they want the finished solution. In a field study, the first went with better ratings, because people came to see themselves as more competent. The second went with worse ratings, because colleagues came to see them as less competent. Three experiments with written scenes pointed the same way [@liu2021, abstract].

Peter Bamberger and D. Geller found something similar among new people. Among 110 newly hired customer contact staff, asking for a lot of help went with better performance only in those who asked in order to learn, or who relied little on other people's solutions [@bamberger2011, abstract]. Performance was measured from company records, and not from a manager's opinion, which makes the finding more interesting.

Neither study involved people who write software. Read together, they change the question from "am I asking too much?" to "what does my question ask for: a fish, or a fishing lesson?". The message in "Break it on purpose" asked for the fish.

## "If nobody complained, it was agreed"
Mayara Souza studied two Brazilian software teams for her doctoral thesis at the Federal University of Pernambuco. She held 32 interviews, read documents and observed the work [@souza2026, abstract]. One of the questions was: who depends on what you do? One developer replied that he thought nobody did, paused, and said the question had made him think [@souza2026, p. 78]. Somebody did.

The thesis calls this **asymmetry of perception**: on one side, someone is waiting; on the other, nobody knows they are being waited for. Where the asymmetry was greater, there was more anxiety and frustration on the receiving side [@souza2026, p. 148].

Nilo was in that position. He depended on a rule Caetana was writing, and she did not know it. His silence was not agreement. It was a lack of news.

## "Autonomy means being left alone"
The last prediction confuses freedom with isolation. In a field study, Frederick Morgeson and colleagues measured people's autonomy, their ability, and the size of their role, that is, how many tasks each person considered their own. More autonomy went with a **broader** role, and a broader role went with better performance [@morgeson2005, abstract]. The three measures together explained 23% of the differences in the size of roles. It is an association, and it leaves a good deal out.

Even so, the direction goes against intuition. People who gain autonomy tend to end up talking to more people, not fewer. If your calendar emptied after the promotion, be suspicious: the part you were given may be smaller than the title.

# rodar
## When is it worth asking? A sum that fits on a napkin
The three-column rule came out of a conversation. You can also reach it with a sum, and the sum shows **why** the right-hand column is short.

Asking costs time: yours, to write, and the other person's, to stop and understand. Say 15 minutes altogether. Not asking sometimes costs too: the chance that you are wrong, multiplied by the time it takes to redo the work. If that expected loss is greater than 15 minutes, ask.

```python rodar
ASKING = 15
choices = [
    ("button colour", 0.3, 5),
    ("notice wording", 0.4, 10),
    ("folder name", 0.5, 10),
    ("price difference", 0.5, 960),
]
for name, wrong, redo in choices:
    loss = wrong * redo
    turning = ASKING / redo
    advice = "decide"
    if loss > ASKING:
        advice = "ask"
    print(f"{name:16} loss {loss:5.1f} min |", f"turns at {turning:6.1%} | {advice}")
```

The numbers are invented for the lesson, and 960 minutes are the two eight-hour days from that Friday. The **turns at** column is the most useful one. It gives the chance of being wrong at which the question starts to pay. For the colour, you would have to be wrong more than 100% of the time: it never pays. For the price difference, a 1.6% chance of being wrong already pays for the conversation.

```svg alt="Bars: colour 1.5 minutes, wording 4, folder 5 and price difference 480. A dashed line marks 15 minutes, the cost of asking" legenda="Only the bar that passes the dashed line pays for the question. The numbers are invented; the distance between the bars is what matters."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">minutes you expect to lose by not asking</text><text x="150" y="68" font-size="15" text-anchor="end" fill="#e6edf3">button colour</text><rect x="160" y="48" width="3.0" height="28" rx="4" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="171" y="68" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">1.5</text><text x="150" y="112" font-size="15" text-anchor="end" fill="#e6edf3">notice wording</text><rect x="160" y="92" width="3.0" height="28" rx="4" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="171" y="112" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">4</text><text x="150" y="156" font-size="15" text-anchor="end" fill="#e6edf3">folder name</text><rect x="160" y="136" width="3.0" height="28" rx="4" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="171" y="156" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">5</text><text x="150" y="200" font-size="15" text-anchor="end" fill="#e6edf3">price difference</text><rect x="160" y="180" width="170.0" height="28" rx="4" fill="#fb8b8b" fill-opacity=".45" stroke="#fb8b8b" stroke-width="2"/><text x="338.0" y="200" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">480</text><path d="M165.3 40V220" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="172" y="238" font-size="15" text-anchor="start" fill="#facc15">15 min: the price of asking</text></svg>
```

Now think of the whole month. If 40 choices like the first three come up, asking about all of them costs 600 minutes, ten hours of talk. Deciding alone and redoing the ones that go wrong costs, on average, 3.5 minutes each: 140 minutes in total. **When you stop asking about what is cheap, you free the hours in which you ask about what is dear.**

## What the sum hides
The sum is good at showing the shape of the problem and poor at deciding a case. There are four reasons.

**You do not know your chance of being wrong.** One trainee in the Canadian study said they ask only when things seem urgent, and that they were not sure of being the best judge of that [@kennedy2009, results]. A newcomer's typical mistake is believing they are not mistaken.

**The cost falls on someone else.** The 960 minutes were Caetana's. The hard phone call would be Nilo's, and the £30 would be the buyer's. Neither of them is in the sum.

**Asking teaches.** An answer with a reason serves the next ten choices. The sum treats each question as though it were the last.

**Some things cannot be redone.** Money refunded in excess, a message sent to three thousand people, data deleted. For those, "redo" has no number.

That leads to the practical version. Instead of estimating chances, sort by **type**. Money, promises to the public, data about people, another team's work and anything with no way back go under "I ask first", even when you are certain. The rest you decide.

## The same week, with the agreement
Go through Caetana's calendar again with the three-column sheet.

| Day | How it went | With the agreement |
|---|---|---|
| Monday | asks about the colour | decides the colour and looks for gaps in the request with Nilo, for half an hour |
| Tuesday | asks about the wording | writes it and sends it to Nilo: "this is going out, tell me if anyone will find it odd" |
| Wednesday | asks about the folder | looks at where the other files live |
| Thursday | decides the difference in silence | takes the difference with a plan; carries on testing until the answer comes |
| Friday | learns of the rule in public | shows the swap with the rule already agreed |

That is three conversations instead of three questions and a fright. The first of them, with Nilo, yields the most: **the person who answers the public knows the gaps before there is a program**. Half an hour with him on Monday would probably have revealed the price difference. "Probably" is this lesson's inference: there is no measurement of it here.

# linhas
## The agreement, filled in and annotated
This is the sheet Rosângela and Caetana wrote that Friday, after a month of use.

| Column | What goes in | How the other person finds out |
|---|---|---|
| **I decide** | names, folders, colours from the house style, order of work, tests | no need |
| **I decide and tell** | wording the public reads, delays of up to two days, a new tool for my own use | one line in the team channel, the same day |
| **I ask first** | money, a date promised outside the team, buyers' data, another team's work, anything with no way back | a message with a plan and a time |
| **Not mine** | ticket prices, contracts with the theatres, who goes on the on-call rota | I take it to its owner |

Four details make the sheet work.

**The fourth row.** Saying what is not yours protects you as much as saying what is. Without it, within two months Caetana would be deciding the on-call rota because nobody else had.

**"The same day".** Telling people on Friday what you decided on Monday is stale news. By then the reader can do nothing with it.

**Examples, not principles.** "Important decisions" does not help, because everyone thinks they know which those are. "Delays of up to two days" does.

**A date for review.** They set thirty days. At the review, the notice wording moved down to "I decide", because Nilo had never changed anything. A sheet that only grows to the right has turned into control.

The idea of settling beforehand what always deserves a call also appears in the Canadian study, as a recommendation to medical schools: make explicit, for each stage, which kinds of situation always justify contacting the senior person [@kennedy2009, discussion]. The group proposes it and does not test it. The sheet above is this lesson's own model.

## The question with a plan, piece by piece
Read the mended message from the first pass again, now as someone about to write the next one.

| Piece | In Caetana's message | If it is missing |
|---|---|---|
| the fact | "the new show may be sold out" | the other person guesses the subject |
| two ways | hide, or show with a notice | it seems yours is the only one |
| your preference | "I prefer the notice" | the decision goes back to whoever knows less |
| the reason, with a source | what Nilo hears on the phone | it becomes taste against taste |
| the time | "by 10 a.m. tomorrow" | the answer comes next week |
| the cost of going back | "it is one line" | nobody knows whether a mistake is affordable |
| what carries on | "I am carrying on with the tests" | an idle day that nobody notices |

The fifth and sixth pieces go together. **Give silence the value of a yes only when going back is cheap.** If the swap touched money, the right sentence would be: "I will not go ahead without your answer; if it slips past Thursday, the date changes". It is harder, and it is honest.

## The person who answers also teaches how to ask
The other half of the sheet is missing: what the person running the team does with the question. Nancy Sturman and colleagues listened, in group discussions, to people training in general practice in Australia. The way a first question was received weighed heavily on the next ones. People went back to those who answered promptly, whom they saw as competent in the matter, and who did not belittle them in front of the patient [@sturman2020, abstract].

They are few people, nearly all from large cities [@sturman2020, limitations]. The message for Rosângela fits anywhere, though: the sheet does not work if each third-column question is met with a sigh. Agree the answer as well. "I will reply by the end of the day, even if only to say I do not know yet" is worth more than "you can call me about anything", which nobody knows how to use.

## The help that takes the part back
The agreement settles things with whoever runs the team. There is another relationship, less talked about.

Amadeu is the team's senior developer. Nobody argued harder for Caetana's promotion. In the second week she asks him to look at a piece of code. He looks, rewrites half of it that night, and in the morning sends: "I tidied it up a bit, it is cleaner now". So it is. Caetana thanks him and spends the afternoon trying to understand her own part.

The interests are generous on both sides. Amadeu wants to spare her an embarrassing delivery; showing the right way is how he looks after people. Caetana wants to answer for what is hers, and does not know how to say so to the man who helped her get there. And there is one interest nobody has voiced: if the part breaks on a Sunday, who will know how to mend it?

She has three ways out, and all three cost something.

- **Accept, and study the new code.** It keeps the friendship and earns a lesson. The price is that the part becomes theirs jointly, without that having been agreed, and the scene repeats itself the following month.
- **Undo what he changed.** It recovers the part. It costs the goodwill of a morning, and may throw away a real improvement.
- **Talk before touching the code.** "I learnt from what you changed, and I want to keep two things. When something breaks, the phone rings with me, and I need to recognise every line. Next time, will you show me the spot and let me change it?" It costs an awkward conversation, and Amadeu may be hurt.

Caetana chose the third. Amadeu was a little hurt, for the length of one lunch. Then he began to write questions in place of repairs. Nothing guarantees that it ends like this. What shifts the odds, in this lesson's reading, is the reason she gave: she did not speak of respect or territory, but of who picks up the phone when it breaks.

The other side deserves a defence too. There are times when whoever knows more must take the keyboard: tickets are being sold twice over, and the audience is at the door. In an emergency, help first and talk later. The trouble is the repair that arrives with no emergency and no warning.

# quebre
## Five ways of doing the old job under the new title
People who arrive seldom go wrong for want of technique. They go wrong because they carry on doing well what they already did. The five ways below are this lesson's model, and almost everyone passes through two or three.

1. **Asking for the next task.** You finish the screen and ask "what do I do now?". The part still has four open boxes. The new question is "what is missing before someone can use this?".
2. **Handing in code and calling it delivery.** Everything is ready and nobody has switched it on. The public still cannot swap shows.
3. **Settling everything without saying so.** That was Thursday's mistake. It looks like maturity and leaves hidden rules.
4. **Accepting the date that came ready-made.** "Can it be Friday?" "Sure." At the level below, the date was someone else's problem. Now it is a promise of yours. The subject continues in [aula:diaspleno].
5. **Becoming everyone's helper.** You know more than you did a year ago, people ask, and it feels good to answer. By the end of the week your part has not moved. The sum for that is in [aula:semanapleno].

The third and the first look like opposites and share a root: the person does not yet know how big the part is. That is why the same agreement cures both.

## The loss nobody mentions
It took Caetana three weeks to say to a friend: "I was better off before". It was not the work. It was having nobody tell her, every day, that it was good.

At the level below, praise came built into the process. Each reviewed task was a small mark. Over a six-week part, the process goes quiet, and the mind fills the silence with the worst guess. Add the end of the licence not to know, and the most praised person of last quarter feels like a fraud with a new badge.

Three things help, and none of them is advice to be more confident.

- **Split the part into pieces someone can use.** One piece live each week gives back the mark that vanished, and this time it comes from the people who use it.
- **Ask for the conversation that used to come ready-made.** "Fifteen minutes a month: what should I carry on doing, and what should change?" The person running the team often thinks that silence is already praise.
- **Name the loss.** Saying "I miss having someone check" is not asking to go back. It is information for whoever shares out the work.

::: limite When it is not the arrival
Sadness that does not lift, nights without sleep and a wish to disappear are not a rung on a career ladder. Go to a health service and, if you can, tell someone you trust. This lesson is about the ordinary discomfort of a new role.
:::

## Eliseu does not want to move up
Eliseu has been mid-level for nine years at the same company. He knows the seating plan of every theatre in the city, delivers what he promises, and leaves at five to collect his granddaughter. Every year someone asks when he will become a senior. Every year he answers that he will not.

The people around him have theories. "He has got comfortable." "He is afraid." Nobody has asked what Eliseu gains by staying: he likes the making, and he does not want the phone in the small hours.

Research has a name for people who stay a long time at one level: **career plateau**. A review of forty years, with 72 sources, found the picture you might expect. People who see themselves on a plateau generally report less satisfaction and more wish to leave [@yang2019, abstract]. But the review separates two plateaus that corridor talk mixes up.

::: definicao Title plateau and content plateau
On a **title plateau**, the person expects no further promotion. On a **content plateau**, the work has stopped bringing anything new. They may come together or apart [@yang2019, abstract].
:::

And it brings three findings that speak for Eliseu.

**Wanting it matters.** The title plateau weighed more on those who wanted the promotion [@yang2019, p. 18 of the manuscript]. For someone who does not, its absence is only a fact.

**Challenge protects.** People who were given interesting work felt the effect of not moving up less [@yang2019, p. 19 of the manuscript].

**Broken expectations hurt.** In a smaller study, with 87 people followed for eight months, part of the damage ran through the distance between what the person expected and what came. Only the content plateau went directly with lower satisfaction [@yang2018, abstract].

Staying is a legitimate choice, and it has a price. The pay for the level stops somewhere. Technology changes, and someone who does only what they already know may wake up on a content plateau without having chosen it. If you want to stay, say so aloud and negotiate the other half: "I do not want the senior post. I want, once a year, a subject I have never worked on". And whoever runs the team can offer something rare in return: they can stop treating the answer as a phase.

## When the company gives the title and not the part
So far the fault has seemed to lie with the person arriving. Often it does not.

There are places where a promotion changes the badge and the pay, and the person goes on receiving tasks with the way laid out. Others hand over the part and reopen each decision at the Thursday meeting. There is also the reverse: the whole part arrives without the title, for a year, with a promise that it "will come through".

One test serves all three. Take the six boxes in the drawing and write in each one who decided during your last delivery. If your name appears in only one, you changed title and not work. If it appears in five and your pay belongs to another level, you changed work and not title. In both cases the sheet is the start of a dated conversation, and not an accusation. How to gather that evidence is the subject of [aula:dossiepleno].

::: debate Is the problem yours or the house's?
On one side: a person has to occupy the space, and someone who waits for permission for everything never arrives. On the other: Aghion and Tirole remind us that real authority depends on what others allow to happen. If the holder of the right to decide reopens everything, initiative does not pay, and ceasing to propose is a rational reply [@aghion1997, p. 3]. This lesson settles for the practical order: occupy it for six weeks, telling people and keeping a record. If decisions still come back after that, the subject is no longer your attitude.
:::

## What these studies do not say
Almost everything measured in this lesson comes from hospitals, customer service and samples from many occupations. Only Mayara Souza's thesis looked at software teams. We looked for a study following developers through the passage from junior to mid-level, before and after, and did not find one in this search. It may exist.

Carrying medicine over to software also calls for care. In a hospital, training has stages, exams and compulsory supervision. In a company, "mid-level" is a name each house defines for itself. There is one likeness that justifies the use: in both places, a person starts deciding with nobody at their side, and has to choose when to call.

# agora
## Exercises
::: exercicio 1. Find the gaps
The request says: "People who bought a half-price ticket need to be able to swap shows". In Brazil, a half-price ticket is a discount for people entitled to it, such as students, with proof. Write down four things the request does not say, and the column of the agreement each one belongs in.
:::
::: solucao
Four possible ones, among others. (1) Does the proof have to be shown again for the new show? A legal rule is involved: I ask first, and I ask whoever handles legal matters. (2) If the half-price seats for the new show have run out, may the person swap by paying the difference? Money: I ask first. (3) Does the button wording change for half-price buyers? I decide and tell. (4) What is the field that stores the ticket type called? I decide.

Marking from 0 to 5: one point for each real gap, up to four; one point if at least one went to someone outside the team. A list made only of screen details is worth two at most.
:::

::: exercicio 2. Do the sum again
Asking someone in another time zone costs 15 minutes of work and a day of waiting, during which you get through half of what you otherwise would. A day has 480 minutes. A choice takes 90 minutes to redo. At what chance of being wrong does the question start to pay?
:::
::: solucao
The question costs $15 + 480/2 = 255$ minutes. The greatest loss, if you are certainly wrong, is 90. Since $255 > 90$, the question does not pay at any chance: decide, tell, and leave the way back ready. The sum changes if you have other work to do while you wait. Then the cost goes back to 15 minutes, and it turns at $15/90$, about 17%. **Having a second piece ready to work on makes your questions cheaper.**
:::

::: exercicio 3. Reply to Amadeu
It is nine in the morning. You open the computer and read: "I tidied up your code last night, it is cleaner now". Delivery is on Thursday. Write or record your reply, in no more than five sentences.
:::
::: solucao
One possible reply: "Thank you for looking so carefully. I like how you separated the calculation of the difference; I will keep that. I need to recognise every line, because if it breaks on Sunday I am the one who answers. Can we go through the other two changes together at ten, for fifteen minutes? Next time, show me the spot and I will change it."

Marking from 0 to 5. One point for thanking him for something specific. One for saying what stays. Two for explaining the reason without accusing. One for proposing how to do it next time, with an hour. Take off two points for "no problem!" with the anger kept inside, and also for "please do not touch my code": both sentences hide the reason.
:::

## A case to work through slowly
You became mid-level a month ago. The person running the team has left, and the new one starts in three weeks. Your three-column agreement was with the one who left. In your third column there are two open decisions: what to do with people who swapped once and want to swap again, and the date that sales has already announced to the theatres, ten days earlier than you think possible. A senior colleague says: "go on, decide, everyone trusts you". Write what you do about each of the two, whom you talk to and what you put on record.

::: solucao One reading, and the criteria
More than one answer can be defended. A good one separates the two decisions.

The **second swap** is a rule for the public and, for now, there is a way back: you can start with "one swap per ticket" and loosen it later. You can put that to Nilo and to someone in sales, write down who agreed, and set a date for the new team lead to review it. Starting strict is the side from which it hurts least to return.

The **date** is a promise another area has already made. "Go on, decide" gives nobody the right to change it. The way forward is to find who answers for the team while the post is vacant and bring what fits into the announced date, what does not, and what changes if it stays. Without an answer, the announced date stands, and the risk is written down with the name of the person who was told.

Marking from 0 to 5: one point for separating the two by whether there is a way back; one for talking to the person who lives with the consequence; one for finding who has the right to decide during the vacancy; one for a record with a review date; one for saying what remains unanswered. Zero for settling the date alone, and for waiting three weeks in silence.
:::

## To use on Monday
1. Write the three columns for your current part, with two examples in each. Add the fourth: what is not yours.
2. Show it to whoever runs the team and ask: "what is in the wrong column?".
3. Find the person who answers the public and ask for half an hour: "what will people ask about this?".
4. Ask three colleagues: "is anything of yours waiting for me?". Note the answers that surprise you.
5. Put the review of the sheet in the calendar, thirty days from now.

## A small piece of research that fits into one semester
**Question:** which questions do new mid-level people stop asking, and what do they cost? **Method:** a four-week diary kept by ten to fifteen recently promoted people, from at least three companies. Each time someone decides alone or thinks of asking, they note the subject, what they did and why. Then one interview each. **Comparison:** silent choices that had to be redone and those that did not. **Threats:** the diary changes behaviour, as the Canadian study itself fears of observation; and people who agree to take part may already ask more. Data about work calls for consent, and for care that managers do not read individual answers.

# lembrar
## What is firm, what is a hint and what belongs to the lesson
| Statement | Standing |
|---|---|
| People in training weigh their own credibility when asking for help | carefully described in hospitals [@kennedy2009, results]; plausible elsewhere |
| More supervision in the room lowers the sense of autonomy | measured in one trial, in one hospital [@finn2018, abstract] |
| More supervision in the room lowers errors | not shown in that trial; not ruled out either |
| Asking in order to learn goes with better ratings than asking for the finished answer | one field study and three experiments [@liu2021, abstract] |
| Staying at one level is harmful | depends on wanting to move up and on the work having something new in it [@yang2019, p. 18 and 19 of the manuscript] |
| Three columns prevent surprises | a practice proposed by this lesson; nobody has tested it here |

## One step up
A senior reads Caetana's Friday and asks where else there are rules written by someone who did not know they were writing a rule. The interest moves from the part to the system.

People who run the company read something else. The company promoted Caetana on a Monday and did not set aside a single hour to say what changed. The director who promotes ten people a year produces ten Fridays like that one, and usually hears of them as each person's "lack of maturity". If three newly promoted people trip at the same spot, the spot is not in them. A question for the next directors' meeting: **who talks to a promoted person in the first week, and what must that conversation leave in writing?**

## What is still open
**How long does the arrival last?** Lessons speak of ninety days by convention. We found no measurement for this passage in software.

**Do three columns work with any team lead?** With someone who changes their mind every week, the sheet may become evidence against the person who wrote it. It would help to compare teams with and without the agreement, drawing lots for who starts first.

**Do artificial intelligence assistants change what people ask?** A question put to a program spends no credibility in front of anyone, and that may help people who are afraid to ask. It may also bury for good the rule that only Nilo knew. It stands as this lesson's hypothesis.

## What would make this lesson change its advice
An experiment in software teams showing that a written agreement slows people down without reducing rework. Or a measurement showing that people who decide in silence and correct later end up in the same place, at lower cost to others. Until then, the advice rests on a small sum, on studies from other fields and on the experience of people who have sat where Nilo sat.

## Take this with you
- A whole part includes the gaps in the request and the weeks after delivery.
- Sort by type, not by confidence: money, promises, data about people, other people's work and things with no way back call for a conversation.
- Bring a plan along with the question. Silence counts as a yes only when going back is cheap.
- Ask who is waiting for you. Many people do not know the answer.
- Staying at a level is a choice. Choose it with interesting work inside.
