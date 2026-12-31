# ideia
## Before it had initials, the matrix was an enquiry into what was already happening
The responsibility chart is usually presented as a form to fill in. It began as something else. In 1959, George Steiner and a colleague named Root described, in a management journal of the University of California, how they had untangled a confusion over authority in a product planning unit. The first step was to **find out who was doing what**. They read the job manual and filled the gaps with personal conversations, until they could see the activities as they really were. Only then did they list the duties and draw the chart, which they called a linear organisation chart [@steiner1959].

Nine years later, in the same journal, Hamilton explained what the "responsibility matrix" was for. The organisation chart and the job description do not show how people coordinate, and the matrix helps them reach a quick and complete understanding of who does what [@hamilton1968]. Of these two articles we read the abstract published by the journal, not the full text.

What was lost on the way to the initials was the first step. Anyone who downloads a RACI template starts with the answer: they pick letters and add names. The authors of 1959 started with a question about the present. The difference shows in the result. A chart invented in a meeting room describes the project somebody would like to have. A chart that comes from an enquiry shows where two people already believe the same decision is theirs.

::: definicao Project RACI, in this lesson
A table with one row for each **decision or deliverable** and one column for each **role**, linked to a list that says **which person holds each role today**. In every row, exactly one role has the A, and that role has one person in it. The table is valid for a stated period, and somebody looks after it.
:::

The definition joins three requirements that often appear apart: a decision in the row, a role in the column and a name in the list beside it. The reason for the third comes further on. The exact origin of the four letters still has no known primary source, and the comparison with other sets of initials belongs to [aula:quemdecide].

## The A does not work without somebody who asks
"Answering for the outcome" is an incomplete phrase. Answering **to whom**? The political scientist Mark Bovens proposed a definition that has become a reference. Accountability is a relationship between a person and a **forum**. The person has an obligation to explain and justify what they did. The forum can ask questions and pass judgement. And the person may face consequences [@bovens2007].

Apply the definition to the school's chart. Inês has the A for "open enrolment on the 10th". Who is her forum? If it is the head teacher's office, when will it hear her? What information will it judge with? What happens if the 10th goes by? If nobody can answer, the letter is in the table and the relationship does not exist. That is why many correct charts change nothing: they name one end and forget the other.

The definition also shows why the market uses the word in two ways that do not fit together. The public handbook of GitLab, a software company, works with the figure of the directly responsible individual, the DRI, and credits Apple with the expression. This person has the final word and must hear the teams involved. But the handbook adds that they **do not owe explanations** for their decisions, so that the project does not freeze in debate or start to hide [@gitlabdri].

::: debate Does the person who decides need to give reasons?
For Bovens, without explanation and questions there is no accountability [@bovens2007]. For GitLab, the duty to convince everybody slows projects down and pushes them into the shadows [@gitlabdri].

The two are answering different questions. The handbook is about **asking permission beforehand**, from every colleague. Bovens is about **explaining afterwards**, to a defined forum. A team can drop the first and keep the second. The risk lies in reading "do not owe explanations" as dropping both. The handbook itself sets limits: for changes that involve three or more functions, a lot of money or serious risk, somebody else may hold the final decision [@gitlabdri].
:::

A practical rule comes out of this contrast. Beside each A, write **to whom** the person accounts and **on what date**. They are two short pieces of information, and none of the four letters asks for them.

## A project is an organisation born with an end date
In a neighbourhood bakery, people learn over years who looks after what. A project brings together people who may never have worked together and breaks up months later. Beth Bechky studied an extreme case, the film set. The common view held that temporary organisations are unstable. She found the opposite: a well-structured system of roles, known to everyone in the trade before filming starts, whose details are **negotiated on the spot** [@bechky2006].

The most interesting part is how the negotiation happens. Roles were taught and corrected through warm thanks, polite telling-off and jokes about each person's job [@bechky2006]. Nobody consulted a spreadsheet to learn who adjusts the lighting.

That puts the chart in its proper place. It is most needed where what cinema has is missing: professions with known borders, people who meet again and work that everybody can see. A software project with a legal team, customer service and a new supplier has none of the three. There, writing helps. And even there, the chart is the start of the negotiation, because the cases nobody foresaw will go on being settled in conversation.

A Canadian study came close to the same conclusion. Ly and colleagues looked at cooperation between hospitals and community services in the care of lung disease. Defining roles went through three phases: first contact, getting to know each other, and only then dividing the work. In two teams, doubt about what role the other side could have stopped the partnership before it started [@ly2018, results]. The authors treat clarity as a process repeated day by day, and warn that they used data collected for another purpose. A chart filled in before the second phase divides work that nobody has yet understood.

## A role in the column, a person in the list
There is an old quarrel about what to write at the top of the columns. Job titles or names?

A **role** survives a change of people. If Caio goes on holiday, "whoever looks after the website" still exists. A **name** survives Friday night: a family has rung, and somebody needs to know which number to call.

Melissa Valentine and Amy Edmondson described the strength and the weakness of roles with precision. In an emergency department, nurses, residents and attending physicians knew what belonged to each function. Anybody could take another person's place. Even so, before the redesign they studied, people did not know who was sharing each patient with them, did not know each other's names or could not find each other [@valentine2015, p. 412]. The role said **what** to do. It did not say **who, today, with me**.

This is why the definition in this lesson asks for both records, kept apart:

| Record | Example | Changes when |
|---|---|---|
| Decision chart | "Postpone the opening": the A is enrolment coordination | The project changes |
| List of holders | Enrolment coordination: Inês; stand-in: Tomás | The rota changes |

Whoever mixes the two redoes the chart at every holiday. After two or three times, they stop redoing it.

## Why one person only? There are three reasons, and they do not always hold together
The rule of the single A is repeated as dogma. It is worth separating the reasons, because each has its own limit.

1. **Finding.** When something goes wrong, whoever is looking needs a name. This is the reason in the short part, the phone call at eight in the evening. It asks for a person who can be **reached**, and it accepts a rota: Tuesday's duty can be one person's and Wednesday's another's.
2. **Giving a reason to try.** When the result is shared among many people and nobody sees each one's effort, little reason remains for each to try their hardest. Economics has a theorem about this, proved further on.
3. **Breaking a tie.** Two people acting in good faith may want opposite things. One of them needs the final word.

The third reason matters only where disagreement is possible. The second loses strength when the work is visible and people care about one another. The first can be met by a team with a single channel. That is how Scrum lives with both forms: the order of the backlog belongs to one person, not a committee, while **the whole team** is accountable for creating a useful increment every sprint [@scrumguide2020].

The rival to the rule, then, is not chaos. It is **bounded collective** responsibility: a small group, with a name, that shares a whole task. The part on what goes wrong shows a case in which it worked very well.

## Responsibility has two tenses, and the chart mixes them
"Inês is responsible for the opening" can be said in January and in March. In January it looks forward: Inês should see to it that it happens. In March it looks back: Inês should explain what happened. The first is a **task**; the second is an **account to give**.

The two tenses usually come together, and quarrels begin when they part. Whoever joined in February is handed the bill for a deadline chosen in January. Whoever chose the deadline is already on another project. The chart shows the new name against the A and does not keep the old one. A cheap way out is a date beside the name: *Inês, since 3 February*. With it, the question "who decided this?" has an answer again, and the decision record, in [aula:adr], keeps the reason.

The distinction belongs to this lesson and was made for use. Philosophy and law have finer versions, and none of them fits in a letter.

## What the chart is not
| Neighbour | What it answers | Where it lives |
|---|---|---|
| Job description | What is expected of the person in general | In the contract and the career plan |
| Schedule | When each piece of work happens | [aula:critico] |
| Comparison between sets of initials | Which scheme suits which type of decision | [aula:quemdecide] |
| Division between product, project and technology | Which decisions belong to each function | [aula:papeis] |
| System permission | What the person **is able** to do on the computer | In access control |
| Decision record | What was decided and why | [aula:adr] |

The permission row hides a frequent failure. The chart says that only Tomás decides to delete documents, and the system lets four people delete them. When the two disagree, the system wins. Anyone building a RACI about personal data should compare the A column with the access list, on the same day.

# imagine
## The shout gets the timing right and hides whoever designed the court
**Where it is right.** "Mine!" is said **before** the ball drops, out loud and by one person. All three things matter. Said afterwards, it becomes an excuse. Said quietly, two people collide. Said by two, the ball drops all the same.

The laboratory has a similar result. Linda Babcock and colleagues put groups in front of a task that everybody wanted done and nobody wanted to do. In one version, an outsider could ask one member of the group to take it on. Those who were asked did so 65.5% of the time. Those who were not, 14% [@babcock2017, p. 733]. The person asking chose whom to ask, so the difference is not a pure measure of the effect of the request. Its size is striking all the same: pointing at somebody changes who moves.

**Where it misleads.** In volleyball, everybody sees the same ball. In a project, the ball that drops is usually invisible to both people at once. Aline thinks Caio told the families. Caio thinks Aline did. Neither knows there is a ball in the air, and neither shouts. The chart has to be read **beforehand**, precisely because there will be no moment when everybody looks up.

**What it hides.** The shout settles that ball. The **formation** decides how many balls fall between two people, and it was designed by somebody who is not on the court. If the same failure repeats itself between the office and IT, changing who shouts will not fix it. Somebody has to answer for the formation, and that person almost never appears on the chart.

# preveja
## Zero A and two A come from opposite motives
The short part treated the two mistakes as lapses of attention. Often they are choices. Lisa Kwan studied the subject in her doctoral thesis at Harvard. She listened to 77 executives describe 117 episodes of conflict between groups that were supposed to collaborate, in 53 organisations [@kwan2017, p. 95-96]. They had signed up on executive education courses and told the episode from their own side. It is a rich portrait of how the fights happen, and not a measure of how common they are.

Her explanation uses the idea of **territory**: an area of work that a group feels is its own. Territory supports three things a group needs in order to feel secure in the organisation, which are legitimacy, control and identity [@kwan2017, p. 46]. When a new project touches the borders, groups protect themselves.

The most original finding is the movement in the other direction. There are contests **not** to be the owner, which the author calls hot potato. Being responsible for an area takes work and exposes the group to consequences. A group that already feels secure, or that has a better area to occupy, tries to push the task on to its neighbour [@kwan2017, p. 74].

```svg alt="Chart with two bands. Row with two A: the matter brings prestige, two groups want it, the question is what each one loses. Row with no A: the matter brings work and risk, nobody wants it, the question is what would make somebody accept" legenda="Compare the two bands. Counting letters finds both mistakes in the same way. The conversation that repairs each one is different."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="376" height="146" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="52" cy="62" r="19" fill="#facc15"/><circle cx="84" cy="62" r="19" fill="#facc15"/><text x="52" y="68" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">A</text><text x="84" y="68" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">A</text><path d="M22 100H50M42 94l9 6l-9 6M114 100H86M94 94l-9 6l9 6" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="134" y="44" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">Two A: territory</text><text x="134" y="70" font-size="15" fill="#e6edf3" text-anchor="start">The matter brings prestige.</text><text x="134" y="92" font-size="15" fill="#e6edf3" text-anchor="start">Two groups want it.</text><text x="134" y="122" font-size="15" fill="#a9b7c6" text-anchor="start">Ask: what does each one</text><text x="134" y="143" font-size="15" fill="#a9b7c6" text-anchor="start">lose by not having it?</text><rect x="12" y="174" width="376" height="146" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="68" cy="224" r="20" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><text x="68" y="230" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><path d="M50 262H22M30 256l-9 6l9 6M86 262H114M106 256l9 6l-9 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="134" y="206" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">No A: hot potato</text><text x="134" y="232" font-size="15" fill="#e6edf3" text-anchor="start">The matter brings work.</text><text x="134" y="254" font-size="15" fill="#e6edf3" text-anchor="start">Nobody wants it.</text><text x="134" y="284" font-size="15" fill="#a9b7c6" text-anchor="start">Ask: what would make</text><text x="134" y="305" font-size="15" fill="#a9b7c6" text-anchor="start">somebody accept?</text></svg>
```

That changes the prediction and changes the conversation. Faced with two A letters, the useful question is: *what does each group lose if the A goes to the other?* It may lose a notice, a budget or recognition, and those can be offered without splitting the decision. Faced with no A, the question is: *what would make somebody accept?* Sometimes the answer is time. Sometimes it is a guarantee that an honest mistake will not be punished.

In the school's chart, the form has two A letters because it is the visible part of the project. The notice to families has none because it is the part that attracts complaints. That reading is ours, and the case is fictional. Check whether the pattern repeats itself in your own charts.

## People on the inside think everybody knows
The second wrong prediction is consensus. In a meeting somebody asks "does everyone know who decides this?", and heads nod. Each person is certain that they know. Nobody has discovered that the answers are different.

The best documented case we found is HealthCare.gov, the website through which the United States began to sell health insurance in 2013. The health department's audit office interviewed 86 people. Asked "who led the project?", several named **posts that were vacant**. Asked which division led it, the answers pointed to **four different divisions** [@oig2016, p. i, 10]. The whole case comes back further on. The project's documents already held signs: the divisions understood their shared responsibilities in different ways [@oig2016, p. 8]. The signs were scattered, and the project went on. For now, keep the method. The same question, put to different people, separately, turned scattered signs into a short list that is hard to ignore.

## When you ask for a volunteer, you can predict who will offer
Faced with a row without an owner, the custom is to ask "who can take this?". It seems fair. The experiment by Babcock and colleagues shows a pattern. In mixed groups, women offered themselves about 48% more often than men for the task that nobody wanted [@babcock2017, p. 722]. When groups were made up of people of the same sex, the difference vanished [@babcock2017, p. 717].

The second result knocks down the explanation that women "enjoy helping more". What changes is the expectation: in a mixed group, everybody bets that a woman will offer. Whoever hands out the work makes the same bet. A woman had a 39% chance of receiving the request, and a man 27% [@babcock2017, p. 733]. The participants were students at an American university, in a game for small sums. The size of the effect in your team is unknown. The mechanism is plausible anywhere.

The authors draw a recommendation that suits anyone filling in charts: for tasks that help the organisation and do not help a career, use **a rota or a draw** instead of volunteers [@babcock2017, p. 744].

## A finished chart feels like finished work
The last prediction is about the effect. Whoever completes a RACI feels relief and predicts that the confusion is over. Research on short interventions to clarify roles calls for modesty. A systematic review gathered 19 studies, with 6,338 participants, of interventions lasting less than half a day in healthcare teams. The verdict was promising results, with the caveat that many studies were weak: each met between two and six of the eight quality criteria [@kilpatrick2020, abstract]. What appeared alongside lasting improvement was **repetition**: short sessions over weeks and monthly meetings.

None of those studies tested a RACI chart. The parallel is ours: what is known about clarifying roles points to repeated conversation, and a chart filled in once is the opposite of that.

# rodar
## First the separate answers, then the chart
The workshop below fits into two hours for a project with up to fifteen decisions. The timings are this lesson's suggestion. The idea of starting with what already happens comes from Steiner and Root [@steiner1959]; collecting the answers separately is the lesson of HealthCare.gov [@oig2016, p. 10].

1. **List decisions, not tasks (20 min, one person).** Walk through the project from start to finish and note every point at which somebody can say yes, no or not now. "Set up the server" is a task. "Accept that the server is ready to receive families" is a decision.
2. **Cut (10 min).** Keep the decisions that involve more than one person, that cost a lot to undo or that have already caused an argument. The rest is settled by talking.
3. **Ask separately (10 min, by message).** Send the list to everyone involved and ask for one name per row: *who decides this today?* Accept "I don't know" and "nobody".
4. **Compare before meeting (10 min).** Sort from the row with most disagreement to the row with least. The next section shows how.
5. **Meet only for the disagreement (45 min).** Start with the worst row. Rows where everybody gave the same answer do not need a meeting.
6. **Test with a past case (15 min).** Choose a problem that has already happened and follow the chart: who would have decided, how quickly, with what information?
7. **Ask everybody given an A whether they accept (10 min).** Put three things on the table: time, power and to whom they account.

Step 5 is where the saving lies. A meeting that rereads fifteen rows spends its attention on the eleven nobody disputes.

## Disagreement has a size, and you can sort by it
Four people at the school answered separately the question "who decides this today?". The data are invented. The index is the simplest one possible: among all pairs of people, in what fraction did both give the same name.

| Decision | The four answers | Equal pairs | Agreement |
|---|---|---|---|
| Write to families | Aline, Caio, Inês, Tomás | 0 of 6 | 0% |
| Postpone on error | Inês, Caio, Tomás, Inês | 1 of 6 | 17% |
| Change the form | Caio, Caio, Aline, Aline | 2 of 6 | 33% |
| Delete documents | Tomás, Tomás, nobody, Tomás | 3 of 6 | 50% |
| Open on the 10th | Inês, Inês, Inês, Inês | 6 of 6 | 100% |

With four people there are six pairs: the first with the other three, the second with the next two and the third with the last, $3 + 2 + 1 = 6$. For the form, only two pairs match: the two Caios and the two Alines. That is 2 of 6, or 33%. The table is already in the order of the conversation, from least agreement to most.

Read from top to bottom. "Write to families" has zero agreement: four people, four names. It is the row that appeared without an A in the short part. "Delete documents" shows something else, because three say Tomás and one says that nobody decides. Whoever answered "nobody" may be misinformed, or may be the only one who has already tried to delete something and could not get an answer. Hear her out before counting votes.

The index has two limits. With four people there are six pairs, and one different answer changes the number a great deal. And agreement is not accuracy: everybody can agree on a name that has already left the school. Use it to choose the order of the conversation.

## There is a limit of A letters per person, and it can make a chart impossible
The short part warned that a person with almost every A has become a queue. More can be said: it is possible to know, **before** arguing over names, whether a chart with a limit per person can exist.

For each decision, list who **could** hold the A, by knowledge, position or law. Call that list $N(d)$. Fix a limit $L$ of A letters per person. For a group $S$ of decisions, call $N(S)$ the set of all the people who could take at least one of them.

::: teorema When the chart fits
There is an allocation with exactly one A per decision and at most $L$ per person if, and only if, for every group $S$ of decisions,
$$ |S| \le L \cdot |N(S)| $$
:::

::: demonstracao
**If the allocation exists, the condition holds.** Take a group $S$. Each decision in $S$ has its A with somebody in $N(S)$. Each person in $N(S)$ holds at most $L$. So $S$ has at most $L \cdot |N(S)|$ decisions.

**If the condition holds, the allocation exists.** Imagine $L$ badges for each person, numbered from 1 to $L$. A decision $d$ accepts any badge belonging to somebody in $N(d)$. The group $S$ accepts, in all, $L \cdot |N(S)|$ badges, and by hypothesis that is at least $|S|$. Hall's marriage theorem says that, in this situation, a different badge can be chosen for each decision [@schrijver, exercise 3.5, p. 43]. Each decision ends up with a badge, and therefore with a person. Since each person has $L$ badges, nobody receives more than $L$ decisions.
:::

The value of the theorem is in its negative half. When the chart does not fit, there is a **group of decisions that proves it**, and you can find it on paper.

| Decision | Who could hold the A |
|---|---|
| Open on the 10th | Inês |
| Postpone on error | Inês |
| Accept the site | Inês |
| Write to families | Aline or Inês |
| Store documents | Tomás or Inês |
| Change the form | Aline or Caio |
| Drop a question | Aline |
| Hire support | Tomás |

On paper, start with the decisions that have a single name and count how many fall to the same person.

| Limit of A letters per person | Does it fit? | The group that proves it |
|---|---|---|
| 1 | No | Open on the 10th and postpone: two decisions, only Inês |
| 2 | No | Open on the 10th, postpone and accept the site: three decisions, only Inês |
| 3 | Yes | No group is too tight |

To show that it fits with three, one allocation is proof enough: Inês takes her three, Aline the families and the question, Tomás the documents and the support, and Caio the form.

```svg alt="Eight decisions linked to the people who could answer for them. Three of them, open on the 10th, postpone and accept the site, have a line to Inês only" legenda="Follow the lines from left to right. The three decisions in red reach only one person. With a limit of two each, one is left over, however the others are divided."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><path d="M190 34L300 70" stroke="#fb8b8b" stroke-width="3"/><rect x="8" y="19" width="182" height="30" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="18" y="39" font-size="15" fill="#e6edf3" text-anchor="start">open on the 10th</text><path d="M190 73L300 70" stroke="#fb8b8b" stroke-width="3"/><rect x="8" y="58" width="182" height="30" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="18" y="78" font-size="15" fill="#e6edf3" text-anchor="start">postpone on error</text><path d="M190 112L300 70" stroke="#fb8b8b" stroke-width="3"/><rect x="8" y="97" width="182" height="30" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="18" y="117" font-size="15" fill="#e6edf3" text-anchor="start">accept the site</text><path d="M190 151L300 70" stroke="#64748b" stroke-width="1.8"/><path d="M190 151L300 190" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="136" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="156" font-size="15" fill="#e6edf3" text-anchor="start">write to families</text><path d="M190 190L300 130" stroke="#64748b" stroke-width="1.8"/><path d="M190 190L300 190" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="175" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="195" font-size="15" fill="#e6edf3" text-anchor="start">change the form</text><path d="M190 229L300 70" stroke="#64748b" stroke-width="1.8"/><path d="M190 229L300 260" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="214" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="234" font-size="15" fill="#e6edf3" text-anchor="start">store documents</text><path d="M190 268L300 260" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="253" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="273" font-size="15" fill="#e6edf3" text-anchor="start">hire support</text><path d="M190 307L300 190" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="292" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="312" font-size="15" fill="#e6edf3" text-anchor="start">drop a question</text><rect x="300" y="52" width="88" height="36" rx="18" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="344" y="76" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">Inês</text><rect x="300" y="112" width="88" height="36" rx="18" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="344" y="136" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Caio</text><rect x="300" y="172" width="88" height="36" rx="18" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="344" y="196" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Aline</text><rect x="300" y="242" width="88" height="36" rx="18" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="344" y="266" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Tomás</text><text x="344" y="300" font-size="15" fill="#a9b7c6" text-anchor="middle">who</text><text x="344" y="320" font-size="15" fill="#a9b7c6" text-anchor="middle">could</text></svg>
```

With a limit of two, the chart does not fit, and whoever filled it in is not to blame. "Open on the 10th", "postpone on error" and "accept the site" can only go to Inês. Rearranging the other five rows does not help at all. There are three ways out: accept that Inês has three letters and take something else off her desk, prepare somebody else to "accept the site", or merge two of the decisions into one.

Brazilian public contract law knows this problem from the practical side. When choosing who will look after a contract, the rule requires considering **the complexity, the number of contracts per official and the capacity** to do the work [@decreto11246, art. 8, § 2]. It is the $L$ of the theorem in the language of law.

::: limite What the sum does not see
It treats all decisions as equal. An A for opening enrolment weighs more than an A for the colour of a poster. It also assumes that the list of who **could** is a fact, when it is usually a habit. Before concluding that only Inês can accept the site, ask why.
:::

## The C can also come from evidence rather than courtesy
Who needs to be heard? The usual answer is political: whoever would complain at being left out. Research in software engineering offers another, drawn from the work itself.

Marcelo Cataldo and James Herbsleb start with two tables. One says which person touches which file, $T_A$. The other says which files tend to **change together**, $T_D$. Multiplying the two, and then by the transpose of the first, gives a person-by-person table of how much one person's work depends on another's [@cataldo2013, p. 347]:

$$ C_R = T_A \, T_D \, T_A^{\top} $$

Compare $C_R$ with who actually talks. **Congruence** is the share of the coordination needs that have some matching conversation [@cataldo2013, p. 347].

In two large projects, at two companies, higher congruence came together with change requests resolved in less time and with fewer failures. The effect of each separate measure on time was small; added up, the four measures in one of the projects ranked second among the factors, behind experience [@cataldo2013, p. 352]. These are observational data, with no random allocation, and the authors warn that the measures depend on how the team uses its tools [@cataldo2013, p. 357].

Apply the sum to the school, with invented data: who touches the form, the notice, the register and the contract, and what changes together.

| Person | Touches |
|---|---|
| Inês | Notice and contract |
| Caio | Form and register |
| Aline | Notice |
| Tomás | Register and contract |

Three pairs of items tend to change together: form with notice, form with register, and register with contract. Each item also counts as a pair with itself, because two people may touch the same thing.

The weight between two people is the number of linked pairs, with one item from each side. For Caio and Tomás there are four combinations. Form with register: linked. Form with contract: not. Register with register: linked. Register with contract: linked. Weight 3.

| Pair | Weight | Do they talk? |
|---|---|---|
| Caio and Tomás | 3 | **No** |
| Inês and Caio | 2 | Yes |
| Inês and Tomás | 2 | Yes |
| Inês and Aline | 1 | **No** |
| Caio and Aline | 1 | **No** |
| Aline and Tomás | 0 | No need, by this sum |

Five pairs need to talk, and two do. Congruence is 2 in 5, or 40%.

The strongest dependency in the project is between Caio and Tomás, and the two do not talk. In the school's chart, Tomás answers for storing the documents and Caio does the work. If the chart gives Tomás only an I on changes to the form, he will find out afterwards that the register has started to ask for a new document. The sum suggests a C.

Read the result as a list of questions. It shows pairs who should be talking and are not. It does not show who has a right to be heard for another reason: families touch no file, and do not appear in the sum.

## Three numbers for keeping an eye on the chart
Counting letters does not prove that a chart is good. It helps you see when it has fallen ill.

| Count | How to do it | What to ask |
|---|---|---|
| Letters per row | How many people have a C or an A on each decision | If it passes four or five: what information does each C bring? |
| A per person | How many A letters each person carries, adding up **all** projects | Do they have time to say no? |
| Age | Days since the last change to the chart or the list | Has anybody joined or left since then? |

The second number is usually the most revealing, because each project fills in its own chart without seeing the others. A person with two A letters in each of five projects has ten, and none of the five tables shows it. The limits in the first row are this lesson's guess, with no study behind them. Choose your own and watch.

# linhas
## Sharing the result takes away each person's reason
The second reason for the single A came from economics. In 1982 Bengt Holmström showed a limit of teamwork when only the joint result can be seen [@holmstrom1982]. The version below follows lecture notes by K. C. Border, who rebuilds the proof in detail [@border2004, p. 1-4].

There are $n \ge 2$ people. Person $i$ chooses how hard to try, $a_i \ge 0$, and this costs them $v_i(a_i)$. Everybody's effort produces a result $x(a_1, \dots, a_n)$, which grows with each effort. Nobody sees anyone else's effort; everybody sees $x$. A **sharing rule** says how much each one receives, $s_i(x)$, and hands out exactly what was produced: $\sum_i s_i(x) = x$.

The best for the group is the effort $a^*$ that maximises $x(a) - \sum_i v_i(a_i)$.

::: teorema No exact sharing rule produces the best effort
Suppose the functions are differentiable, that $x$ grows strictly with each effort and that every effort in $a^*$ is positive. Then $a^*$ is not an equilibrium: under any exact and differentiable sharing rule, at least one person gains by trying a different amount.
:::

::: demonstracao
At the group's best point, the derivative with respect to each effort is zero. So, for every person $i$,
$$ \frac{\partial x}{\partial a_i}(a^*) = v_i'(a_i^*) $$

Suppose $a^*$ is also an equilibrium. Person $i$ maximises $s_i(x(a)) - v_i(a_i)$ alone, and then
$$ s_i'(x^*)\,\frac{\partial x}{\partial a_i}(a^*) = v_i'(a_i^*) $$

The right-hand sides are equal and the derivative of $x$ is positive. Therefore $s_i'(x^*) = 1$ for **each** person, and those derivatives add up to $n$.

But the sharing is exact: $\sum_i s_i(x) = x$ for every $x$. Differentiating, the derivatives add up to 1. Then $n = 1$, which contradicts $n \ge 2$.
:::

The proof assumes differentiable rules. Border shows that the conclusion holds even without that, with an argument that compares the fall in the result with what would have to be taken from each person to discourage them from holding back [@border2004, p. 4].

The intuition fits into one sentence. For each person to feel the full weight of their own effort, each would have to receive the whole result, and there is only one result to share.

::: exemplo The size of the loss
Suppose the result is the sum of the efforts, the cost is $a_i^2/2$ and the sharing is equal. The best is for each person to try 1. Receiving $1/n$ of what they produce, each one chooses $1/n$. The total gain falls to the fraction $(2n-1)/n^2$ of the maximum: 75% with two people, 44% with four, 23% with eight.
:::

What does this say about the letter A? Holmström was not writing about role charts. This lesson's reading is as follows. When a deliverable belongs to "everybody", each person carries a fraction of the consequence. Giving an A to somebody who answers for the **whole** result changes the sum for that person. It does not change it for the others. That is why the A needs to be able to see, press and help those with the R; without that, the letter concentrates the blame and leaves the effort as it was.

::: limite Where the model stops being valid
It assumes that nobody sees the others' effort, that each person thinks only of themselves and that the game happens once. In a team that works together, with the work in sight and next week ahead, all three assumptions fail to some extent. The theorem explains why diffuse responsibility **can** fail. It does not prove that it will.
:::

## A Brazilian decree is a carefully written RACI
When a federal body in Brazil hires a company, somebody has to follow the contract. Decree 11,246 of 2022, with wording amended in June 2026, divides that work. It applies to the federal public administration, not to a private company. It is worth reading because the text tackles almost everything a project chart leaves blank. The articles were read on 26 December 2026.

| The question RACI does not ask | What the decree answers |
|---|---|
| Does the person know they have the letter? | They are formally told of the nomination and the duties **before** the appointment [@decreto11246, art. 8, § 1] |
| Are they able to do it? | The post, the complexity, the number of contracts and the capacity all count [@decreto11246, art. 8, § 2] |
| Can it be a department? | Only as an exception, with a reason; and then **the head of the department** answers [@decreto11246, art. 8, §§ 4 and 5] |
| What if the chair is empty? | The duties fall on **whoever should have made the appointment**, unless an internal rule says otherwise [@decreto11246, art. 8, § 6] |
| And during holidays? | Each function is described together with that of its stand-in [@decreto11246, arts. 21 to 24] |
| What if the person does not know how? | They report the limitation; the manager offers training or chooses somebody else [@decreto11246, art. 11, §§ 1 and 2] |
| Can whoever does the work check it? | One person does not combine the functions most exposed to risk, with adjustment to the case [@decreto11246, art. 12] |

Three of these rules deserve to be copied into any project.

**The vacancy rises.** The fourth row is the cleverest. If nobody has been appointed, the task belongs to whoever should have appointed them. The rule gives that person a good reason not to leave the row empty. In the school's chart, it would fit into a sentence at the foot: *a row without a name belongs to the head teacher, until she writes one in*.

**The committee has a face.** The third row settles the case in the short part, where the A belonged to the committee. The decree allows the collective and, in the same breath, says which person answers for it.

**Checking has two stages.** **Provisional** acceptance falls to whoever inspects; **final** acceptance, to whoever manages the contract or to a committee [@decreto11246, art. 25]. The one who follows the daily work says "it has arrived and looks right". Somebody else says "accepted". In a project these are two rows of the chart, and they are usually written as one.

There is one rule that should **not** be copied. The official cannot refuse the duty [@decreto11246, art. 11]. In public service, that prevents contracts being left with nobody. In an ordinary project, the chance to say no is your best source of information about the chart. Whoever refuses usually knows something.

## In law, answering together is an exception, and it must be written down
There is a field in which two A letters in the same row are legitimate and have a name: **joint and several liability**, *solidariedade* in Portuguese. The Brazilian Civil Code describes it as the situation in which more than one person owes the same obligation, and each is bound to the **whole** debt [@codigocivil, art. 264]. Whoever suffered the harm can claim everything from one of them. Afterwards, the one who paid claims from the others their share [@codigocivil, art. 283].

The next article is the one that interests anybody building charts. Joint and several liability is **never presumed**: it comes from the law or from the will of the parties [@codigocivil, art. 265]. The law, then, does with two A letters what this lesson recommends. It allows them, provided somebody has written it down, and with a defined consequence: each one answers for everything, not for half.

The data protection law uses the same idea. It calls the party that takes the decisions about the data the **controller** and the party that processes them on its behalf the **processor** [@lgpd2018, art. 5, VI and VII]. It is a pair very close to A and R. The processor answers jointly, for the whole, when it breaks the law or does not follow the controller's lawful instructions [@lgpd2018, art. 42, § 1, I].

In the school's case, that changes how one row is read. If a company hosts the children's documents, it has an R on the chart. The internal chart does not change what the company owes by law, nor what the school owes the families. **RACI tidies the house; it does not allocate legal liability.** Anyone who needs the second asks a lawyer and reads the contract.

## The school's chart, filled in to the end
This is the complete model, with invented data. Notice that it has columns the four-letter RACI does not have.

| Decision | Role with the A | R | C, and what they know | I, and by what channel | Accounts to | If it goes wrong |
|---|---|---|---|---|---|---|
| Open on the 10th | Coordination | Website | Office: last year's queues | Families, by message | Head teacher, the 11th | The reserve date applies, the 17th |
| Postpone on error | Coordination | Website | Nobody: there is no time | Head teacher, by phone | Head teacher, same day | When in doubt, postpone |
| Change a question on the form | Office | Website | Documents: what may be asked | Coordination, on the board | Coordination, on Fridays | The old question comes back |
| Write to families | Office | Office | Two families who read the draft | All classes | Coordination, the 9th | A notice on the door and the phone |
| Store and delete documents | Documents | Website | Legal: how long to keep them | Head teacher, in writing | Head teacher, every month | Nothing is deleted without this row |

And the list that changes without touching the chart:

| Role | Person | Stand-in |
|---|---|---|
| Coordination | Inês | Tomás |
| Office | Aline | Inês |
| Website | Caio | Contracted company, on the duty phone |
| Documents | Tomás | Head teacher |

Five choices in the model need explaining.

- **"Nobody: there is no time."** Writing that there is no consultation is different from forgetting it. The person left out knows it was on purpose and can complain beforehand.
- **The C comes with what the person knows.** If the cell holds only a name, nobody notices when consultation has turned into courtesy.
- **The I has a channel.** "Informed" without a channel usually means that somebody thought somebody else would pass it on.
- **"When in doubt, postpone."** This is the rule for the night when ten minutes remain and nobody picks up the phone.
- **Aline's stand-in is Inês, who already has two A letters.** If both are away in the same week, the chart breaks. A list of stand-ins must be read together with the count of letters.

The documents row involves children's personal data. How long to keep them and what may be asked are questions for the data protection officer or a lawyer, and the chart only says who asks them.

## "I can take a look" is not an A
On Friday, somebody asks who looks after the families who cannot use the website. Tomás says: "I can take a look". On Monday, the chart goes round with his name in two new rows. One of them carries an A.

Tomás writes to Inês: "I was going to count how many there are, not answer for this". Caio, who filled in the chart, is embarrassed. He heard a yes and wanted to help: an empty row frightens the head teacher.

Both readings are honest. Tomás offered an hour. Caio needed a name. Inês has to hand in the chart on Wednesday. And the row is a serious one: a family that cannot use the website may lose its place.

| Way out | What it gains | What it costs |
|---|---|---|
| Leave Tomás with the A and "adjust later" | The chart goes out complete | The first name sticks, and he learns not to offer again |
| Delete the name and leave the cell blank | Nobody answers for what they did not accept | The blank looks like an oversight, and everyone assumes it is somebody's |
| Write the gap down, with a date and with who will fill it | The chart tells the truth | The head teacher sees something missing, and Inês has to explain it |

Inês chose the third. In the author's practice, there are two steps, in this order.

**First, what each person said.** Before the work is shared out, a checklist with the sentence and the date. It shares out nothing.

| Who | What they said, and when | What this seems to be |
|---|---|---|
| Tomás | "I can take a look at how many families there are", Friday | A count, once |
| Aline | "The message to families is mine", Friday | A commitment |
| Caio | "If nobody takes it, I'll see to it", Thursday | An offer with a condition |

The list goes to all three with one question: "did I get this right?". Tomás corrects it: "I will count them by Tuesday and say what I found. Somebody else decides what to do". Only after that does anyone choose. It is the difference between **quoting** a person and **assigning** a person.

**Then, the gap on purpose.** The row ended up like this: "Families without internet. A: *nobody until Thursday the 14th. Inês asks the head teacher to choose, with Tomás's count in hand*. Until then, the office enrols by phone." That is four pieces of information: that it is empty, until when, who will settle it and what applies in the meantime. Without the second, "no owner" becomes the owner.

Why is a bare blank dangerous? Psychology has studied for decades what happens when several people see the same problem. Peter Fischer and colleagues gathered 105 measures, with more than 7,700 participants: the presence of other people lowers the chance that anyone will help, with an average effect of $g = -0.35$ [@fischer2011]. The same work shows the limit. The effect is smaller when the danger is clear. A blank row in a chart does not look dangerous at all, and that is where the trouble lies. We read the abstract. Those are situations of giving aid, usually among strangers, and not project charts. The bridge is ours.

**The price of the choice.** The chart reached the head teacher with a visible hole, and she asked whether Inês "had not managed to finish". A complete and false chart would have spared her that question until the day the first family was left without a place.

::: exercicio Three sentences said in the meeting
Classify each remark as a commitment, an offer with a condition or an interest, and write the checking message: "leave it with me, it will be out on Wednesday"; "I think the office people could look at that"; "I do know someone who has done it before". Then write the row of the chart for whatever is left without an owner.
:::
::: solucao
The first is a commitment. The second is none of the three: it speaks about people who are not in the room, and calls for a question to the office. The third is an interest, and what it offers is a contact. Message: "I noted that you will deliver on Wednesday, and that you can give us a contact. Did I get this right? None of this shares out the work yet". Row: "Nobody until the 22nd. Aline takes it to the office on Monday. Until then, the old form applies".

**Marking, from 0 to 5.** Separates what was said from what was assumed (2). Asks before writing the name (1). The gap has a date and somebody charged with settling it (1). Says what applies in the meantime (1).
:::

**One step up.** A principal reads the gaps before the names: a gap with a date is management, and a gap without one is risk. A director looks after what happens to people who show a hole. If her question is "why didn't you finish?", the next chart will arrive full of "I can take a look" with an A beside it.

## At the end of the project, each A needs a destination
A project chart has a built-in flaw: it describes a group that is going to end. The day after delivery, somebody still has to decide whether the form changes, whether the document is deleted, whether the site goes down for maintenance. If the chart does not say who, the answer will be "the project people", who no longer exist.

The American case shows the cost of a poor handover, at the start rather than the end. The programme was born in an office of the department and was moved to the agency after ten months. The move brought structure and delayed the work: roles and timelines had to be redone, and the technical planning had not yet been looked at [@oig2016, p. 20].

For each A in the project, write one of four destinations:

| Destination | When to use it | Example at the school |
|---|---|---|
| Passes to routine | The decision will repeat itself | Change a question on the form: office |
| Ends | The decision was a one-off | Open on the 10th |
| Goes back up | Nobody in the routine can take it | Change supplier: head teacher |
| Stays for a fixed time | Somebody still has to learn | Accept fixes: Caio, for 60 days, with Aline beside him |

The handover is complete only when the person receiving says, in their own words, what has become theirs. Sending the spreadsheet is telling. Hearing the person repeat it is checking.

## Translating the letters already decides half the chart
Luis Finatto tested a RACI matrix in a clinical study at the University Hospital of Santa Maria, in a dissertation for the Federal University of Rio Grande do Sul. He translated R as *responsável*, responsible, and A as *autoridade*, **authority** [@finatto2018, abstract]. It is a good solution to a real problem: in Portuguese, responsible and accountable tend to become the same word.

But the translation chooses a meaning. "Authority" brings out the power to say yes. "Answers for the outcome" brings out the consequence. In a team where both rest with the same person, it makes no difference. Where they are apart, the translation hides the gap: the director has the authority, the coordinator gets the telling-off, and the chart writes one A.

One test settles the ambiguity, in any language. Read each row aloud with two sentences, using the name against the A:

1. *She can say yes or no to this without asking permission.*
2. *If this fails, she is the one who will explain.*

Both true: the row is good. Only the first: a forum is missing. Only the second: you have found somebody ready to take the blame for another person's decision.

## The C has a cost that does not show in the row
In the short part, four consultations in sequence took 14 days, and in parallel, 5. There is a second cost, less visible, that falls on whoever is consulted. A C asks somebody to stop, understand and write. A person sought out for knowing a lot appears in many rows, of many projects, and nobody adds them up.

Three questions help decide whether a person goes in as a C:

- **What do they know that nobody in the row knows?** If the answer is "nothing, but they like to take part", it is an I.
- **What would we do differently if they disagreed?** If the answer is "nothing", the consultation ended before it began.
- **By what date?** Consultation without a deadline is a veto in disguise.

The exception is whoever bears the effect. The families may know nothing that the office does not know, and still have a right to be heard about what is asked of their children. That C is not justified by information. It is justified by legitimacy, and [aula:stake] deals with it.

## Four words fit where four letters confuse
In the author's practice, the chart that goes to the room has no letters at all. Each cell carries a verb: **answers**, **does the work**, **is consulted** or **is told**. When one person holds two, the cell says **answers and does the work**. An empty cell means "takes no part", and that has been agreed as well.

The reason is small and turns up every time. Faced with an R and an A, half the room asks which is which. The other half does not ask, and gets it wrong. Faced with "answers", nobody needs a key.

```svg alt="Four cards from top to bottom, with icons: is consulted, before; answers, says yes or no; does the work, after the yes; is told, at the end" legenda="Read from top to bottom, in order of time. The verb already says when the person comes in, which the letter does not."
<svg viewBox="0 0 400 404" font-family="system-ui"><rect width="400" height="404" fill="#0f1419"/><rect x="12" y="12" width="376" height="72" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><g transform="translate(28 30) scale(1.5)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="82" y="43" font-size="19" fill="#f472b6" text-anchor="start" font-weight="700">is consulted</text><text x="82" y="68" font-size="15" fill="#e6edf3" text-anchor="start">before: her knowledge changes it</text><path d="M46 84V100" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M46 109l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="110" width="376" height="72" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(28 128) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="82" y="141" font-size="19" fill="#34d399" text-anchor="start" font-weight="700">answers</text><text x="82" y="166" font-size="15" fill="#e6edf3" text-anchor="start">says yes or no, and explains later</text><path d="M46 182V198" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M46 207l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="208" width="376" height="72" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(28 226) scale(1.5)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="82" y="239" font-size="19" fill="#6aaeff" text-anchor="start" font-weight="700">does the work</text><text x="82" y="264" font-size="15" fill="#e6edf3" text-anchor="start">after the yes, by an agreed date</text><path d="M46 280V296" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M46 305l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="306" width="376" height="72" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><g transform="translate(28 324) scale(1.5)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="82" y="337" font-size="19" fill="#94a3b8" text-anchor="start" font-weight="700">is told</text><text x="82" y="362" font-size="15" fill="#e6edf3" text-anchor="start">at the end, by a named channel</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="0s" repeatCount="indefinite" path="M46 84V110"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.6s" repeatCount="indefinite" path="M46 182V208"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-1.2s" repeatCount="indefinite" path="M46 280V306"/></circle></svg>
```

The order of the drawing is the other advantage. Whoever is consulted comes in **before** the yes. If she was called afterwards, she was told, and the right word leaves that in plain sight.

**The price.** The table gets wider, and counting letters with a filter stops working: you count the word "answers". In a chart with more than seven roles, the verbs do not fit on a phone. The way out is to split the chart by subject, not to go back to letters.

**When not to use it.** If the whole organisation already reads a RACI without asking, changing the vocabulary costs more than it returns. A supplier contract that cites the letters also stays as it is, with the key beside it. We found no study comparing the two forms. This is practice, not proof.

## Who designs, who builds and who says yes
Many project quarrels fit into a confusion between three roles:

- **whoever designs** compares the routes, recommends one and writes down what it makes worse;
- **whoever says yes** accepts the design with its price, or refuses it, or accepts it with a written condition;
- **whoever builds** turns the accepted design into something that works, and speaks up when it does not hold.

One person can hold two of these roles in a small matter. When the design binds other teams, the author's practice is to separate the first from the second: somebody who has spent two weeks with an idea is the worst person to notice that it does not serve. The commonest confusion is another one, though. Somebody builds first, and what is ready starts to count as an approved design.

With an artificial intelligence assistant, that happens in three nights. The case below shows how.

## The waiting list, from request to result
The case is fictional, with invented dates and numbers. A year after the enrolments, the school joined a network with three others. Inês now manages enrolment for all four. Violeta is the network's principal architect. Leopoldo leads the integration team. Hortênsia is the network's director.

**The request.** On 4 May, Hortênsia meets Caio at the door: "families need to see where they are in the queue. Can we show that?". The same afternoon, she writes to Violeta asking for a design "for all four schools". Both sentences came from one person, on one day, and neither mentions the other.

**What happened.** Caio heard "build it". With an assistant, he had a working screen in three nights. Violeta heard "design it". She had two pages on the 12th. On the 15th, the two things turned up at the same meeting.

```svg alt="A notice at the top, two teams built the same screen, and three cards: the principal asks which design serves all four schools; the manager, who loses hours; the director, why the request came in through two doors" legenda="One piece of news, three questions. Notice that none of the three asks whose fault it is."
<svg viewBox="0 0 400 376" font-family="system-ui"><rect width="400" height="376" fill="#0f1419"/><rect x="12" y="12" width="376" height="46" rx="9" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="200" y="41" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Two teams built the same screen</text><path d="M30 58V313" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M30 116H48" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M57 116l-10 -6v12z" fill="#94a3b8"/><rect x="58" y="76" width="330" height="82" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(70 98) scale(1.5)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M15 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M9 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M6 15v-1a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v1" /><path d="M12 9l0 3" /></g><text x="122" y="100" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">principal</text><text x="122" y="123" font-size="15" fill="#e6edf3" text-anchor="start">Which design serves all four</text><text x="122" y="144" font-size="15" fill="#e6edf3" text-anchor="start">schools, and why?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0.0s" repeatCount="indefinite" path="M30 58V116H57"/></circle><path d="M30 214H48" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M57 214l-10 -6v12z" fill="#94a3b8"/><rect x="58" y="174" width="330" height="82" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(70 196) scale(1.5)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="122" y="198" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">manager</text><text x="122" y="221" font-size="15" fill="#e6edf3" text-anchor="start">Who loses hours over this,</text><text x="122" y="242" font-size="15" fill="#e6edf3" text-anchor="start">and what leaves the week?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0.6s" repeatCount="indefinite" path="M30 58V214H57"/></circle><path d="M30 312H48" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M57 312l-10 -6v12z" fill="#94a3b8"/><rect x="58" y="272" width="330" height="82" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(70 294) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M3 10l18 0" /><path d="M5 6l7 -3l7 3" /><path d="M4 10l0 11" /><path d="M20 10l0 11" /><path d="M8 14l0 3" /><path d="M12 14l0 3" /><path d="M16 14l0 3" /></g><text x="122" y="296" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">director</text><text x="122" y="319" font-size="15" fill="#e6edf3" text-anchor="start">Why did the request come in</text><text x="122" y="340" font-size="15" fill="#e6edf3" text-anchor="start">through two doors?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.2s" repeatCount="indefinite" path="M30 58V312H57"/></circle></svg>
```

**What was said in the room.**

"Mine is ready", says Caio. "We can switch it on on Monday."

Violeta looks at the screen. "It's good. It counts the queue by order of arrival. In two of the schools, a pupil's brother or sister goes ahead."

"Nobody told me that."

"Nobody told me you were building it."

Hortênsia looks at the clock. "So we switch Caio's on and adjust it later?"

Inês asks: "If a family sees place five, and the following week place nine, who picks up the phone?". Nobody replies. "Then this isn't yet a choice between two screens. We haven't said who chooses."

**The options.**

| Way out | What it gains | What it makes worse |
|---|---|---|
| Switch on Caio's screen and adjust it later | Ready on Monday | Two schools show the wrong order to anxious families |
| Follow the design and throw the screen away | Each person's role is clear | What Caio learned is lost, and he does not offer again |
| Stop for two days, correct the design with what the screen taught, and give the building to integration | One design, which serves all four | Three more weeks; integration drops another job; Caio sees his screen become a draft |

**The decision.** Inês chose the third, with one condition: before it goes live, ten families read the screen and say what they understood. The list went live on 8 June, three weeks later than Hortênsia wanted.

**Who won and who lost.** Families with brothers and sisters gained a correct order. Those who were waiting in May spent three more weeks ringing the office. Leopoldo postponed work he had already promised, and had to tell the people expecting it. Caio lost the authorship of what the network saw. The record says that the idea of searching by the parent's name came from his screen. He noticed. It is not the same as seeing your own screen go live.

**What nobody foresaw.** In the first week, three families rang Caio, at night, because his number was in the test version. The project had said who designs, who builds and who says yes. It had forgotten who picks up **afterwards**. The next section tells how that was repaired.

**What was left in writing.** One page, with the chart in words.

| Decision or deliverable | Network director | Enrolment manager | Architecture | Integration | School website |
|---|---|---|---|---|---|
| Choose the design | is told | **answers** | does the work | is consulted | is consulted |
| Build the list | | is told | is consulted | **answers** and does the work | is consulted |
| Accept that it can go live | is told | **answers** | is consulted | produces the proof | is consulted |
| Change the order of the queue | **answers** | drafts the proposal | is consulted | is told | is told |
| Deal with a failure once live | is told | is told | | is consulted, for two weeks | **answers** and does the work |

And three lines underneath: "Valid until 30 September. New requests come in through the enrolment manager, in writing. The director may ask anybody, and that person brings the request here."

The last sentence cost a conversation. Hortênsia heard a telling-off in it. Inês explained that it was protection: one request in a corridor had used up three nights of one person and two weeks of another.

```svg alt="Four columns: asks, designs, says yes, builds. Six arrows: written request, two options, yes with a condition, ready in test, it may go live, live with a date" legenda="Time runs downwards. There are two yeses, not one: the one that accepts the design and the one that lets it go live. Between them is the building."
<svg viewBox="0 0 400 420" font-family="system-ui"><rect width="400" height="420" fill="#0f1419"/><path d="M50 78V406" fill="none" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="3 5"/><rect x="6" y="10" width="88" height="66" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><g transform="translate(37 16) scale(1.08)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="50" y="64" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">asks</text><path d="M150 78V406" fill="none" stroke="#c084fc" stroke-width="1.5" stroke-dasharray="3 5"/><rect x="106" y="10" width="88" height="66" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(137 16) scale(1.08)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M15 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M9 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M6 15v-1a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v1" /><path d="M12 9l0 3" /></g><text x="150" y="64" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">designs</text><path d="M250 78V406" fill="none" stroke="#34d399" stroke-width="1.5" stroke-dasharray="3 5"/><rect x="206" y="10" width="88" height="66" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(237 16) scale(1.08)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="250" y="64" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">says yes</text><path d="M350 78V406" fill="none" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="3 5"/><rect x="306" y="10" width="88" height="66" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(337 16) scale(1.08)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="350" y="64" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">builds</text><rect x="37" y="101" width="127" height="20" fill="#0f1419"/><text x="100" y="116" font-size="15" fill="#e6edf3" text-anchor="middle">1. written request</text><path d="M50 128H140" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 128l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.0s" repeatCount="indefinite" path="M50 128H150"/></circle><rect x="148" y="153" width="104" height="20" fill="#0f1419"/><text x="200" y="168" font-size="15" fill="#e6edf3" text-anchor="middle">2. two options</text><path d="M150 180H240" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 180l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.4s" repeatCount="indefinite" path="M150 180H250"/></circle><rect x="218" y="205" width="163" height="20" fill="#0f1419"/><text x="300" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">3. yes, with a condition</text><path d="M250 232H340" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M350 232l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.8s" repeatCount="indefinite" path="M250 232H350"/></circle><rect x="245" y="257" width="110" height="20" fill="#0f1419"/><text x="300" y="272" font-size="15" fill="#e6edf3" text-anchor="middle">4. ready in test</text><path d="M350 284H260" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 284l10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2000000000000002s" repeatCount="indefinite" path="M350 284H250"/></circle><rect x="242" y="309" width="116" height="20" fill="#0f1419"/><text x="300" y="324" font-size="15" fill="#e6edf3" text-anchor="middle">5. it may go live</text><path d="M250 336H340" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M350 336l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.6s" repeatCount="indefinite" path="M250 336H350"/></circle><rect x="84" y="361" width="132" height="20" fill="#0f1419"/><text x="150" y="376" font-size="15" fill="#e6edf3" text-anchor="middle">6. live, with a date</text><path d="M250 388H60" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M50 388l10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-2.0s" repeatCount="indefinite" path="M250 388H50"/></circle></svg>
```

**The sign that it is time to change.** If two requests in a row come in through another door again, the chart is not wrong: the agreed door is too slow. Measure how many days a written request waits for a reply.

::: exemplo A yes comes in three forms
**Yes.** "I accept design 2, with the price that is written here."

**Yes, with a condition.** "I accept, if ten families read it first. Aline checks that, by the 5th." The condition has an owner and a date; without both, it is a maybe.

**No.** "I do not accept it: the order changes when there are brothers and sisters. I will look again when the design says how." The no says what would turn it into a yes.

"Let's keep moving" is none of the three. Whoever hears it should ask which one it is.
:::

### A yes that nobody uses goes back to where it was
One of the author's practices is uncomfortable for people who keep a low profile. When somebody receives, in public, the power to decide, they need to **use it** soon: approve something, refuse something, record it, keep the chart alive. Inês was given the yes on the design in a room with five people. If she let three weeks go by without using it, the next question would go straight to Hortênsia, and nobody would have taken anything away from Inês.

The price is being seen. A person who decides little and says less may be doing everything right, and the room has no way of knowing.

## A handover between teams ends with whoever receives it
Hortênsia's request ended with a live screen. The work did not end. Leopoldo's team built it, and Caio's was going to look after it from then on. What was missing was the handover.

[aula:interacao] shows the five-part script hospitals use at a change of shift, and [aula:arqpapeis] its trial in a Brazilian hospital. In software, Christoph Stettina and Egbert Kroon heard people from 30 teams about delivering projects to those who will maintain them. The largest gaps they perceived were in the usefulness of the design and requirements documents. What helped most, they said, was having maintenance people inside the building work, before delivery [@stettina2013]. We read the abstract. It is the perception of those who took part, with no measure of what came later.

The finding fits into one sentence for a manager: **invite whoever will receive the work while something can still be changed.** That is what was missing with Caio. On the chart he appears as "is consulted"; during the work, nobody called him.

```svg alt="Four states of a handover: prepared, accepted, shadowed and handed over. A red line goes back from accepted to prepared" legenda="Follow it from top to bottom. The return in red is a right of whoever receives, not a failure of whoever delivers."
<svg viewBox="0 0 400 392" font-family="system-ui"><rect width="400" height="392" fill="#0f1419"/><rect x="70" y="12" width="318" height="54" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><g transform="translate(82 25) scale(1.17)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="122" y="35" font-size="16" fill="#94a3b8" text-anchor="start" font-weight="700">prepared</text><text x="122" y="56" font-size="15" fill="#e6edf3" text-anchor="start">the sheet is written</text><path d="M229 66V80" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M229 89l-6 -10h12z" fill="#94a3b8"/><rect x="70" y="90" width="318" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(82 103) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="122" y="113" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">accepted</text><text x="122" y="134" font-size="15" fill="#e6edf3" text-anchor="start">the receiver said yes</text><path d="M229 144V158" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M229 167l-6 -10h12z" fill="#94a3b8"/><rect x="70" y="168" width="318" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(82 181) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="122" y="191" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">shadowed</text><text x="122" y="212" font-size="15" fill="#e6edf3" text-anchor="start">both teams, two weeks</text><path d="M229 222V236" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M229 245l-6 -10h12z" fill="#94a3b8"/><rect x="70" y="246" width="318" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(82 259) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="122" y="269" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">handed over</text><text x="122" y="290" font-size="15" fill="#e6edf3" text-anchor="start">they solve a case unaided</text><path d="M70 117H36V49" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M36 39H60" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M69 39l-10 -6v12z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.0s" repeatCount="indefinite" path="M229 66V87"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.6s" repeatCount="indefinite" path="M229 144V165"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-1.2s" repeatCount="indefinite" path="M229 222V243"/></circle><text x="12" y="350" font-size="15" fill="#fb8b8b" text-anchor="start">Red line: something is missing, and</text><text x="12" y="372" font-size="15" fill="#fb8b8b" text-anchor="start">the sheet goes back with the reason.</text></svg>
```

The sheet Leopoldo and Caio filled in has seven rows. On the right, the same sheet, blank.

| Question | Waiting list | Yours |
|---|---|---|
| What is handed over, and what is not | The screen and the notice to families are; the rule on the order stays with the director | |
| Who delivers and who receives, and who stands in | Integration delivers; the website receives; Tomás stands in during holidays | |
| What is still pending | Small lettering on phones; one school without a list of brothers and sisters | |
| What may go wrong, and what to do | Wrong order: switch the screen off and publish the phone number | |
| What has already been promised, to whom | A reply to families within one working day | |
| Which case proves the receiver can cope | One change of order, from request to live, without integration | |
| Until when the old team answers | 22 June, by message; after that, by written request only | |

Whoever receives has three replies, like whoever says yes: accepted, accepted with a condition, returned. Caio returned the first version. The row on what may go wrong was missing. Leopoldo was put out for an afternoon. The following week, that was the row Tomás used.

**The price.** Two weeks with both teams on one subject, and the hurry of people who already have another task. **When to shrink it.** If the change is small and the same team goes on looking after it, a paragraph will do.

::: limite No manager hands over work alone
Those who build and those who receive know the work; the manager knows the weeks. Her part is a different one: making sure the two weeks exist in both teams' plans. A handover booked for after hours is a handover that will not happen.
:::

## The same chart, seen from three chairs
The meeting on the 15th holds three different jobs, and confusion starts when one chair does another's.

| | Principal: Violeta | Manager: Inês | Director: Hortênsia |
|---|---|---|---|
| **What she does** | Compares the two routes by what each makes worse; says what serves all four schools | Chooses on that basis; puts the hours in the plan; looks after the conversation with Caio | Says where requests come in; decides the order of the queue, which affects families |
| **What she signs** | "This design can bear what is written here" | "I accept the design and its cost" | "This is the network's rule" |
| **What she does not do for the others** | Does not hand out the hours of Leopoldo's team | Does not redesign the screen in the meeting | Does not choose between the two screens to get it over with |
| **What she asks** | "What would make this design stop serving?" | "What goes out for this to come in?" | "Why did two people hear two things?" |

The third row is the one most often broken, and nearly always out of kindness. Violeta could redesign Leopoldo's week, because she sees the whole route. Hortênsia could end the discussion with one sentence. Either way the meeting would finish earlier, and at the next one nobody would bring the decision to Inês.

## The assistant fills in the grid; the person accepts the word
Building a chart is a good job to share with artificial intelligence, with the boundary in the right place.

**What the machine does well.** It reads the minutes and messages you are allowed to use, finds the sentences in which somebody commits themselves and proposes a row for each. It compares the chart with the system's list of access rights. It points out a row where nobody answers, or where two people do.

**What it cannot do.** Say that somebody has accepted. Accepting is an act by the person. [aula:resumoreuniao] shows what happens when an automatic summary turns "somebody could look at that" into a task with a name and a deadline.

The request Inês wrote to the assistant, for you to copy:

::: exemplo A request with a boundary
"Read the attached minutes. For each decision or deliverable, propose a row saying who answers, who does the work, who is consulted and who is told. Beside each name, copy the **exact sentence** that supports it. Without a sentence, write *no owner*. Do not deduce anything from job titles. At the end, list what has no owner and the sentences you could not classify."
:::

```svg alt="Three bands that narrow: 14 remarks marked by the assistant, 9 became a proposed row, 6 confirmed by the person. Underneath, 2 changed verb and 1 was refused" legenda="Look at the last step. All nine proposals were well written, and three did not say what the person had meant. Invented numbers."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><path d="M20.0 12H380.0L350.0 74H50.0Z" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(146 18) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="196" y="41" font-size="24" fill="#6aaeff" text-anchor="start" font-weight="700">14</text><text x="200" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">remarks marked by the assistant</text><path d="M200 74V93" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 103l-6 -10h12z" fill="#94a3b8"/><path d="M50.0 104H350.0L320.0 166H80.0Z" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(146 110) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="196" y="133" font-size="24" fill="#c084fc" text-anchor="start" font-weight="700">9</text><text x="200" y="156" font-size="15" fill="#e6edf3" text-anchor="middle">became a proposed row</text><path d="M200 166V185" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 195l-6 -10h12z" fill="#94a3b8"/><path d="M69.0 196H331.0L301.0 258H99.0Z" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(146 202) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="196" y="225" font-size="24" fill="#34d399" text-anchor="start" font-weight="700">6</text><text x="200" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">the person confirmed them</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="0s" repeatCount="indefinite" path="M200 74V104"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.8s" repeatCount="indefinite" path="M200 166V196"/></circle><rect x="12" y="290" width="376" height="70" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(24 308) scale(1.42)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="72" y="319" font-size="15" fill="#e6edf3" text-anchor="start">2 changed verb and 1 was refused:</text><text x="72" y="342" font-size="15" fill="#a9b7c6" text-anchor="start">“I only said someone could look”</text></svg>
```

**How to check it,** in three steps and in this order:

1. **Open the sentence** behind the rows that weigh most. If it does not say what the row says, the row goes.
2. **Ask the person**, in writing: "I understood that you answer for this until the 8th. Is that right?". Without a reply, the row still has no owner.
3. **Let a program count.** One "answers" per row has a right answer, and is work for an automatic check. It shows consistency; it does not show that the person named is the right one [@huwyler2026, p. 5].

**The price.** Three more questions than sending the chart as it came out. **When not to use it.** If the conversation dealt with somebody's life or performance, it goes into no tool at all. A chart of five rows is quicker by hand.

# quebre
## Little is known about the effect of a RACI
Start with the direct evidence, which is short. This lesson's searches, in databases of theses and articles, found three kinds of work.

**Accounts of building one.** Natalia Michalek designed, applied and adjusted a matrix in three project portfolios of an international organisation, between 2023 and 2024 [@michalek2026, abstract]. Finatto did something similar in a clinical study and reported that the matrix helped to size the team and showed the need to train newcomers [@finatto2018, abstract]. In both, whoever created the chart also evaluated it, and there was no comparison group.

**Proposals for new fields.** Hernan Huwyler gathered the matrices published for artificial intelligence systems and concluded that they are a practical way of making it explicit who answers, without strong evidence, across organisations, that they improve the outcome by themselves [@huwyler2026, p. 4-5]. The text is a manuscript without peer review.

**Rules a machine can check.** The same author verified 158 activities against rules such as "one A per row". He makes the caveat that matters: passing the rules shows consistency, not that the person named is the right one [@huwyler2026, p. 5].

We did not find in this search a study comparing projects with and without a RACI, chosen at random. That does not prove that none exists. It proves that anyone promising "projects with a RACI succeed more often" needs to show where they got it.

The indirect argument is a little firmer. A meta-analysis from 2000 redid, with more data, the sum on unclear roles and performance, and found a correlation of -0.21 [@tubre2000, abstract]. The 1985 version, discussed in [aula:quemdecide], found smaller values when somebody else measured the performance. A correlation of -0.21 corresponds to about 4% of the variation. It is too little to promise miracles and enough not to dismiss. The same study found that the link changes with the type of work and with who does the rating.

Another meta-analysis assessed team building programmes, one kind of which clarifies roles. The average effect was moderate, and showed up more in how people feel and work together [@klein2009, abstract]. Of both papers we read the abstract.

## HealthCare.gov: eighteen warnings and no owner
On 1 October 2013, the United States government opened the website through which residents of 36 states would buy health insurance. It fell over. The report by the department's audit office, published in 2016, heard 86 people and read thousands of documents. The failure it considers **most critical** was not technical: it was the absence of clear leadership, which delayed decisions and confused tasks [@oig2016, p. i].

The story has the shape of a row without an A that nobody wanted to face:

- **At the start**, no official below the agency's top post answered for the programme. The leadership never declared who the "business owner" was [@oig2016, p. 10].
- **At the end of 2011**, the White House chief information officer warned that leadership was fragmented and recommended one person at the head of the project. In December of the same year, a technical official at the agency complained that nobody was there to sign off the requirements [@oig2016, p. 10, 15].
- **Between July 2011 and July 2013**, the agency received **18 documented warnings** about the problems. The most common advice was to install a single leader and stop changing the rules [@oig2016, p. 21].
- **In early 2013**, the agency followed the advice, on paper. It gave the project to its chief operating officer. The appointment was not formally announced, did not come with clear responsibilities, and the person already had an enormous job, with the deputy's post vacant [@oig2016, p. 22].

```svg alt="One question, who leads the project, with four answers: division 1, division 2, division 3 and division 4, and a fifth, a vacant post. Below, the 18 warnings between 2011 and 2013" legenda="The answers came from people on the project itself, in separate interviews. The documents held scattered signs; the same question, put to several people, brought the disagreement into view."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><rect x="50" y="12" width="300" height="46" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="200" y="41" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Who leads the project?</text><path d="M200 58V74H44V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="8" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="116" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">division</text><text x="44" y="138" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">1</text><path d="M200 58V74H122V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="86" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="122" y="116" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">division</text><text x="122" y="138" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><path d="M200 58V74H200V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="164" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="116" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">division</text><text x="200" y="138" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">3</text><path d="M200 58V74H278V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="242" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="278" y="116" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">division</text><text x="278" y="138" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">4</text><path d="M200 58V74H356V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="320" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="356" y="116" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">vacant</text><text x="356" y="138" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">post</text><text x="14" y="188" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">18 warnings in writing</text><path d="M20 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M41 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M62 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M83 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M104 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M125 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M146 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M167 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M188 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M209 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M230 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M251 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M272 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M293 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M314 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M335 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M356 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M377 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M12 242H388" stroke="#94a3b8" stroke-width="2"/><text x="14" y="264" font-size="15" fill="#a9b7c6" text-anchor="start">Jul 2011</text><text x="386" y="264" font-size="15" fill="#a9b7c6" text-anchor="end">Jul 2013</text><text x="14" y="298" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">One question showed the disagreement.</text></svg>
```

The last item is the most instructive for anyone building charts. An automatic check would have passed it: there was an A, and it was a person. Three things were missing that the letter does not record. **Nobody had been told**; the group "sort of knew", in the words of one person interviewed [@oig2016, p. 22]. **The power had not been defined.** And **there was no time**. Compare that with the Brazilian decree in the previous section, which demands exactly those three.

There was another empty row. An adviser recommended hiring somebody to integrate the parts of the system. The agency's technical leadership understood that the agency itself already played that role. The contractor thought nobody did, and reported having done extra work because of it [@oig2016, p. 22]. It is the invisible mistake from volleyball: on one side, "it's ours"; on the other, "it's nobody's". The two sentences lived side by side through the project.

And there was one A that worked, at the worst hour. Federal rules require an official to sign the authorisation to operate and **accept the risk**. Days before the opening, the head of security raised doubts about the testing. The leadership concluded that the signature should move up a level. It was signed by the highest official in the agency, valid for six months and with a correction plan [@oig2016, p. 29]. The decision can be criticised. But the owner of the risk was known, with a name, a deadline and a condition.

The recovery confirms part of the lesson and complicates another. The head of the agency took over in person, and in August 2014 one person was hired only to run the programme [@oig2016, p. 62]. At the same time, the agency adopted what it called a **badgeless and titleless** culture, in which anybody could point out a problem, whichever company they came from [@oig2016, p. 45]. The repair joined a stronger A to weaker borders between the R holders.

::: limite What the case allows us to conclude
The report looks back, knowing the outcome, and lists several other factors: a fixed deadline, uncertain money, changing rules, a badly managed contract. It says that clear leadership **may** have corrected many of the deficiencies [@oig2016, p. 20]. There is no way to repeat the project with an A and compare.
:::

## The World Cup Responsibility Matrix: when a green light is a declaration
Brazil has a case in which the chart was itself the instrument of government. After the difficulties of the 2007 Pan American Games, the Federal Court of Accounts, *Tribunal de Contas da União*, ruled that the preparations for the 2014 World Cup should have a **Responsibility Matrix**, *Matriz de Responsabilidades*, setting out what fell to the federal government, the states and the cities. Being in the matrix became a condition for obtaining federal finance, for using a faster procurement regime and for staying outside a debt limit [@tcu2012, report, items 11 and 12].

The first version held 94 projects and 23.8 billion reais [@tcu2012, report, item 13]. In November 2011, of the 49 urban transport works in the matrix, **eight** had a signed contract and four had received their first payment [@tcu2012, report, item 55].

The most useful passage of the ruling is in the opinion. The ministry in charge of cities followed the works with traffic lights: 26 green, 19 amber and five red. The reporting judge noticed how the colour was chosen. It came from the **date given by whoever was building**. Anyone who declared they would finish by the end of 2013 was green. Anyone who declared a date after May 2014 was red. There was not enough critical examination of the deadlines, and this was the information that fed the decision to keep a project or take it out [@tcu2012, opinion].

```svg alt="Flow from top to bottom: the city declares the date, the ministry paints the colour from the date, the managing group decides to keep the project. Beside it, the missing question: who checked?" legenda="Follow the arrows. The same information passes through three bodies and looks more reliable at each one, without anybody having verified it."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="232" height="60" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="24" y="37" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">The builder declares</text><text x="24" y="59" font-size="15" fill="#e6edf3" text-anchor="start">finished by December</text><path d="M128 72V92" stroke="#94a3b8" stroke-width="2.5"/><path d="M128 100l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="100" width="232" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="24" y="125" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">The ministry paints</text><text x="24" y="147" font-size="15" fill="#e6edf3" text-anchor="start">green, from the date</text><path d="M128 160V180" stroke="#94a3b8" stroke-width="2.5"/><path d="M128 188l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="188" width="232" height="60" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="24" y="213" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">The group decides</text><text x="24" y="235" font-size="15" fill="#e6edf3" text-anchor="start">to keep the project</text><circle cx="224" cy="118" r="8" fill="#34d399"/><rect x="262" y="60" width="126" height="116" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="325" y="88" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Missing</text><text x="325" y="112" font-size="15" fill="#e6edf3" text-anchor="middle">somebody to</text><text x="325" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">examine</text><text x="325" y="160" font-size="15" fill="#e6edf3" text-anchor="middle">the date</text><path d="M262 130H252" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 3"/><text x="14" y="280" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The same sentence, three times</text><text x="14" y="304" font-size="15" fill="#a9b7c6" text-anchor="start">The colour added no information.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M128 72V188"/></circle></svg>
```

The sentence in the opinion that sums up the lesson speaks of a relationship of **shared responsibility, not submission**, between the governments [@tcu2012, opinion]. In chart language: whoever receives the information and does not examine it has turned the A into a rubber stamp.

The outcome shows another property of charts tied to money. Over time, targets were adjusted and works that would not be ready were **removed from the matrix** [@senado2016, p. 3]. Anderson Ferreira da Silva compared the versions city by city, in his thesis at the University of Brasília. The case of Brasília is the light rail line: the work dropped out of the plans, blocked by court rulings and by heritage questions, and what remained was the abandoned structure of a station [@silva2019, p. 136].

Taking out of the chart what is not going to happen is honest, and it was what the court asked for. The danger lies in reading the last version as if it were the first. A matrix in which everything is green may be a project that went well or a chart from which whatever went wrong has been removed. **Keep the versions**, with the date and the reason for each row taken out. The design is modest: a cut row stays visible, struck through, with the name of whoever decided to cut it.

## When the bounded collective beat the individual role
The case against the rule of the single A is a good one and deserves to be told in full. The emergency department studied by Valentine and Edmondson had very clear roles. Each person knew what was theirs. Even so, patients waited a long time, because nobody answered, together with anybody, for a group of patients.

The redesign divided the department into fixed pods of six places: three nurses, two residents and one attending physician. The people changed every shift. The **pod** was permanent and answered, as a whole, for a set of patients [@valentine2015, p. 406]. The average time in the department fell by about three hours, from a previous average of eight, which is almost 40%, after allowing for other changes in the period [@valentine2015, p. 418].

The authors' explanation is not "they removed the boss". It is that the boundary created three things: people who held one another to account, a shared view of what was in progress and a feeling of belonging [@valentine2015, p. 405]. The best summary is this: before, responsibility was divided by **function**; afterwards, it was divided by **patient**.

::: debate One person or a group?
**For one person.** Holmström shows why a shared result weakens effort [@holmstrom1982]. The audit of HealthCare.gov shows a project in which four divisions were thought to be in charge [@oig2016, p. 10].

**For the group.** The emergency department improved with collective responsibility [@valentine2015, p. 418]. Scrum gives the whole team responsibility for the increment [@scrumguide2020].

**What separates the cases**, in this lesson's reading, are four conditions. The group is small. Each person's work is visible to the others. The task is whole, from start to finish. And feedback comes within hours. In the American project, none of the four was present.
:::

The authors warn that this is a single hospital, with especially poor performance beforehand, and that strong conclusions about performance cannot come from one case [@valentine2015, p. 420]. It serves to knock down the word "always". It does not serve to put another in its place.

## Two signatures are almost never two checks
Those who defend two A letters are usually thinking of safety: if one person misses the mistake, the other sees it. Nursing tests this idea every day. In many hospitals, two professionals must check certain medicines before giving them.

Amanda Koyama and colleagues reviewed 13 studies of the practice and concluded that there is not enough evidence that checking in pairs reduces errors compared with checking once. Only three studies said whether the second check was truly **independent** [@koyama2019, results and discussion].

Later, part of the same team went to look closely. They followed 298 nurses at a children's hospital, through 5,140 doses. For 3,563 of them, the pair was mandatory. The rule was met 93.5% of the time, and only **36 checks**, 1%, were independent. In 92.5%, the first person told the second what was to be checked, and the second was already looking with the answer in mind. Where the pair was mandatory, the link with fewer errors was not significant: an odds ratio of 0.89, with an interval from 0.65 to 1.21 [@westbrook2020, results].

```svg alt="Three bars over 3,563 doses with a mandatory pair: 1% independent checks, 92.5% in which the first person gave hints to the second, 6.5% incomplete or missing" legenda="Compare the sizes. The rule of two signatures was met for almost every dose, and almost none had two separate looks."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="28" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">3,563 doses with a mandatory pair</text><text x="14" y="60" font-size="15" fill="#e6edf3" text-anchor="start">Independent check</text><rect x="14" y="68" width="290" height="20" rx="4" fill="#24303d"/><rect x="14" y="68" width="3" height="20" rx="4" fill="#34d399"/><text x="316" y="84" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">1%</text><text x="14" y="118" font-size="15" fill="#e6edf3" text-anchor="start">With hints from the first person</text><rect x="14" y="126" width="290" height="20" rx="4" fill="#24303d"/><rect x="14" y="126" width="268" height="20" rx="4" fill="#facc15"/><text x="316" y="142" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">92.5%</text><text x="14" y="176" font-size="15" fill="#e6edf3" text-anchor="start">Incomplete or missing</text><rect x="14" y="184" width="290" height="20" rx="4" fill="#24303d"/><rect x="14" y="184" width="19" height="20" rx="4" fill="#fb8b8b"/><text x="316" y="200" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">6.5%</text></svg>
```

The most interesting detail comes from the other group. Where the rule did **not** oblige them, and the professionals chose to check in pairs, there were fewer errors: 0.71, with an interval from 0.54 to 0.95 [@westbrook2020, results]. This is observation, not random allocation. Those who choose to check may be more careful, or may have noticed something odd about that dose. One possible explanation is that the chosen check was done with more attention.

And there was a measured cost: 6.4 minutes per pair, on average [@westbrook2020, results].

There is a result on the other side, and it should be cited. In a simulation with 43 pairs allocated at random and mistakes planted on purpose, 33% of those checking in pairs found one of the mistakes, against 9% of those checking once [@westbrook2020, introduction]. In the laboratory, when it is known that the partner is really going to check, the second look helps. On the ward, it turned into agreement.

Translating this to a project chart calls for care, because medicine is not a schedule. Three uses seem safe. If you want two pairs of eyes, give each pair a **different** question. Ask for the second opinion **before** showing the first. And do not call somebody an A if all they do is check: the second person has a mandatory C, with a deadline, or has a row of their own.

### Signing together is not sharing the A
In a decision with a wide reach, more than one person signs on purpose. That is what levels 4, strategic, and 5, principle, ask for on the ladder of five levels of decision, an **original model by Sophie Pyxis**, the author of the course, published in the [adr_hub](https://github.com/sophie-pyxis/adr_hub) project and explained in [aula:adr]. It fits with the single A when each signature answers a question of its own. At the school, "how long to keep families' documents" holds for every class:

| Who signs | What the signature says | If they say no |
|---|---|---|
| Tomás, with the A | "This period works, and I answer for it" | There is no decision |
| Legal | "The law allows this period" | The period changes; nobody in the house overrules it |
| Head teacher | "We accept the cost of keeping and of deleting" | The period or the cost changes |

Tomás is still the name people look for. The other two have more than a C: without their signature, the row does not hold. That is why the date for an answer is written beside it. Without one, the signature becomes an endless wait.

The corridor sentence changes. "Legal wouldn't let us" becomes "this was the decision, these people signed it, each for this reason". Before asking for one more signature, ask what only that person can answer. If it repeats somebody else's question, it is the second check on the doses, with the answer already in mind.

## In code, the owner helps in one company and almost vanishes in another community
Programs let you measure ownership in a way that ordinary projects do not: you can count who changed each file. Christian Bird and colleagues did this for Windows Vista and Windows 7. They called a minor contributor anyone with less than 5% of the changes to a component [@bird2011, p. 3]. Components with many minor contributors failed more, even after allowing for size, complexity and the number of changes. Having one strong main owner also helped, with a weaker effect [@bird2011, p. 7].

The story could stop there, and many talks do stop there. In 2014, Foucault, Falleri and Blanc repeated the study in seven open source projects. The relationship was weak: at best, fewer than half the projects showed a significant correlation, and the **size** of the module explained a good deal more [@foucault2014, abstract]. The following year, a Microsoft team redid the analysis on four of the company's products and found the link again [@greiler2015, p. 1].

| Study | Where | Does ownership matter? |
|---|---|---|
| Bird and others, 2011 | Two Microsoft systems | Yes, above all the number of minor contributors |
| Foucault and others, 2014 | Seven open projects in Java | Little; size weighs more |
| Greiler and others, 2015 | Four Microsoft products | Yes |

The pattern suggests that ownership depends on the setting. Inside a company, with deadlines and fixed teams, whoever passes through a component without knowing it leaves defects behind. In open projects, a few people do almost everything, and there is little variation to compare. That is what the second team proposes [@foucault2014, abstract].

For your chart, the lesson is about method. All three are observational studies, and they measure **who touched the files**, which is the R, not who answered for it. Anyone citing this research to defend one A per component is taking a step further than the data.

## When the A serves as a bumper
Madeleine Clare Elish studied accidents in which a person took the blame for a system they barely controlled. She gave the pattern the name **moral crumple zone**. In a car, the crumple zone absorbs the impact to protect those inside. In an automated system, the nearest person absorbs the responsibility, and what is protected is the system [@elish2019, p. 40-41]. One of the cases is the nuclear accident at Three Mile Island, where the first news reports spoke of operator error, and only later did the faults of the control panel enter the account [@elish2019, p. 43-45].

A RACI row can manufacture one of these zones in ten seconds. There are three signs: the person with the A did not choose the deadline, cannot stop the work and was only told at the end.

The subject has become more urgent with artificial intelligence agents. It is tempting to write "R: agent; A: Marta" and consider the risk settled. A survey of 885 product managers at Microsoft, carried out partly by the company's own people, put in its title the words of one participant: accountability must not be delegated to non-human actors [@ulloa2025, p. 1]. The principle is good, and incomplete. If the agent makes two hundred changes a day, Marta cannot examine any of them. The A exists, has a person's name, and is a bumper.

The question that repairs the row is the same as in the first test of this lesson, with a sum beside it: *how many actions a day can Marta really examine?* If the answer is twenty, the agent makes twenty, or somebody designs a check that does not depend on Marta. The budget of what a person can review is what limits the R, and not the other way round.

## Who loses with the chart
- **Those who organise without a letter.** Somebody books the workshop, chases the answers, updates the list of stand-ins. That work rarely has a row. If it does, count who receives it, with the research by Babcock and colleagues in mind [@babcock2017, p. 733].
- **Those who have the R and disagree.** The chart says they do the work. It does not say what they do when they think the decision is wrong. Write down the way out: to whom they appeal, and whether the work stops meanwhile.
- **Those who receive the consequence.** Patients, students, families and customers usually appear as an I, when they appear at all.
- **Those who arrived later.** The chart was negotiated by people who have left. The newcomer receives the letters as if they were a law of nature. An expiry date on the sheet gives them the right to ask.
- **Those left holding the hot potato.** If the same team receives every difficult row, there is a relationship of force, and a neutral spreadsheet helps to hide it.

## When not to make a RACI
Five people in the same room do not need a chart. An emergency does not wait for one; what counts there is the role agreed beforehand, as in [aula:incidente]. An exploratory project, in which nobody yet knows what decisions will come, changes too fast for a fixed chart, and a list of the week's three decisions serves better.

And there is a case in which it does harm: when the problem is trust. If two directors are not speaking, a chart gives each of them a document to use against the other. The conversation comes first. If it does not happen, the question goes up, as [aula:discordar] shows.

# agora
## For Monday: repairing a chart that already exists
Most teams do not start from nothing. There is a chart in some folder, made at the beginning of the project. These forty-five minutes tell you whether it still works.

1. **Choose the five rows that matter most (5 min).** Those with a public deadline, money or personal data.
2. **Ask three people, separately, who decides each one (10 min).** Compare with the chart. Two comparisons matter: the people with one another, and the people with the paper.
3. **Read the two sentences (5 min).** "Can say yes or no without asking permission." "If it fails, is the one who will explain." Mark the rows where only one is true.
4. **Look for the missing name (5 min).** Who stands in? Does the person still work here? Do they know they have the letter?
5. **Add up the A letters per person, counting the other projects (5 min).**
6. **Repair a single row (10 min).** The one with most disagreement. Take a written question to the right people, with a date for the answer.
7. **Write the expiry (5 min).** A date and a name: how long the chart is valid and who rereads it.

Step 6 calls for discipline. The urge is to redo the whole chart. One row repaired this week teaches more than fifteen reviewed in a meeting next month.

::: exemplo The message that opens the conversation
"Hi, Aline and Caio. I asked four people who decides changes to the form, and the answers were split between the two of you. Nobody got it wrong: we never agreed on it. My proposal: Aline decides the questions, because she answers to the families; Caio decides when the change goes in, because he knows what breaks. If nobody proposes anything else by Thursday, I will write it on the chart like that, and we will reread it in 30 days."
:::

The message does four things: it shows the fact without accusing, splits the decision in two, proposes instead of asking into the void and says what silence means. The case is fictional.

## The following week, in minutes
The 45-minute repair is Monday. The rest of the week swaps letters for words, finds the door through which requests come in and prepares a handover.

| Day | What to do | Minutes | What remains |
|---|---|---|---|
| Monday | The repair above, with five rows | 45 | One row settled |
| Tuesday | Rewrite the five rows with verbs; read them aloud to somebody from outside | 25 | The chart in words |
| Wednesday | List the last ten requests and where each one came in | 20 | The agreed door, in one sentence |
| Thursday | Fill in the handover sheet for a piece of work that will change hands, with whoever receives it | 40 | Seven rows, and what was returned |
| Friday | Ask each person with "answers" to confirm, in writing | 15 | The confirmations, with a date |

That is 145 minutes. If you have only an hour, do Monday and Friday: without each person's yes, the rest is drafting.

## The contract of roles, blank
Copy it. One row per decision, up to ten rows, with roles across the top and names on the list beside it.

| Decision or deliverable | Who asks | Who designs | Who says yes | Who builds | Who looks after it later | Who is told, and by what channel |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |

And the four lines underneath, which are worth as much as the table:

- **New requests come in through:** ____
- **Valid until:** ____ **Reread by:** ____
- **No owner, on purpose:** ____ **until** ____ **, to be settled by** ____
- **If there is no reply in** ____ **working days, the question goes up to:** ____

The last line is agreed before there is a case. With the rule written down, taking the question upwards stops sounding like a complaint, and [aula:escalar2] shows how to say it.

## Exercises, from the first to one that would fit a qualifying exam
::: exercicio 1. Decision or task?
Separate: (a) migrate the old records; (b) accept that the migrated records are correct; (c) write the manual; (d) switch off the old system; (e) tell the neighbouring schools. Which deserve their own row with an A?
:::

::: solucao
Clear decisions: (b) and (d). Both say yes or no to something that is expensive to undo. Task (a) feeds (b), and whoever migrates should not be the only person to accept.

(c) is a task; it becomes a decision if the manual needs approval. (e) looks like a task and hides a decision: **what** to say and **when**. If the answer is controversial, give it a row.
:::

::: exercicio 2. Territory or hot potato?
In an electronic health record project, three teams fight for the A of "define the home screen" and none accepts the A of "check allergies imported from the old system". What conversation do you open in each case?
:::

::: solucao
The first is a fight over territory. Ask what each team loses if the screen goes to another. If the answer is "our notices disappear", guarantee the notices and leave a single A.

The second is a hot potato: a lot of work and a mistake that could hurt somebody. Ask what would make somebody accept. Probably time, access to both systems and a second person to check a sample. While nobody accepts, the row belongs to whoever is above, and the import does not go live.

The two rows carry very different weights. If the meeting spends forty minutes on the screen and five on the allergies, say so out loud.
:::

::: exercicio 3. Does the chart fit?
There are six decisions. $d_1$ and $d_2$ can only go to Ana. $d_3$ can go to Ana or Bento. $d_4$, only to Bento. $d_5$ can go to Bento or Clara. $d_6$ can go to any of the three. With a limit of two A letters per person, does the chart fit? And if Bento goes on leave?
:::

::: solucao
It fits. Ana takes $d_1$ and $d_2$. Bento, $d_3$ and $d_4$. Clara, $d_5$ and $d_6$.

Without Bento it does not fit, for two reasons. $d_4$ has nobody: the group $\{d_4\}$ has one decision and zero people. And the group $\{d_1, d_2, d_3\}$ depends on Ana alone, with three decisions against a limit of two.

The ways out come from the groups themselves. Somebody must be prepared for $d_4$ **and** somebody other than Ana for one of the other three. Hiring a person who can only do $d_5$ solves nothing.
:::

::: exercicio 4. The team's sum
In the example with the result shared equally, with cost $a_i^2/2$, how hard does each person try in a group of five? What fraction of the maximum gain does the group reach? What changes if one person receives the whole result and the other four receive nothing?
:::

::: solucao
Each one receives a fifth of what they produce and chooses effort $1/5$. The fraction is $(2 \cdot 5 - 1)/25 = 9/25 = 36\%$.

If one person receives everything, they try 1 and the others 0. The result is 1, the cost is $1/2$, and the gain is $1/2$. The group's maximum is $5/2$. The fraction falls to **20%**.

Placing the whole consequence on one person, without changing anything else, turned out **worse** than sharing it. The A helps only when it comes with the means to mobilise the others: to see the work, to press, to remove obstacles, to give recognition. The model has none of that, and this is why it condemns the letter on its own.
:::

::: exercicio 5. Congruence
In a project, $C_R$ shows that seven pairs of people depend on each other. The recorded conversations cover three of them and four more pairs with no dependency. What is the congruence? What decisions would you take?
:::

::: solucao
The congruence is $3/7 \approx 43\%$. The four extra pairs do not enter the sum: the measure asks what share of the need was met, not how much conversation there is.

There are two moves. For the four missing pairs, start with those of greatest weight and create a C or a direct channel. For the four pairs that talk with no apparent dependency, do **not** cut straight away. The dependency may be of a kind that files do not show, such as teaching somebody. Ask.
:::

::: exercicio 6. Two doors for one request
A waste pickers' cooperative wants an alert when the lorry is late. The chairman asked Luana, a technician, in the corridor, and also opened a request with the systems team. Luana made a version in one night, with an assistant, and twelve people already use it. The systems team has set its start for three weeks from now. Write the contract of roles in words, with three rows, the message that you, the manager, send Luana and the question you put to the chairman.
:::

::: solucao
One possible chart. **Choose the design:** the manager answers, systems does the work, Luana is consulted, because she knows what twelve people use. **Build it:** systems answers and does the work, Luana is consulted. **Keep the current version until the change:** Luana answers and does the work, for three weeks, with hours in her plan.

To Luana: "Your version already helps twelve people, and it stays live until the new one arrives. I need you to show the systems team what you learned, on Thursday. What leaves your week so that this fits?". To the chairman: "When you ask two people for something, which of the two answers counts?".

**Marking, from 0 to 5.** There is a single "answers" per row (1). Luana is consulted before the choice, not told afterwards (1). Somebody answers for the version already in use (1). The message recognises what was done and deals with the hours (1). The question to the chairman points at the door, not at blame (1). Take two marks off anyone who switches off Luana's version without asking the twelve people.
:::

::: exercicio 6. Qualifying question
A fictional public network of 40 clinics is about to change its booking system. There are three organisations: the health department, a contracted company and the association of clinics. The chart has 22 decisions. These are the facts:

- 14 of the 22 A letters are with the department's technology director. She holds an A in two more projects.
- "Declare a clinic ready to migrate" has its A at the contracted company. The contract pays per clinic migrated.
- In separate interviews, 9 out of 12 people correctly named who approves the schedule. On who can **stop** a migration in progress, there were five different answers.
- The receptionists, who will use the system, appear as an I in every row.
- The three pilot clinics migrated without incident. All three were chosen for being the best organised.
- The association proposes that each clinic should answer, as a whole, for its own migration, as in the case of the emergency department.

Say whether the chart should be approved, what changes before the fourth clinic and how you would answer the association.
:::

::: solucao
**The chart should not be approved as it stands.** Five observations support the answer, and the order matters.

*First: the conflict of interest.* Whoever is paid per clinic migrated cannot be the one to declare the clinic ready. It is not a suspicion about the company; it is the same problem as the World Cup traffic lights, where the colour came from whoever was building. The company can hold the R and present the evidence. The A goes to somebody in the department or the clinic, who checks a sample. The federal rule that separates whoever does from whoever accepts points the same way [@decreto11246, arts. 12 and 25].

*Second: stopping is the most urgent decision and the least known.* Five answers in twelve interviews, on a decision taken within minutes. It needs one name per shift, at the clinic itself, and a rule for when in doubt.

*Third: 14 letters on one person.* The capacity theorem helps to ask **why** only she can. If it is by law, people are missing. If it is by custom, delegate the local ones and leave her those that affect all 40 clinics.

*Fourth: the receptionists.* They know what happens at seven in the morning with twenty people in the queue. That changes decisions, and so it is a C, with paid time to take part.

*Fifth: the pilot proves little.* Three successes in the best organised clinics say almost nothing about the other 37. The fourth clinic should be a hard one.

**To the association**, an honest answer recognises the merit. The conditions of the emergency department exist inside each clinic: a small group, visible work, a whole task. They are missing on one point: feedback does not come within hours, and the failure of one clinic can corrupt everybody's data. A defensible combination is for the clinic to answer for its **own** migration, including the power to stop, and for the department to answer for what is shared: the data format, the order of the clinics, the contract.

**Another defensible answer** approves the chart for 30 days, with three immediate changes (who declares ready, who stops, a review date), because delay also costs, for example if the old system is about to lose its support. Marks are lost by anyone who approves without touching the conflict of interest.

**Marking criteria** (10 points): conflict of interest identified and settled, 3; decision to stop, with a name and a rule, 2; concentration treated as a question rather than a defect, 1; receptionists, 1; criticism of the pilot sample, 1; an answer to the association that uses the study's conditions, not only its conclusion, 2.
:::

## A research project that fits into a term
**Question.** Does asking "who decides?" separately, before building the chart, reduce disagreement more than building the chart directly in a meeting?

**Method.** Gather 16 to 24 project teams, at a university or in partner companies. Draw lots to assign half to each way. All receive the same total time and the same template.

**Data.** Measure agreement with this lesson's index, on ten decisions per team, at three moments: before, one week after and eight weeks after. In the eighth week, ask also for the most recent case in which a decision was late, and have an outsider classify the cause without knowing the group.

**Analysis.** Compare the average change between the groups, with a confidence interval, treating the **team** as the unit, not the person. With twenty teams, only a large effect will show clearly. Say so before you start.

**Threats.** Asking is already intervening: measuring agreement beforehand teaches the other group to talk. One way out is to measure "before" in only half of the teams on each side. The teams that agree to take part may be the best organised. And greater agreement is not a better project; for that, the study would need to be much larger.

**Ethics.** The answers show who does not know who is in charge. Give the teams back the disagreement per decision, never per person.

# lembrar
## What is proved, what is measured and what is opinion
| Statement | What kind of support it has |
|---|---|
| If there are more decisions than places in a group of people, the chart does not fit | Proved, given a limit and a list of who could |
| Sharing the result exactly weakens effort | Proved under strong assumptions [@holmstrom1982] |
| Unclear roles go together with slightly worse performance | Measured; correlation of -0.21 [@tubre2000] |
| Asking somebody by name raises the chance that they act | Measured in a laboratory, with the asker choosing whom to ask [@babcock2017, p. 733] |
| When responsibility is divided by patient, not by function, the queue moves faster | One hospital, before and after [@valentine2015, p. 418] |
| Clear ownership of code reduces failures | Confirmed at one company, weak in open projects [@greiler2015; @foucault2014] |
| Groups fight over areas to feel secure and avoid those that only bring work | Theory and interviews [@kwan2017, p. 46, 74] |
| A RACI improves the outcome of the project | No comparative study found |
| A row should have at most four or five names | This lesson's guess |

The verbs in place of letters, the seven-row sheet, the yes in three forms and the single door for requests are the author's practice. They have worked in more than one place, and no study we found has tested them.

## Four open questions
::: aberto Does the chart make the difference, or the conversation that produces it?
Huwyler records that evidence is lacking, across organisations, on the effect of the matrices [@huwyler2026, p. 4-5]. **Question:** do teams given a finished chart and teams that build one gain the same? **Method:** random allocation between the two forms, with the same final content. **Data:** agreement between people and delay in real decisions. **Threat:** the chart built by the team turns out different, and it becomes hard to separate form from content.
:::

::: aberto When does collective responsibility beat individual responsibility?
Valentine and Edmondson call for studies with other designs and places [@valentine2015, p. 420]. **Question:** does the gain depend on the size of the group, the visibility of the work or the speed of feedback? **Method:** compare units of one network that changed on different dates. **Data:** time and errors per case, before and after. **Threat:** the units that change first are usually those that were doing worst, and the improvement may be a return to the average.
:::

::: aberto What does it mean to answer for an agent that does more than can be read?
The survey of product managers shows the principle, not the practice [@ulloa2025, p. 1]. **Question:** from how many actions a day does human review stop finding mistakes? **Method:** plant known mistakes in a queue of changes and vary the volume. **Data:** fraction of mistakes found by volume. **Threat:** whoever knows that mistakes have been planted searches harder than in real work.
:::

::: aberto Who ends up with the letters without prestige?
The experiment by Babcock and colleagues was carried out with students [@babcock2017, p. 717]. **Question:** in real charts, are the R letters for support tasks concentrated in some group? **Method:** analyse archived charts, with permission, and classify the rows by their visibility for a career. **Data:** letters per person and self-declared characteristics. **Threat:** the chart records what was agreed, and invisible work, by definition, is not in it. **Care:** the data are personal and sensitive; without anonymity and consent, it is not done.
:::

## What would make this lesson change its advice
The lesson recommends asking separately, placing one A per row and saying to whom the person accounts. Three findings would lead to a review.

- A study with random allocation in which the chart built directly in a meeting worked as well as the one that starts with the question. The most laborious step would lose its reason.
- More cases like the emergency department, in project work. The rule would move from "one person" to "a small bounded group, and one person who picks up the phone".
- Evidence that naming one person makes the others draw back. The experiment cited shows that those who are asked act more and those who are not act little [@babcock2017, p. 733]. If in projects the second effect weighs more than the first, the A will be costing dear.

## One sentence to take away
A responsibility chart is a photograph of an agreement. If the agreement does not exist, the photo comes out sharp and shows an empty room. Start with the question the authors of 1959 asked, and the auditors of 2016 had to repeat: *who is doing what, today?*
