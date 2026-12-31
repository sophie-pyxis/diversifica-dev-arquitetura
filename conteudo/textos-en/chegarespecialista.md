# ideia
## One rung, two jobs, and neither is management
In the first pass, Damião and Iara were announced on the same day and tripped on opposite sides. He went on solving the hardest things. She became the general help desk. Both made the same mistake: they carried the old work into the new role.

::: definicao Specialist and tech lead, in this lesson
A **specialist** answers for a hard subject that several teams use. What people expect is depth, and an honest word about where it ends. A **tech lead** answers for the technical direction of **one** team: the standard, the reviews, how the hard work is shared out. Neither hires, appraises, sets pay or approves leave.
:::

The definition belongs to the lesson. The market uses both names very freely, so it is worth asking about the content before celebrating the title.

| Question | Specialist | Tech lead |
|---|---|---|
| Answers for what? | A subject | A team |
| Who comes to them? | People from many teams | Their own team, and those who depend on it |
| What do they decide? | How to measure, what is safe to claim | Standard, technical order, who takes what |
| What do they not decide? | Whether a team will use it, and when | Product priority, leave, appraisal |
| When does it go wrong? | They become an oracle, or general help | They become a bottleneck, or a messenger |
| Proof that it goes well | Someone else knows how to check | The team decides well without them |

## Four places draw the boundary in four ways
**A practice book.** Will Larson interviewed people in senior technical jobs and described the tech lead as the one who guides a team's approach and execution, beside a manager. He adds two useful cautions. In some companies tech lead is a title; in others it is a role someone holds for a while. And it is common to hold the role without the reach expected of a staff engineer [@larson2020, chapter "Staff engineer archetypes"]. In the same book, one interviewee separates two profiles at the company where he worked: the one who coordinates and shares out, and the one who dives into a subject almost nobody else could solve.

**A university.** In 2026, Princeton published the career ladder of its research software engineering group. The individual path climbs to a certain level and splits there. Those who go on as team leads get **less** formal responsibility for domain expertise, engineering and study, because the time goes to setting scope, looking after milestones and guiding people. It is a calculated reduction, written into the job description [@cosden2026, p. 4]. There, the team lead also officially manages up to three people. Our tech lead does not.

**An industry.** Simone Spiegler, Christoph Heinecke and Stefan Wagner listened to 75 practitioners from eleven divisions of Bosch. They found nine leadership roles that start with one person and pass to the team as it matures. What helps the passage is an empty space and a supportive climate. What hinders it is role conflict [@spiegler2021]. The study is about whoever runs the agile method, not about tech leads. What we borrow is the movement: leading well, there, includes handing over pieces of leadership.

**A neighbouring profession.** Eli Cohen and Ira Gordon, writing about artificial intelligence in veterinary radiology, ask for specialists to follow these systems from start to finish, from development to use [@cohen2022, section 5]. It is a good description of Iara's work. She is not called at the end to stamp something. She is on the path.

All four agree on one thing: part of the role **leaves**. An announcement that only adds is incomplete.

## Where this meets the neighbouring lessons
Choosing between management and a technical path is in [aula:trilhas2]. What a manager does is in [aula:gestor]. The shapes of staff and principal are in [aula:arquetipos]. Passing a decision on, with its levels, is in [aula:delegar]. And the risk of one person knowing everything is in [aula:pessoachave]. What stays here is the passage: what changes on the day you stop being a senior and receive one of these two names.

# imagine
## The choir is right about the choice and hides the conductor
**Where it is right.** Soloist and section leader are two forms of excellence, and neither is a step towards the other. Both people go on singing. And the section leader's temptation is real: covering the others' wrong entry with your own voice works that night, and the next rehearsal starts from the same place.

**Where it misleads.** In a choir, the score already exists. In Damião's team, part of the work is deciding what is written on it. And the soloist rehearses alone, while Iara depends on Noemi, the radiologist, to know whether she got it right.

**What it hides.** Someone chose the two names. The story does not say who else sang well and stayed in the section, or what that person was told. We will come back to them.

# preveja
## "People who know a lot are good at estimating a learner's time"
Quitéria would take 14 hours. Damião, without asking, would have said six.

Pamela Hinds tested this prediction in two studies. People with high, medium and low experience estimated how long a beginner would take over a complex task. Those who knew more predicted **worse**, on the low side. Techniques designed to correct the error helped that group little. People with intermediate experience may be the most accurate [@hinds1999].

For a tech lead, the consequence is practical. The time you imagine for someone else carries your own hand in it. Ask them, and ask whoever learned it recently. On Damião's team, the best estimate about Quitéria may come from Heitor, who worked on the ward screens six months ago.

For a specialist, the same mistake shows up in writing. The sentence Iara finds obvious is the one reception does not understand.

## "The title changes, and I change with it"
Herminia Ibarra followed professionals moving into more senior roles. They did not put on the new identity all at once. They watched models, tried provisional versions of themselves, and judged each attempt by what they felt and by what others gave back [@ibarra1999].

Todd Maurer and Manuel London thought about people who leave individual work to lead in organisations that value invention. They describe a scale: change little, add elements of leadership, or be transformed completely. And they warn that policies made to encourage technical excellence can **hold back** that change [@maurer2015]. It is a theory article, with no measurement.

Translated to Pedra Alta: if the hospital goes on rewarding whoever fixes the hardest bug, Damião will go on fixing. The role sheet loses to the praise.

## "They will notice what I do"
This often fails, and we have a Brazilian portrait of it. Mayara Souza studied two software teams in a thesis at the Federal University of Pernambuco, with 32 interviews, documents and observation [@souza2026, p. 8]. In one of them, the person who coordinated said their work depended on the whole team's work, and the other way round: answering questions, unblocking, following up. Most of the people who programmed mentioned no link with that person at all [@souza2026, p. 87].

Nobody there was lying. Support that works disappears from the view of whoever receives it. It is one case, not a rate. It serves as a warning: at the end of the first month, ask the team what has changed, instead of assuming they saw it.

# rodar
## Teaching costs more hours, and only sometimes pays back in hours
In the short part, fixing it alone cost 9 hours, and fixing it while teaching cost 18. People who defend the second option usually say "it pays off in the long run". Do the sum before repeating the sentence.

::: teorema When teaching pays off
Let $s$ be the time the experienced person takes alone. The first time, the learner spends $a$ and the experienced person spends $b$ beside them. Afterwards, the learner solves it in $c$. If the problem appears $n$ times, teaching costs fewer total hours when $c < s$ and
$$ n > \frac{a + b - c}{s - c} $$
If $c \ge s$, teaching never pays off in total hours, unless it was already cheaper the first time.
:::

::: demonstracao
Always solving it alone costs $ns$. Teaching costs $a+b$ the first time and $c$ in each of the $n-1$ that follow: $a + b + (n-1)c$. The difference between teaching and solving is $a + b - c - n(s-c)$. If $s > c$, it becomes negative exactly when $n$ passes $(a+b-c)/(s-c)$. If $s \le c$, the term $-n(s-c)$ does not fall with $n$, and the difference never drops below its first-time value, which is $a+b-s$.
:::

With the Pedra Alta figures, $s = 9$, $a = 14$, $b = 4$ and, say, $c = 8$. The threshold is $(14+4-8)/(9-8) = 10$. In total hours, teaching Quitéria only wins on the **eleventh** time. Anyone who promised the manager quick savings is heading for embarrassment.

So why teach? Because an hour is not worth the same at every desk. While Damião fixes, reviews stop and people wait. Suppose each hour of his costs the team $w$ hours. Solving it alone costs $9wn$. Teaching costs $14 + 4w + 8(n-1)$.

| Times the bug appears | Teaching wins if each hour of Damião's is worth more than |
|---|---|
| 1 | 2.80 team hours |
| 2 | 1.57 |
| 3 | 1.30 |
| 10 | 1.00 |

The question is no longer "do I believe in teaching?" but "how many people are standing still behind me?". On Tuesday, four people were waiting. That week, the sum was clear. In a quiet month, with a bug that never returns, fixing it alone may be right.

::: limite What the sum leaves out
It does not count the day Damião is on leave, Quitéria's taste for that work, or the risk to the animal while the repair takes longer. The figures are invented. It is useful for taking the argument out of the realm of virtue, not for deciding on its own.
:::

## The specialist has a different sum: how often the same question
Iara answered 11 spreadsheet questions in one day. At 20 minutes each, that was 3 hours and 40 minutes. Suppose a help page takes 3 hours to write and settles 7 out of every 11 questions. It saves 2 hours and 20 minutes per batch of 11. By the second batch, it has paid for itself.

The same sum applies to her own subject. The question "can I trust the model when it says this is not urgent?" comes from emergency, from the clinic and from reception. Answered three times out loud, it gets three versions. Written once, with a date and a limit, it gets one.

```svg alt="Three boxes from top to bottom: what only the new role does stays with you; what someone can learn is handed over, with you beside them; what belonged to the old role leaves your desk" legenda="The first week's triage. Read from top to bottom and put each task in a box. If the third is empty, the role has not changed yet."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><rect x="30" y="8" width="340" height="52" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="30" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Stays with you</text><text x="200" y="50" font-size="15" text-anchor="middle" fill="#e6edf3">what only the new role does</text><path d="M200 60v16" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="30" y="76" width="340" height="52" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="98" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Handed over, you beside</text><text x="200" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">what someone can learn</text><path d="M200 128v16" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="30" y="144" width="340" height="52" rx="12" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="166" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Leaves your desk</text><text x="200" y="186" font-size="15" text-anchor="middle" fill="#e6edf3">what the old role did</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M200 60V144"/></circle></svg>
```

# linhas
## The role sheet, with comments
This is the version Celeste, Damião, Iara and Samara settled in the second week. The content is invented; the form is there to copy.

| Line | Damião, tech lead | Iara, specialist |
|---|---|---|
| Becomes mine | The team's standard, reviews, who takes the hard work | Measuring the model, writing its limits, teaching people to check |
| Stops being mine | The hardest fix, by reflex | Spreadsheets and loose tasks |
| Remains mine | Programming a small part | Programming the model's tests |
| I do not decide | Priority, leave, appraisal | Clinical report, purchase, emergency queue |
| Who decides with me | The team, on the standard | Noemi, on what counts as a serious error |
| If I am away | Quitéria reviews, Samara breaks ties | Noemi checks with the script |
| We review it in | 30 days | 30 days |

**"Stops being mine" is the line people skip.** Without it, the newcomer's week holds the old role plus the new one. Ask someone to read that line aloud.

**"Remains mine" protects against the opposite excess.** A tech lead who stops programming overnight loses touch with what they ask of others. A little, on something that blocks nobody, is usually better than nothing. This is practical advice, not a research result.

**"I do not decide" is the most political line.** It protects Celeste, who does not want a second manager on the team, and it protects Damião from being held to a promise he did not make. Writing the limit beforehand costs a sentence. Discovering it in a meeting costs a relationship.

## The tech lead and the manager are a pair, and pairs need an agreement
Celeste looks after the people, the budget and the order of what the hospital asks for. Damião looks after how the team builds. The boundary looks clean on the sheet and turns cloudy in four situations, all of them from the first month.

| Situation | Damião's temptation | Celeste's temptation | A possible agreement |
|---|---|---|---|
| Someone delivers less | Judge the person by the reviews | Ask him for a mark | He describes facts of the work; she talks and appraises |
| The date is tight | Promise on the team's behalf | Fix the date without asking | She brings the request, he brings the cost, and the date comes from both |
| Two people fight in a review | Rule on who is right | Treat it as a technical sulk | He decides the standard; she looks after the relationship |
| There is a vacancy | Choose alone | Hire without hearing the team | He tests the craft; she decides and answers for it |

The third line deserves attention. A fight about the name of a variable may be only that. It may also be the visible part of an old disrespect. If Damião decides the name and walks away, the second part goes on. If Celeste treats it all as relationship, the code has no answer. Both need to look, each at their own half.

**One short conversation a week** holds most of this. Fifteen minutes, three questions: what will you tell the team this week that affects me? What am I about to decide that affects you? Who is too quiet?

The specialist has a less obvious pair. Iara reports to a manager, but the person who uses her work is Noemi, in radiology, and the people who want results are the hospital's leaders. With no agreement, she receives three priorities. The role sheet has to say **who breaks the tie**.

## What an X-ray of six people shows
Ann Thompson and Suzanne Henwood interviewed six Australian radiography professionals who came to run a department without leaving the examinations. They did technical work for 60% to 90% of their time [@thompson2016]. It is the closest portrait of a double role we found in a hospital, with three warnings: it is six people, in the private sector, and their job included managing staff, which Damião's does not.

- All of them had, at some point in their careers, come to the job by an informal route: an invitation, a temporary cover that stayed.
- None had an organised induction. Several asked for a job description and received something vague.
- Five of the six met resistance from someone on the team. One of the reasons was having been passed over for the post.
- One described taking care not to look as if he was dodging technical work when he was busy with paperwork.

Read the last item again. Damião's guilt on Wednesday, writing a rule while the others programmed, has company. It is part of the passage, not a sign that he took the wrong role.

## Specialism too has a part people forget to value
A group from universities in the United States asked, in 2025, what defines a specialist in veterinary diagnostic imaging. Eighty people answered, almost all already specialists. The rule was to keep whatever at least 70% considered important [@noyes2026, table 3].

```svg alt="Bars. Anatomy, 100%. Clear reports, 100%. Teaching peers and residents, 69%. Taking part in associations, 35%. The study's cut-off was 70%" legenda="How many of the 80 people thought each ability important or very important. Teaching fell one point below the cut-off. Data from Noyes and colleagues, 2026."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3">Anatomy</text><rect x="14" y="31" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="31" width="290" height="15" rx="7" fill="#6aaeff"/><text x="386" y="44" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">100%</text><text x="14" y="72" font-size="15" text-anchor="start" fill="#e6edf3">Clear reports</text><rect x="14" y="79" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="79" width="290" height="15" rx="7" fill="#6aaeff"/><text x="386" y="92" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">100%</text><text x="14" y="120" font-size="15" text-anchor="start" fill="#e6edf3">Teaching peers and residents</text><rect x="14" y="127" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="127" width="200" height="15" rx="7" fill="#facc15"/><text x="386" y="140" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">69%</text><text x="14" y="168" font-size="15" text-anchor="start" fill="#e6edf3">Taking part in associations</text><rect x="14" y="175" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="175" width="102" height="15" rx="7" fill="#fb8b8b"/><text x="386" y="188" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">35%</text><text x="200" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">the study&#x27;s cut-off: 70%</text></svg>
```

Knowing anatomy and writing a clear report reached 100%. Teaching peers and residents reached 69%: one point below the cut-off. The group running the study discussed it and kept teaching on the final list, as the last of the 30 abilities. Taking part in associations, at 35%, was dropped.

Do not conclude that specialists despise teaching. Almost seven in ten thought it important. Conclude something more modest: when you ask specialists what defines their craft, knowing comes before passing on. If your company's ladder asks for both, someone has to say so out loud, because the profession will not.

## How much to stay hands-on: three ways seen in nursing
Damião asks how many hours of code he should keep. Nobody has the number. Nursing, which has discussed the same doubt for decades, at least has the formats. The review by Subashini Siwan and colleagues gathered, from two of its 49 studies, three ways for a manager to stay close to care [@siwan2026, section 4.2]:

1. **Be part of the rota**, with her own patients, like anyone else on the team.
2. **Keep a focus on care without counting in the rota**: she steps in when needed, and the shift does not depend on her.
3. **Support in a crisis**, and on an ordinary day look after operations, or standards and protocols.

Translated to the team, with this lesson's reading. In the first way, Damião takes tasks from the plan, and his delay delays everyone. In the third, he writes standards and touches the code only during a fire, and the team may learn that a fire is how to get his attention. In the study, the manager on the rota was the most accessible; the one in a support role, the least involved in care. The second usually serves a newcomer better: small, useful tasks off the critical path, and time to sit beside people.

The translation has a hole in it. Those managers had staff and a budget. And the same review says little is known yet about how they decide, day by day, between one side and the other.

For Iara, the question is different: how much of the time is **study**, and how much is answering? A specialist who only answers lives on what she learned before. One who only studies finds out late that nobody uses what she knows.

## The loss nobody mentions
There are three losses, and naming them helps.

1. **The quick return.** A bug fixed at 3 pm gives joy at 3 pm. A standard that prevented ten bugs gives silence, in some month or other.
2. **A clear measure of yourself.** Before, Damião knew he was good because he solved things. Now the result passes through other people's hands, and he has no thermometer.
3. **Part of a friendship.** Those who had lunch with you as an equal start to weigh their words. In the Australian study, one person said former peers had changed towards him, although he felt the same [@thompson2016].

None of this appears in the congratulations message. Whoever announces the role can say: "you will miss some things; come and tell me which".

# quebre
## The model nobody had checked
The worst outcome for Iara is not a wrong prediction. It is letting the hospital think someone has checked.

A university hospital in the United States tested, on 38,455 hospital stays, a commercial sepsis alert already used in hundreds of hospitals. The alert separated the cases far less well than its maker had reported. It missed 67% of the patients with the condition and still fired in 18% of all stays [@wong2021]. The figures come from human medicine, one hospital and one version of that product.

In veterinary medicine the ground is less protected. David Brundage examined the public documentation of 71 clinical products with artificial intelligence sold in North America. For 45 of them, he found **none** of the transparency items he was looking for. Only one stated the species, breed, age and sex of the animals used in training [@brundage2026]. He looked only at what was public; a supplier may tell buyers more.

Iara's work is born in that gap. The most valuable sentence she wrote in the first week was "the model has never been tested on rabbits". It solved nothing. It stopped silence from being read as a guarantee.

## The specialist who stops seeing
Erik Dane proposed that experience in a domain can stiffen the patterns a person thinks with. They get better at the familiar and worse at seeing what has changed. In the same article he argues that this is not destiny: it depends on whether the environment changes and whether the person keeps some attention outside their subject [@dane2010]. It is theory, not a measurement.

For both paths the antidote is similar and cheap. The specialist arranges a conversation with someone from another area in which she asks questions and gives no answers. The tech lead asks whoever arrived most recently to point out what looks strange in the standard.

## The machine that writes code changes both roles
In 2026, many of the changes that reach review were written with help from artificial intelligence. Kaia Newman and colleagues, from Carnegie Mellon and Microsoft, interviewed 24 people and collected 2,590 survey responses. Of the 322 who answered about what had changed, 71% said review had moved up to questions of design and intent. And 62% said it felt **less** like a chance to mentor someone [@newman2026, p. 8, 12]. These are perceptions, in a single large software company.

Read the two numbers together. The tech lead discusses higher things with less teaching in the conversation. Someone who wrote with the machine sometimes cannot explain the passage, and review stops being the place where Quitéria learned from Damião. If that was how you developed people, it has to be put back somewhere else: sitting together, sketching first, asking the person to explain the change aloud.

Dana Feng, Bhada Yun and April Yi Wang reached something similar with a small group, ten experienced people and ten beginners. The experienced keep control by delegating to the machine in great detail. The beginners swing between trusting too much and avoiding it [@feng2026, p. 1]. The ability to detail a request came from years without the machine. It is one more reason why teaching should not depend on review alone.

For the specialist, the change is different. Questions that used to reach Iara now go to an assistant, which answers with confidence and without knowing that the hospital treats rabbits. Her value shifts: less answering, more **saying when the ready answer does not apply**. The neighbouring subject, of people using the machine in their own work, is in [aula:usoia].

## The colleague who wanted it too
Go back to Samara. She has been there longer, she wrote the dosing module, and she heard Damião's name at the same time as everyone else.

**What she may be defending.** A place she thought was hers. The module, which someone can now order changed. And a fair question: why him?

**What Damião may be defending.** A new authority that feels fragile. The wish to be liked by those who were his peers until yesterday.

**What Celeste defends.** The choice she made, and did not explain to Samara before the announcement. Notice: of the three, she is the only one who could have prevented the scene.

Damião has three reasonable paths, and none is free.

- **Act as if nothing had happened.** It saves a conversation. Samara concludes that he did not notice, or that he noticed and lacked the courage.
- **Talk to her the same day, alone.** He says he knows she wanted it, does not apologise for being chosen and does not promise what he does not control. It costs the discomfort and the risk of hearing something hard.
- **Ask Celeste to sort it out.** Sometimes this is right, because the choice was hers. If it is the first reaction, Damião begins the role by showing that conflict goes up the stairs.

The lesson chooses the second, followed by the third: he talks to Samara and tells Celeste that **she** owes an explanation. The Australian study gives a reason not to feign surprise: five of the six people met this resistance [@thompson2016].

One difficult sentence remains. "I want the rule to go out under your name" may sound like a consolation prize. It only works if it is true: Samara did write half the rule. If she had not, the sentence would be a small lie with good intentions, and she would know.

And if the choice followed a pattern, in which the same people are always passed over because of who they are? Then it is not for Damião to smooth over. It belongs in the organisation's formal channel, on the record.

## Someone from outside arrives with a different handicap
Damião was already on the team. What if they had hired someone? A person from outside does not have the Samara problem with a former peer, and has three others.

They do not know why the strange standard exists. They have no history of helping to draw on when they ask for something hard. And they tend to bring the standard of the previous place, which worked there. [aula:noventastaff] treats these three with studies.

Someone promoted from inside runs the opposite risk: they know the place so well that nothing looks strange any more. Damião has lived for two years with a weight field that has no unit. It took a resident asking "is this grams or kilos?" for the rule to be born. If you come from inside, your first task is to borrow the eyes of whoever arrived yesterday.

## Signs that you have gone back to the old role
Nobody goes back on purpose. You go back on a rushed afternoon. These signs are the lesson's, drawn from practice, and are good for a look on Friday:

- your best news of the week is something **you** did, not something someone else has started to do;
- more than two reviews have been waiting for you for more than a day;
- someone has written "when you have a moment" for the third time;
- you knew the answer to everything you were asked, and nobody brought you a new question;
- if you are the specialist, you went the whole week without opening the subject you answer for.

One sign is a bad week. Three, for three weeks, are a role that has not changed. Take your manager the facts, not the guilt: "over the last three weeks, 12 of my 40 hours went on fixes; I need help deciding what to drop".

## Those who do not want to go up
Olavo has looked after the hospital's bookings and billing for nine years. When asked whether he wanted to be the specialist, he said no. He likes to close the computer at 5 pm and to solve problems the size of one day.

Staying is a legitimate choice. It needs no medical, family or philosophical justification. Three precautions make the choice honest on both sides:

1. **Say what you still want.** "I do not want the role, and I do want to go on learning about billing."
2. **Ask what staying costs here.** In some companies pay has a ceiling per rung. It is better to know beforehand.
3. **Do not do the role without the name.** If everyone asks Olavo and nobody records it, he is already a specialist, for free. The subject is in [aula:arquetipos] and [aula:pessoachave].

A ladder that respects only those who climb soon loses the people who hold the place up.

## One rung up
Someone at **staff** level would look at the week in Pedra Alta and see a problem between teams: the weight rule was born in patient records, but the pharmacy and the laboratory record weight too. If each writes its own, the hospital will have three. The invitation to write a single one is work of the next rung, and is in [aula:chegarstaff].

Those who **run** the hospital should read their own announcement. It was the leadership that wrote "from now on they approve any technology decision", in a four-line text sent in a hurry. The queue that appeared the following week was born there, not in any clumsiness of the two. And it was the leadership that praised, in public, at Monday's meeting, "the person who saved the ward". As long as the applause goes to the fix, the role sheet will be only paper.

## When the title appears in a job advert
Both names change meaning from one company to the next. Five questions, asked calmly in conversation, show what is behind them:

- **How many people will I guide, and who appraises them?** If the answer is "you", it is a management job with a technical name.
- **What did the last person in this role stop doing when they took it?** Silence here means nothing left.
- **Who decides when the manager and I disagree?** This covers dates and standards.
- **For the specialist: which company decision changed, in the last year, because of this subject?** If none did, they may want a name to show.
- **Does the role have its own pay band, or is it a hat?** Both answers are acceptable. Finding out later is not.

The last question has a side this lesson does not settle. In Brazil, taking on the tasks of another job with no change of contract or pay may raise employment questions, and the answer depends on the case. Keep in writing what you were asked to do and since when. If in doubt, go to the people department, the union or a lawyer, before signing and before refusing.

```svg alt="Two columns. All through them: five people ask, two answer, questions wait, nobody learns. Each in their place: standard with Damião, model with Iara, task with whoever did it, leave does not stop the team" legenda="The left is Monday's announcement. The right is the corrected one. Count how many questions still pass through the same two people."
<svg viewBox="0 0 400 172" font-family="system-ui"><rect width="400" height="172" fill="#0f1419"/><rect x="8" y="10" width="188" height="148" rx="12" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="102" y="36" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">All through them</text><text x="102" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">5 people ask</text><text x="102" y="88" font-size="15" text-anchor="middle" fill="#e6edf3">2 answer</text><text x="102" y="112" font-size="15" text-anchor="middle" fill="#e6edf3">questions wait</text><text x="102" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">nobody learns</text><rect x="204" y="10" width="188" height="148" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="298" y="36" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Each in their place</text><text x="298" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">standard: Damião</text><text x="298" y="88" font-size="15" text-anchor="middle" fill="#e6edf3">model: Iara</text><text x="298" y="112" font-size="15" text-anchor="middle" fill="#e6edf3">task: whoever did it</text><text x="298" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">leave stops nothing</text></svg>
```

# agora
## A script for your first fortnight
**Before the announcement,** ask to read the text. Look for what it says is **not** yours. If it says nothing, propose a sentence.

**On the first day,** talk to whoever also wanted the place. Alone, with no apology and no promise.

**In the first week,** write each task in one of three columns: new role, old role, not sure. On Friday, take the sheet to your manager.

**In the second week,** settle the role sheet with its seven lines. Book the review.

**On any day,** before taking the hardest problem, ask: is there danger now? If there is, solve it. If not, who could learn?

## The blank sheet
| Line | Write here |
|---|---|
| Becomes mine | |
| Stops being mine | |
| Remains mine | |
| I do not decide | |
| Who decides with me | |
| If I am away | |
| We review it in | |

## Exercises
::: exercicio 1. Classify and correct
A tech lead of another hospital team noted her week: reviewed 6 changes; fixed at night a bug only she understood; decided, alone, to replace the date library; showed a new colleague how to test; refused someone's leave because the deadline was tight. Say what belongs to the new role, what belongs to the old one and what is not hers. Correct two lines.
:::
::: solucao
New role: reviewing and showing how to test. Old role: the night-time fix. It may have been necessary; what is missing is the next step, someone else learning it. Replacing the library is a matter of standards, and so hers, but deciding alone wastes what the team knows. Leave is not hers, in any case.

Two possible corrections: "I proposed replacing the library, listened to the team for two days and recorded the reason"; "I told the manager that the deadline and the leave clash, and she decided".

**Marking from 0 to 5.** One point per line correctly classified, up to three. One point for seeing that the fix may have been right that night. One point for saying that leave belongs to the manager without blaming the person.
:::

::: exercicio 2. Redo the sum with other figures
A tech lead fixes something in 5 hours. A colleague would take 9 the first time, with him beside her for 3, and then 6 alone. In total hours, when does teaching pay off? And if each of his hours is worth two of the team's and the problem appears twice?
:::
::: solucao
Here $c = 6$ is larger than $s = 5$. In total hours, teaching **never** pays off: she will stay slower than him.

With a weight of 2 and two occurrences, solving it alone costs $2 \times 5 \times 2 = 20$. Teaching costs $9 + 3 \times 2 + 6 = 21$. It still loses, by one hour. With three occurrences it is 30 against 27, and teaching wins.

A complete answer adds what the sum cannot see: if he goes on leave, the cost of nobody knowing may be far more than one hour.
:::

::: exercicio 3. Write the message to the person who stayed
Write, in up to six sentences, what Celeste should have told Samara **before** the announcement. Then read it aloud.
:::
::: solucao
One possible version: "Samara, tomorrow I am going to announce Damião as tech lead, and I wanted you to hear it from me. I know you wanted it too. What weighed was his work on the team's reviews this half-year; your work on the dosing module is not in doubt. I have no other post like this to promise. I would like to talk next week about what you want to do here, and bring what I have seen. You may disagree with the choice, and I would rather hear it."

**Marking from 0 to 5.** One point for each: it came before the announcement; it named what she wanted; it gave a reason that can be checked; it did not promise what is not there; it made room for disagreement. Take off a point if the message praises so much that the no disappears.
:::

## Qualifying exercise
::: exercicio A role for the nursing school
A nursing school has a team of four that looks after the emergency simulator. The leadership wants to name Rute "specialist and tech lead". She is the only one who understands the simulation engine. The other three depend on her to release any change. Some of the data conflict: the internal survey says the team is happy with Rute; the log shows that 80% of changes wait for her for more than three days; and she has asked, in writing, "to go back to studying the engine".

Recommend a design of roles for the next six months, on one page. Cover both functions, what leaves, the risk and what would change your mind.
:::
::: solucao
**More than one answer can be defended.** One good line separates the roles in time. For the first three months, Rute is the specialist, with half the week for the engine, and teaches two people to release. Someone else on the team takes on the reviews and the sharing out of work, with help. At the end, it is reviewed.

Another line makes Rute the tech lead and hires, or develops, the depth in the engine. It goes against her request, and has to say so.

A weak answer accepts the double role because the satisfaction survey is good. The figures do not conflict: people who like a colleague can wait three days for her and like her all the same.

**Criteria, from 0 to 5.** (1) Uses all three pieces of data and explains why they coexist. (2) Takes Rute's written request seriously. (3) Says what leaves her desk, with the name of whoever receives it. (4) Gives a plain measure: waiting time to release, and how many people release. (5) Says what would change the recommendation, with a date.
:::

## A research project that fits in a semester
**Question.** What do people say they have stopped doing in their first quarter as tech lead or specialist, and what do colleagues say they have seen?

**Method.** Interviews at 30 and 90 days with 8 to 12 newly named people and, with everyone's permission, with two colleagues of each. Compare the lists.

**Data.** The tasks named by each side, and how many match. The starting point is the difference in perception found in one of Souza's teams [@souza2026, p. 87].

**Threats.** A small, voluntary sample; colleagues who protect the person; the interview itself making the role change. Names of companies and people stay out of the report.

# lembrar
## What is firm, what is debated and what is this lesson's choice
**Firmer.** People who know a lot tend to underestimate a learner's time, in two studies [@hinds1999]. Double roles in health care appear linked to ambiguity, conflict and overload: a review of 49 studies of nurse managers concludes so, and almost two thirds of them come from five English-speaking countries [@siwan2026].

**Under debate.** How much a tech lead should program. Whether a role with a title is better than a role that rotates. The Bosch study shows roles passing to the team [@spiegler2021], and this favours the second idea without proving it.

**The lesson's choice.** The definition of the two roles, the seven-line sheet, the Pedra Alta figures and the recommendation for the talk with Samara.

**How far we read.** Of the 16 works in this lesson, six were read only as abstracts. Each carries that note in the list, and we claim from them only what the abstract says.

## Three open questions
1. Does someone who takes one of these two roles and later returns to a senior one lose anything by it? We did not find, in this search, a study that followed these people.
2. When the machine writes much of the code, is there more time left to guide people, or does review swallow it? The lesson [aula:semanaespecialista] brings a first piece of data.
3. Under what conditions does a specialist teach more: inside one team, or serving several?

## What would make this lesson change its advice
A study comparing teams with and without a named tech lead, chosen by lot, with quality and waiting measured over a year. Or one showing that keeping the hard fix in the most experienced hands gives a better result **even** when that person is away.

## To keep
- The title arrives in a day. The role arrives when something leaves your desk.
- Specialist: one subject. Tech lead: one team. Neither: the whole hospital.
- Whoever also wanted the place deserves a conversation before the announcement, not a note afterwards.
- Staying where you are is a career.
