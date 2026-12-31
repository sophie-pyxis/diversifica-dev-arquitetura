# ideia
## Proving work that, done well, carries other people's names
Three and a half years after taking on the tools team at Pitombeira, the fictional publisher of school textbooks, Nazaré Quirino is applying to be director of digital product. There are two internal candidates and one from outside. Rosaura, the director of operations, said the usual thing: "send a summary of what you've done".

Nazaré opened a blank page and froze. In her old job, the proof was a working program. Now every result she is proud of was the work of somebody: Otávio, Mirela, Jandira, Tomás. To write "I did it" would be a lie. To write "the team did it" does not answer the panel's question, which is what she did so that the team could.

::: definicao The case, in this lesson
A **case** is a small set of claims about your work, each with four parts:

1. what changed, with a before and an after;
2. what you decided, or stopped deciding, for it to change;
3. who, apart from you, can check it, and where;
4. what is not yours, and what would bring the claim down.
:::

The fourth part is the one almost nobody writes. It is the cheapest to produce and the one that most convinces a person who reads many of these, because it shows that you looked for the hole before the panel did.

## The three signs of this step
The map of this course says what usually shows that a manager is ready to direct. There are three signs, and none of them speaks of technique.

| sign | why it matters to a board of directors | the cheap imitation |
|---|---|---|
| someone is ready to take your seat | if only you can make it work, promoting you breaks the team | a name on paper, who has never decided anything |
| you cut something you liked to pay for what mattered | directing is choosing with a loss, in public | cutting other people's projects |
| bad news reaches you first | a director decides with what people tell her | "I have a great relationship with the team" |

## What is left to the neighbouring lessons
How to separate your contribution from the rest, and give it a size without inflating it, is in [aula:impacto]. Mentoring and sponsorship are in [aula:patrocinar]. The plan that comes before the case is in [aula:pdi] and [aula:carreira]. Here there is one subject: what proof works for something done by other hands, and what happens to that proof inside a company with politics, bias and few vacancies.

**A warning, before anything else.** A good case does not guarantee a promotion, and this lesson does not promise one. There are fewer places than people who are ready. The case makes it more likely that the decision will be taken on what you did, and it is useful even when the answer is no.

# imagine
## The orchard and next year's crop
The comparison with the orchard works in three ways.

**The fruit does not carry the pruner's name.** Whoever tastes the mango praises the mango tree.

**The best proof is what happens in your absence.** If the orchard bears fruit only with the person there every day, she is a watering can, and an expensive one.

**Pruning looks like damage.** On pruning day the neighbour asks why you cut such a handsome branch. The answer only shows in the next crop.

It hides three things.

**The tree does not sign the report.** Jandira has an opinion about who trained her. One person is not the fruit of another's labour, and a case that treats her that way will be read by her.

**It rains on everyone alike.** Part of the good crop was the rain. In a company, it was a year of high sales, a competitor who stumbled or someone hired before your time.

**Whoever judges the orchard lives far away.** They will look for an hour, once a year, and sometimes choose by the photograph.

# preveja
## Four guesses about how people are chosen
### "My assessments are excellent, it's all in writing"
It is in writing for the others too. Three researchers brought together personnel data from six large companies. As a rule, more than 95% of the marks fell on three values at the upper end of the scale. And one year's mark looked very much like the last [@frederiksen2017, p. 5]. A high assessment takes you off the list of people who cannot be promoted. It rarely separates you from the other two in the room.

### "They'll see my potential"
Be careful with that word. In a North American retail chain, with 29,809 people on a management track, bosses gave two marks: performance, which looks back, and potential, which bets on the future. Women received higher marks for performance and lower ones for potential. The difference in potential accounted for up to half of the gap in promotions [@benson2022, p. 2]. And the bet was wrong: with the same mark for potential, they went on to do better. [aula:viesavaliar] tells the study from the inside.

The consequence for the case is one of form. Replace every adjective about the future with a fact from the past that resembles the new work. "Has strategic vision" is a bet. "Closed her own program and moved 400 hours to accessibility" can be checked.

### "If I train a successor, I become disposable"
It is the fear nobody confesses, and it has company. At a large German manufacturer, 55% of the managers who answered a survey said that helping someone grow clashes with their own interest, and 75% admitted to some practice of holding people back [@haegele2025, p. 2].

Another study looked at the opposite. In an organisation with almost ten thousand internal vacancies over five years, managers whose people were promoted more often went on to receive more applications, better ones and from more varied areas [@keller2023]. Someone who lets people go becomes the place people want to go to. It is an association, and we read only the abstract; but the fear and the data point in opposite directions, and that is worth knowing.

### "The work speaks for itself"
Yours less than anyone's. Otávio's program runs in front of whoever cares to look. The decision not to redo his program, three years ago, left no trace anywhere.

# rodar
## Measuring whether bad news arrives first
"Bad news reaches me" is a sentence every manager says and no panel accepts. Can it be checked?

Nazaré searched the problem log for cases in which someone on the team had known about something bad. She noted how many days passed between the first trace of the problem and the conversation with her. In the first year, seven cases. In the third, nine. The numbers are invented.

In year 1, the seven delays were 3, 11, 14, 9, 21, 6 and 30 days. In year 3 they were 1, 2, 0, 4, 2, 9, 1, 3 and 2. The median fell from 11 to 2.

Before writing that in the case, she asked the question the panel would ask: what about the news nobody told her? It is not on the list, and it is the worst kind. If there is any, the true median is higher. By how much?

::: teorema How far silence can move the number
Let there be $n$ known delays, in increasing order $x_1 \le x_2 \le \dots \le x_n$, and $k$ hidden cases, all with a delay greater than $x_n$. If $n + k$ is odd and $k < n$, the median of all the cases is $x_m$, with

$$ m = \frac{n + k + 1}{2} $$
:::

::: demonstracao
The hidden cases are greater than all the known ones, so they take positions $n+1$ to $n+k$ in the ordered list. The median of a list of $n + k$ items, an odd number, is at position $m = (n+k+1)/2$. Since $k < n$, we have $n + k + 1 \le 2n$, and so $m \le n$. Position $m$ belongs to a known case, the one ranked $m$. $\square$
:::

The theorem gives an honest defence: there is no need to know *how long* the hidden news took. It is enough to suppose how many pieces there were. Run it.

```python rodar
def median(values):
    v = sorted(values)
    mid = len(v) // 2
    return v[mid] if len(v) % 2 else (v[mid - 1] + v[mid]) / 2


year1 = [3, 11, 14, 9, 21, 6, 30]
year3 = [1, 2, 0, 4, 2, 9, 1, 3, 2]
never = 999
for hidden in [0, 2, 4, 6]:
    a = median(year1 + [never] * hidden)
    b = median(year3 + [never] * hidden)
    print(f"{hidden} that nobody reported: year 1 = {a} days, year 3 = {b} days")
```

Even if four pieces of news in year 3 never reached her, the median would go from 2 to 3 days. With six, to 4. In year 1, two hidden ones would already take the median from 11 to 14. The improvement stands under all these suppositions.

::: limite What this does not prove
The sum supposes roughly the same number of hidden pieces in both years. If the team has learned to hide things better, year 3 looks excellent and is the worst. The evidence against that is not on the list. It lies in another source: how many times, in year 3, did Rosaura or Ciro know about a problem in the team before Nazaré? She went and asked. It was two in nine, against five in seven in year 1.
:::

```svg alt="Two rows of dots. In year 1, seven dots spread from 3 to 30 days, with a median of 11. In year 3, nine dots between 0 and 9 days, with a median of 2" legenda="Each dot is a piece of bad news, and its position shows how many days it took to arrive. Look where the dots have moved to. Invented numbers."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M30 86H376" stroke="#475569" stroke-width="2"/><text x="30" y="40" font-size="16" fill="#fb8b8b" font-weight="700">year 1: 7 pieces of news</text><circle cx="67" cy="78" r="6" fill="#fb8b8b"/><circle cx="100" cy="78" r="6" fill="#fb8b8b"/><circle cx="133" cy="78" r="6" fill="#fb8b8b"/><circle cx="155" cy="78" r="6" fill="#fb8b8b"/><circle cx="188" cy="78" r="6" fill="#fb8b8b"/><circle cx="265" cy="78" r="6" fill="#fb8b8b"/><circle cx="364" cy="78" r="6" fill="#fb8b8b"/><path d="M155 90v14M149 97l6-8 6 8" fill="none" stroke="#facc15" stroke-width="3"/><text x="167" y="108" font-size="15" fill="#facc15" font-weight="700">median 11</text><path d="M30 170H376" stroke="#475569" stroke-width="2"/><text x="30" y="124" font-size="16" fill="#34d399" font-weight="700">year 3: 9 pieces of news</text><circle cx="34" cy="162" r="6" fill="#34d399"/><circle cx="45" cy="162" r="6" fill="#34d399"/><circle cx="45" cy="149" r="6" fill="#34d399"/><circle cx="56" cy="162" r="6" fill="#34d399"/><circle cx="56" cy="149" r="6" fill="#34d399"/><circle cx="56" cy="136" r="6" fill="#34d399"/><circle cx="67" cy="162" r="6" fill="#34d399"/><circle cx="78" cy="162" r="6" fill="#34d399"/><circle cx="133" cy="162" r="6" fill="#34d399"/><path d="M56 174v14M50 181l6-8 6 8" fill="none" stroke="#facc15" stroke-width="3"/><text x="68" y="192" font-size="15" fill="#facc15" font-weight="700">median 2</text><text x="34" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="144" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="254" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="364" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="200" y="235" font-size="15" text-anchor="middle" fill="#a9b7c6">days until the manager knew</text></svg>
```

## An absence is the best test of succession
The second number in the case came from a holiday. In year 3 Nazaré was away for three weeks, with no telephone. When she came back she listed the decisions of that period.

| decision during the absence | who took it | would she have done the same? |
|---|---|---|
| hold back a batch with a wrong answer key | Jandira | yes |
| swap the order of two editing requests | Jandira, with Ciro | no; she would have done worse |
| turn down a request from Evaristo | Jandira | yes, and more fearfully |
| authorise overtime at a deadline | Mirela | would have avoided it; it was needed |
| accept a supplier's delay | waited for her return | |
| seven others, smaller | the team | she does not know, and that is fine |

Twelve decisions, one waiting. The right-hand column is the one that matters. If the answer were "yes" every time, the successor would be a copy. The line "no; she would have done worse" is worth more than the others: it shows that Jandira decides with her own head.

A review of 30 studies on succession in nursing management found, among the obstacles, precisely the reaction of the person in the post: resistance to preparing someone and fear of losing the seat [@mirzaee2025]. Whoever gets past that has something rare to show.

What happens when nobody prepares anybody has been described too. In Norwegian hospitals, many people became managers because the person leaving talked them into it, sometimes by surprise, and there was seldom another applicant [@spehar2012]. The succession took place, only on the last day and by insistence. A manager who comes to the panel with a name tested over a year is offering the company the opposite.

# linhas
## Nazaré's case, filled in
One page for each sign, at most. The numbers are invented.

### Sign 1: someone is ready to take my seat
| part | what she wrote |
|---|---|
| claim | Jandira Lopes answers for the team when I am away, with decisions of her own |
| before and after | year 1: in my first week of holiday, 9 decisions waited; year 3: in three weeks, 1 in 12 waited |
| what I did | I passed her the budget and the rota, in writing; I have stayed out of the meetings with the editors since March |
| who can check | Ciro Belmonte, mathematics editing; the record of decisions for the period |
| what is not mine | Jandira was already the most respected person on the team before me; the management course was paid for by HR |
| what would bring it down | if she did not want the job. I asked: she does, on one condition, which is on her own sheet |

### Sign 2: I cut something I liked
| part | what she wrote |
|---|---|
| claim | I closed the answer-key program that I wrote myself |
| before and after | 400 hours of maintenance a year; today the check uses a bought tool, with 60 hours |
| what I did | I asked Otávio for an opinion without telling him my preference; he recommended closing it; I decided within a week |
| to pay for what | audio description for the science books, which had been stuck for two years |
| who can check | Sônia, science editing; finance |
| what is not mine | the tool we bought came into existence only last year; before that, keeping ours was right |
| what would bring it down | if errors in the answer keys rise. So far, 2 in 11 books, against 3 in 10 |

### Sign 3: bad news reaches me first
| part | what she wrote |
|---|---|
| claim | the team tells me about problems early, and before other areas |
| before and after | a median of 11 days down to 2; other areas knew before me in 5 of 7 cases, and now in 2 of 9 |
| what I did | I stopped asking "who did it"; I published two mistakes of mine; I reply the same day, even without a solution |
| who can check | the problem log; Rosaura; anyone on the team, without me present |
| what is not mine | a new alert system catches part of the problems by itself |
| what would bring it down | news that nobody told me; even with four of those, the median would be 3 |

Notice what the three sheets have in common. All of them give the panel a name outside the team to ring. All of them admit help that did not come from her. And the row "what would bring it down" already carries the answer.

## Why the cut is the rarest proof
The second sign is the one most often missing. People write down what they built. Hardly anyone writes down what they killed, for three reasons: there is nothing left to show, somebody was sad, and the manager who cut may look like the one who was wrong to begin.

But directing is, in good part, drawing a line across a list. A manager heard in a study in Quebec had 150 projects and said he would do 20. When people complained about one left out, he asked which of those above should go [@boucher2024]. It is a good sentence because it makes the others choose too. And it is incomplete as proof: we do not know whether any of the 130 was his own.

That is the difference between mark 1 and mark 3 on the scale. Cutting other people's projects shows authority. Cutting your own shows that the ruler applies to the person holding it. Nazaré was attached to the answer-key program: it had made her name. Closing it took away the last place where she was still the best in the room.

The rule for deciding before attachment sets in is in [aula:matar]. For the case, what matters is the trace: what was cut, how much it freed, where that went and who lost.

## The scale, from 0 to 5
Ask two people who do not work with you to give the marks, separately. If they differ by more than one point, it is the text that is ambiguous, and not the person.

| mark | someone ready | cut to pay | bad news first |
|---|---|---|---|
| 0 | there is no name | has never stopped anything | there is only good news |
| 1 | there is a name, with no proof | cut something belonging to others | "I have a good relationship with the team" |
| 2 | she covered for days, without deciding | cut something with no owner | one example, with no date |
| 3 | she decided, and someone outside confirms it | cut something of her own and states the cost | several cases, with dates |
| 4 | she decided differently from you, and it worked | shows what the cut paid for | before and after, with another source |
| 5 | it has worked without you for months, and she wants the seat | whoever lost confirms being told | the team confirms it without you in the room, and you tell of a case that arrived late |

The 5 for the third sign requires a case of failure. Someone who says no news ever arrived late is displaying a 0 with great confidence.

**How to use it.** The mark is for choosing what to improve before you send it, and not for adding up. A total of 11 with a zero is worse than one of 9 without, because the panel goes straight to the zero.

## Prepare the people who will confirm, without rehearsing the answer
A name in the case is an invitation to the panel to telephone. If Ciro is caught unawares he will say "oh, Nazaré's great", and the proof dies there. If he has been rehearsed he will use her words, and it dies a worse death.

Her conversation with each person lasted fifteen minutes and had four points.

1. **What is written.** She read aloud the sentence in which the person appears as a source.
2. **An open question.** "Is that how you remember it?" Ciro remembered another date. She checked, and he was right.
3. **Leave to disagree.** "If they ask what I do badly, tell them. Only tell me first, so I don't hear it there."
4. **A way out.** "If you'd rather not be named, I'll take you out and won't ask why."

The third point is frightening and the most useful. Sônia said that Nazaré is slow to reply when the answer is no. It became a line in the case, under "what I still do badly", with what she had been trying. The panel did not have to find it out.

## What does not count
- **The size of the team.** It says what was entrusted to you, and not what you did.
- **Hours, sacrifice and loyalty.** They are real, and do not show that you can choose.
- **Praise without a fact.** "An excellent leader", said by someone important, is worth less than "she told me the same day", said by Ciro.
- **The whole company's results.** If sales rose for everyone, they rose for you.
- **The course you took.** What counts is what changed after it.
- **A higher post with your name down as acting**, if nothing was decided in that time.

## Start a year early, with a folder and a few questions a month
Someone who writes the case in the week of the vacancy works from memory, and memory keeps the last three months and the big frights. Nazaré had a folder with one sheet a month. Each sheet answered three questions, in five minutes.

- What did the team decide without me that would once have waited?
- What did I stop, turn down or leave to someone else?
- What bad news arrived, when did it begin, and who knew first?

In twelve months that makes thirty-six answers. Most are good for nothing. Six or so become claims, and none of those would have been remembered without the sheet. A date written on the day is worth more than a date pieced together later, even to the person writing.

The folder has a better use than the case. If the first question goes unanswered for three months, Nazaré already knows what is wrong, and there is still time to change it. Keep facts about the work in it, and not company secrets or people's confidences.

## The case, blank
| part | sign 1 | sign 2 | sign 3 |
|---|---|---|---|
| the claim, in one sentence | | | |
| before and after, with dates | | | |
| what I decided, or stopped deciding | | | |
| who can check, outside my line | | | |
| what is not mine | | | |
| what would bring the claim down | | | |
| has the person named read it and agreed? | | | |

The last row came out of a stumble, told in the next part.

# quebre
## "I developed Jandira"
The first version of sign 1 said: "I developed Jandira Lopes, who is now ready to replace me". Nazaré sent the file to Ciro to check a date. Ciro, with the best of intentions, forwarded it to Jandira: "look how lovely".

Jandira did not find it lovely. She had been in the house for eleven years when Nazaré became manager, in the post she herself had expected. She learned budgeting on an evening course. She went months barely speaking to her boss, until the two of them put things right. And now she read that she had been *developed*.

Look at all three generously. **Nazaré** wrote in the genre she had been asked for: cases like this speak in the first person and reward strong verbs. She believed she was paying a compliment. **Jandira** acknowledges that she was given room, and wants the story to say who filled it. **Ciro** wanted to give someone a nice moment, and did not ask.

What she could do:

**Explain that this is how such documents are written.** It is true, and it settles the panel. Jandira learns that, when it suits, her story can be told by someone else.

**Take Jandira out of the text.** It avoids the friction. It also loses the best proof for sign 1, and hides Jandira's work from the people who will decide the succession.

**Rewrite it with her.** Nazaré asks: "how would you tell it?". The price is losing the strong verb, admitting in writing a bad first year between the two of them and ending up with a sentence in which she appears less.

They rewrote it together. The final version says: "Jandira Lopes answers for the team when I am away. She was already the person the group looked to. What I did was get out of the way: I passed her the budget and the rota, in writing, and stopped going to the meetings with the editors". Jandira asked for one more line, and it went in: "this took a year longer than it should have, through my own mistake".

At the panel, that was the line people talked about most.

**Your turn to write.** Take a result of yours that depended on one person. Write two sentences: the one you would use without thinking and the one the person would sign. It earns 5 if the second says what the person did, what you did and one limit, without false modesty. Take off two if the person becomes the object of a verb of yours, such as "developed", "shaped" or "transformed". Take off one if the sentence is so modest that nobody can tell why you should be heard.

**One step up.** Directors ask for cases full of "I" and then complain about managers who do not give credit. The form teaches. One more question on the template, "who has read this and agreed?", changes the text that comes back. And there is one piece of information only the directors can produce: talk to Jandira without Nazaré in the room, and ask what she would tell differently.

## Three weak cases that look strong
**The catalogue.** Twenty-seven deliveries over nine pages. The reader does not know which one matters, and suspects that the writer does not either. Three claims that have been checked are worth more than twenty-seven that have been listed.

**The hero.** Every story begins with a disaster and ends with the manager solving it over the weekend. It is stirring, and it proves the opposite of what it means to: without her, the team falls over. A board of directors reads a risk there. See [aula:heroi].

**The flawless one.** No mistake, no doubt, no case that went wrong. It works on a reader in a hurry. A reader who takes time asks what was left out, and the conversation becomes about that. A failure told well, with what changed afterwards, is often the page people remember; how to tell it is in [aula:historiaserro].

## Who speaks for you when you are not in the room
The panel lasts an hour. The decision takes shape in corridors, over lunches and in meetings Nazaré was not asked to. Pretending that this does not exist is the commonest way to lose.

She did three things, all of them in the open.

1. **She asked Rosaura**, in plain words: "will you defend me when I'm not there? What still leaves you in doubt?". Rosaura said yes, and that the doubt was money: she had never seen her argue over a budget that was not her own.
2. **She went to someone who doubted her.** Evaristo, the commercial director, had lost a project through a decision of hers. She did not ask for his support. She asked what he would say if they asked him. He replied: "that you say no early, and that sometimes I'd have liked a yes".
3. **She gave her supporters something they could repeat.** Three sentences, with a number and a name, fit into a lunch. Nine pages do not.

The difference between this and scheming fits into one test: would you mind if the other candidate saw what you are doing? If the answer is no, carry on. Asking for support is politics. Spreading doubt about a rival is politics too, and it spoils whoever does it.

The lesson on sponsorship, [aula:patrocinar], explains why that help reaches some people more than others. If nobody speaks for you, the cause may not be your work.

## A fair promotion yields more, and an unfair one costs
This has been tested, a long way from offices. In Sierra Leone, with the ministry of health, researchers changed how far the promotion of health workers to supervisor depended on merit. Ten months later, where it depended more, productivity was 22% higher. The less quoted part is the other one: making people see that the promotion paid much more helped where merit counted, and *lowered* productivity by 27% where it counted less [@deserranno2025]. We read the abstract.

For Pitombeira's directors the lesson is uncomfortable. Displaying the prize attached to a post without showing how it is decided may cost more than not displaying it. For a candidate it is an argument: asking for a clear criterion helps even the person who wins.

## After a no
Nazaré did not get the post. It went to the person from outside. This section exists because most people who prepare a case will need it.

Two researchers followed 9,355 internal rejections in one company over five years. Two things reduced the chance that the person turned down would leave: having been interviewed by the hiring manager, and having lost to someone from inside [@dlugos2021]. According to the university of one of the authors, people who are turned down leave almost twice as often as those who were hired or never applied, and each of those two conditions cuts the chance of leaving by half [@greco2021]. Their explanation: the person reads the rejection as information about the future.

Nazaré lost to someone from outside. So she had reason to read it badly. What she did:

**The same day, nothing.** She said thank you, went home early and answered no messages. Few decisions taken on the night of a no still look good the following week.

**Within a week, three questions to those who decided.** "Which of my proofs was the weakest?" "What would I have had to show for the answer to be different?" "When is this post, or one like it, likely to open again?" She wrote down the answers without disputing any.

**Within a month, a decision.** If the answers are concrete and there is a horizon, it is worth agreeing what to build, in writing, with a date for review. If they are vague, the answer has already come. Rosaura said: "money, and only that". It was concrete. Nazaré asked to take on the budget of two areas the following year, and gave notice that, if that could not be done, she would look outside.

**With Jandira, the truth.** The post Jandira was waiting for did not open, for the second time. The two of them talked before the rumour arrived.

And the person who came from outside? Nazaré sent them the list of what the team had promised. She had learned that from a colleague.

If the no repeats itself, without a reason or with reasons that change each time, the problem may not be in the case. Suspected discrimination has its own channel and, if need be, legal advice; see [aula:trabalhobr].

# agora
## Exercises
::: exercicio 1. Find what is missing
All three sentences are invented. Say which of the four parts is missing: the before and after, your decision, who can check or the limit.

a) "I cut departures from 30% to 10% a year." b) "The team rolled out the new tool in two months, according to finance." c) "I decided to end the weekly report, and nobody complained."
:::

::: solucao
a) **The decision** and **the limit** are missing. In a team of ten, 30% is three people and 10% is one. A difference of two cases may be chance. And what did she do to bring it about?

b) **The decision** is missing. The team rolled it out; she may have helped, hindered or been on holiday.

c) **The after** is missing, and so is **who can check**. Nobody complaining may mean that nobody was reading it, which would be excellent, or that nobody found anyone to complain to.
:::

::: exercicio 2. The median and the silence
A manager has eleven known delays, in days: 0, 1, 1, 2, 2, 3, 4, 4, 6, 8, 15. a) What is the median? b) What if there are four hidden pieces of news, all worse than 15? c) How many hidden ones would it take for the median to go above 5?
:::

::: solucao
a) Eleven cases: the position is the 6th. The median is 3 days.

b) $n + k = 15$, and $m = (11 + 4 + 1)/2 = 8$. The eighth value is 4 days.

c) The first value above 5 is the 9th, which is 6. For $m = 9$ we need $n + k + 1 = 18$, that is, $k = 6$. With six hidden out of seventeen cases, a third of the total, the median reaches 6. If you think it possible that a third of the bad news never arrives, that is the problem to deal with, and not the median.
:::

::: exercicio 3. A cut that counts and a cut that does not
Mark each from 0 to 5 on the second sign of the scale, with one line of reasoning.

a) "I cancelled the end-of-year party to save money." b) "I closed the dashboard I had created, because 3 people were using it; the team gained 5 hours a week." c) "I stopped Evaristo's project, told him first, and he confirms that he heard it from me. The hours went to audio description."
:::

::: solucao
a) **1.** She cut something belonging to others, and does not say what it paid for.

b) **3.** She cut something of her own and states the gain. What is missing is where the 5 hours went.

c) **4, perhaps 5.** It shows what was paid for, and the person who lost confirms the warning. The doubt: was it something *she* liked? If it was only Evaristo's, the courage was of another kind, that of saying no to a director. That counts too, under a different sign.
:::

::: exercicio 4. The three questions after the no
Write the message in which you ask for a conversation with those who decided, in up to four lines, a week after the rejection. It may contain neither a disguised complaint nor exaggerated thanks.
:::

::: solucao
One example: "Rosaura, I'd like to understand the decision so that I can choose my next step. Could you give me half an hour this week? I'll bring three questions: what was my weakest proof, what would have changed the answer and when something similar may open. I won't ask you to review the decision."

The last line lowers the other person's guard, and has to be honoured. It earns 5 with a clear request, the questions sent in advance and no message between the lines.
:::

## A qualifying case: two cases for one post
::: exercicio 5. You are on the panel
The post of director of digital product has two internal finalists. You receive these summaries.

**Nazaré**, manager for three and a half years, seven people. A successor confirmed by another area. Closed her own program. Marks: performance 4 out of 5 for three years. Has never managed a budget above 2.5 million reais. Evaristo wrote: "says no early".

**Heitor**, manager for five years, twenty-two people. Doubled the sales of the private schools channel in a year when the market grew by 60%. Marks: performance 5 out of 5 for four years, given by the same boss. A budget of 9 million. Names nobody for his place: "the team still needs me". Rosaura remarks: "he looks like a director".

The post looks after forty people and a budget of 14 million. Write what each case proves, what questions you would ask each of them and how you would decide. One page.
:::

::: solucao A defensible answer, with comments
**What each one proves.** Heitor proves scale: a budget and a size closer to the post. The doubled sales shrink once the market is discounted: if everything grew by 60%, he went from 160 to 200, or 25% more than expected. It is still good. Nazaré proves the three signs and does not prove money.

**What each one leaves open.** "The team still needs me", after five years, is evidence against, put forward as if it were in favour. The four marks of 5 from the same person are worth less than they seem, because marks repeat from one year to the next and pile up at the top [@frederiksen2017, p. 5]. "Looks like a director" has to be replaced by a fact, or ignored: it is the mark for potential, and we have seen which way it errs [@benson2022, p. 2].

**Questions.** To Heitor: "tell us about an important decision someone on your team took against your opinion"; "what have you stopped doing in the last two years?". To Nazaré: "what cut would you make in a budget of 14 million, and what don't you know that you'd need in order to answer?".

**The decision.** It does not come off the page. Both people have to face the same situation, with the same questions and the same scale, as in [aula:contratar]. Before the conversation, the panel writes down how much each criterion weighs. If money is a knock-out criterion, that should be said now, and Nazaré spared a performance.

**Another defensible answer** chooses Heitor for the scale and makes succession a written condition of his first six months.

**Marking, from 0 to 5.** One point for discounting the market's growth; one for treating the lack of a successor as evidence; one for doubting the repeated marks and the "looks like"; one for asking each about their own blind spot; one for fixing the criteria beforehand. Zero for anyone who decides on the strength of Rosaura's remark.
:::

## For use on Monday
1. Write one claim about your work and ring the person who would confirm it. Ask what they would say.
2. Mark your next week's absence and, when you return, list the decisions that waited.
3. Open a sheet with three columns: what happened, when it began, when I knew.
4. Show the people you name in the case the sentence in which they appear.
5. Ask your boss what doubt they would have if they had to defend you tomorrow.

## A small piece of research that fits in a term
**Question.** Does asking the person named to read the case change what the panel thinks of it?

**Method.** In an internal promotion programme, choose half of the applications by lot to use a template with the row "who has read this and agreed?". With readers who do not know about the draw, compare the number of claims that can be checked, the credit given to others and the mark.

**Threats.** People given the new template may grow wary and write less. The panel's mark is not the truth about the work; it is their opinion. And the person named may agree out of fear of whoever assesses them, which is the most serious limit of the whole idea.

# lembrar
## What is firm, what is a bet and what is ours
**Firm.** Performance marks in companies gather at the top of the scale and repeat from one year to the next. This appeared in six companies, and limits how far they can tell people apart.

**Well supported, in one place.** The bet on women's potential erred downwards in a large retail chain. People turned down for an internal post leave more, and less so when they were interviewed or lost to someone from the house.

**A bet.** That the three signs predict a good director. They are what this course considers observable and relevant. Nobody has tested them, ourselves included.

**Ours.** The definition of the case, the scale, the sum about silence, the test of absence and all of Nazaré's numbers.

**How far we read.** Of the ten works, three were read only in the abstract: the one on internal rejections, the one on managers who promote their own teams and the one from Sierra Leone. On rejections, the university's news item adds what the abstract leaves out, and whoever wrote it works for the author's own institution.

## What is still argued about
::: debate Does a written case help, or does it reward people who write well?
**It helps.** It takes the decision out of the hands of memory and liking, and gives people with less sponsorship a way of being seen.

**It rewards writing.** People with time, practice and someone to edit them write better. The work is the same, and the page is not.

An arrangement that meets both sides: a short template, the same for everyone, writing help offered to anybody, and the telephone number of whoever can check counting for more than the sentence.
:::

## Three open questions
::: aberto Is there a way of measuring who is ready before the vacancy?
Marks for potential carry some information and a known bias. Simulated exercises carry another kind. Comparing the two, with follow-up for years after the promotion, would require companies to record also who was not chosen and how they did elsewhere.
:::

::: aberto Does preparing someone for your own seat help or harm the person who prepares them?
One study associates the manager who gets people promoted with more and better applicants [@keller2023]. What happens to *her* career is not in the abstract we read.
:::

::: aberto What changes when an AI assistant writes every case?
The pages will look alike, and good. The difference will move to what does not write itself: who can check, and what the person named says on the telephone. This is a prediction of ours, with no study behind it.
:::

## What would make this lesson change its advice
Finding out that panels systematically ignore the row "what is not mine", or that they punish whoever fills it in. If honesty costs people the post in places where this has been measured well, the advice will have to say so in plain words, and readers will decide whether they want to work there.

## Take this with you
The proof of your work is what other people have begun to do, told in a way they would sign. Write the sentence, show it to them and only then send it.
