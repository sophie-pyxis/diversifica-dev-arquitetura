# ideia
## A number enters a decision or it is decoration
The first pass gave a rule: with no limit and no action, the number leaves the dashboard. The rule has a theory behind it, and the theory is more demanding than it looks.

Decision economics asks what a piece of information is worth **before** you receive it. The answer compares two worlds. In the first, you choose with what you already know. In the second, you see the signal and then choose. The value of the information is the difference between what you expect to gain in the second and in the first. The idea of comparing sources of information by what they allow you to gain, across every possible decision problem, is David Blackwell's, from the 1950s, and the lecture notes by Omer Tamuz, of Caltech, are a good way in [@tamuz].

The consequence is hard on dashboards. If your choice would be the same whatever the number, the two worlds are equal and the number is worth zero. It may be true, handsome and expensive, and it is still worth zero for that decision. The proof is in the part on how it works inside.

::: definicao Architecture signal, in this lesson
A **measure** tied to five things written down before looking at the value: the **decision** it informs, the **limit** that separates two choices, the **action** on each side of the limit, the **person** who acts and the **date** on which the signal will be reviewed. If one of the five is missing, there is a measure. It may be a good measure. It is not yet a signal.
:::

## The same number does four jobs, and they quarrel
Anyone defending a dashboard tends to say "it is good to keep track". Keep track for what? Research on managing for results separates functions that meetings mix up. Pedro Marin's thesis, at Fundação Getulio Vargas, gathered these functions into three families, performance, governance and politics, to study the city governments of Rio de Janeiro and São Paulo [@marin2016, p. 7]. For an architecture dashboard, four jobs are enough for the confusion to show. The division below is this lesson's own.

| What it is for | Who looks | What it asks of the measure | What spoils it |
|---|---|---|---|
| Deciding | Whoever chooses on Monday | To arrive in time, even if imprecise | Delay |
| Learning | The team itself | To show the bad case without fear | Punishment |
| Accounting | Management, auditors | To be the same for everyone and checkable | A rule changed midway |
| Persuading | Whoever pays for the practice | To speak of money and risk | Choosing the best month |

The most common conflict lies between the second and third rows. A team that records its own mistakes in order to learn needs protection. On the day the record becomes an account to be rendered, the mistakes vanish from the record and stay in the work. The number improves, and the organisation goes blinder. If both uses are needed, use two measures, with different owners.

## How far from the result are you measuring?
"Measuring architecture" can mean five things, along a chain. Each link matters more than the one before and is harder to credit to architecture.

1. **Activity.** Drawings published, meetings, training. The team controls all of it, and the number says nothing about anyone else.
2. **Decision.** Time to decide, decisions with an alternative on record, decisions undone. The team has a good deal of influence.
3. **Adherence.** Projects that followed what was agreed, exceptions open and expired. It depends on many people.
4. **Project.** Time, cost and defects for those that went through architecture and those that did not. There are dozens of other causes.
5. **Organisation.** Cost of technology, time to launch a service, serious incidents. Architecture is one cause among many, and the effect arrives years later.

Wendy Günther, in a master's dissertation at Leiden University, walked this chain with 18 experts and a set of indicators discussed in rounds. She arranged them in four areas: the decision-making process, the results of the decision, the running of programmes and their results [@gunther2014, p. 63]. One expert's remark sums up the dilemma: the time needed to decide is an important indicator, and it is hard to tie it to architecture alone [@gunther2014, p. 35].

```svg alt="Five links in a column: activity, decision, adherence, project and organisation. The green bar for what you control shrinks from top to bottom; the purple bar for what matters grows" legenda="Compare the two bars in each row. At the top, full control and little importance. At the bottom, the reverse. The sizes are illustrative, and not measured."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><rect x="14" y="52" width="150" height="38" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="89" y="77" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Activity</text><rect x="178" y="58" width="96" height="26" rx="5" fill="#34d399" fill-opacity=".8"/><rect x="290" y="58" width="8" height="26" rx="5" fill="#c084fc" fill-opacity=".8"/><path d="M89 90V102" stroke="#94a3b8" stroke-width="3"/><rect x="14" y="104" width="150" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="89" y="129" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Decision</text><rect x="178" y="110" width="80" height="26" rx="5" fill="#34d399" fill-opacity=".8"/><rect x="290" y="110" width="30" height="26" rx="5" fill="#c084fc" fill-opacity=".8"/><path d="M89 142V154" stroke="#94a3b8" stroke-width="3"/><rect x="14" y="156" width="150" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="89" y="181" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Adherence</text><rect x="178" y="162" width="58" height="26" rx="5" fill="#34d399" fill-opacity=".8"/><rect x="290" y="162" width="56" height="26" rx="5" fill="#c084fc" fill-opacity=".8"/><path d="M89 194V206" stroke="#94a3b8" stroke-width="3"/><rect x="14" y="208" width="150" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="89" y="233" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Project</text><rect x="178" y="214" width="30" height="26" rx="5" fill="#34d399" fill-opacity=".8"/><rect x="290" y="214" width="78" height="26" rx="5" fill="#c084fc" fill-opacity=".8"/><path d="M89 246V258" stroke="#94a3b8" stroke-width="3"/><rect x="14" y="260" width="150" height="38" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="89" y="285" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Organisation</text><rect x="178" y="266" width="10" height="26" rx="5" fill="#34d399" fill-opacity=".8"/><rect x="290" y="266" width="96" height="26" rx="5" fill="#c084fc" fill-opacity=".8"/><text x="226" y="34" font-size="15" text-anchor="middle" fill="#34d399">you control</text><text x="338" y="34" font-size="15" text-anchor="middle" fill="#c084fc">it matters</text></svg>
```

This lesson bets on link 2, with one eye on 3 and the other on 4. The reason is the one given at the start: that is where the number still changes what the architect does, and where her effect can still be recognised. As for link 5, the lesson [aula:ea] shows what research can and cannot claim.

## Two fields found the same problem and gave opposite advice
The sentence "when a measure becomes a target, it ceases to be a good measure" circulates as a proverb. Charles Goodhart's original wording was narrower: a statistical regularity tends to fall apart when pressure is put on it in order to control something [@manheim2018, p. 1]. Behind the proverb there are two traditions that hardly cite each other.

**Policy evaluation.** Donald Campbell, a psychologist, wrote in the 1970s that the more a social indicator is used for decisions, the more it is exposed to pressures that corrupt it, and the more it tends to distort the process it was meant to follow [@campbell1976, p. 34]. His examples come from policing, schools, war and public service. One of them is an employment office: judged by the number of people placed, it took to handling the easiest cases and setting aside those who needed it most [@campbell1976, p. 35]. The advice that follows is one of prudence: use several indicators, from different sources, and distrust the one that decides alone. The author himself warns that the evidence he gathered is, for the most part, anecdotal [@campbell1976, p. 34].

**The economics of contracts.** Bengt Holmström and Paul Milgrom studied, from 1991, a person with several tasks, some of which can be measured and others hardly at all. Paying for the measured task pulls effort towards it and away from the other. The advice is counterintuitive: when the part that is hard to measure matters, weaken the reward for the measurable part, even if you can measure it perfectly [@holmstrom2016, p. 427-430].

A third field is usually left out of the conversation, and the most useful part of this lesson comes from there. **Quality engineering** asks whether a variation is news or the normal coming and going of the process. In its view, the typical mistake is not cheating with the number. It is reacting to it when nothing happened, changing the process because of one month and making worse what was stable [@nist2012b]. The section on the limit uses that tool.

The first two agree on the diagnosis and part ways on the remedy. Campbell asks for **more** eyes. Holmström asks for **less** reward. The part on what goes wrong shows a case in which hard targets worked, which is awkward for both.

## Neighbours of this lesson
Four subjects touch this one. [aula:maturidadeea] asks whether the practice withstands a bad day. [aula:antiea] teaches you to recognise an artefact with no use and a standard with no owner. [aula:relogiodecisao] sets the deadlines that the signal "days to decide" will hold people to. And [aula:little] explains why a queue of decisions grows. Here there is a single question: which number deserves somebody's attention.

# imagine
## What the thermometer gets right and what it hides
**Where it is right.** The agreement was made before the fever. The family does not argue, at three in the morning, about whether 38.6 is a lot. And the thermometer has two ranges that lead to two acts. It is the definition of a signal, inside a drawer.

**Where it misleads.** A fever does not know it is being measured. People do. A thermometer that gave prizes to children with a low temperature would find children with their faces at the window. Almost every difficulty in this lesson comes from that difference, and the picture of the medicine drawer has no way of showing it.

**What it hides.** The thermometer's limit came from many people, over a long time. The limit of "ten days to decide" came from a conversation. On paper the two look the same. The second needs a review date, and a little humility.

# preveja
## Measuring more did not lead to using more
The most common prediction of anyone who builds a dashboard is that, with the number in front of them, people will use it. The United States government offers a large-scale test. Laws on targets and results have existed there since the 1990s. From time to time, the audit office of Congress asks managers whether they use this information.

In 2017 the sample was 4,395 managers in 24 agencies, with a 67% response rate. Reported use had generally not improved since 2013. One of the questions matters to this lesson: whether the person used the information to adopt a new approach or change the work. The share who said yes, to a high degree, **fell** from 54% to 47% [@gao2018, p. 2 and 11].

The same study offers a clue. More use was reported by people whose programmes went through regular reviews, in which someone sits down with the data and discusses what to do [@gao2018, p. 2]. It is an association in a self-assessment questionnaire, and does not prove that the meeting causes the use. It fits, though, with the idea of this lesson: what a dashboard lacks is seldom another number. It lacks the moment when the number meets a choice.

## The colour green deceives those who do not ask how it was chosen
Another prediction: the government's dashboard, or the board's, shows the risk. In 2016 the same office compared the risk rating that chief information officers gave to 95 large investments with the rating the auditors worked out from the projects' own risk registers. The two agreed on 22. The auditors saw more risk in 60, and less in 13 [@gao2016b, p. 2].

Before concluding that someone lied, look at the causes given. Forty of the 95 ratings had not been updated in the month examined. In seven agencies, the rating process did not look at active risks [@gao2016b, p. 23]. And there is room for honest judgement: one office answered that a project was green because it was well run, and the auditors pointed to 20 high risks out of 26 [@gao2016b, p. 22]. Both sides had read the same list.

The pattern is the worrying part. If they were only mistakes, they would fall on both sides. Sixty one way and thirteen the other is a slope. Someone who rates their own project leans towards green, with no need for bad faith.

## Most do not measure, and know they do not
Sandra Castro and Jürgen Jung asked practitioners, most of them at logistics companies in Germany, how they know whether an architecture decision worked out. Of 38 participants, 34 said that their company has no system of indicators for judging such decisions [@castro2021, p. 7-8]. It is a small sample, chosen for convenience. One comment is worth the study: you cannot measure the success of a decision whose aim was never stated [@castro2021, p. 8].

The lesson is about order. Many teams look for the indicator after the decision, when someone asks whether it was worth it. By then the starting point is lost. The decision record, in [aula:adr], is where you write what you expect and when you will check.

::: exemplo Three predictions to make before opening the dashboard
Write on paper, before seeing the numbers: which signal will be outside its limit; which way it has moved since last time; what you will do if you are wrong about the first two. If you miss the prediction, you have learnt something. If you always get it right, you can stop measuring that.
:::

# rodar
## What it is worth to know, with Nascente's numbers
Nascente Water Company reviews exceptions every quarter. The full review costs the team 20 hours. When a serious problem is hidden among the exceptions, finding it in time avoids 80 hours of repair. Experience says this happens in one quarter out of five. All the numbers are invented.

**With no signal.** Always reviewing yields, on average, $0.2 \times 80 - 20 = -4$ hours. The team loses. The best choice is not to review, and the gain is zero.

**With the signal "expired exceptions above the limit".** When there is a problem, the signal lights up 80% of the time. When there is none, it lights up by mistake 10% of the time. So it lights up in $0.2 \times 0.8 + 0.8 \times 0.1 = 0.24$ of quarters. The chance of a problem, given that it lit up, rises from 20% to $0.16/0.24 \approx 67\%$. The team reviews only when it lights up. The mean gain is

$$ 0.16 \times 80 - 0.24 \times 20 = 12.8 - 4.8 = 8 \text{ hours a quarter} $$

The signal is worth 8 hours. If collecting and discussing the number costs more than that, it should go, even though it is informative. A perfect signal, never wrong, would be worth $0.2 \times (80 - 20) = 12$. No refinement of the indicator can go beyond that ceiling, and knowing it saves you from projects to "refine the metric".

```svg alt="Tent-shaped curve: zero up to 4%, rising to 10.5 hours at 25% and falling to zero at 60%. Nascente's point is at 20%, with 8 hours" legenda="Read the bottom axis as your certainty before measuring. At both ends you already know what to do, and the signal is worth nothing. It is worth most where the doubt is greatest."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><path d="M46 226H380M46 226V56" stroke="#64748b" stroke-width="2"/><path d="M46 226L59.2 226L128.5 79.0L244.0 226H376" fill="#6aaeff" fill-opacity=".2" stroke="#6aaeff" stroke-width="3"/><circle cx="112.0" cy="114" r="7" fill="#facc15"/><text x="106.0" y="102" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">8 h</text><text x="138.5" y="83.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">10.5 h</text><text x="59.2" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">4%</text><text x="128.5" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><text x="244.0" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">60%</text><text x="372" y="248" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="310.0" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">would review</text><text x="310.0" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">anyway</text><text x="46" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Value of the signal, in hours a quarter</text><text x="210" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">chance that there is a problem</text></svg>
```

The drawing shows the surprising part. The value of the signal depends on how much you already know. If the problem hardly ever occurs, in under 4% of quarters, not even a lit signal persuades anyone to review, and it is worth zero. If it occurs in more than 60%, the team reviews anyway, and it is also worth zero. The peak is at 25%, at the point where the doubt is greatest.

The practical rule is worth learning by heart: **measure where you are in doubt and the doubt is expensive**. A dashboard full of numbers about what everyone already knows is a dashboard of zero value, with every number correct.

## Seven weeks to leave the drawing count behind
Nascente's director did not replace the dashboard in one meeting. This was the path, with timings suggested by the lesson.

1. **Week 1: list the decisions.** Which choices did architecture make or influence in the past six months? The team found eleven. The dashboard informed none of them.
2. **Week 2: ask where there was doubt.** In three of the eleven, someone said "if I had known earlier...". The candidates for a signal come out of those sentences.
3. **Week 3: write the sheet.** Five fields: decision, limit, action, person, review date. Two candidates died here, because nobody could say what they would do.
4. **Week 4: look back.** Work out the signal for the past four quarters. If it would never have lit up, or would always have done, the limit is wrong.
5. **Week 5: try to cheat.** Ask two people to improve the number without improving the work. Give them an hour. Whatever they find becomes the second signal, the one that balances.
6. **Week 6: run in silence.** Collect without showing it in a meeting, to find the errors of collection.
7. **Week 7: the first conversation.** Twenty minutes, with the signal, the worst case and one choice to make.

Step 5 often yields more than people expect. At Nascente, "decisions with no owner" fell to zero in ten minutes: the two people wrote the manager's name on all of them.

## The decisions still waiting do not enter the median
The median time to decide was 6 days, within the limit of 10. The sum used seven **closed** decisions. What about those still open? They are, almost by definition, the slowest, and they were left out of the sum for having no end date.

The problem has a name in medicine and engineering: **censoring**. Of those still waiting, all we know is that the time is longer than what has already passed. The statistics handbook of the United States standards institute describes the remedy, the Kaplan-Meier procedure, which makes use of incomplete observations without assuming a shape for the curve [@nist2012]. On each day when someone decides, it asks what share of those still waiting have left.

Suppose that, besides the seven closed ones, Nascente has five open, waiting for 12, 20, 30, 38 and 60 days. The table follows all twelve, day by day.

| Day of the decision | Waiting until that day | Left on that day | Share still waiting |
|---|---|---|---|
| 2 | 12 | 1 | 11/12 = 92% |
| 3 | 11 | 1 | 10/12 = 83% |
| 4 | 10 | 1 | 9/12 = 75% |
| 6 | 9 | 1 | 8/12 = 67% |
| 7 | 8 | 1 | 7/12 = 58% |
| 9 | 7 | 1 | 6/12 = 50% |
| 45 | 2 | 1 | 1/2 × 6/12 = 25% |

| Sum | Median |
|---|---|
| The seven closed ones only: 2, 3, 4, **6**, 7, 9, 45 | 6 days |
| With the five open ones: the first day on which half or fewer remain | 9 days |

Read one row at a time. On day 2, twelve decisions were waiting and one left: 11 in 12 remain. It goes on like that until day 9, when exactly half remain. On day 45, only two were still under observation: the one decided that day and the one open for 60 days. The other four open ones had already left the sum, on the last day for which anything is known about them.

The median goes from 6 to 9 days. The signal is still green, narrowly. Now try the experiment in the box.

::: experimento One more decision in the queue
Add a decision that has been open for 14 days and redo the table on paper or in a spreadsheet, starting with 13 instead of 12. Try to predict first. On day 9, 7 in 13 remain, or 54%. The median jumps from 9 to 45. With the new decision, fewer than half had left by day 9, and the next known departure happens only on day 45.

The jump is not a flaw in the method. It warns that the company knows very little about what happens between 9 and 45 days. With twelve or thirteen cases, show the whole list and leave the median for when there are more.
:::

The bias of the simple sum has a cruel direction. If the team stops settling the hard cases and closes only the quick ones, the median of the closed ones **improves**. The dashboard congratulates the team for abandoning what matters most. That is why Nascente began to show next to it the age of the oldest open decision: 60 days. It is a number nobody improves without settling the case.

## The minutes of a twenty-minute meeting
The document below is what Nascente kept from its first conversation with the new signals. It is fictional and serves as a template. Notice that every line with a number ends in a person and a date, or in "nothing to do".

::: exemplo Architecture signals, 6 May
**Prediction before opening.** Rita: "the oldest decision has gone past 30 days". Davi: "expired exceptions have risen". Rita was right; Davi was wrong.

**1. Oldest open decision: 60 days. Limit: 30.** It is the choice of the meter reading system. What is missing is the cost of leaving the current contract. *Action:* Davi brings the number by 13 May; if it does not come, we decide with whatever range there is. *What may go wrong:* closing it only to clear the signal.

**2. Expired exceptions: 3. Limit: 0.** Two concern the same standard, the one on passwords. *Action:* close the third; for the two, review the standard, and not the teams. Rita, by 20 May.

**3. Decisions undone within 90 days: 1 in 6. Limit: 2.** Nothing to do. We read the case all the same: the need changed, and the decision was good given what was known.

**Outside the numbers.** The team at the southern station gave up on a request in April. Nobody had recorded it. Ana will talk to them.

**From last time.** We agreed on three things; two were done. The third no longer made sense and was struck out.
:::

Three choices in these minutes have a reason. The prediction comes **before** the number, so that someone can be surprised. The undone case was read even with a green signal, because a good result teaches too, and a good decision can be undone through nobody's fault. And there is a fixed place for what lies outside the numbers. Without that field, the southern station's giving up would only appear a year later, as a system bought on the side.

What the minutes leave out was also chosen. There is no comparison between teams, no overall average and no use of the word "maturity". Anyone who wants that other conversation will find it in [aula:maturidadeea].

## The red signal points at the person who asked for it
On 3 June, Nascente's oldest decision is still open. It is the choice of the meter reading system, the same one as in May's minutes. It now stands at 88 days, and the limit is 30. Davi splits the time before the meeting:

| Stretch | Days | Who had it |
|---|---|---|
| Up to the meeting on 6 May | 60 | The team, waiting for the exit cost |
| Up to 13 May | 7 | Davi, who brought the number on time |
| From 13 May to 3 June | 21 | The director |

Helena, the director, asked for this dashboard. She asked what she would do differently on Monday, and this month's honest answer is: decide. Rita and Davi have an hour before the meeting.

::: exercicio Before you read what they did
Write how you would give Helena this news. Choose the place (before, during or after the meeting), who speaks and the first two sentences. Keep it for comparison.
:::

::: solucao
There is no single answer. One example: "Before, me, in her office. 'The signal for the oldest decision is still red, and since the 13th what is missing is your choice. Would you like to decide today, or will you help me write down what we are waiting for?'"

**Marking, from 0 to 5.** She knows before the room knows (1). The number is given whole, with the part that belongs to the team (1). The sentence describes what is missing, and not who she is (1). It asks whether there is something you don't know (1). It ends in a choice or a date (1).
:::

### What each of them knew
Rita wanted to show the table in the meeting. The field teams have already been told, on that same dashboard, that they had expired exceptions. If management's red is handled more gently than theirs, the dashboard is finished.

Davi wanted to speak beforehand. It was Helena who defended the signals when two areas preferred the 48 diagrams. A surprise in public could cost them the whole dashboard.

Helena had a reason neither of them knew. The current supplier had offered, in a private conversation, to lower the exit penalty if she waited until the 20th. She did not tell the team because the negotiation is confidential. Nor did she say there was something she could not tell.

### What they did, and what it cost
They went to her office with the table. Helena looked at the 21 days and went quiet. Then she said: "I thought you knew I was dealing with it". They agreed two things. The row appears in the meeting, like all the others, with its three stretches. And Helena herself reads hers out: "it has been with me since the 13th; there is a negotiation I can't open up; I decide by the 20th, with it or without it".

There is a price. The director had a warning the field teams don't get, and somebody will point out the difference. The rule that came out of it applies to everybody: whoever is behind a red signal knows the day before. And the 20th is now public. If the supplier asks for another week, Helena loses the smaller penalty or loses her word.

Rita's alternative also stands up. Where management has already proved it listens well, showing it straight in the meeting saves a conversation and teaches that the dashboard has no top floor.

### Does warning upwards change anything?
Alan Walker and James Smither followed 252 managers for five years. Each year, the team rated its manager. Those who started with poor ratings improved, by more than chance would explain. And the detail that matters here: those who sat down with the team to discuss the result improved more than those who did not, and the same person improved more **in the years when they had that conversation** [@walkersmither1999].

The other side has been measured too. James Smither, Manuel London and Richard Reilly brought together 24 studies that followed people rated from several sides, and the average improvement was small. It is more likely when the person sees a need to change, believes they can and does something with what they heard [@smither2005]. I read both abstracts. They deal with ratings of managers' behaviour, and not days of waiting, and those who choose to talk may already have been more open to change.

Together, the two say something modest. The upward number, alone, changes little. The conversation about the number is the part that does the work. That is why the choice between "before" and "during" weighs less than making sure that, at some point, Helena talks about her own signal in front of the people who are waiting.

**One step up.** A principal designs the dashboard already assuming it will light up for management, and agrees this on the day it is born: "one of these signals is going to point at you; how would you like to find out?". A director can go beyond accepting the warning. Helena asked everyone for speed and never said which decisions needed her. Half of those that reach her desk could have another name at the bottom. Twenty-one days are no proof of carelessness: they are the portrait of a company where too much goes up. The signal she can ask for next quarter is the one that bothers her most: how many open decisions are waiting for me?

# linhas
## Why a signal with no choice is worth zero
The dashboard rule fits in a short theorem. Call $\theta$ the state of the world, which you do not know, $a$ the action and $u(a, \theta)$ what is gained. The signal $S$ can take a few values, each with a certain probability.

$$ V(S) = \mathbb{E}_S\!\left[\max_a \mathbb{E}[u(a,\theta) \mid S]\right] - \max_a \mathbb{E}[u(a,\theta)] $$

::: teorema The value of a signal
For someone who decides alone, with a finite number of actions, and may ignore the signal, $V(S) \ge 0$. And $V(S) = 0$ if, and only if, there is a single action that is optimal for every value of $S$ with positive probability.
:::

::: demonstracao
Let $a^*$ be an optimal action without a signal. For each value of $S$, the maximum over the actions is at least what $a^*$ yields: $\max_a \mathbb{E}[u(a,\theta)\mid S] \ge \mathbb{E}[u(a^*,\theta)\mid S]$. Averaging over $S$, the right-hand side becomes $\mathbb{E}[u(a^*,\theta)]$, which is the second term of $V$. So $V(S) \ge 0$.

If $V(S) = 0$, the average of a difference that is never negative is zero. Then the difference is zero at every value of $S$ with positive probability, and $a^*$ is optimal at all of them. In the other direction, if an action $b$ is optimal for every value of $S$, the first term is $\mathbb{E}[u(b,\theta)]$, which is no more than $\max_a \mathbb{E}[u(a,\theta)]$. So $V(S) \le 0$ and, by the first part, $V(S) = 0$.
:::

The lesson's question, "what would you do if the number doubled?", is the condition of the theorem said out loud.

Now read the premises, because that is where real dashboards escape. The theorem speaks of **one** person deciding and of a world that **does not react** to the signal. In an organisation, those who are measured change their behaviour. The act of publishing the number alters $\theta$. In that case the value can be negative: the company would be better off not measuring. Goodhart's law is the popular name for what happens when the second premise falls.

## Four ways for a measure to come loose from what matters
David Manheim and Scott Garrabrant, cited in the first pass, separate four mechanisms [@manheim2018, p. 1-2]. The distinction helps you choose the remedy.

| Mechanism | What happens | At Nascente | What helps |
|---|---|---|---|
| Regression | Choosing the highest value of the measure also chooses the best luck | The "champion" team of the quarter returns to the average in the next | More data; no prize for first place |
| Extreme | Far from the known range, the relationship changes | Deciding in 6 days is better than in 20; in 6 hours, no | A limit on both sides |
| Cause | Working on the measure does not work on the result | Good projects record decisions; forcing the record does not make the project good | Trying the change in a few teams |
| Adversary | Someone adjusts the number to their own benefit | The manager's name on every line | A second signal; reading cases |

The first row involves nobody behaving badly, and it is the most forgotten. If half of the difference between teams is chance, the best team of one quarter should lose, on average, half its lead in the next. Whoever got a prize seems to have relaxed. Whoever got a telling-off seems to have learnt. None of it need have happened.

## One person, two tasks, one reward
Holmström's theory fits in a small version that anyone can check.

::: teorema Effort migrates to what is paid
A person divides $T$ hours between two tasks, and an hour on either is equally tiring. They receive $\alpha > 0$ per hour on the first, which is measured, and nothing for the second, which is not. If they choose by pay alone, they give all $T$ hours to the first, however small $\alpha$ is.
:::

::: demonstracao
With $e$ hours on the first task, they receive $\alpha e$. The tiredness depends only on the total $T$ and does not change with the split. What is received grows with $e$, so the maximum is at $e = T$.
:::

Notice the "however small". Intuition says a small reward distorts little. In the model, the size of the reward does not matter, because the other task pays zero. Holmström draws the general conclusion: if there is no way to measure the second task, and the two compete for the same time, it is best to put no reward on either [@holmstrom2016, p. 428].

Real people do not choose by pay alone. Many do what is not measured out of pride in their work, and that is why organisations function. The model shows the force that the reward exerts **against** that pride. At Nascente, paying for decision records took hours away from the conversations that prevented the bad decision. The conversations were on no dashboard.

## The limit: an agreement or a calculation?
There are two kinds of limit, and confusing them produces false alarms.

The **promise limit** comes from outside the number. "Ten days to decide" was agreed with those who wait. If it is passed, you talk, even when passing it is normal.

The **process limit** comes from the number itself. It answers whether today's value differs from what is usual. The control chart for individual observations uses the variation between neighbouring points, the moving range, to estimate the size of the ordinary coming and going [@nist2012b].

Look at twelve months of "days to decide": 6, 8, 5, 7, 9, 6, 7, 8, 6, 10, 7, 5. The mean is 7. The average difference between one month and the next is 2.27. The usual sum adds and subtracts 2.66 times that difference, and gives limits of 1.0 and 13.0. In the following month, the value is 9. An ordinary dashboard would write "80% worse", because the month before was 5. The control chart says that 9 is within the usual coming and going. There is no news.

```svg alt="Line chart with 13 months between 5 and 10 days. A red line marks the promise of 10 and a blue band runs from 1 to 13. The last point, 9, is highlighted" legenda="The last point rose compared with the one before and is still inside the blue band: there is no news. The band goes beyond the red line, so the promise will be broken now and then without anything having changed."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="30" y="61" width="320" height="156" fill="#6aaeff" fill-opacity=".12"/><path d="M30 61H350" stroke="#6aaeff" stroke-width="2" stroke-dasharray="7 5"/><text x="358" y="66" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">13</text><path d="M30 217H350" stroke="#6aaeff" stroke-width="2" stroke-dasharray="7 5"/><text x="358" y="222" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">1</text><path d="M30 100H350" stroke="#fb8b8b" stroke-width="2.5"/><text x="358" y="105" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">10</text><path d="M40 152L65 126L90 165L115 139L140 113L165 152L190 139L215 126L240 152L265 100L290 139L315 165L340 113" fill="none" stroke="#a9bdd3" stroke-width="2"/><circle cx="40" cy="152" r="5" fill="#e6edf3"/><circle cx="65" cy="126" r="5" fill="#e6edf3"/><circle cx="90" cy="165" r="5" fill="#e6edf3"/><circle cx="115" cy="139" r="5" fill="#e6edf3"/><circle cx="140" cy="113" r="5" fill="#e6edf3"/><circle cx="165" cy="152" r="5" fill="#e6edf3"/><circle cx="190" cy="139" r="5" fill="#e6edf3"/><circle cx="215" cy="126" r="5" fill="#e6edf3"/><circle cx="240" cy="152" r="5" fill="#e6edf3"/><circle cx="265" cy="100" r="5" fill="#e6edf3"/><circle cx="290" cy="139" r="5" fill="#e6edf3"/><circle cx="315" cy="165" r="5" fill="#e6edf3"/><circle cx="340" cy="113" r="8" fill="#facc15"/><text x="342" y="139" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">9</text><text x="30" y="30" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Promise: 10 days</text><text x="30" y="50" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Process: from 1 to 13 days</text><text x="190" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">13 months of days to decide</text></svg>
```

The two limits live together in the drawing. The promise is 10 and the process reaches 13. That means that, with nothing changed, the company will break its promise now and then, with nobody to blame. The honest choice is to change the process or change the promise. Looking for a culprit in the month when the promise was broken is not one of the options.

::: limite Where the control chart gets in the way
Twelve points are few, and the calculated limit is uncertain. The method assumes months that resemble one another; a process that is changing slowly may pass for a stable one. And waiting times are lopsided, with a few enormous values. For data like these, use the chart as a conversation, and not as a court.
:::

## Comparing with before is not comparing with what would have happened
Decision time fell from 25 to 6 days after Nascente delegated. The sentence everyone wants to write is "delegation cut 19 days". It assumes that, without the delegation, the time would have stayed at 25. There may have been fewer requests that half-year, or a difficult project may have ended.

What you are after is the difference between what happened and what **would have happened** to the same teams without the change. The second part is never observed. Every assessment of an effect is a way of imagining it with discipline.

The way most within a company's reach is the **difference in differences**, the same one used in the English study further on. Choose a similar group that did not receive the change and see how far it moved in the same period.

$$ \text{effect} = (\bar y_{\text{changed, after}} - \bar y_{\text{changed, before}}) - (\bar y_{\text{stayed, after}} - \bar y_{\text{stayed, before}}) $$

Suppose the teams that did not receive the delegation went from 24 to 14 days. The fall for those who did was 19, and for those who did not, 10. The estimated effect is 9 days, less than half of what was announced. The numbers are invented.

The method rests on a hypothesis that the data do not prove: without the change, the two groups would have moved together. You can examine it indirectly. If in the four quarters **before** they were already moving together, the hypothesis gains credit. If the delegation went first to the teams that were improving, it falls.

From this comes a recommendation that costs little and changes everything: **start with half**. A new practice that enters every team on the same day can never be assessed. One that enters half of them, with the other half three months later, leaves a comparison group for free. If the order is drawn by lot, better still.

## You can judge a decision before knowing how it ended
Measuring decisions has a weakness: speed is not quality. Measuring results has another: it takes years, and a good decision can end badly through bad luck. There is a middle way, little used in architecture, the **forecast with a date and a probability**.

When it records the decision, the team writes two or three forecasts that will be settled soon. "By 30 June, the integration with billing will be in use: 80%." On the date, you mark 1 if it happened and 0 if it did not. The score is the square of the distance, $(q - y)^2$, the Brier score. The smaller, the better.

::: teorema The Brier score rewards those who say what they think
If you believe that an event has probability $p$, the expected score is smallest when the stated probability $q$ equals $p$, and only in that case.
:::

::: demonstracao
The event occurs with probability $p$. The expected score is $p(q-1)^2 + (1-p)q^2 = q^2 - 2pq + p$. Adding and subtracting $p^2$, it becomes $(q-p)^2 + p(1-p)$. The second term does not depend on $q$. The first is zero when $q = p$ and positive in any other case.
:::

Rules with this property are called proper scores, and Tilmann Gneiting and Adrian Raftery brought their theory together [@gneiting2007, p. 359]. The difference from an ordinary indicator is remarkable. Someone who wants a better Brier score gains nothing by inflating their confidence: the shortest route is to forecast honestly and to know more.

Three teams made ten forecasts, and six of the events happened. The first wrote 90% on all of them and scored 0.33. The second wrote 60% on all of them: 0.24. The third ranged from 20% to 90%, according to what it knew of each case, and scored 0.10. The second got the frequency right and told nothing apart. The third **knew** something.

What you should expect at first is the first team. Tanja Gruschke and Magne Jørgensen report that when software project leaders said they were 90% sure of a range, it contained the actual effort 60% to 70% of the time. In their own two studies, with five students and ten professionals, most stayed overconfident, even with repeated and prompt feedback. Using an explicit strategy instead of intuition helped, with no guarantee [@gruschke2007, p. 1 and 3]. Another paper from the group points to a reason that is not in the estimator's head: managers reward overconfidence [@jorgensen2004, p. 21].

That is why the forecast score belongs in the team's conversation and stays out of any appraisal of people. With a reward, forecasts about what is safe to predict come back.

## More signals, more false alarms
Suppose ten signals, each with a 5% chance of lighting up by chance in a good month. If they are independent, the chance of at least one lighting up is $1 - 0.95^{10} \approx 40\%$. With thirty, 79%. On a dashboard of thirty indicators, almost every month brings a red with no cause. The team learns to ignore reds, and one day it ignores the one that mattered.

It is an argument for few signals that depends neither on patience nor on looks. The option turned down in the first pass, the dashboard with thirty indicators, also lies more.

## Ready-made lists of indicators deserve a question before use
There are catalogues of architecture indicators, and the temptation is to copy ten of them. Two reviews help you to know what you are copying.

A mapping study found 22 journal papers, published up to the end of 2018, that propose some measure of enterprise architecture. Only 36% were tried out with a partner in practice. Almost 80% come from the same school, the one that sees architecture as the design of the company's technology [@abdallah2019, p. 14]. Measures on the organisation's side are missing, and those are precisely the ones the board asks for.

The same group later examined the arithmetic of these proposals. Several start from ordered ratings, such as "low, medium, high", and add or multiply them as if they were kilos. Others join different units and reach a result with no unit. The authors recommend putting more trust in the few where every operation is allowed by the scale of the data [@abdallah2023, p. 337 and 347-348]. Why adding ordered ratings misleads is demonstrated in [aula:mapacap].

There are also those who hold that the problem is the lack of a common model. Monica Nehemia, in a thesis at the Cape Peninsula University of Technology, studied documents from the governments of Egypt and Ghana. She starts from the observation that public institutions in developing countries lose benefits because they cannot show the value of architecture, and proposes a model of measures for them [@nehemia2023, p. iii]. The concern is fair: those who do not measure lose the funds to those who measure badly. The model, however, came from reading documents, with no application. It serves as a list of questions, and not as a ruler.

The question to put to any ready-made indicator is short: **in what unit is the result, and could I say what twice as much would be?** Days, hours, incidents and pounds pass. "Alignment index 3.7" does not.

## Ten candidates, with the way to cheat each one
This list is not to be copied whole. Choose up to three that touch a real doubt in your company. The third column is the one missing from ready-made lists, and the fourth says what to put alongside. The suggestions are this lesson's own.

| Signal | Decision it informs | How it is cheated | What to put alongside |
|---|---|---|---|
| Age of the oldest open decision | Call an extra meeting | Close and reopen | Decisions reopened |
| Days to decide, counting the open ones | Delegate more or less | Stop recording hard requests | Requests made off the record |
| Decisions undone within 90 days | Review what was delegated | Call the reversal "evolution" | Reading three cases |
| Expired exceptions | Close, renew or change the standard | Renew them all in one batch | Exceptions renewed more than once |
| Exceptions per standard | Retire a bad standard | Not ask, and carry on | Departures found in review |
| Records with a rejected alternative | Train those who write | Invent a bad alternative | Forecasts that came true |
| The team's forecast score | Ask for more evidence before deciding | Forecast only the safe things | Importance of what was forecast |
| Systems with no owner | Name someone, or retire | Put the same name on all | Time until the owner responds |
| Incidents linked to an unrecorded departure | Change the route for exceptions | Not investigate the cause | Incidents with no written cause |
| Requests to architecture that gave up | Review the deadline or the door | Not ask | A talk with whoever gave up |

The row on exceptions per standard deserves a word. Fifteen exceptions to the same standard are seldom fifteen undisciplined teams. They are fifteen votes against the standard. Read by team, the number becomes a telling-off. Read by standard, it becomes an architecture decision.

## Read, quoted, adopted: what shows that the work is used
The ten candidates measure decisions and exceptions. What is missing is a measure of what architecture itself writes. Davi published three pages on how the stations should send in meter readings. Six weeks later, were they any use to anyone? In the author's practice, use is the measure of a document, and it shows in four signals.

| Signal | How to notice without watching anyone | What can mislead |
|---|---|---|
| They read it | The page counts openings, with no names | Whoever opened it may have given up on the first line |
| They asked | Questions came that only someone who tried it would have | The same question every week is a fault in the text |
| They quoted it | Someone used the text in a meeting without Davi | A quotation that shields what had already been decided |
| They adopted it | A station did it that way without an order | Compulsory adoption measures the strength of the order |

In the third week, the page has 31 openings and no questions. Davi wants to write more.

"I opened it", says Rita. "I stopped on the second page. Where is the part I do?"

It is on the third. Davi changes the **format** and leaves the content alone. The page now begins with a submission already filled in, and the reason comes afterwards. For the director, he writes a counterpart in her language: what it costs to correct readings by hand, when that ends and what may go wrong.

In the sixth week, openings have fallen to 19. But four questions have come in, two of the five stations have adopted it, and Ana reports that the southern station quoted the page in a shift meeting. The first signal got worse, and the work came into use. Anyone looking only at openings would have gone back to the old version. The numbers are invented.

The full sheet stops this from becoming a collection of compliments. *Decision:* keep the page, change its format or stop updating it. *Limit:* in six weeks, at least one use by someone nobody asked. *Action:* below that, talk to two people who opened it, change the format once and wait another six. Still no use, close it. *Who acts:* Davi. *Review:* at the end of the half-year.

Five precautions apply.

- **Count openings, and never who opened.** A list of names turns reading into inspection, and people start opening pages for show.
- **Do not set a target for quotations.** Quoting is cheap. With a reward, everybody quotes.
- **Do not add up records written.** That rewards volume, the fault of the 48 drawings.
- **Zero use has more than one cause.** A disaster plan sits still for years and is still needed. The lesson [aula:antiea] shows how long to observe.
- **Part of the work leaves no trace.** The conversation that prevented a bad purchase produces no page. Record it in one line, in the voice of whoever was spared the loss.

The cheapest measure comes before writing. Davi now asks himself three questions: who will use this, when, and what decision will they make with it? With no answer, the page does not begin.

## A sheet that fits on half a page
| Field | Nascente's example |
|---|---|
| Name | Age of the oldest open decision |
| Decision it informs | Whether to call an extra meeting on Friday |
| How it is worked out | Days since the request for the longest-open decision |
| What is left out | Requests made in conversation, with no record |
| Limit and where it came from | 30 days; agreed with the three areas that wait most |
| Action if it is passed | A 20-minute meeting with those who can decide |
| Who acts | Rita, from operations |
| How someone could cheat | Close and reopen the request with another date |
| Balancing signal | Decisions undone within 90 days |
| Review on | Two quarters, or a change of directors |

The most valuable field is the fourth. Every measure has a door, like every catalogue, and what does not pass through it drops out of the conversation. Writing down what is left out is a number's completeness statement, for the reason that [aula:catalogos] develops.

# quebre
## The study that says architecture saves 19%, read from the inside
Those who need to persuade a board often quote a number: projects with architecture overrun their budget by 19 points less. It comes from Raymond Slot's doctoral thesis, defended at the University of Amsterdam in 2010, and it deserves the reading it hardly ever gets.

The work examined 49 software development projects, through a multiple-choice interview with the person who had done the architecture or managed the project [@slot2010, p. 81 and 83]. It crossed ten characteristics linked to architecture with eight measures of success. That makes 80 tests. Nineteen came out below the 5% cut-off [@slot2010, p. 89]. The famous finding is one of them: where the customer had an architecture governance process, the mean overrun was 3%, against 22% where it did not [@slot2010, p. 91].

Eighty tests with a 5% cut-off produce, on average, four findings even if **nothing** is linked to anything. Nineteen is well above four, so some link exists. The question is which of the nineteen deserve trust. There are rules for this. The strictest divides the cut-off by the number of tests. A middle one, from Benjamini and Hochberg, accepts a small share of false findings among those announced. The table applies the middle one to the values published in the thesis table [@slot2010, p. 90].

| Position | Published p-value | Cut-off of the middle rule | Is it below? |
|---|---|---|---|
| 1 | 0.0% | 0.062% | yes |
| 2 | 0.1% | 0.125% | yes |
| 3 | 0.2% | 0.188% | no |
| 4 | 0.2% | 0.250% | yes |
| 5 | 0.2% | 0.312% | yes |
| 6 | 0.3% | 0.375% | yes |
| 7 | 0.3% | 0.438% | yes |
| 8 | 0.6% | 0.500% | no |
| 9 to 19 | from 0.8% to 5.0% | from 0.563% to 1.188% | no |

In the strictest rule there is a single cut-off: 5% divided by 80, or 0.0625%. Only the first value passes. In the middle rule, the cut-off grows with the position: 0.0625% times 1, times 2, times 3. You look for the **last** row that falls below its own cut-off, here the seventh, and accept every one up to it, including the third.

| Count | Findings |
|---|---|
| With a p-value up to 5% | 19 |
| Expected by chance, with no effect at all: 80 × 5% | 4 |
| Survive the strictest rule | 1 |
| Survive the middle rule | 7 |

By the strict rule, 1 of the 19 is left. By the middle one, 7, and the budget finding is among them, at 0.3%. In other words, the most quoted result survives the first criticism. The sum is this lesson's own, on values rounded by the thesis, and the middle rule assumes a kind of dependence between the tests that cannot be checked there.

The other criticisms are harder to set aside.

- **Cause.** A customer with a governance process probably also has good cost control. The study does not separate the two. The author himself warns that the characteristics influence one another, and that nobody knows which of them produces the effect [@slot2010, p. 103].
- **Memory.** The person who says whether the project had good architecture is the one who did it, after learning how the project ended.
- **Size.** Forty-nine projects divided among three answers give groups of about sixteen [@slot2010, p. 81].
- **Interpretation.** The thesis describes the p-value as the chance that the null hypothesis is true [@slot2010, p. 79]. It is something else: the chance of seeing a result at least as extreme if the null hypothesis were true.

What should you tell the board, then? "In 49 projects from a 2010 study, architecture governance went along with less overrun. We do not know whether it was the cause. We can measure it in ours." The last sentence is worth more than the 19%.

## Hard targets worked, and the number was tampered with too
England's public health service in the early 2000s is the favourite case of those who criticise targets. Hospitals were given limits on waits for planned surgery, the results were published and managers could lose their jobs. The regime was nicknamed "targets and terror". If Goodhart's law were a law, it would have failed.

Carol Propper and colleagues took advantage of a natural experiment. Scotland had the same kind of service and did not adopt the regime. Compared with it, the share of people waiting more than six months fell by 6 to 9 percentage points more in England [@propper2007, p. 16]. In a second study, the team looked for the harm that was expected. The mean wait fell by 13 days. Operations increased. There was no apparent fall in emergency care, nor any worsening in the health outcomes examined [@propper2008, p. 4].

And tampering did appear. People were taken off the list or suspended, for a time or for good, and anyone suspended does not count towards the target [@propper2008, p. 4 and 8]. The team concludes that, on the measures it examined, this did no harm to health. It also warns that the data do not allow the people removed to be identified [@propper2008, p. 13].

::: debate What does this case teach an architecture practice?
**The optimistic reading.** A clear target, on something valued by the people affected, with public data, moves an enormous organisation. Fear of Goodhart cannot be an excuse for not measuring.

**The cautious reading.** The target worked where what is measured **is** what matters. A shorter wait is a benefit in itself for those in the queue. "Number of decisions recorded" is a benefit to nobody; it is a trail. The further the measure is from what matters, the more room there is to improve one without the other.

**This lesson's reading.** Both are right, and the difference can be tested. Ask those who receive the service: "if only this number improves, does your life improve?". If so, a target is defensible, with an audit of the list of those left out. If not, use the number to talk and promise no reward.
:::

## Medicine has already tested dashboards in hundreds of trials
There is one field in which the question "does showing numbers change the work?" has been answered by drawing lots. Hospitals and clinics do **audit and feedback**: they measure professionals' practice, compare it with a standard and give the result back. The latest Cochrane review gathered 292 randomised studies [@ivers2026].

The effect exists and is modest. In 177 studies that compared feedback with none, the median improvement was 2.7 percentage points in the desired practice, with half of the results between 0.0 and 8.6. The weighted mean was 6.2 points, with a 95% interval from 4.1 to 8.2 [@ivers2026]. A quarter of the results were at zero or below. Anyone who promises that the dashboard will transform the company is promising more than the best available body of evidence delivered in another profession.

What separated the feedback that worked better is more useful still, and part of it confirms this lesson.

- There was **plenty of room to improve**. Measuring what already goes well yields little, as the theorem on the value of information predicts.
- The feedback brought an **action plan** with specific advice. That is Monday's verb.
- The comparison was with those who do best, and not with the average.
- Someone respected, with a relationship to the person, led the conversation.

Another part goes against it, and ought to be said. Feedback on **individual** practice worked better than feedback on the team's. Repeating the feedback many times was associated with a **smaller** effect. Writing the action plan together showed no clear advantage [@ivers2026].

::: limite What crosses the bridge between medicine and architecture
A prescription is repeated thousands of times, has an accepted standard and belongs to one person. An architecture decision is rare, debatable and collective. The finding on individual feedback depends on that difference, and this lesson keeps its recommendation not to measure people. The finding on action plans depends on it less. Note too that "was associated" comes from comparisons between studies, which are weaker than the drawing of lots within each one.
:::

The matter of repetition deserves an experiment in your own company. If the monthly signal no longer starts a conversation, try a quarterly one. The habit of looking can wear out the effect of seeing.

## The clock that had not started counting yet
The English case ended well. This one did not, and the difference lies in the list of who is left out.

In 2014, the inspectors of the United States Department of Veterans Affairs investigated the health system in Phoenix. The national dashboard said that new patients waited, on average, 24 days for their first primary care appointment. The inspectors redid the sum with a sample of 226 appointments. The mean was 115 days. The share waiting more than 14 days was not 43% but about 84% [@vaoig2014, p. iii].

```svg alt="Two bars: 24 days on the dashboard and 115 in the recalculation. Below, 14 filled blue circles and 17 empty red ones, each standing for a hundred people" legenda="Each circle stands for a hundred people. The empty ones were waiting without their clock having started, and so they weighed on no average."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Mean wait, same 226 appointments</text><text x="14" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">on the dashboard</text><rect x="14" y="70" width="61.199999999999996" height="26" rx="4" fill="#6aaeff"/><text x="85.19999999999999" y="89" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">24 days</text><text x="14" y="126" font-size="15" text-anchor="start" fill="#a9b7c6">recalculated by the inspectors</text><rect x="14" y="134" width="293.25" height="26" rx="4" fill="#fb8b8b"/><text x="317.25" y="153" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">115 days</text><text x="14" y="202" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">People waiting for an appointment</text><circle cx="22" cy="224" r="8" fill="#6aaeff"/><circle cx="45" cy="224" r="8" fill="#6aaeff"/><circle cx="68" cy="224" r="8" fill="#6aaeff"/><circle cx="91" cy="224" r="8" fill="#6aaeff"/><circle cx="114" cy="224" r="8" fill="#6aaeff"/><circle cx="137" cy="224" r="8" fill="#6aaeff"/><circle cx="160" cy="224" r="8" fill="#6aaeff"/><circle cx="183" cy="224" r="8" fill="#6aaeff"/><circle cx="206" cy="224" r="8" fill="#6aaeff"/><circle cx="229" cy="224" r="8" fill="#6aaeff"/><circle cx="252" cy="224" r="8" fill="#6aaeff"/><circle cx="275" cy="224" r="8" fill="#6aaeff"/><circle cx="298" cy="224" r="8" fill="#6aaeff"/><circle cx="321" cy="224" r="8" fill="#6aaeff"/><circle cx="344" cy="224" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="367" cy="224" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="22" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="45" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="68" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="91" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="114" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="137" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="160" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="183" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="206" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="229" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="252" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="275" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="298" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="321" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="344" cy="248" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="14" y="284" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">on the official list: 1,400</text><text x="14" y="306" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">off it: another 1,700</text></svg>
```

How does an official number come to be wrong by three months? The inspectors found about 1,400 veterans on the official electronic list, waiting for an appointment. And they found another 1,700 who were also waiting and were not on it. For these, says the report, the reported waiting time had not even started [@vaoig2014, p. iii]. In the final report, the number of people waiting and off the official list went past 3,500 [@vaoig2014b, p. 34].

It is the censoring of the section on the decisions still waiting, with sick people in place of decisions. The median of Nascente's closed decisions and the mean in Phoenix share the same flaw: they count only those who got onto the clock. And there was a reason for nobody to mend the clock. Waiting time was one of the factors considered for the local leadership's awards and pay rises [@vaoig2014, p. iii].

::: limite What can be claimed about Phoenix
The interim report credits most of the difference to the gap between the request and the creation of the appointment in the system. In at least a quarter of the cases in the sample, the person had received some care through another door, such as the emergency department [@vaoig2014, p. iii]. The document describes scheduling practices that were improper and known to the management. This lesson goes no further than that.
:::

Compare the two cases. In both there were targets, publication and consequences. In England, an independent team was able to compare different sources and check the removals from the list. In Phoenix, the check came later, after a complaint. The practical difference for an architecture dashboard fits on one line: **the most important indicator is the size of the list of those who did not get into it**.

## In Rio and in São Paulo, the game changed shape with whoever was watching
Pedro Marin's thesis followed the target systems of Brazil's two largest city governments, with 15 interviews: 12 people from public management and 3 from civil society [@marin2016, p. 7 and 35].

In Rio de Janeiro, the system served performance above all. There were agreements between the departments and the central team, with pay that depended on the result. According to people on the central team, it happened fairly often that departments blurred the results they reported. The response was to check on the spot, with the city's audit office, and to adopt indicators made by people outside the city government, which hold out better [@marin2016, p. 114].

In São Paulo, the programme of targets is a public commitment, and the one watching is society. There the adjusting faced outwards: signs that the monitoring team itself presented the data in the most favourable way, and that unsuitable targets were kept because dropping them would be politically expensive [@marin2016, p. 152].

The lesson for an architecture dashboard is precise. **The number bends towards whoever can punish.** If the dashboard goes to the board, expect optimism from the architecture team. If it judges teams, expect optimism from the teams. Before choosing the measure, write the name of whoever reads it and think about which way it will be pushed. This conclusion is the lesson's own. The thesis has few interviews, almost all with people who ran the systems, and the author speaks of signs.

## Bonuses in schools: the result changed with the state, the year group and the year
Brazilian education tested rewards for results on a large scale, and the studies do not tell a single story. That is instructive for anyone who expects "research to show" whether targets work.

In Pernambuco, Rafaela Ferreira compared, in a master's dissertation at the Federal University of Pernambuco, the state's schools with those of others, before and after the bonus. She found a rise of about 8.5 points in Portuguese and in mathematics [@ferreira2022, p. 6]. In São Paulo, Oshiro, Scorzafave and Dorigan studied the 2008 bonus. There was a positive effect for the fourth grade after a year, of 6.3 points in mathematics and 2.6 in Portuguese. For the ninth grade, the effect was negative or nil, depending on the year and the method. That is how Ferreira's dissertation summarises them [@ferreira2022, p. 42-43].

Same idea, same country, opposite signs. And neither number says whether the children learnt to like reading. The mark measures what the test measures. When someone brings you a success story about an indicator in another company, the right question is "in which year group, in which year and with which test?".

## Who loses when architecture starts to measure
Four groups usually pay the bill for the dashboard, and are seldom in the meeting that approves it.

**Those measured by something they do not control.** A team with old systems has more exceptions. The dashboard that ranks teams by number of exceptions publishes a list of who received the worst inheritance.

**Those who do the work that does not show.** The conversation that prevented a bad decision creates no record. The person who prevents the most damage may have the lowest number. Once a quarter, ask the team: "what important work from this period is in none of the numbers?".

**Those who tell the truth first.** The first team to mark red on a dashboard of greens learns a lesson, and the others learn it too. What the management does that day is worth more than any policy on transparency. The lesson [aula:segpsico] deals with this.

**Those who fill it in.** Ten minutes a week, across thirty people, is more than 250 hours a year. That cost belongs in the sum for the value of information, and almost nobody adds it up.

One rule protects against most of this: **an architecture signal measures decisions and systems, and not people**. The moment "time to decide" becomes an individual appraisal, it stops being any use for deciding anything. If the organisation wants to use these data about people, the conversation also becomes one about employment relations and data protection, and calls for those who understand each of them.

## The signal nobody takes to the meeting
Sometimes none of this goes wrong. The measure is good, the limit is sensible, nobody cheats. And nothing happens, because the number arrives by email on a Tuesday.

Return to the survey of federal managers: what was associated with more use was the regular review in which someone discusses the data [@gao2018, p. 2]. A signal needs a place in the diary. At Nascente it is twenty minutes a month, with three fixed questions. What is outside its limit? What are we going to do, who and by when? What we agreed last time, did it happen? The third is the one that tells a practice from a ritual.

# agora
## Exercises, from recognition to proof
::: exercicio 1. Measure or signal
Say what is missing from each item for it to become a signal: (a) "85% of projects follow the standards"; (b) "if an exception goes past 90 days, someone should take a look"; (c) "licence cost per month, limit of £30,000, Rita renegotiates".
:::
::: solucao
(a) Everything is missing except the measure: which decision, which limit, which action, who and until when it holds. (b) The person and the action are missing. "Someone" and "look" are the two words that kill the most signals. (c) The review date is missing, and the decision is implicit: renegotiate or not. It is the closest to a signal. It still has to say where the limit came from, because the limit will be challenged the first time it hurts.
:::

::: exercicio 2. The price of a signal
In half of the quarters there is a serious integration problem. A review costs 25 hours and, if there is a problem, avoids 40. An indicator lights up in 90% of the quarters with a problem and in 20% of those without. Collecting it costs 5 hours a quarter. Is it worth it? And a perfect indicator, at the same price?
:::
::: solucao
With no signal, always reviewing yields $0.5 \times 40 - 25 = -5$. Better not to review: zero. With the signal, it lights up in $0.45 + 0.10 = 0.55$ of quarters. Acting only when it lights up, the gain is $0.45 \times 40 - 0.55 \times 25 = 18 - 13.75 = 4.25$ hours. It costs 5. It is not worth it, although it is often right. The perfect one would yield $0.5 \times (40 - 25) = 7.5$, and would be worth it. So there is room to improve the indicator or make collection cheaper, and that room has a known size: at most 7.5 hours.

Check the unlit signal too. When it does not light up, there is still a $0.05/0.45 \approx 11\%$ chance of a problem, and reviewing would yield $0.11 \times 40 - 25 < 0$. Not acting is right.
:::

::: exercicio 3. Is three out of five a lot?
In the first pass's challenge, undone decisions went from 1 in 5 to 3 in 5. Suppose the delegation changed nothing and that the 4 undone decisions, out of 10, fell into the two periods by chance. What is the chance of 3 or more falling into the second?
:::
::: solucao
There are $\binom{10}{4} = 210$ ways of choosing which 4 were undone. With 3 in the second period and 1 in the first, there are $\binom{5}{3}\binom{5}{1} = 50$. With all 4 in the second, 5. The chance is $55/210 \approx 26\%$. One quarter in four would give this fright for no reason at all. The data do not prove harm and do not rule it out either. That is why the lesson's answer was to read the three decisions, and not to reverse the delegation.
:::

::: exercicio 4. Is this news?
The past eight months of "days to decide" were 4, 6, 5, 7, 6, 8, 5 and 7. The new month brought 12. Work out the process limits and say whether there is news.
:::
::: solucao
The mean is 6. The differences between neighbours are 2, 1, 2, 1, 2, 3 and 2, with a mean of 1.86. The limits are $6 \pm 2.66 \times 1.86$, that is, 1.1 and 10.9. The value 12 is outside. It is worth looking for a cause specific to that month. With eight points the limit is rough, and the right word is "look for", and not "conclude".
:::

::: exercicio 5. Swapping the number for a colour
A dashboard swaps each number for green, amber or red. Prove that the coloured signal is never worth more than the number. When is it worth the same?
:::
::: solucao
Each colour joins a group $G$ of values of the signal. For an action $a$, let $r_s(a)$ be the expected gain with value $s$, already multiplied by the probability of $s$. Seeing only the colour, you choose one action for the whole group, and the best result is $\max_a \sum_{s \in G} r_s(a)$. Seeing the number, you choose one action for each value, and the result is $\sum_{s \in G} \max_a r_s(a)$. For any $a$, each term $r_s(a)$ is at most $\max_a r_s(a)$. So the sum with a single action does not exceed the sum with a free action. Adding over the colours, the result follows.

It is worth the same when, within each colour, a single action is optimal for all the values. So the advice for whoever designs the dashboard is this: the border between the colours should sit exactly where the action changes. A colour that does not change the action is paint. An action that changes in the middle of a colour is information thrown away.
:::

::: exercicio 6. How much was due to the delegation
A company delegated decisions in half of its teams. In them, the median went from 20 to 8 days. In the others, from 22 to 18. (a) Estimate the effect. (b) It turns out that, in the three previous quarters, the chosen teams had already been falling by 3 days a quarter, and the others were standing still. What changes?
:::
::: solucao
(a) The fall was 12 in one group and 4 in the other: an estimated effect of 8 days. (b) The hypothesis that the groups would move together loses its support. If the fall of 3 days a quarter had gone on by itself, and the comparison covered one quarter, 3 of the 8 days would come from the old trend and 5 would be left. If it covered two quarters, 2 would be left. The estimate now depends on an assumption about the future of the trend, and the report has to show both sums.
:::

## A qualifying question: five numbers and a bonus
Carapeba Logistics is fictional, and the numbers are invented. A year ago, the company created a bonus for teams that follow the architecture standards. The board asks: **do we keep the bonus, and which three signals do we want to see next year?** Five pieces of information arrive.

1. **Architecture:** adherence to the standards rose from 62% to 91%.
2. **Finance:** adherent projects overran their budget by 8%, on average (12 projects); the others, by 17% (15 projects).
3. **Operations:** serious incidents went from 9 to 14 in the year.
4. **Exceptions register:** requests fell from 40 to 11. Three teams that used to ask a lot asked for none.
5. **Internal survey:** 71% of people say they are satisfied with architecture. 22% replied.

::: exercicio 7. The opinion
Write one page: what each number allows you to say, the recommendation on the bonus, the three signals with limit and action, and what would change your mind. More than one recommendation is defensible.
:::

::: solucao Reading the data
**Adherence and exceptions have to be read together.** If the standards had become easier to follow, the fall in exceptions would be good news. If following them began to pay money, asking for an exception began to cost money. Three teams that asked a lot and suddenly stopped are the best place to look. A conversation with them is worth more than the other four numbers.

**The 9 points of budget have no known cause.** Simple projects adhere readily and overrun little. There are 27 projects, with no drawing of lots. It is a clue, with the same weakness as Slot's study.

**From 9 to 14 incidents may be chance.** If nothing had changed and the 23 incidents fell into either year with equal chance, 14 or more in the second would occur about 20% of the time. It may also be the effect of hidden departures. The number does not decide, and reading the 14 reports may.

**The survey says little.** With 22% replying, 71% satisfaction describes those who wanted to answer.
:::

::: solucao Two defensible answers
**Answer A: end the bonus now.** The reward pays for the link that is easiest to adjust and punishes those who warn that the standard does not work. The fall in exceptions is already a sign of possible harm. New signals: age of the oldest open decision; expired exceptions; incidents whose analysis points to an unrecorded departure. The risk is seeming to have given up on the standards.

**Answer B: freeze for a quarter and investigate.** Payment is suspended, with no announcement of an end, and the three teams and the 14 incidents are looked into. If hidden departures exist, the bonus ends. If not, it comes back tied to something the internal customers value. It gains evidence. It loses time, and the announcement of the suspension already changes behaviour.

Both refuse to present 91% as proof of success.
:::

::: solucao Marking criteria
**Pass:** links adherence and exceptions; treats budget as an association; recognises the small sample of incidents and the low response to the survey; proposes three signals with the five parts of the sheet; includes one that balances another.

**Distinction:** works out the chance of 14 or more; foresees how each new signal would be cheated; says in which direction each source has an interest in pushing the number; protects anyone who reveals departures during the investigation.

**Fail:** adds the five numbers into one score; recommends more indicators without saying which decision they inform; blames the three teams; claims that the bonus caused the incidents.
:::

## On Monday: twenty minutes with the dashboard you have
Take the current dashboard and put four questions to each number, out loud.

1. **If it doubled, what would we do?** With no answer, it leaves the meeting. It need not be deleted.
2. **Who would look bad if it got worse?** The answer says which way the number is pushed.
3. **What is not in it?** The open decisions, the spreadsheets, those who gave up asking.
4. **When did it last change a choice?** Ask for the date. "Always" means never.

After a year, ask the fifth question: **can this signal retire?** There are three good reasons for it. The matter was settled, and the number has stood in the same place for four quarters. The decision it informed is now taken by someone else. Or people have learnt to work on it. A retired signal should leave with a date and a reason in writing, because someone will propose creating it again.

Expect to remove half. Choose one signal to start with, fill in the sheet from the section on the half page and put twenty minutes in this month's diary. When **not** to use any of this: in a small team that talks every day, the conversation is already the signal, and a dashboard only adds work.

::: experimento A research project that fits in a master's degree
**Question.** Do signals with a limit and an action written beforehand lead to more changes of course than a dashboard with the same numbers and neither limit nor action?

**Design.** Twenty-four teams in one organisation. Twelve, drawn by lot, receive three signals with the full sheet. The others receive the same three numbers, on the same day, with no sheet. Six months.

**Measure.** For each decision, two outsiders read the minutes without knowing the group and answer whether there was a change of course citing the number. The agreement between them is measured.

**Size.** To tell 30% from 55% of decisions with a change, with an 80% chance of noticing and 5% of false alarms, you need about 60 decisions per group, if they were independent. Those from the same team are not. With 24 teams and some five per team, the study can only see large effects, and that should be said before starting.

**Threats.** The teams talk. Those who receive the sheet also receive attention. A change of course may be for the worse, and so it is worth going back six months later to ask what was undone.
:::

# lembrar
## What is firm and what is under discussion
**Proved, within the premises.** For someone who decides alone and may ignore the signal, information is never worth less than zero, and it is worth zero when it does not change the choice. Swapping the number for a colour never increases its value. If only one of two equally tiring tasks is paid, and the person looks only at the pay, all the effort goes to it.

**Measured with a good design.** Giving numbers back to health professionals improves practice a little, on average, with a lot of variation. Hard targets reduced long waits in England compared with Scotland, with some tampering with the list and no harm in the health outcomes examined.

**Measured with a weak design.** Architecture governance went along with less budget overrun in 49 projects. Regular reviews went along with more use of data among federal managers. Neither shows cause.

**Signs from few accounts.** The adjusting of numbers follows the direction of whoever can punish, in two Brazilian city governments.

## Measure the decision or measure the result?
There is an underlying disagreement, and this lesson has taken a side. The other deserves a voice.

**Measure the result.** A practice that measures only its own decisions may be quick, tidy and useless. Whoever pays wants to know whether the company got better. Slot and Günther work in that direction, each in their own way, and Günther holds that every architecture practice should one day be able to show how far it is effective [@gunther2014, p. 63].

**Measure the decision.** The result has dozens of causes and arrives late. To separate the effects of two project characteristics at once, Slot calculates that he would need 135 projects, and he had 49 [@slot2010, p. 103]. Most companies do not carry out 135 comparable projects in a decade.

**Where each side is right.** To decide on Monday, the decision. To justify the practice's budget every two or three years, the result, with the comparison planned **beforehand** and with the sentence "we do not know whether it was the cause" written in the report. The frequent mistake is to use the second kind of number in the first meeting, where it arrives stale, and the first kind in the second, where it looks like vanity.

## Measure people or measure the system?
The second disagreement is more uncomfortable, because the evidence is not all on the side this lesson prefers.

**For measuring people.** In the medical trials, individual feedback had a larger effect than the team's [@ivers2026]. The explanation is reasonable: nobody recognises themselves in an average of twenty.

**Against.** The theory of several tasks predicts that individuals will divert effort from what is not measured, and architecture work is full of that: listening, warning, teaching. There is also what the trials do not usually measure, such as the confidence to admit a mistake the following month.

**A defensible middle ground.** The individual number exists, and only the person sees it. They know how they forecast, how long they take, what comes back. The team sees the team's. The management sees the system's. Whoever proposes joining the three levels in a single report should explain which decision would be better for it. If the answer is a decision about pay, the conversation has changed subject and rules.

## Three open questions
::: aberto Which use of a target system breeds which kind of game?
Marin observed different forms of adjusting in each city government and asks for more research on the relation between them and the functions of the system [@marin2016, p. 166]. **How to investigate:** compare the same measure reported to two audiences, for example the central team and the press, and check a sample on the spot. **Data:** the difference between what was reported and what was checked, with its sign. **Threat:** those who agree to be checked usually have less to hide.
:::

::: aberto How can architecture decisions be judged without waiting for the final result?
Castro and Jung present their framework for measuring the success of these decisions as a first version, and the great majority of those they asked had nothing like it in their company [@castro2021, p. 1 and 8]. **How to investigate:** ask each decision for a forecast with a date and a probability, and score the forecasts later. **Data:** accuracy over time, by type of decision. **Threat:** people start forecasting what is safe to get right, this lesson's version of an old acquaintance.
:::

::: aberto How much of the reported use is real use?
The survey of federal managers measures what people say they do [@gao2018, p. 2]. Someone who likes data tends to answer that they use it. **How to investigate:** compare the answer with meeting minutes and access records, with permission. **Threat:** opening a report is not using it, and the decision it influenced may leave no trace.
:::

## What would make this lesson change its conclusion
The lesson holds that a number with no decision should leave the meeting. A good study could show the opposite: that looking regularly at numbers with no immediate use builds a kind of background knowledge, and that teams that have it react better to surprises. The idea is reasonable. In this search we found no study on architecture that tests it.

The lesson also distrusts rewards tied to indicators. The English case shows that this distrust is not absolute. Two or three more natural experiments of that quality, in knowledge work, and the text would have to be rewritten.

## What to take from here
Before measuring, write down the choice. Limit, action, person and date come before the value. Count what is still waiting too, and not only what has finished. Ask which way the number will be pushed and put next to it another that points the other way. And once a quarter read three whole cases, because there are things no number tells.
