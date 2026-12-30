# ideia
## A meeting does four jobs, and the text has to do all four
When a group meets to decide, four things happen without anyone announcing them. Someone **proposes**. People **inform**, saying what they know and what they fear. Someone **closes**, with a "right, that's settled". And the group leaves **knowing** that it closed. The room does part of this for free: an empty chair shows who is missing, a frown shows who disagrees, and the end of the hour forces an ending.

Text does nothing for free. A message that only proposes leaves three jobs without an owner. That is why the request in the first pass has so many lines for such a small decision: each line replaces something the room used to do by itself.

::: definicao Asynchronous decision
A decision is asynchronous when people contribute at different moments, within a time limit, and the result holds without their meeting. It is complete with seven parts: the **question**; the **recommendation**, which is also the default; the **owner**, who closes; the **list** of people who need to be heard; the **deadline**; the **silence rule**, which says what a missing reply is worth; and the **objection rule**, which says what happens when someone disagrees.
:::

The last two parts give the method its name, and they are also the ones most often missing. A request with no silence rule is not neutral. Each reader invents one: one thinks that keeping quiet means accepting, another thinks that nothing moves without a reply. The two discover the difference only after the deadline.

Asynchronous does not mean distant either, nor digital. A notebook passed from desk to desk is asynchronous. A video call across three continents is synchronous. The confusion matters because much of the research measures distance or technology, and only part of it measures separation in time.

## Silence has been treated as yes, as no and as nothing
The question "does silence mean consent?" is older than any tool. The Roman jurist Paulus gave an answer that still serves: a person who is silent does not confess, but it is also true that they do not deny. The line reached us through the Digest and is discussed by Pedro Sack in his dissertation on silence in Brazilian law [@sack2022, p. 30]. The popular saying comes from another source, canon law, and civil law has refused it as a general rule [@sack2022, p. 121].

The reason for the refusal matters to any team. If silence always counted as acceptance, everyone would have a permanent duty to watch for, and contest, whatever was sent to them. People who are shy, distracted or too busy would be captured by whoever writes first. Sack gathers jurists from Brazil and Portugal who give this same warning [@sack2022, p. 121].

The Brazilian Civil Code settled in the middle. Under article 111, silence amounts to agreement when the circumstances or customs allow it, and when the law does not require an express statement [@codigocivil]. Those are two conditions, and the second is often forgotten. The same code shows that the meaning can be the reverse. In article 299, someone who wants to pass on a debt may give the creditor a time limit in which to agree, and the creditor's silence is read as **refusal** [@codigocivil]. The logic is visible: the creditor is the one who loses if the new debtor does not pay. The silence protects whoever carries the risk, not whoever is in a hurry.

There is also silence that is worth nothing at all. In the European data protection regulation, silence, a pre-ticked box and inactivity do not constitute consent [@rgpd2016]. In the Brazilian Consumer Defence Code, delivering a product nobody ordered is an abusive practice, and the product counts as a free sample [@cdc1990]. In both cases there is a stronger party who would gain if the other were distracted.

::: definicao The meaning of silence, in this lesson
Silence is a fact with no meaning of its own. A rule gives it one. The rule is legitimate when it was announced beforehand, when the person could speak without harm, and when the cost of a mistake does not fall on whoever was silent.
:::

The three conditions are this lesson's own synthesis, drawn from the rules above. None of the sources states them that way.

## The rule was born to free people who never replied
One case explains why anyone would choose to give silence a value, knowing all this. The IMO, the United Nations agency for shipping, looks after the treaties on ship safety. In the older treaties, an amendment came into force only after two thirds of the countries had accepted it in writing. The convention on safety of life at sea, in its 1960 version, received six amendments between 1966 and 1973. None gathered enough acceptances to take effect [@imo2026].

Notice what that means. The countries were not against. They did not reply. The 1974 version turned the burden round: an amendment to the technical annexes takes effect on a set date **unless** more than a third of the countries, or countries with half the world's merchant tonnage, object. The organisation reports that amendments then began to come into force, in general, within 18 to 24 months [@imo2026].

Three details of the design tend to get lost when the idea is copied into an office. The normal time limit is two years, not three days. The rule covers most of the annexes, which are the technical part, not the whole treaty. And a lone objection does not bring the amendment down. The organisation is telling the story of its own success, and it does not say what was lost in discussion. The dates of entry into force, though, are facts that can be checked.

## Six silence rules, side by side
It is worth comparing them. The middle column is the one that changes everything.

| Where | Time limit | Silence counts as | A single objection |
|---|---|---|---|
| Amendments to the annexes of the safety at sea treaty, 1974 [@imo2026] | 2 years, with a minimum of 1 | acceptance | does not block; more than a third is needed |
| UN General Assembly, March 2020 [@onu74544] | at least 72 hours | adoption | breaks the silence and sends the text back for consultation |
| Apache Software Foundation projects [@apache2026] | usually 72 hours | consent | must bring a reason, and opens a conversation |
| Virtual sessions of Brazil's Supreme Court, 2016 to June 2020 [@souza2022, p. 36] | 7 days at first | a vote equal to the rapporteur's | any justice can take the case to an in-person session |
| The same sessions, since July 2020 [@souza2022, p. 47] | 6 working days | nothing; non-participation is recorded | the same |
| A creditor facing a change of debtor [@codigocivil] | whatever is given | refusal | does not apply |

The same court appears twice, with silence worth different things. The story of that change is the main case of this lesson and returns further on.

## Voting, consenting and consulting are three games
Anyone who asks for opinions in writing has to say which of these games people are joining.

- In **voting**, you count people. Each reply is worth one, and the majority ends it.
- In **consent**, you count objections. The question stops being "who prefers this?" and becomes "can anyone not live with this?". That is the wording of RFC 7282, the document in which the community that looks after internet standards explained how it decides [@resnick2014, p. 5].
- In **consultation**, the owner listens and decides. At GitLab, a company that works with no office and mostly without shared hours, each task has a directly responsible individual. They receive suggestions, asked for or not, and are free to turn them down [@choudhury2020].

Dalva's request is a consultation with a consent brake: she closes, but she does not close over an unanswered objection. It is a common mixture, and a good one. The damage appears when the game changes halfway. The colleague who counted "3 to 1" turned a consultation into a vote after the replies had been read.

RFC 7282 carries a caveat that defenders of silence rarely quote. A solution with no objections, but no support either, met with complete apathy, has no useful consensus [@resnick2014, p. 5]. The absence of a "no" allows the owner to proceed. It does not prove that anyone will help make it work. If the decision depends on other people's work, ask for an "I'll do it" from whoever will do it.

## Deciding in writing was once a scientific method
The idea of gathering opinions without gathering people has a respectable ancestor, the **Delphi method**. Experts answer separately, without knowing who said what. A coordinator summarises the answers and the reasons, returns the summary to everyone, and each person may change their mind in a new round. It is text, deadline and rounds, with one piece that Dalva's request lacks: anonymity.

Gene Rowe and George Wright reviewed the studies that measured the outcome in forecasts. Delphi did better than a plain average of separate opinions in 12 studies, worse in two and the same in two. Against groups that talked freely, it won five, lost one and drew two. Against **other structured methods**, no consistent advantage appeared [@rowe1999]. We read the abstract; the review is from 1999 and deals with estimating numbers, not with choosing between alternatives.

The last comparison teaches the most. The gain seems to come from the structure: thinking before hearing the others, exchanging reasons, having a set end. A meeting that does this gains too. An exchange of messages without it gains nothing from being written. **The text is not the method.** It is a place where the method becomes cheaper to follow.

Three features of Delphi can be borrowed when a decision is delicate: replies without names, a summary of reasons made by someone neutral, and a second round after the summary. The price is time. Keep them for what is worth two weeks, not for a label.

## What stays with the neighbouring lessons
How to prepare the encounter when it is needed is in [aula:reuniao]. Writing the whole memo or RFC is in [aula:escrever], and the long technical document in [aula:docdesenho]. Who should be the owner is in [aula:quemdecide]. What to do after losing the argument is in [aula:discordar]. Defending uninterrupted hours belongs to [aula:tempofoco]. What stays here is the core: the deadline, the silence, the objection and the closing.

# imagine
## What the lunch teaches and what it hides
**Where it is right.** The second message does what the first did not: it proposes something that can be accepted in silence. "And Sunday?" demands forty replies because it offers no default. With a place, a time and a limit, only people with a problem need to write.

**Where it misleads.** At a family lunch, a mistake costs little and almost everything can be undone. If Aunt Zuleide did not read the message and arrived at one o'clock, someone warms up a plate. The same sentence, "if nobody says anything, it's settled", looks very different if the subject is selling Lurdes's house.

**What it hides.** The story does not say who is in the group. The cousin who left the app, the grandmother who only answers the telephone and the sister-in-law who has fallen out with Lurdes each received a different message: none, none, and one she would rather not answer. All three look the same on the screen.

```svg alt="A box with the word silence linked to four situations: never arrived, no one thought about it, they agree, they disagree and did not say" legenda="From outside, the four situations look identical. The silence rule treats them all as the third. The work of whoever asks is to make the other three rare."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><rect x="110" y="12" width="180" height="40" rx="20" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="38" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">silence</text><path d="M30 98H52" fill="none" stroke="#64748b" stroke-width="2"/><rect x="52" y="76" width="336" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="64" y="96" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">the message never arrived</text><text x="64" y="114" font-size="15" fill="#b9c5d2" text-anchor="start">leave, full inbox, wrong group</text><path d="M30 156H52" fill="none" stroke="#64748b" stroke-width="2"/><rect x="52" y="134" width="336" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="64" y="154" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">it arrived; no one thought about it</text><text x="64" y="172" font-size="15" fill="#b9c5d2" text-anchor="start">saved for later</text><path d="M30 214H52" fill="none" stroke="#64748b" stroke-width="2"/><rect x="52" y="192" width="336" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="64" y="212" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">they thought, and they agree</text><text x="64" y="230" font-size="15" fill="#b9c5d2" text-anchor="start">the case you were hoping for</text><path d="M30 52V272H52" fill="none" stroke="#64748b" stroke-width="2"/><rect x="52" y="250" width="336" height="46" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="64" y="270" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">they disagree and did not say</text><text x="64" y="288" font-size="15" fill="#b9c5d2" text-anchor="start">fear, tiredness, lack of time</text><path d="M110 32H30V56" fill="none" stroke="#64748b" stroke-width="2"/></svg>
```

The drawing above is the map of this lesson. Everything that follows serves one aim: making the silence, in your own request, almost always the green one.

# preveja
## Silence hands back the opinion of whoever is asking
Make a prediction before reading on. In a group conversation, the majority spoke in favour of something and two people said nothing. What do you think the silent ones think?

Kimberlee Weaver and Anne Hamby asked this in three experiments. The result is uncomfortable. People watching the conversation tend to think that the silent ones agree **with them**, the observers, even when the majority who spoke argued the opposite. The authors describe silence as a mirror. Each person imagines why **they** would keep quiet there and attributes that reason to the others [@weaver2018].

The consequence for a written request is direct. Dalva wants the short code. On seeing Bento and Caia silent, the first reading that comes to her is "they want it too". If Ari preferred the code with the date, he would look at the same silence and see two dissatisfied people. Nobody would be lying. That is why the silence rule has to be written **beforehand**: it stops each person filling the gap with their own wish.

::: limite What we read of this study
We read the abstract of Weaver and Hamby's article. It describes three experiments and does not give sample sizes. The context is consumption and opinion, not decisions at work. The bridge to Dalva's desk is this lesson's.
:::

## The sender thinks the deadline is clear, and the receiver hears "now"
Another prediction that fails is on the writer's side. You send a request on Friday night, thinking about the following week. Laura Giurge and Vanessa Bohns measured what arrives at the other end. In eight experiments with 4,004 participants, people who receive a non-urgent work message outside working hours believe a faster reply is expected than the sender in fact expects. The average effect is about half a standard deviation, $d = 0.54$ [@giurge2021, p. 14].

The gap narrows when the sender adds a short note saying when a reply is needed [@giurge2021, p. 2]. It is the deadline line, seen as a gesture of care. It protects against delay and against excess hurry. Most of the studies asked people to imagine receiving or sending a message; the first used the memories of public sector workers in Spain. They are measures of expectation, not of behaviour in the field.

## Giving more time does not bring more replies
"I'll give them a month, so nobody can say there wasn't time." It sounds generous. Stephen Knowles and three colleagues tested the idea with an invitation to a short survey that triggered a donation. They sent about 1,090 letters to each group in New Zealand. With a one-week deadline, 6.6% replied. With a month, 5.5%. With no deadline at all, 8.3% [@knowles2021, p. 11].

The long deadline was the worst of the three. The authors' explanation is that it gives permission to put the task off, and putting it off is halfway to forgetting. In that setting, no deadline sounded like "do it soon" [@knowles2021].

Do not copy the whole conclusion. This was a letter to strangers, about charity, with a voluntary reply. The authors themselves report that, in tasks that benefit the person replying, other studies found the opposite: no deadline, fewer replies [@knowles2021, p. 4]. And in a decision at work, having no deadline has another cost, which their research does not measure: nobody knows when the owner may go ahead. What can be used is the sturdy half: **a long deadline does not buy participation**. Prefer a short one that fits everybody's diary, and send a reminder halfway through.

## More people on the list, fewer replies from each
"If in doubt, I copy everyone in." The prediction behind this is that more recipients bring more safety. Carrie Blair, Lori Foster Thompson and Karl Wuensch tested it with 400 students at a university in the United States. Each received an email asking for help, with an indication of how many others had also received it. With none or one other person, 36% replied. With fourteen or 49 others, 14% [@blair2005, p. 175].

The fall did not follow group size step by step. Between one and two people there was no difference, and between fifteen and fifty there was none either. What changes is moving from "I was chosen" to "I am one of a crowd".

Now do the sum that the study does not do. Fifty people at 14% give, on average, seven replies. Two people at 36% do not quite give one. The long list brings **more voices**, and that is useful for finding problems nobody foresaw. But in it each individual silence is worth less, because reading and replying were left to the others. The two lists serve different purposes. Use the long one to ask "what am I not seeing?". Use the short one, with names, when silence is going to count. Dalva's request can have both: three names that must be heard and an open notice for anyone who wishes to comment.

The request in the study was a favour to a stranger. Between colleagues the obligation is greater, and the numbers are likely to differ. The direction of the effect is what carries over.

## "In writing, nobody disagrees"
Many people predict that text cools disagreement: with nobody looking anybody in the eye, everyone signs what the rapporteur wrote. Brazil's Supreme Court supplies a figure against that prediction, and it has to be read with care.

In March 2020, the court allowed any case to be decided in writing, in what is called the Virtual Plenary. The court's own research department compared before and after. The share of full-court decisions with at least one vote against the rapporteur's rose from 9.7% to 29% [@souza2022, p. 115].

::: debate Did the text increase disagreement?
**The court's reading:** the written setting brought a greater variety of arguments [@souza2022, p. 115].
**This lesson's objection:** the same change that widened the use of the written setting took harder cases there. Before, it mostly received appeals with a very small chance of success; the court had chosen them for that reason [@souza2022, p. 32]. A hard case divides people more, in any room. The figure does not separate the effect of the medium from the effect of the subject.
**What is left standing:** the text did not stop disagreement from appearing in almost a third of the decisions. The prediction "in writing nobody disagrees" is wrong. The opposite prediction is not proven.
:::

## The default pushes, and the owner chooses the default
Dalva's recommendation is not neutral information. It is what happens if nobody does anything. Jon Jachimowicz and colleagues gathered 58 studies, with 73,675 participants, on what happens when one option comes already chosen. The starting option gains ground: the average effect is $d = 0.68$, with a 95% interval from 0.53 to 0.83 [@jachimowicz2019, p. 1]. It is larger when people read the default as advice from whoever chose it, and it varies a great deal from one study to another. Two studies found the opposite effect.

The studies are about individual choices, such as plans and products. Taking the number to a team would be a misuse. The mechanism, though, is the one the request uses on purpose: the recommendation is advice, and silence confirms it. So the person who writes the recommendation has more power than it seems. The remedy is not to stop recommending. It is to show the best reason **against** your own recommendation, in the same text, in letters of the same size.

# rodar
## When a silence reassures, and when it ought to worry you
What Dalva went through on day three can be turned into a sum. Before sending the request she already had some doubt: say that each colleague had a 10% chance of seeing a problem. The deadline passed and Bento did not reply. Did the chance of a hidden problem go up, go down or stay the same?

It depends on three habits, each a number between 0 and 1:

- $r$, the chance that the person **reads** the request in time;
- $s$, the chance that someone who read it and objects **says so**;
- $a$, the chance that someone who read it and agrees **announces** the agreement.

Call the initial doubt $p$. A person with an objection stays silent in two ways: they did not read it, or they read it and did not say. That has chance $1 - rs$. A person with no objection stays silent when they did not read it, or read it and did not bother to announce it: $1 - ra$. By Bayes' rule, the chance $q$ that there is an objection, given the silence, is:

$$ q = \frac{p\,(1 - rs)}{p\,(1 - rs) + (1-p)\,(1 - ra)} $$

::: teorema Silence reassures only if objecting is more frequent than agreeing out loud
Suppose $0 < p < 1$ and $r > 0$. Then $q < p$ if and only if $s > a$. If $s = a$, or if $r = 0$, silence changes nothing: $q = p$.
:::

::: demonstracao
The denominator is an average of $1-rs$ and $1-ra$ with weights $p$ and $1-p$. To say that $q < p$ is to say that $1 - rs$ is smaller than that average. One of the two numbers in an average is smaller than it exactly when it is smaller than the other. So $q < p$ is equivalent to $1 - rs < 1 - ra$, that is, $ra < rs$. Since $r > 0$, this is $a < s$. With equality, or with $r = 0$, the two numbers coincide and $q = p$.
:::

The theorem knocks down two beliefs at once. The first is that silence always indicates some agreement. In a team where praise is cheap and disagreement is expensive, those who agree send a thumbs-up and those who disagree vanish. There, silence is **bad news**. The second is that asking "everyone, please reply" makes silence safer. The request reduces the number of silent people, which is good. But the ones who remain become more suspicious.

```svg alt="Five bars with the chance of a hidden objection: 3.0%, 3.9%, 7.0%, 10.0% and 14.7%; a mark shows 10%" legenda="The chance that an objection sits behind one silence. Short of the mark, silence reassures. Beyond it, silence ought to worry you. Invented numbers, worked out in this lesson."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="40" font-size="15" fill="#e6edf3" text-anchor="start">reply only if you object; safe to speak</text><rect x="14" y="47" width="60.0" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="82.0" y="61" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">3.0%</text><text x="14" y="88" font-size="15" fill="#e6edf3" text-anchor="start">some who agree say so; safe to speak</text><rect x="14" y="95" width="78.0" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="100.0" y="109" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">3.9%</text><text x="14" y="136" font-size="15" fill="#e6edf3" text-anchor="start">reply only if you object; hard to speak</text><rect x="14" y="143" width="140.0" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="162.0" y="157" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">7.0%</text><text x="14" y="184" font-size="15" fill="#e6edf3" text-anchor="start">no one read it</text><rect x="14" y="191" width="200.0" height="16" rx="3" fill="#facc15" stroke="none" stroke-width="2"/><text x="222.0" y="205" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10.0%</text><text x="14" y="232" font-size="15" fill="#e6edf3" text-anchor="start">those who agree say so; hard to speak</text><rect x="14" y="239" width="294.0" height="16" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="316.0" y="253" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">14.7%</text><path d="M214 44v22" stroke="#facc15" stroke-width="3"/><path d="M214 92v22" stroke="#facc15" stroke-width="3"/><path d="M214 140v22" stroke="#facc15" stroke-width="3"/><path d="M214 188v22" stroke="#facc15" stroke-width="3"/><path d="M214 236v22" stroke="#facc15" stroke-width="3"/><text x="200" y="286" font-size="15" fill="#facc15" text-anchor="middle">yellow mark: the doubt you began with, 10%</text></svg>
```

The five bars use $p = 0.10$ and, except in the fourth, $r = 0.80$. Speaking is safe when $s = 0.90$ and hard when $s = 0.40$. Where the label says that those who agree say so, the chance is 0.70; where it says some do, 0.30; and it is zero when the rule is to reply only to object. The numbers are invented. The order of the bars follows from the formula for these values.

::: exemplo What changes when Caia is on leave
With $r = 0$, the sum returns the same 10% as at the start. Caia's silence contains no information at all. Waiting three more days for her would contain none either. The only way out is a different one: asking whoever is standing in for her.
:::

The sentence "reply only if you object" sets $a$ to zero and makes silence yield as much as it can. Even so, there is a ceiling. If everyone who disagreed spoke up, $s = 1$, the doubt would fall from 10% to 2.2%, not to zero, because a fifth of people did not read it. **The limit of the method is reading.** Anyone who wants to trust silence more has to work on $r$: a short list, a name at the start of the message, a reminder halfway to the deadline.

One study looked inside silence, in another setting. Phyllis Ellickson and Jennifer Hawes followed requests for permission sent to parents in two schools in the United States. When the rule was "reply if you do **not** give permission", silence generally reflected conscious approval. When the rule was "reply if you give permission", silence was not refusal either: it was approval that nobody had formalised. Almost all the families had received the papers, but other means were needed to get them to pay attention [@ellickson1989]. We read the abstract. It covers two schools, in 1989, and a subject on which most would have approved anyway.

## The size of the damage decides whether it is worth ringing
Now Dalva has two silences, Bento's and Caia's. Assume the best rule, $a = 0$ and $s = 0.90$, with 80% reading. Each silence hides an objection with a chance of 3.0%. The chance of at least one, if people are independent, is $1 - (1 - 0.030)^2$, about 5.9%.

Ringing both takes twenty minutes. Going ahead without ringing costs, on average, 5.9% of the damage $L$. Ringing is worth it when the expected loss exceeds the cost of the calls:

$$ Q \cdot L > c \quad\Longleftrightarrow\quad L > \frac{c}{Q} = \frac{1/3\ \text{hour}}{0.059} \approx 5.6\ \text{hours} $$

- **The code format.** Changing it later costs an afternoon, 4 hours. The expected loss is 14 minutes. Ringing does not pay. Dalva was right to decide.
- **The printer's contract.** Leaving costs a penalty and weeks of work; put it at 40 hours. The expected loss is over 2 hours and 20 minutes. Twenty minutes on the telephone are a bargain.

The first pass's question, "can it be undone?", is the pocket version of this sum. It works because, among decisions of the same team, $L$ varies far more than $Q$.

::: limite Where the sum does not apply
It assumes that a call reveals every objection, that the silences are independent and that the damage fits into hours. The second point often fails: if the message landed in the wrong folder for one person, it may have done so for all. And no average will serve when the damage is serious harm to someone. There the rule is to hear each person, whatever the chance.
:::

## Seventy-two hours can be nine
The Apache Software Foundation usually allows 72 hours for consensus by silence, and explains that votes need time for people in other time zones [@apache2026]. But 72 hours on the clock are not 72 hours of anyone's. The program below counts how many working hours, 9:00 to 18:00 on weekdays, fit into the same time limit in three cities. The start is given in universal time, and the offsets are those of November.

```python rodar
from datetime import datetime, timedelta


def working_hours(start, offset, length, days_off=()):
    total = 0
    for h in range(length):
        local = start + timedelta(hours=h + offset)
        workday = local.weekday() < 5
        workday = workday and local.date().day not in days_off
        if workday and 9 <= local.hour < 18:
            total += 1
    return total


friday = datetime(2026, 11, 6, 20)
tuesday = datetime(2026, 11, 3, 13)
offsets = {"São Paulo": -3, "London": 0, "Singapore": 8}
for place, offset in offsets.items():
    a = working_hours(friday, offset, 72)
    b = working_hours(tuesday, offset, 72)
    c = working_hours(friday, offset, 72, days_off={9})
    print(f"{place:10} Friday {a:2} h | Tuesday {b:2} h | Friday with holiday {c:2} h")
```

A request sent on Friday at 17:00 in São Paulo and closed 72 hours later gives nine working hours to each city. If Monday is a holiday, São Paulo is left with one hour and the other two with none. The same time limit, opened on Tuesday at 10:00, gives 27 hours to everyone. The number 72 did not change. What changed was the $r$ of the previous sum.

A practical rule follows: **count the time limit in the reader's working days**, not in the sender's hours. Brazil's Supreme Court made that switch. Its limit began as seven calendar days and came to be counted in working days, first five and then six, because five had proved short [@souza2022, p. 36, 46].

## Replies arrive at the end, and closing early cuts off those who disagree
Ari wanted to print on day one. The hurry looks harmless when the replies already in are favourable. Maria Helena Pedrosa showed what is lost. She scraped the data of the Supreme Court's virtual sessions in the second half of 2021 and measured at what point of the session each vote arrived after the rapporteur's.

```svg alt="Nine lines, one per vote; the first arrives on average 26% into the session, the fifth at 88%, and the sixth to ninth between 96% and 100%" legenda="Each line is one vote, in order of arrival. Its length shows how much of the time allowed has gone. Averages worked out by Pedrosa (2022), table 3; drawing made for this lesson."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M44 40H129.9" stroke="#6aaeff" stroke-opacity=".45" stroke-width="3"/><circle cx="129.9" cy="40" r="6" fill="#6aaeff"/><text x="30" y="45" font-size="15" fill="#b9c5d2" text-anchor="middle">1</text><path d="M44 64H209.3" stroke="#6aaeff" stroke-opacity=".45" stroke-width="3"/><circle cx="209.3" cy="64" r="6" fill="#6aaeff"/><text x="30" y="69" font-size="15" fill="#b9c5d2" text-anchor="middle">2</text><path d="M44 88H258.4" stroke="#6aaeff" stroke-opacity=".45" stroke-width="3"/><circle cx="258.4" cy="88" r="6" fill="#6aaeff"/><text x="30" y="93" font-size="15" fill="#b9c5d2" text-anchor="middle">3</text><path d="M44 112H299.5" stroke="#6aaeff" stroke-opacity=".45" stroke-width="3"/><circle cx="299.5" cy="112" r="6" fill="#6aaeff"/><text x="30" y="117" font-size="15" fill="#b9c5d2" text-anchor="middle">4</text><path d="M44 136H330.0" stroke="#6aaeff" stroke-opacity=".45" stroke-width="3"/><circle cx="330.0" cy="136" r="6" fill="#6aaeff"/><text x="30" y="141" font-size="15" fill="#b9c5d2" text-anchor="middle">5</text><path d="M44 160H356.6" stroke="#facc15" stroke-opacity=".45" stroke-width="3"/><circle cx="356.6" cy="160" r="6" fill="#facc15"/><text x="30" y="165" font-size="15" fill="#b9c5d2" text-anchor="middle">6</text><path d="M44 184H366.5" stroke="#facc15" stroke-opacity=".45" stroke-width="3"/><circle cx="366.5" cy="184" r="6" fill="#facc15"/><text x="30" y="189" font-size="15" fill="#b9c5d2" text-anchor="middle">7</text><path d="M44 208H369.8" stroke="#facc15" stroke-opacity=".45" stroke-width="3"/><circle cx="369.8" cy="208" r="6" fill="#facc15"/><text x="30" y="213" font-size="15" fill="#b9c5d2" text-anchor="middle">8</text><path d="M44 232H370.0" stroke="#facc15" stroke-opacity=".45" stroke-width="3"/><circle cx="370.0" cy="232" r="6" fill="#facc15"/><text x="30" y="237" font-size="15" fill="#b9c5d2" text-anchor="middle">9</text><path d="M44 252H370" stroke="#94a3b8" stroke-width="2"/><path d="M370 26V252" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><text x="44" y="274" font-size="15" fill="#a9b7c6" text-anchor="start">session opens</text><text x="372" y="274" font-size="15" fill="#fb8b8b" text-anchor="end">deadline</text><text x="200" y="18" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">when each vote arrives, on average</text><text x="200" y="298" font-size="15" fill="#facc15" text-anchor="middle">from the 6th on: only at the end</text></svg>
```

The first vote arrives, on average, a quarter of the way through. From the sixth on, almost all fall in the last two days, and the ninth fell on the last day in **every** case analysed [@pedrosa2022, p. 89-90]. In a session of six working days, closing on the fifth would do without a good part of the bench.

The most useful finding is another one. When the majority formed **against** the rapporteur, it was completed in the final stretches of the session [@pedrosa2022, p. 85]. Agreeing is quick. Disagreeing takes reading, thinking and writing. The reply that changes the decision tends to be the one that takes longest. The explanation is this lesson's; the dissertation describes the pattern and does not test the cause.

The same data carry a caution: the dissertation also records that the justices took part in practically all the decisions of that half-year [@pedrosa2022, p. 90]. By then, silence no longer counted as a vote. We do not know how much the change of rule contributed, because the court did not publish how often silence had been counted before.

## The request, from draft to file
Putting the sums together, a request of three working days has this rhythm. The timings are this lesson's suggestion.

1. **The day before, 40 minutes.** The owner writes and answers two questions alone. Can the decision be undone? Is whoever uses the result every day on the list? If she cannot write the question in one line, she stops here and sets up a conversation.
2. **The day before, 10 minutes.** Someone from outside reads it and says, in their own words, what will happen if nobody replies. If they get it wrong, the text is at fault, not the reader.
3. **Day 1, in the morning.** The request goes out at the start of the working day of whoever is furthest ahead on the clock. The owner checks whether anyone is on holiday, on leave or on call, and replaces the name with whoever is standing in.
4. **Day 2, in the middle.** A reminder only to those who have not replied, with the question repeated and the closing time. Those who have replied receive nothing.
5. **At each reply.** The owner reacts within half a day. A plain question gets an answer. An objection gets thanks and a time for the response. A two-word "got it" keeps people from feeling that they are talking to themselves.
6. **Day 3, at the stated time.** Time is up. The owner goes through the two questions of the drawing in the next part: is there an unanswered objection? can it be undone?
7. **The same day.** The closing message goes out, in the same place as the request. Whoever objected gets the answer first, in private, so as not to find out in public.

The second step is the one most often skipped, and the cheapest. It catches the defect that appears most in Wikipedia's abandoned requests: the badly framed question, which we will see further on.

## Turning a standing meeting into written requests
The most common case is not a new decision. It is the Tuesday meeting that nobody remembers the reason for. A four-week test settles it better than a debate.

In the first week, note each subject dealt with and sort them into three: **notice**, which asks for nothing; **decision**, with a clear question; and **conversation**, in which nobody yet knew what the question was. In the second, notices become a message. In the third, decisions that can be undone become requests. What is left in the fourth week is what really needs people together, and it tends to fit into half the time.

Agree from the start what would bring the meeting back: two decisions redone, or someone saying they found out late. And keep the part of the meeting that was not on the agenda. The coffee beforehand also informs, and text does not replace it.

## When writing costs less than meeting
An hour's meeting with $n$ people spends $n$ hours of work. A written request spends the writer's time, $w$, and each person's reading and replying time, $\ell$. Counting only work, the text is cheaper when:

$$ w + n\,\ell < n\,h \quad\Longleftrightarrow\quad n > \frac{w}{h - \ell} $$

With a one-hour meeting, an hour and a half to write and fifteen minutes to read, the turning point is $n > 1.5 / 0.75 = 2$. With three people to hear, the text already pays. If writing the request takes four hours, the turning point passes five people.

The sum hides a transfer. A meeting divides the cost equally. Text concentrates it in one person, the writer. Whoever writes well becomes everybody's scribe, and that work rarely appears in anyone's appraisal. Take turns at writing, or the group's gain will always be paid for by the same person.

# linhas
## A decree that draws the silence rule well
Brazil's public administration has a silence rule written with care, and it serves as a model even for someone who has never applied for a permit. Decree 10,178, of 2019, deals with the authorisation of economic activities. If the federal body does not reply in time, the application is tacitly approved. Read what the decree puts around that sentence.

1. **The time limit is set beforehand and has a ceiling.** The head of the body sets the limit, which as a rule does not exceed sixty days [@decreto10178, art. 10, 11]. Whoever is silent knew about the clock.
2. **The burden falls on the stronger side.** The one who loses by keeping silent is the State, which has staff and a diary, not the citizen.
3. **There is a list of what silence does not decide.** Among others, it leaves out acts that commit public money, appeals against a refusal and activities with a significant impact on the environment [@decreto10178, art. 10, § 3]. These are decisions that are costly, hard to undo or that reach people who are not in the conversation.
4. **Silence does not clean up what is wrong.** Tacit approval exempts nobody from complying with the rules, nor from making the corrections that a later inspection calls for [@decreto10178, art. 10, § 2].

All four items fit into a half-page request. The third is the one most often missing in offices. Write the list **once**, for the whole team, not with every request: "here, silence never decides a contract, a dismissal, personal data, security or spending above so much".

## Five classes of decision, five rules
The list of what silence does not decide is half of the policy. The other half says what holds in the remaining cases. This table is this lesson's, built from the decree's criteria and the sum in the previous part.

| Class | Example in Dalva's chain | Time limit | Silence counts as |
|---|---|---|---|
| Cheap to undo, and affects only those on the list | label format | 2 to 3 working days | going ahead with the recommendation |
| Can be undone, but affects people not on the list | opening hours | 5 working days, with a notice on the door | going ahead as a trial, with a review date |
| Expensive to undo | two-year contract | as long as needed | nothing; ask each person for a reply |
| Touches someone's rights, data or safety | medical records, cameras, dismissal | whatever the rule requires | **no** |
| Urgent, with damage under way | power cut at the vaccine fridge | none | there is no consultation; whoever is in command decides and reports afterwards |

Look at the second row. It is the class where most mistakes are made, because the silence of the list seems complete. Everyone who was asked agreed, and the people who will be affected were not asked.

## Dalva's request, rewritten with everything we have seen
This is the complete model. The case is fictional, like the one in the first pass.

| Line of the request | What it prevents |
|---|---|
| **To Ari, Bento and Caia (or Rute, who is covering Caia's leave).** | Zero reading. The name of the stand-in solves the $r = 0$. |
| **To decide by Thursday, day 3, at 18:00: which code format goes on the label?** | Endless conversation and a vague question. |
| **I recommend the short one, because it fits on today's label.** | Everyone starting from scratch. |
| **The best argument against: with the short one, two clinics might generate the same code.** | The default pushing everyone along without the flaw appearing. |
| **How I will close: I read everything and decide. I do not close over an unanswered objection.** | Somebody counting votes. |
| **Write only if you have an objection, a question or a fact I do not have. To object, say what may go wrong and for whom.** | Ambiguous silence, and objections with no content. |
| **If nobody writes, the short one stands. It can be changed next month, with an afternoon's work.** | A rule invented afterwards. |
| **Prefer to talk? I am free on Wednesday, 14:00 to 15:00. Anyone who wishes can write to me privately.** | Losing the objection of someone who does not write well, or fears writing in public. |

There are eight lines, and the fourth would have saved the case. In the first pass, the person who found the flaw was Dirce, from reception, in another request about the same label. In the request with three names, nobody from reception was heard, and two silences nearly sent the repeated code to the printer. Before sending, ask one more question: who is going to use this every day, and are they on this list?

## Three answers in one message, and one of them does not count by silence
The label moves forward, and three points are left that only Marisa, the chain's director, can decide. Dalva thinks of asking: "what do we do about the size, the printing and the family's phone number?". In the author's practice, she brings **answers**, not questions. The craft of proposing a decision to one person is in [aula:pedido]. In writing and with a deadline, a new difficulty appears: which of the proposals may stand if Marisa does not reply?

Ari wants a single rule: "silence approves everything, as always". His interest is plain. The four clinics are waiting, and Marisa replies late. Bento prefers the opposite: nothing stands without her yes. He has already had to explain to a client a decision that "somebody approved". Each describes a real risk.

Dalva separates the proposals by the damage they could do.

| Proposal | If Marisa does not reply by Friday, 17:00 | Why |
|---|---|---|
| A label of 5 by 3 cm | It stands | Changing it costs an afternoon |
| Each clinic prints its own | It stands for a month, and returns to the list | It can be undone, at some cost |
| Take the family's phone number off the label | **It does not stand. I need your yes or your no** | The number is in view of anyone passing, and reception uses it every day |

The third goes first in the message, out of the order in which it arose. The price is this: if Marisa goes quiet, the whole label waits for one line. Ari will chase Dalva, and she has already agreed what to do. Until the yes, the label goes out **without** the phone number, which is the more protected state, and reception looks the number up in the file.

### Choosing instead of letting it pass
There is research on the difference between a default and a required choice. Gabriel Carroll and colleagues studied a large company in the United States that, until 1997, asked new employees for a written answer within 30 days: do you want to join the pension plan or not? Then the company changed, and silence came to mean "no". At three months, 69% had joined among those who had to answer, and 41% among those who could leave it for later. The gap fell with time: 17 points at 24 months and 5 at 42 [@carroll2009].

Many people in the second group wanted to join and took a while. The silence looked like an opinion and was, in good part, delay. The authors' model says when requiring the choice pays off: when people tend to put things off **and** preferences vary a great deal. Where almost everyone wants the same thing, a good default works better.

These are people's savings, in one company, with groups hired in different years and no random draw. There was also another difference: those who had to answer and missed the date got a new chance only in January. The bridge to Marisa is this lesson's. It serves as a criterion: **a default for what almost everyone would choose alike and can be undone; a choice for what divides opinion or cannot be undone**.

### When an "ok to everything" comes back
Marisa replies at 16:50 on Friday: "ok to everything". Dalva has the yes she asked for, and distrusts it. The message came at the end of a closing week, and "everything" does not prove that she read the first line.

Dalva can accept it, because it is a reply, and insisting looks like doubting the director. Or she can ask a question. She chooses to ask, about one item only: "Thank you. Let me confirm the phone number: reception will need to open the file for every call. Do we go ahead like that?". Marisa writes back: "I had not seen that. Leave the last four digits". The proposal improved, and the record says whose idea it was.

The care costs half a day. Used on every item, it would turn into distrust and one more message for someone who already has many. It is kept for the line where silence does not count.

::: exercicio Which rule for each one?
A library is going to decide in writing: (a) the colour of the new signs; (b) the end of Sunday lending; (c) the coffee supplier, for three months. For each one, say whether silence counts, what happens without a reply and who else needs to be heard.
:::
::: solucao
(a) It counts; it can be undone, at the cost of the signs, and people with low vision should be heard. (b) It does not count: it affects people who can come only on Sundays, and the effect shows up in people who are not on the list. Without a reply, Sunday lending **continues**. (c) It counts for three months, with a review date.

**Marking, from 0 to 5.** Separates the three by whether they can be undone and by the damage (2). In (b), without a reply, what remains is the state that protects users (1). Names someone affected who is not on the list (1). Sets a review date in (c) (1).
:::

**One step up.** A principal writes this separation down once, as policy, so that each owner does not reinvent it under pressure. A director counts how many decisions last month stood on **her** silence. If there were many, she did not gain time. She delegated without saying to whom, and the person who pressed the button does not know whether they hold her authorisation or only her absence.

## A useful objection has three parts
"I don't like it" is no work for the writer and a lot of work for the reader. Apache's rule asks that an objection come with a legitimate reason and that the person be open to discussing alternatives [@apache2026]. In three parts:

- **What** may happen: two appointments with the same code.
- **Who** suffers, and how badly: reception hands one animal's test results to another's family.
- **What would change your mind**: the clinic's initials at the start, or proof that the numbers do not repeat.

The third part speeds things up the most. It tells the owner what to do to resolve it.

Be careful, though, about demanding form. Someone who works at a counter, writes in a second language or finds reading hard may hold the most important fact and none of the three parts ready. Requiring the form as a condition for being heard is a polite way of silencing. The form is help on offer, and completing the objection is the work of whoever receives it.

## Four honest answers to an objection
RFC 7282 insists on a difference: an objection can be **left behind**, and never **ignored**. Whoever closes has to give the objector a reasoned explanation [@resnick2014, p. 8-9]. A hundred messages saying "we can go ahead" do not cancel one technical question that nobody answered [@resnick2014, p. 15]. There are four ways out, and each fits into two sentences.

1. **"You are right, and I have changed it."** Say what changed and who it came from.
2. **"You are right, and we are going ahead anyway."** The problem is real and costs less than avoiding it. State the cost and who will bear it.
3. **"I don't think it will happen, for this reason."** Bring the fact, not the rank. If there is a cheap test, run it before closing.
4. **"This matters, and it does not belong to this decision."** Valid only with a destination: where it will be dealt with, by whom and when.

The second is the rarest and the most respectful. It treats the colleague as someone able to hear "yes, this is going to hurt".

Watch for a fifth outcome that looks like agreement. After three rounds, the person writes "do what you like". The RFC calls this capitulation and warns that the objection still stands, even if whoever raised it has grown tired [@resnick2014, p. 6]. Answer the content as if they were still in the conversation.

## Who sees the replies before the deadline
It remains to decide whether people read one another's replies. Both choices have a cost.

With **visible replies**, one good objection wakes another, and nobody repeats what has been said. In exchange, the first opinion weighs more. RFC 7282 notes that a poll taken when a majority already exists can discourage the minority from speaking [@resnick2014, p. 12].

With **replies held back until the deadline**, each person thinks alone, and the owner receives independent views. In exchange, repetition appears, and a plain question goes unanswered for three days.

For small groups with a boss in the middle, a combination works: replies held back until halfway, open in the second half. It is a suggestion of this lesson, with no study comparing it with the others. The effect of a boss who speaks first has its own sum in [aula:discordar].

## The door to a conversation needs criteria
Every decision in writing needs an exit to an encounter. In Brazil's Supreme Court it is called **destaque**, a request to single the case out: any justice can take it from the written setting to an in-person session. Agree yours beforehand, with three triggers.

- The **same objection** has come back after being answered. The text is not coping.
- Two people are answering **different questions**.
- The subject has stopped being the decision and become **someone**.

```svg alt="Flow: deadline has passed; if there is an unanswered objection, answer it and talk if needed; if not and it can be undone, decided; if it cannot, confirm one by one" legenda="Start at the top. Silence reaches the green box only after two questions. The other two exits need contact with people."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="90" y="12" width="220" height="36" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="35" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">the deadline has passed</text><path d="M200 48L200 70" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 77l-6 -11h12z" fill="#94a3b8"/><rect x="60" y="78" width="280" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="101" font-size="15" fill="#facc15" text-anchor="middle">an unanswered objection?</text><path d="M110 114L110 150" stroke="#94a3b8" stroke-width="2.5"/><path d="M110 157l-6 -11h12z" fill="#94a3b8"/><text x="122" y="138" font-size="15" fill="#b9c5d2" text-anchor="start">no</text><path d="M300 114L300 150" stroke="#94a3b8" stroke-width="2.5"/><path d="M300 157l-6 -11h12z" fill="#94a3b8"/><text x="312" y="138" font-size="15" fill="#b9c5d2" text-anchor="start">yes</text><rect x="14" y="158" width="186" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="107" y="181" font-size="15" fill="#facc15" text-anchor="middle">can it be undone?</text><rect x="216" y="158" width="170" height="36" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="301" y="181" font-size="15" fill="#c084fc" text-anchor="middle">answer it</text><path d="M60 194L60 232" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 239l-6 -11h12z" fill="#94a3b8"/><text x="70" y="218" font-size="15" fill="#b9c5d2" text-anchor="start">no</text><path d="M156 194L156 232" stroke="#94a3b8" stroke-width="2.5"/><path d="M156 239l-6 -11h12z" fill="#94a3b8"/><text x="166" y="218" font-size="15" fill="#b9c5d2" text-anchor="start">yes</text><path d="M301 194L301 232" stroke="#94a3b8" stroke-width="2.5"/><path d="M301 239l-6 -11h12z" fill="#94a3b8"/><rect x="12" y="240" width="96" height="52" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="60" y="262" font-size="15" fill="#e6edf3" text-anchor="middle">confirm</text><text x="60" y="281" font-size="15" fill="#e6edf3" text-anchor="middle">one by one</text><rect x="118" y="240" width="86" height="52" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="161" y="271" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">decided</text><rect x="216" y="240" width="170" height="52" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="301" y="262" font-size="15" fill="#e6edf3" text-anchor="middle">if that fails,</text><text x="301" y="281" font-size="15" fill="#e6edf3" text-anchor="middle">set up a talk</text></svg>
```

The conversation that follows is small: the owner, the objector and, if needed, whoever holds the missing fact. Everyone else receives the result in writing. The decision goes back into the text, with what changed and why.

## Closing is a job, and someone has to do it
A deadline that passes does not close anything by itself. Amy Zhang, in the doctoral thesis she defended at MIT, studied requests for comment on the English-language Wikipedia, one of the largest experiments in the world in deciding in writing. Of 7,087 discussions opened between 2011 and 2017 whose outcome could be reconstructed, 57.7% were closed by someone, with a summary. Another 9.5% ended informally. The remaining 32.9% were **abandoned**: thirty days without activity, and a robot removed the tag [@zhang2019, p. 102-104].

One conversation in three spent everybody's time and decided nothing. The interviews with ten people who close many discussions, and the reading of forty cases, point to familiar reasons: a badly framed question, bickering among a few participants, and nobody from outside willing to conclude [@zhang2019, p. 109-112]. Even among those that were formally closed, 37% of the total time was spent waiting for the conclusion, after the last comment [@zhang2019, p. 108].

On Wikipedia, the person who closes is a volunteer and turns up afterwards. In your team, that person can be named in the first line of the request. It is the cheapest difference there is between the two worlds.

::: exemplo The message that closes
"**Decided on day 3:** short code with the clinic's initials in front. **What changed:** the initials came in because of Dirce's objection, about repeated codes. **Left out:** the code with the date, because it does not fit on the label. **Did not comment:** Bento and Caia. **In force from** Monday. **We review it** on day 3 of next month, or sooner if a repeated code turns up."
:::

The line "did not comment" is uncomfortable, and it is the most honest one. It records a fact instead of an agreement nobody gave. If the code fails next month, nobody will be able to say that Bento approved it. The longer record, with context and consequences, belongs to [aula:adr].

# quebre
## One silence, two opposite votes, in the same week
Between 2016 and the middle of 2020, in the written setting of Brazil's Supreme Court, a justice who did not speak within the time limit had their vote counted as agreement with the rapporteur [@souza2022, p. 36, 46]. The rule is the same as in Dalva's request: announced beforehand, equal for all, with a deadline. See what it produced.

In June 2020, the same virtual session received a group of cases on one subject: whether lawyers employed by the State may receive success fees. One dealt with federal laws and had one rapporteur. The others dealt with state laws and had another. The two rapporteurs disagreed. The first voted that the payment was unconstitutional; the second, that it was constitutional, below a ceiling.

One justice did not record a vote in any of them. Under the rule, her silence followed the rapporteur of each case. So it counted **against** the payment in the federal case and **in favour** in the state ones: the same person, in the same session, on the same question, on both sides. The contradiction was corrected before the decision was published, and the silence was placed with the winning side [@pedrosa2022, p. 36-37].

The case is a clean counterexample. If silence were an opinion, it could not be two contrary opinions. **What the rule measured was not what the justice thought. It was what each rapporteur had written.** The silence copied the recommendation, as it always does.

And there was a precedent of the same kind inside the court itself. In the screening of appeals, created in 2007, silence counted as "yes, the subject has general repercussion". In 2009, an amendment ruled that, when the rapporteur considered that the question was not even constitutional, silence would count as "it does not" [@souza2022, p. 25, 27]. A change of rule reversed the meaning of what nobody was saying.

## When the institution believes its own presumption
Pedrosa wanted to know how many decisions of that period had been formed with presumed votes. She asked for the data under the freedom of information law. The court's answer was that there was no presumption at all: those who did not dissent were voting, expressly, with the rapporteur. She insisted, and the answer was repeated. The researcher concludes that the data may not even exist [@pedrosa2022, p. 52-53].

This is the deepest failure, and it does not depend on a court. The rule begins as a useful convention: "let us act **as if** it were a yes". With use, the "as if" vanishes from the record. Months later, the system reports that eleven people approved. What was a shortcut has become a fact, and nobody kept the information that would allow the confusion to be undone.

The Brazilian Bar Association asked for the change in May 2020. On 1 July, the court altered the rule: a justice who does not speak has their **non-participation** recorded in the minutes, and, if the quorum is not met, the decision continues in the next session to collect the missing votes [@pedrosa2022, p. 36-38]. The Superior Court of Justice removed the same presumption from its system in 2021 [@silva2024, p. 41].

::: limite What this case does not entitle anyone to say
A court decides other people's rights, and the Constitution requires a minimum number of votes in certain cases. A team choosing a label format does not need that rigour. The lesson that crosses both worlds is smaller: **record how many people were silent**. Nor does it follow that any decision came out wrong. The dissertation shows that the information does not exist, not that the result would have been different.
:::

## The silence rule teaches people to be silent
There is a third failure, a slower one. Beatriz Olivon, in reconstructing the history of the Virtual Plenary, notes that the justices' participation there was almost optional, since not speaking also counted towards the result. And she cites earlier research according to which abstentions in the written setting were higher than in person [@olivon2022, p. 51].

There is nothing legal about the mechanism. Reading takes time. If silence produces an acceptable result, and if other people will probably read, each person has a reasonable motive not to. When everyone thinks that way, the decision goes out with the group's name and the reading of a single person, the one who wrote it. The rule that was meant to save replies ends up saving reading.

The sign shows up in the list of requests: a run of approvals, with no comment at all, for weeks. It may be competence. It may be that nobody is reading. A cheap test separates the two: in an unimportant request, ask two named people to write **one** consequence that the text does not mention. If they cannot, the problem was not that request. Do not plant mistakes on purpose to catch people out. It works once, and it costs the trust on which the whole method depends.

## The emergency brake pulled after the end
The exit to a conversation can fail too. In March 2022, the Supreme Court was deciding in writing a pensions question that affected many insured people. All eleven votes were recorded, and the result was 6 to 5. With thirty minutes to go, a justice on the losing side asked for the case to be singled out. Under the rule of the time, the judgment would start again from zero in person, with the votes discarded. The rapporteur, who was in the majority, had already retired [@souza2022, p. 158].

Camila Souza calls the episode an improper use of the instrument, and the court itself changed the rule three months later: the votes of those who have retired are now kept [@souza2022, p. 158-159]. The justice acted within the rule that existed. The flaw was in the design. A door to conversation that anyone can open **after** the score is known, without a reason, becomes a second chance for whoever lost.

How often the door is used depends on how you count. In the 416 listings that Pedrosa followed over a half-year, there were 36 cases singled out and 113 requests for more time: 35.8% of interruptions [@pedrosa2022, p. 8]. Adriell Santos examined 247 cases, selected differently, and found 16 singled out, 6.5% [@santos2023, p. 45]. The bases are different, and the numbers cannot be compared. Both show that the door is real, not an ornament of the rules.

Three adjustments avoid the problem in your team. The door closes a little before the deadline. Whoever opens it says in one sentence what the conversation would resolve that the text does not. And what has already been written stands as the starting point.

## One objection at the UN, and what was done with it
On 27 March 2020, with meetings suspended by the pandemic, the United Nations General Assembly began to decide like this: the president circulates the text, countries have at least 72 hours, and whatever nobody contests is adopted [@onu74544]. The rule came with a step-by-step guide. The letter gives the exact closing hour. The necessary documents go with it. Anyone wishing to explain their position after the text is adopted has up to two weeks. And if someone objects, the president tells everyone that the silence has been broken and may return the text to its proposers, for a new round [@onupassos].

The procedure was tested on the most delicate subject: how to vote without meeting. On 19 June, a one-paragraph letter reported that the silence on that text had been broken [@onu19junho]. The letter does not say by whom, or why.

The case shows the strength and the limit. The strength: 193 countries with an equal right to stop everything, and a way of proceeding when nobody does. The limit: when a single objection is enough to block, the objector does not have to convince anyone. The maritime organisation, with the same kind of members, chose the opposite and required more than a third. The choice between the two designs is a choice about which mistake is feared more: running over someone, or standing still.

## "If we don't call, everything is fine"
Medicine knows silence that counts as "yes" very well. In many places, people who have a test are told they will be called only if there is a problem. Lawrence Casalino and colleagues reviewed the records of 5,434 patients, aged 50 to 69, in 23 primary care practices in the United States. There were 1,889 abnormal results. In 135 of them, 7.1%, there was no sign that the person had been told. Between practices, the rate ran from zero to 26.2% [@casalino2009].

In each of those 135 possible cases, silence said "all is well" to someone who needed to hear the opposite. The channel failed, and the rule turned the failure into good news. The study itself warns that some of the cases may be notices given and not written down.

The most instructive detail is in the middle of the results. Practices with straightforward processes for following up results failed less. And those with a **half** electronic record, part on paper and part on the computer, failed more than those with none. Two half-channels are worse than one whole one. Anyone who receives requests for decisions by email, by message, in document comments and in corridor chats lives with the same arrangement. Choose **one** place where requests with a silence rule may be made. Outside it, silence is worth nothing.

The comparison has a limit. Here the silent party is the institution that knows, and the interpreter is the person who does not. In Dalva's request it is the other way round. What they share is the structure: a delivery failure that nobody sees, because the rule has already given it a meaning.

## Plenty of conversation can also fail to decide
A recent study measures deferral in a technical project. Elijah Adejumo, Matteo Vaccargiu and Brittany Johnson analysed 1,469 proposals for changes to the Rust language, from 2014 to 2026, with 57,108 comments. Of these, 609 were accepted, 758 rejected and 102 postponed without a decision [@adejumo2026, p. 2].

The postponed ones drew as many people as the accepted ones: a median of 11, against 8 for the rejected. And they took far longer, a median of 135 days, against 55 and 50. What set them apart was the tone, closer to that of the rejected ones, and more signs of **confusion** in the comments [@adejumo2026, p. 4-5]. The team calls this governance debt: attention spent now, decision pushed to later.

It is a manuscript not yet peer reviewed, from December 2026. The emotions were measured by a program trained on general texts, which may misread technical language, and the authors themselves mention that risk. The design shows association. With those caveats, the practical reading is a good one: **high participation is not a sign that the request is going well**. The warning sign is a question that keeps coming back in different words. When it appears, stop gathering replies and reframe the question.

## So, are decisions in writing worse?
The honest answer is that it depends on what you compare, and the four sources we consulted point in different directions.

**Worse, or better.** The older reviews already disagreed. As Mesmer-Magnus and colleagues summarise them, the 2002 meta-analysis by Baltes and colleagues concluded that computer-mediated groups decided less effectively than face-to-face ones. McLeod's, from 1992, had reached the opposite, with better decisions and more equal participation [@mesmermagnus2011, p. 215]. We opened neither of them, and so we do not judge who is right.

**Different.** Jessica Mesmer-Magnus and colleagues gathered 94 studies with 5,596 groups. Working at a distance **increased** the exchange of information that only one person held and **reduced** the general openness of the conversation [@mesmermagnus2011, p. 214]. The first part is good news for anyone who decides: text gives time for the rare fact to appear. The second is a cost: the social glue thins out. Teams that mixed media, with shared time and separate time, exchanged more information than face-to-face ones ($\rho = 0.41$, from seven studies), while using only one of the two showed no clear difference [@mesmermagnus2011, p. 220].

**Irreplaceable in part.** Jasmina Chauvin, Prithwiraj Choudhury and Tommy Fang used daylight saving time as a natural experiment in a multinational. When colleagues lost one or two hours of shared working time, same-time communication fell by about 11%. Written communication did not rise to make up for it. Those doing non-routine work pushed the conversations outside working hours and paid with their own rest [@chauvin2024]. The figures come from the 2021 working paper, the version we read.

**With reservations, in Brazil.** Nelson Leitão Júnior built, at the Federal University of Pernambuco, a theory of communication in distributed software teams, from interviews and a mapping of the literature. His practical advice runs against current enthusiasm: do your best to talk at the same time, even across time zones, and avoid excessive asynchronous communication [@leitao2021, p. 150]. He himself records that these teams end up resorting to it [@leitao2021, p. 148]. It is a theory made from accounts, not a measure of results.

Together, they support a modest position. Text is good for **gathering facts** and for what already has a clear question. Conversation is better for **finding out what the question is** and for keeping people willing to listen to one another. A team that gives up the mixture, doing everything in text or everything in meetings, loses on one side or the other.

## Who loses when everything moves into writing
Text promises equality: people who get interrupted in meetings finally finish a sentence. That is true for many. For others, the change swaps one disadvantage for another.

- **People who write slowly**, because of schooling, language or disability, are at a disadvantage exactly when they disagree, which takes more text.
- **People whose day is broken up**, at a counter, on call, with children at home, have the same deadline and fewer hours inside it. Their $r$ is lower for reasons that have nothing to do with interest.
- **People in a fragile position** leave written evidence each time they disagree. In a meeting, doubt evaporates; in text, it has a name and a date.
- **People who are not on the list** do not appear even as silence.

For the first three there are remedies: replying by voice, by telephone, through a colleague or in private; a deadline that allows for the day off; and the owner saying, at the close, "I received a private objection about X", without the name. For the fourth, there is only the question asked before sending.

## A machine that reads the replies and says everyone agrees
Tools that summarise conversations already promise to say "the group's consensus is such and such". Two kinds of automation hide in that, and one of them has been tested.

Tengfei Shao replayed a hundred real conversations of human groups about a logic problem, replacing each person with a language model that started from the same initial answer. The groups of models reached full agreement far more often. Comparing only the groups in which every person had spoken, the humans agreed in 51% and the models in 85% and 96%, depending on the mode. And agreement was not a sign of being right [@shao2026, p. 5].

The study has a second result, which matters even more here. The **human** consensus rate ran from 24% to 57% depending on the rule used to count those who had not spoken [@shao2026, p. 2]. One in five participants never wrote. It is the Supreme Court's problem inside a laboratory: before measuring agreement, someone has to decide what silence is worth.

It is a single-author manuscript, with one main model and a task that has a right answer. It did not test conversation summarisers. What can be taken from it is a caution: ask the tool for the **list of unanswered objections**, with the original passage for each, and never "is there consensus?". The list can be checked in two minutes. The consensus cannot.

## When not to decide in writing
The first pass gave three cases: nobody knows what the problem is, there is conflict between people, the decision is urgent. The research and the cases add four.

- **The decision touches someone's job, health or dignity.** Speak to the person. The text comes afterwards, as a record.
- **A rule requires a meeting, a quorum or an express statement.** In Brazilian limited companies, for example, the partners' meeting is dispensed with only when **all** of them decide in writing [@codigocivil, art. 1,072, § 3]. A silence does not complete the "all". Consult whoever looks after the articles of association before using the method there.
- **Disagreeing is risky in that team.** The theorem showed that, in that case, silence is a sign of trouble. Make it safe to speak before adopting the rule; the way is in [aula:segpsico].
- **The decision has already been made.** Asking for opinions as a formality teaches everyone that replying is pointless, and the next silence will not mean anything.

# agora
## Exercises, from a request to a policy
::: exercicio 1. What is missing from this request?
"Hi all, I'm thinking of changing the community library's hours so that it opens at 10:00. What do you think? Best, Teodoro." Point out what is missing and rewrite it in up to six lines. Invent the facts you need and say that you invented them.
:::

::: solucao
The deadline, the silence rule, the reason, the owner and the list are missing. "All" is nobody. "I'm thinking of" leaves it unclear whether the decision has been made. One version, with invented facts: "To Lia, Jonas and Neide, who open the library. To decide by Friday at 18:00: shall we open at 10:00 instead of 9:00? I recommend 10:00, because two people a week came in the first hour over the last month. Against: those two may be the same people, and may not be able to come later. Write only if you see a problem, or ring me. With no objection, it starts on the 1st, and we review it in a month; I decide."

The argument against is the best piece. It turns the consultation into a task: finding out who those two people are.
:::

::: exercicio 2. The meaning of silence
Say what silence should count as in each case, "yes", "no" or "nothing", and why: (a) the team does not reply on whether Thursday's meeting can be cancelled; (b) a customer does not reply on whether she accepts advertising; (c) whoever looks after security does not reply on whether a system can be opened to the public; (d) a supplier does not reply on whether they accept the new, longer payment term.
:::

::: solucao
(a) **Yes.** It can be undone, and the cost of a mistake is low for those who were silent. (b) **Nothing.** In the European regulation, silence is not consent [@rgpd2016]; in Brazil, the General Data Protection Law defines consent as a free, informed and unambiguous statement [@lgpd, art. 5]. Without a reply, do not send it. (c) **No.** The people at risk are third parties who do not even know about the request. It is the silence of article 299: it protects whoever would lose. (d) **Nothing or no.** The contract in force still stands. If you have a long habit of adjusting terms by message, custom may weigh, and then the question is a legal one: consult a lawyer before relying on it.

The test common to all four: **who pays if the interpretation is wrong?** If it is the person who was silent, silence cannot count as yes.
:::

::: exercicio 3. The sum for three teams
In all of them, the initial doubt is 20%. Team A: reading 0.5; objectors speak 0.8; nobody announces agreement. Team B: reading 0.9; the rest the same. Team C: reading 0.9; objectors speak 0.3; those who agree say so 0.8. Work out $q$ and say what you would do in each.
:::

::: solucao
Team A: $q = 0.2 \times 0.6 / (0.2 \times 0.6 + 0.8 \times 1) = 0.12/0.92 \approx 13.0\%$. Team B: $q = 0.2 \times 0.28 / (0.056 + 0.8) \approx 6.5\%$. Team C: $q = 0.2 \times 0.73 / (0.146 + 0.8 \times 0.28) = 0.146/0.370 \approx 39.5\%$.

From A to B, a reminder cuts the doubt in half. In C, the doubt **doubled**: those who agree shout, those who disagree go quiet, and silence gives them away. There, a reminder does not solve it. You need to open a safe route, such as a private reply, and ask "what could go wrong?" instead of "all good?".
:::

::: exercicio 4. Prove the ceiling
Show that, even if everyone who reads and disagrees speaks up, the doubt after silence does not fall below $p(1-r)/(1-pr)$. What does that say about a second reminder?
:::

::: solucao
$q$ rises with $1 - rs$ and falls with $1 - ra$. The smallest possible value comes from $s = 1$ and $a = 0$. Substituting: $q = p(1-r)/(p(1-r) + 1 - p)$. The denominator is $p - pr + 1 - p = 1 - pr$. So $q_{\min} = p(1-r)/(1-pr)$, positive whenever $r < 1$ and $p > 0$.

For small $p$, $q_{\min} \approx p(1-r)$. The doubt that remains is proportional to the fraction who **did not read**. Raising reading from 80% to 90% halves what is left. Improving the candour of those who read helps only down to that floor. That is why a second reminder, aimed at those who have not opened it, is worth more than a paragraph asking for sincerity.
:::

::: exercicio 5. The rule that changes halfway
An owner opened a request with the rule "with no objection, plan A stands". On the last day she received two good objections. She replies: "understood; I have moved to plan B; if nobody objects by tomorrow, that's it". What is right and what is wrong here?
:::

::: solucao
Right: she listened and changed. Wrong: plan B is another decision, and the silence requested for it lasts one day. Whoever approved A in silence has not read B. According to the Supreme Court data, the replies that change the result arrive at the end of the time allowed, and here the end came before the person opened the message. The right thing is to open a new round, with its own deadline. It can be shorter if the list is small and if the objectors have already said that B solves it. The UN Assembly did this: revised text, new period of silence [@onupassos].
:::

::: exercicio 6. Read the number with suspicion
A fictional company announces: "since we swapped meetings for written requests, time to decision has fallen from 9 to 4 days, and 92% of decisions were approved without objection". List four explanations for these numbers other than "the method improved the decisions", and say what data you would ask for in each case.
:::

::: solucao
1. **The kind of decision changed.** The hard ones stayed in meetings, and only the small ones entered the count. Ask for the list of decisions by class, before and after. 2. **The clock changed.** Before, it was counted from the first conversation; now, from the sending of the text. Ask for the date on which the problem appeared. 3. **The 92% is low reading.** Ask how many people on the list replied at all and how many opened it. 4. **The cost was pushed to later.** Ask how many decisions were redone within three months.

A fifth, less visible: those who objected have left or given up. Ask for participation per person over time, taking care not to expose anyone. "Without objection" is a number that rises when all goes well and also when people stop caring. An indicator that improves in both cases does not serve alone.
:::

::: exercicio 7. Two objection rules
A group of $n$ people uses consent. Each one, independently, has a chance $b$ of blocking a **good** proposal by mistake. Work out the chance that the proposal passes with the rule "one objection blocks" and with the rule "it takes two". Use $n = 8$ and $b = 0.05$. What does the result say about the UN and the maritime organisation?
:::

::: solucao
With one objection, the proposal passes if nobody errs: $(1-b)^n = 0.95^8 \approx 66.3\%$. With two, it passes if at most one person errs: $0.95^8 + 8 \times 0.05 \times 0.95^7 \approx 94.3\%$.

With 193 countries and the same chance of error, the one-objection rule would let through fewer than one good proposal in ten thousand. The assembly works like that only because it negotiates **before** opening the silence, and because breaking it has a political cost. Large groups need a higher threshold or prior negotiation. The other side counts too: if the objection is true and only one person sees it, the two-objection rule ignores it. That is why this lesson's rule is neither. One objection creates a duty to **answer**, not to stop.
:::

## A qualifying case: the school and the families' silence
::: exercicio 8. The case
A fictional state school wants to replace the message notebook with an app. The head teacher, Graça, sent the request **through the app**, in Portuguese, on Friday night: "If nobody objects by Monday, we will use only the app from the 15th". There are 240 families. There came 31 messages of support and 4 objections. The other 205 did not reply.

Further facts, also invented. The supplier reports that 168 families opened the message. A teacher says there are about 30 Haitian and Venezuelan families. One of the objections says: "I don't want my daughter's data in this". Another says: "my mother is the one who picks up the boy and she doesn't use a mobile phone". The contract is free for six months and then charges per pupil. The education department wants an answer in ten days. Graça writes to the team: "98% approved or saw no problem".

Write what you would say to Graça in up to two pages: (1) what the numbers allow you to state; (2) what is wrong with the design; (3) what to do with the four objections; (4) what she can decide in ten days, with a price and a condition for review.
:::

::: solucao A defensible answer, with comments
**(1) Numbers.** Of 240 families, 35 spoke, 14.6%. Seventy-two did not open the message: their silence tells us nothing, and they are 30% of the total. Among the 168 who opened it, 133 were silent. That silence also says little: opening is not reading, and the channel keeps away those with the most reason to object, who are the ones who do not use the app. The "98%" adds up different groups and calls all of it approval. A true sentence: "31 support, 4 object, 133 opened it and did not reply, 72 did not see it".

**(2) Design.** The request was made through the very medium in dispute. It is like asking by telephone who has no telephone. The deadline covered a weekend. It was only in Portuguese. Silence weighed against the weaker side. And the rule covers one decision that mixes three: using the app, **ending the notebook** and handing children's data to a company.

**(3) Objections.** The one about data is not answered with a majority. Children's data has its own protection in law [@lgpd, art. 14], and the silence of other families authorises nothing on behalf of that one. Graça needs the legal department or the council's data protection officer before any use. The grandmother's shows a flaw that is not hers alone: the person who collects the child is not always the one with the account. The other two are not described in the case; they have to be read, not added up.

**(4) In ten days.** Separate. Decide now, with a way back: try the app for six weeks in two classes, **keeping the notebook** in all of them. Do not decide by silence: the end of the notebook, the data and the paid contract. Ask again by a note in the notebook, at the gate and with an interpreter, with the right question: "what would make you miss a message?". **Price:** two channels for six weeks and double work for the school office. **Review:** before the free period ends, with the number of messages missed in each channel.

**Another answer also holds up:** refusing the pilot until there is an opinion on the data, because two classes are children too. It is slower and more protective. It is preferable if the supplier cannot say what it stores and for how long.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Numbers | Accepts the 98% | Separates those who opened it from those who did not | Shows that the channel chooses who is able to object |
| Silence | "Silence means consent" | Asks for a longer deadline | Says what silence can and cannot decide in this case |
| Objections | Counts four against 31 | Answers the two described | Treats the grandmother's as a design flaw and the data one as a legal limit |
| Decision | Repeats the whole consultation | Separates the decisions | Gives a step that can be undone, a price, a review and an alternative |

## The clinics' silence policy, filled in
Dalva brought the chain one page, which went through in writing, with a five-day deadline and confirmation from each clinic. It is fictional and may be copied.

- **Where.** Requests with a silence rule only on the "Decisions" board. In a message or a chat, silence is worth nothing.
- **Who opens.** Anyone. Whoever opens is the owner, unless they write another name.
- **Minimum time.** Two of the readers' working days. Nothing closes on the eve of a holiday.
- **Absence.** Each person names who answers for them during leave. With no stand-in, a decision that can be undone goes ahead, and one that cannot waits.
- **Silence never decides:** contracts, hiring or dismissal, customer data, medicines, spending above £500.
- **Objection.** Says what may go wrong and for whom. It can be spoken, written or sent in private. It gets an answer before the close.
- **Conversation.** If the same objection comes back twice, the owner sets fifteen minutes with whoever raised it.
- **Closing.** On the day of the deadline, with what changed, because of whom, and who did not comment.
- **Review of this page.** In three months, with two questions: how many decisions did we redo? who never commented, and why?

The last question is for the owner of the policy, not for embarrassing those who were silent. If a whole clinic never comments, the likeliest flaw is the time of day at which requests go out.

## A research project that fits into a semester
**Question.** In written decisions with a silence rule, what fraction of silences hides an objection, and what makes that fraction change?

**Method.** A field study in teams that already use written requests. In each decision, draw a sample of the people who were silent and contact them within two days of the close, with three fixed questions: did you see it? did you think about it? did you have anything to say? In half of the requests, chosen at random, include the line "the best argument against"; in the other half, leave it out.

**Data.** At least 60 requests in 6 teams, with the size of the list, the deadline in working days, the day of the week and the cost of undoing, estimated by the owner beforehand. Register the analysis plan before starting.

**Analysis.** The proportion of each of the four silences, with an interval, allowing for the fact that replies from the same team resemble one another. Compare the requests with and without the argument against.

**Threats to validity.** The question asked afterwards may create the objection it claims to measure. Teams that agree to take part tend to be the ones that already work well. And people may not admit that they did not read. A partial remedy is to cross-check with the reading log, when one exists and the team agrees.

**Ethics.** Nobody may be exposed for having been silent. The answers go to the researcher, not to the boss. What goes back to the team is aggregated.

# lembrar
## What is firm, what is reasonable and what nobody has measured
**Firm.** By logic, silence reassures only when objecting is more common than agreeing out loud. By history, giving effect to silence frees groups that do not reply: the amendments to the maritime treaty are the clearest example. By evidence, people who read silence tend to hear their own opinion, and people who receive a request overestimate the hurry.

**Reasonable.** Text helps bring out the fact that only one person knows, and mixing text with conversation yields more than using one alone. The studies exist, vary a great deal and in general do not deal with deadlines of several days.

**With no measurement that we found.** How many silences at work hide an objection. Whether three days are better than five. Whether the silence rule changes the quality of decisions, and not only their speed.

## The underlying debate: permission to act, or agreement?
There are two ways to defend the silence rule, and they lead to different practices.

The first says that silence **is** a weak form of agreement. It is the position the Supreme Court took in replying to the researcher: whoever does not dissent agrees. It allows the record to say "approved by all".

The second says that silence is no agreement at all. It is the agreed condition under which the owner may **act alone**. What authorises the decision is the owner's role, together with the real chance other people had to stop her. It is the reading that best fits a consultation, and the one this lesson defends.

The difference shows on the day something goes wrong. In the first reading, the blame spreads: everyone approved. In the second, the owner decided, and the question is whether she listened well. The second is less comfortable for whoever decides and fairer to whoever was on leave.

## Three open questions
::: aberto Does the way of counting silence change the result?
**Why it is open:** Shao's study shows that the human agreement rate runs from 24% to 57% depending on the counting rule [@shao2026, p. 2], and Pedrosa could not obtain the presumed votes from before 2020 [@pedrosa2022, p. 52-53].
**Method:** compare the same court or board before and after it stops counting silence, with cases of one type.
**Data:** participation, time to the vote, dissent and later reversals.
**Threat:** in 2020 the types of case, the deadline and the transparency changed too; a body that had changed only the rule would be better.
**What would change the conclusion:** if participation does not rise when silence stops counting, people were not hiding behind the rule.
:::

::: aberto Can you tell early on that a discussion will not decide?
**Why it is open:** Zhang and colleagues predicted abandonment on Wikipedia with about 75% accuracy, and nearly the same with a week's data [@im2018]; Adejumo and colleagues saw signs at thirty days [@adejumo2026, p. 1]. Predicting is not preventing.
**Method:** an experiment in which half of the discussions with a warning sign receive someone to reframe the question.
**Data:** fraction decided, time, and the satisfaction of those who lost.
**Threat:** a facilitator may help any discussion, with or without a sign; a group without a warning that also receives one is needed.
**What would change the conclusion:** if the help pays off equally in all of them, the warning is unnecessary.
:::

::: aberto Who stops speaking when conversation becomes text?
**Why it is open:** the meta-analysis by Mesmer-Magnus and colleagues measures the information exchanged by the group, not who brought it [@mesmermagnus2011].
**Method:** follow the same people in decisions by text and in meetings, drawing the format at random.
**Data:** participation by schooling, language, position and working hours, with consent and without identifying anyone.
**Threat:** position and language go together in many companies, which makes the effects hard to separate.
**What would change the conclusion:** if text redistributes speech without reducing inequality, the promise that it is fairer falls.
:::

## What would make this lesson change its advice
If a field study shows that silences at work almost never hide an objection, even in expensive decisions, ringing each person will be a waste. If it shows that they hide far more than our invented 10%, the silence rule should go even from decisions that can be undone. And if automatic summaries come to find unanswered objections better than an attentive person, the owner's work moves: less reading, more conversation.

## For Monday
1. Choose a stalled decision, small and possible to undo. Write the request with the eight lines of the model.
2. Count the deadline in the working days of whoever will read it, and send a reminder halfway, only to those who have not replied.
3. Include the best argument against your recommendation.
4. At the end, publish one sentence with who objected, what changed and **who did not comment**.
5. With the team, write the list of what silence never decides. Once, in five lines, where everyone can see it.

If there is time for only one, do the fourth. It takes ten seconds and keeps an absence from becoming an approval on the record.
