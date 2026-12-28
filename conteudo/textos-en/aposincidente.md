# ideia
## An account is a choice, and not a copy of what happened
Rute's library had an incident. It also had a meeting, with the screen open and a confession about January. And it will have a text, which Osvaldo signs and takes to the board. Those are three different things, and the third is the only one most people will ever see.

Between the meeting and the text, somebody decided where the story starts, which facts go in, which verb describes what happened to the setting and which sentence comes first. None of those decisions is in the system's logs. They change what the reader concludes, and this lesson shows by how much.

::: definicao Incident account, in this lesson
A text for people who were not there, written after the service came back, which states four things: what people lived through, for how long, which conditions allowed it, and what will change, with an owner and a date. It carries three obligations: to be **exact** in what it states, **useful** to whoever reads it and **fair** to whoever appears in it.
:::

The definition is the lesson's own. The three obligations often collide, and much of what follows is about that. The most exact text may expose someone. The most protective may hide the organisation behind a sentence with no subject. The most useful one for the person repairing the system is often unreadable for the person who could not book a book.

Leading the investigation is the subject of [aula:posmortem]. Deciding what to record as a problem, of [aula:itil]. The strength of each corrective action and the habit of closing the loop, of [aula:retro]. Here the question is another: **once we have understood, how do we tell it?**

## Three document templates, three ideas of what it is for
Paul Reed, in a master's dissertation at Lund University, asked 307 people in the software industry how they recorded their incidents, and collected the templates they used. He found three types [@reed2018, p. 30, 54-57].

The **record keeper** stores: summary, timeline, actions. It proves that the analysis took place. Reed notes that for some organisations the record is very small, and showing that an analysis happened is not the same as showing that somebody learned. The **facilitator** asks questions: the document itself helps the group to think. The **signpost** points: a short summary, with a chart that catches the eye, and links to the rest.

The commonest items in these documents were the list of repairs, mentioned by 90.5%, and the timeline, by 85.3%. The description of the impact on customers came well behind: 60.8% in the body of the dissertation [@reed2018, p. 31] and 68.1% in the table in its appendix. The work itself does not explain the difference. On either count, about a third of people or more did not mention what the public felt among the things they usually record. The answers came mostly through social networks and professional communities, and do not represent the whole industry.

The template shapes the result. Someone filling in a record looks for dates. Someone answering a facilitator looks for explanations. If your form has a field called "cause", in the singular, somebody will find one.

## "The cause" is a question about us more than about the system
There is an old test for whether something was a cause: take it away and see whether the result disappears. Philosophy and law call it the **counterfactual** test. "But for X, would it have happened?" Apply it to the library's 55 minutes.

- If Beto had not deleted the setting, there would have been no outage. It passes.
- If the screen had asked for confirmation, there would probably have been no outage. It passes.
- If there had been an alert, it would not have been 55 minutes. It passes.
- If the way back had been automatic, it would not have been 55 minutes. It passes.

::: teorema The counterfactual test does not choose between necessary conditions
Suppose a result $R$ occurs only when all the conditions $C_1, \dots, C_n$ are present. Then each of them, on its own, passes the counterfactual test, and the test does not tell any one from the others.
:::

::: demonstracao
The result is equivalent to $R = C_1 \wedge C_2 \wedge \dots \wedge C_n$, where $\wedge$ means "and". Take away $C_i$ and keep the rest. The conjunction becomes false, and $R$ does not occur. So $C_i$ passes. The argument used nothing special about $i$: it holds for all of them.
:::

The theorem is almost trivial, and its consequence is uncomfortable. When an account says "the cause was an employee's mistake", the sentence may be true, and it is a choice among several truths. What decided the choice was not logic.

Christopher Hitchcock and Joshua Knobe explain what did. In an experiment they discuss, a department keeps pens on a desk. Assistants may take them; professors may not. One day a professor and an assistant each take one, none is left, and there is no pen to write down an important message. Both removals were equally necessary. People agreed that the professor caused the problem (mean 5.2) and disagreed that the assistant had (2.8) [@hitchcock2009, p. 12-13 of the manuscript]. The authors' reading: we call a cause the factor that **broke a norm**, because that is where it seems most suitable to intervene.

The habit is useful in daily life and treacherous in an account. If the norm in everyone's head is "staff must pay attention", Beto will be the cause. If the norm is "a screen that deletes must ask first", the screen will be. The fact is the same. **Changing the question from "who?" to "what allowed it?" means changing the norm with which we read the case, and it is honest to say that we have done so.**

```svg alt="Four necessary boxes, someone deletes, the screen does not ask, no alert and manual way back, linked to 55 minutes down. A yellow dashed frame on the first marks the norm of the careful person; a green one on the second, that of the safe screen" legenda="The four arrows have the same logical force. The dashed frame is the lens, and the lens is the reader's norm. Changing the lens changes what is called a cause, without changing any fact."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><rect x="14" y="52" width="150" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">someone deletes</text><rect x="14" y="112" width="150" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="137" font-size="15" text-anchor="middle" fill="#e6edf3">screen never asks</text><rect x="14" y="172" width="150" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="197" font-size="15" text-anchor="middle" fill="#e6edf3">no alert</text><rect x="14" y="232" width="150" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="257" font-size="15" text-anchor="middle" fill="#e6edf3">restored by hand</text><rect x="290" y="132" width="98" height="60" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="339" y="158" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">55 min</text><text x="339" y="178" font-size="15" text-anchor="middle" fill="#b9c5d2">down</text><path d="M164 72L284 146M164 132L284 158M164 192L284 168M164 252L284 180" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M290 150l-13 -2l6 -10zM290 159l-12 4l1 -11zM290 167l-12 6l-1 -11zM290 176l-6 11l-7 -10z" fill="#94a3b8"/><rect x="6" y="44" width="166" height="56" rx="14" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><path d="M14 294H44" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="52" y="299" font-size="15" fill="#facc15">norm: careful person</text><rect x="6" y="104" width="166" height="56" rx="14" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="3 5"/><path d="M220 294H250" stroke="#34d399" stroke-width="3" stroke-dasharray="3 5"/><text x="258" y="299" font-size="15" fill="#34d399">norm: safe screen</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M164 72L284 146"/></circle><text x="14" y="26" font-size="15" fill="#a9b7c6">all necessary, none enough alone</text></svg>
```

## Blaming someone is also a strategy
Hitchcock and Knobe explain why a sincere reader picks one cause. Political science explains why an interested author picks another. Kent Weaver argued in 1986 that people in government are moved more by the wish to **avoid blame** than by the wish to claim credit, because voters feel losses more keenly than gains. From this come strategies he catalogues: keeping the matter off the agenda, passing the problem along, finding a scapegoat [@weaver1986, abstract].

Weaver was talking about politicians. Change the word and read the library's draft. "Beto will be more careful" is the scapegoat. "The supplier has been notified" passes it along. "An isolated failure, now resolved" takes it off the agenda. All three sentences do the same job: they leave the decision of 2024 out of the text.

This changes what can be expected of good intentions. Rute does not have to suppose that Osvaldo is a coward. He has a board, a term of office and some fear, like almost everyone who signs. **The defence against running from blame is a format that puts the awkward question to everyone, always, before there is a case.** A compulsory field reading "which decision of ours, taken before the day, played a part?" embarrasses less than Rute asking it of Osvaldo alone.

## Seventy-one reports and a culprit who is nearly always the same
Brazil has a study that shows this choice being made in series. Rodolfo Vilela, Aparecida Iguti and Ildeberto Almeida read 71 official reports on serious and fatal accidents at work, produced between 1998 and 2000 by the forensic police in the region of Piracicaba, in the interior of São Paulo state. In 80.3% of them, the cause established was an "unsafe act", by the worker or by those giving instructions. Lack of safety on the site explained 15.5% [@vilela2004, p. 575].

The strongest detail is in the wording of the reports. One of them lists the missing side guard, the narrow plank, the unstable support and the uneven ground beneath a scaffold. In the next line, it concludes that the accident happened through an unsafe act by the victim, with negligence and recklessness, made worse by the lack of safety criteria [@vilela2004, p. 576-577]. The conditions were written down. The conclusion walked past them.

The authors call this a person-centred model: the accident as a plain event, with a single cause, to be solved by attention. And they point out whom it serves, because reports like these feed court cases in which the employer is the one defending itself [@vilela2004, p. 577]. These are reports from one region, more than twenty years old. The mechanism they expose is current anywhere that the person writing the account depends on the person who ought to change something.

Nobody was hurt at the library. The shape of the mistake is the same: see the screen, the alert and the manual, write down all three, and end the sentence with Beto's name.

## The neighbours
| Text | Question it answers | For whom | Where it is in the course |
|---|---|---|---|
| Incident account | What happened and what changes? | People who were not there | This lesson |
| First-hour message | What do I know now, and when am I back? | People who are waiting | [aula:primeirahora] |
| Internal analysis | What allowed it? | People who will repair it | [aula:posmortem] |
| Problem record | Is the cause gone? | People who run the service | [aula:itil] |
| Legal notice | What does the law require us to say? | Authority and people affected | [aula:lgpdregistro] |
| Post-mortem on a wrong number | Who used the wrong figure? | People who decided with it | [aula:posmortemdado] |

# imagine
## The lamp explains a lot, and nobody at the theatre asked for the report
**Where it is right.** The manager who asks why the step was dark finds something that can change. The one who calls for attention finds nothing. The light the next day is visible: anyone can check whether the action was done. A good account leaves the reader with that power.

**Where it misleads.** A dark step is a single condition, and the lamp settles it. At the library there are four conditions, and the counterfactual test approves them all. Nor does the theatre have to explain to anyone why it chose the lamp and not a handrail.

**What it hides.** The story does not say what the manager told the person who fell. Changing the lamp in silence improves the stairs and leaves someone with a swollen ankle, thinking it was their own fault. Repairing is half of it. The other half is telling the person who was hurt what was wrong and what has changed.

# preveja
## The size of the harm changes the verdict on the person
Predict: if the same setting had been deleted at three in the morning, with no reader affected, would Osvaldo have asked "who did this?". Probably not. Beto's action would have been identical.

William Lea and colleagues tested this with imaginary hospital incidents. The 212 people in the study read three cases, each with the investigation's findings ready. The case did not change. What changed was what happened to the patient: nothing, serious harm or death. The worse the ending, the greater the responsibility assigned to the staff, on a scale from 1 to 5: 2.99, 3.16 and 3.25 [@lea2025].

The difference looks small until it reaches the recommendations. The share who chose at least one **punitive** measure was this:

| Who judged | Patient unharmed | Serious harm | Death |
|---|---|---|---|
| Public (100 people) | 25.0% | 27.0% | 34.0% |
| Healthcare staff (71) | 12.7% | 12.7% | 25.4% |
| Safety experts (41) | 14.6% | 12.2% | 24.4% |

Read the last row. Training helps and does not immunise. The groups are small, recruited on a social network, and the scenario was on paper. The direction, though, repeats an old result. Jonathan Baron and John Hershey showed in 1988 that people judge a decision more harshly when it ends badly, even while saying that the outcome should not count [@baron1988]. The original experiment had 20 people. A preregistered replication, with 692, found the effect, and a much larger one: from 0.77 to 1.1 standard deviations [@aiyer2023].

For the writer, the consequence concerns order. If the account opens with the harm and goes straight on to what the person did, the reader judges the person by the harm. The lesson recommends opening with the impact, because that is what the public lived through. **Then, between the impact and the human action, put the conditions.**

## The verb hands out blame, in English. In Portuguese, nobody knows
Compare: "Beto deleted the setting" and "the setting was deleted". Caitlin Fausey and Lera Boroditsky gave people descriptions of accidents with that kind of difference. The version with an agent brought more blame and larger fines, even when participants watched a video of what had happened [@fausey2010]. We read the abstract.

The finding is often repeated in training courses as a universal law. Mirjana Tonković, Denis Vlašiček and Francesca Dumančić went to check. With speakers of English, the result was repeated. With Croatian students, in Croatian, the results were mixed: a smaller effect on blame, none on the size of the fine [@tonkovic2022]. Again, the abstract is what we know.

Portuguese, the language this course was first written in, has resources English lacks: forms close to "it deleted itself" and "they deleted it", with no "they" in sight. We did not find, in this search, the same experiment in Portuguese. Treat the rule about the verb as a good hypothesis for other languages, and not as a fact measured in all of them. The strongest reason for leaving Beto out of the sentence does not depend on it. His name **does not help the reader to do anything**.

## The form of the account changes what the reader wants done
Derek Heraghty, Sidney Dekker and Andrew Rae went beyond the verb. They took a real accident on a building site and wrote three accounts. The first was the company's original, linear, focused on the error. The second examined the system: tools, surroundings, the morning meeting. The third carried the testimony of each person involved, even where they contradicted one another. Ninety-three professionals from construction companies read one of the three, allocated at random, and proposed about three actions each [@heraghty2018, p. 3-4].

| Account read | Actions aimed at people or blame |
|---|---|
| Linear, traditional | 27.6% |
| Of the system | 8.0% |
| Several voices | 5.2% |

Four answers asked for punishment. All four came from people who had read the traditional account [@heraghty2018, p. 5-6].

::: limite What this experiment does not separate
The three accounts differed in style **and** in information, as the authors acknowledge. Someone who did not read about the morning meeting could not propose changing it. And the statistical test treats each person's three answers as independent, which they are not; that remark is the lesson's. The result supports "the account changes the recommendation". It does not support "tone, on its own, changes the recommendation".
:::

The first caveat is, at bottom, the best news. **The traditional account does not lie. It leaves out, without saying so, whatever would lead the reader to think of something else.**

# rodar
## The same day, told three times
Go back to the library. The three paragraphs below use the same logs, and none contains a lie. Read each and write down the first action that comes to mind.

**Version A.** "On Thursday, an employee deleted the booking system's setting by mistake, and the system was down for 55 minutes. The employee has been given guidance. We stress the importance of attention to procedures."

**Version B.** "On Thursday, owing to an isolated configuration failure, the booking system experienced temporary unavailability. Service has been restored. Corrective measures are being implemented."

**Version C.** "On Thursday, readers went 55 minutes without being able to book. For 38 of them, we did not know: it was a reader who told us, at the desk. Our screen allows the setting to be deleted with no confirmation, and nobody was alerted when bookings stopped. The alert goes live by 15 March; the confirmation, by 20 March. On the 21st, we will say here whether both are working."

Version A makes you think of training. Version B makes you think of nothing, and was written for that. Version C makes you ask why there was no alert yet, which is the right question and the most uncomfortable one for whoever signs.

Notice what changed subject. In A, the employee acts. In B, nobody. In C, **we** act. The move from A to B protects Beto and protects the library as well. The move from B to C protects Beto and exposes the library. Taking the person out of the sentence is half the work. **The other half is putting the organisation in their place.**

```svg alt="Three sentences with the subject highlighted. In version A an employee acts; in B, nobody; in C, we, the library. Beside each, who is left exposed" legenda="Read the middle column, who acts. From A to B the person vanishes. From B to C the organisation appears. Only in C can someone be held to the change."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="34" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">version</text><text x="146" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">who acts</text><text x="322" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">who is exposed</text><text x="34" y="78" font-size="20" font-weight="700" text-anchor="middle" fill="#e6edf3">A</text><rect x="70" y="48" width="152" height="48" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="146" y="77" font-size="16" text-anchor="middle" fill="#e6edf3">an employee</text><text x="322" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">the person</text><text x="34" y="144" font-size="20" font-weight="700" text-anchor="middle" fill="#e6edf3">B</text><rect x="70" y="114" width="152" height="48" rx="10" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="6 5"/><text x="146" y="143" font-size="16" text-anchor="middle" fill="#a9b7c6">nobody</text><text x="322" y="143" font-size="15" text-anchor="middle" fill="#e6edf3">nobody</text><text x="34" y="210" font-size="20" font-weight="700" text-anchor="middle" fill="#e6edf3">C</text><rect x="70" y="180" width="152" height="48" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="146" y="209" font-size="16" text-anchor="middle" fill="#e6edf3">we</text><text x="322" y="209" font-size="15" text-anchor="middle" fill="#e6edf3">the organisation</text><path d="M226 72H246M226 138H246M226 204H246" stroke="#94a3b8" stroke-width="2.5"/><path d="M254 72l-10 -5v10zM254 138l-10 -5v10zM254 204l-10 -5v10z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M146 98V112M146 164V178"/></circle></svg>
```

| What the reader can do | A | B | C |
|---|---|---|---|
| Know how long it lasted | Yes | No | Yes |
| Know that it took long to notice | No | No | Yes |
| Check later whether it changed | No | No | Yes |
| Identify who deleted it | Almost | No | No |

## The promised savings do not add up
The exercise in the first pass compared actions by minutes saved: the alert took off 33, the button took off 7. There the sums added, because each action touched a different stretch of the same incident. Accounts often promise more: fewer incidents **and** shorter ones. Then addition misleads.

Suppose, with invented numbers, that the setting is deleted 4 times a year and that each time costs 55 minutes. That is 220 minutes a year. The confirmation on the screen would cut the occurrences to 1 a year. The alert would cut the duration to 22 minutes.

| Action | Times a year | Minutes each | Total | Saving |
|---|---|---|---|---|
| None | 4 | 55 | 220 | |
| Confirmation only | 1 | 55 | 55 | 165 |
| Alert only | 4 | 22 | 88 | 132 |
| Both | 1 | 22 | 22 | 198 |

A report that presents the two actions, each with its own saving, promises 165 plus 132: **297 minutes saved in a year that lost 220**. Nobody lied in any row.

::: teorema Two improvements that multiply save less than their sum
Let the loss be $L = p \times d$, with frequency $p$ and duration $d$. One action multiplies $p$ by $a$ and another multiplies $d$ by $b$, with $0 \le a < 1$ and $0 \le b < 1$. The sum of the separate savings exceeds the joint saving by exactly $L(1-a)(1-b)$.
:::

::: demonstracao
The separate savings are $L(1-a)$ and $L(1-b)$. The joint one is $L(1 - ab)$. The difference is
$$ L\left[(1-a) + (1-b) - (1-ab)\right] = L\left[1 - a - b + ab\right] = L(1-a)(1-b) $$
Since $a < 1$ and $b < 1$, the value is positive.
:::

In the example, $a = 0.25$ and $b = 0.4$, and the excess is $220 \times 0.75 \times 0.6 = 99$. Indeed, $297 - 198 = 99$. Whoever reads the report on the board will add. Write the row "both together" before somebody does it wrongly. It also shows the second action by what it adds: after the confirmation, the alert saves 33 minutes a year, and not 132. It may still be worth it, above all because it guards against failures the screen does not prevent. That is another argument, and deserves other words.

```svg alt="Four bars: no action, 220 minutes; confirmation, 55; alert, 88; both, 22. Below, a band of 297 of promised saving runs past the band of 220 lost" legenda="Compare the two lower bands. The added saving runs past what there was to lose. It is the sign that two actions counted the same minutes."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="38" font-size="15" fill="#e6edf3">none</text><rect x="116" y="20" width="198" height="26" rx="4" fill="#fb8b8b"/><text x="322" y="39" font-size="15" fill="#e6edf3">220</text><text x="14" y="74" font-size="15" fill="#e6edf3">confirmation</text><rect x="116" y="56" width="50" height="26" rx="4" fill="#6aaeff"/><text x="174" y="75" font-size="15" fill="#e6edf3">55</text><text x="14" y="110" font-size="15" fill="#e6edf3">alert</text><rect x="116" y="92" width="79" height="26" rx="4" fill="#6aaeff"/><text x="203" y="111" font-size="15" fill="#e6edf3">88</text><text x="14" y="146" font-size="15" fill="#e6edf3">both</text><rect x="116" y="128" width="20" height="26" rx="4" fill="#34d399"/><text x="144" y="147" font-size="15" fill="#e6edf3">22 minutes a year</text><path d="M14 172H386" stroke="#475569" stroke-width="2"/><text x="14" y="198" font-size="15" fill="#a9b7c6">lost in the year: 220</text><rect x="14" y="206" width="242" height="18" rx="4" fill="#fb8b8b"/><text x="14" y="248" font-size="15" fill="#facc15">promised by adding: 297</text><rect x="14" y="256" width="182" height="18" rx="4" fill="#facc15"/><rect x="196" y="256" width="145" height="18" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="105" y="270" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">165</text><text x="268" y="270" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">132</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M14 265H341"/></circle></svg>
```

## Why would anyone tell what nobody has found out?
Publishing a frank account looks like acting against one's own interest. Economics has an argument the other way, and it is an elegant one. Paul Milgrom set it out in 1981 for sellers who know the quality of what they sell [@milgrom1981]. Let us bring it here.

Picture several organisations that have had incidents. Each knows how long it took to notice its own. The figure can be proved, and publishing it costs nothing. The public knows that the figure exists and, faced with silence, assumes the average of those who kept quiet.

::: teorema Silence comes undone from the top down
Under those conditions, in equilibrium, only those with the worst possible figure stay quiet.
:::

::: demonstracao
Suppose a group with different figures stays quiet. The public assigns the group's average to all of them. Whoever has the best figure in the group is above the average and would gain by speaking. So this is not an equilibrium: the quiet ones all have the same figure. Suppose that figure is not the worst possible. Then whoever has the worst, and is speaking, would prefer to keep quiet and be mistaken for them. That is not an equilibrium either. The worst is what remains.
:::

The conclusion is that silence **already is** a confession, provided the reader thinks it through. Why, then, is there so much silence? Three assumptions may fail, and each has a study beside it.

**The public does not know whether you know.** If there is a chance that the organisation lacks the figure, silence may come from ignorance, and bad news hides there. The case is a classic of the theory and comes from an article by Ronald Dye, of 1985; Jeremy Bertomeu and colleagues take it up like this: there is no way to prove that one does not have a piece of information [@bertomeu2026, p. 25]. It is the library's position before the reader came to the desk. An organisation with no alert can say sincerely that it does not know how long it lasted.

The program shows the size of that hiding place. Five organisations took 5, 15, 30, 60 and 120 minutes to notice their failures. Others do not have the figure, and the reader assumes for them the average of the five, 46 minutes. In each round, whoever is better than the reader's assumption speaks. The numbers are invented.

```python rodar
def who_stays_quiet(minutes, no_data):
    typical = sum(minutes) / len(minutes)
    quiet = sorted(minutes)
    while True:
        total = sum(quiet) + no_data * typical
        guess = total / (len(quiet) + no_data)
        stay = [m for m in quiet if m >= guess]
        if stay == quiet:
            return quiet, round(guess, 1)
        quiet = stay


delay = [5, 15, 30, 60, 120]
for no_data in (0, 5, 20):
    quiet, guess = who_stays_quiet(delay, no_data)
    print(f"{no_data:>2} without data: {quiet} stay quiet, readers assume {guess}")
```

When all of them have the figure, only the one with 120 minutes stays quiet, as the theorem says. With five organisations lacking data in the mix, the one with 60 stays quiet too: silence makes it look like a 58.6-minute house, a little better than it is. With twenty, the one with 120 passes for 50. **Every organisation that does not measure protects those that measured and did not like the answer.** It is an argument for requiring the measurement before requiring the publication.

**The public is not suspicious enough.** Ginger Jin, Michael Luca and Daniel Martin put the game in a laboratory. Those with good news told it; those with bad news kept quiet, and those who met the silence were **less** suspicious than they should have been, unless they were told the result again and again [@jin2021, abstract]. Volker Benndorf found something similar in another laboratory: many people disclosed, fewer than the theory predicted, and those who disclosed could even receive less competitive offers than those who hid [@benndorf2018, abstract, p. 16]. Keeping quiet works, for a while, with a new audience.

**Speaking has a cost.** Lawsuit, fine, headline. The theory assumed a cost of zero.

There is also a figure in favour of owning up. Fiona Lee, Christopher Peterson and Larissa Tiedens analysed the explanations that 14 companies gave in their annual reports over 21 years. Those that put a bad year down to internal, controllable causes, that is, to themselves, had higher share prices a year later [@lee2004, abstract]. The authors' interpretation is that owning up makes the organisation seem in control. It is a correlation in a few companies: perhaps the better run are also the franker.

The practical reading is this lesson's. Candour does not stand on being always profitable. It becomes less hard to defend when the public returns, compares and learns, like a library board that hears the same director every year.

## What public accounts leave out
There is a measure, almost accidental, of what organisations tell. Jonathan Sillito and Esdras Kutomi wanted to study incident response in accounts published by companies. They looked briefly at 584. Most had the cause and the repair. Most did **not** have how the problem was noticed or how it was investigated, and so were no use to the study. Their explanation is dry: the aim of the account is often to reassure users that it is over and will not come back [@sillito2020, p. 2-3].

Look again at the 38 minutes. The stretch that dominated the library's incident is exactly the one that public accounts tend to omit.

Haryadi Gunawi and colleagues did another mass reading: 597 outages of 32 internet services, between 2009 and 2015, as told by news reports and public accounts. The duration appeared in 69% of them. The cause was unknown in 355, or 59% [@gunawi2016, p. 2, 6]. They also warn that more popular and more transparent services appear with **more** outages, because they tell more, and that comparing companies by those numbers would be unfair [@gunawi2016, p. 3-4].

That last sentence has a consequence for anyone who decides. If the board rewards the department with fewest accounts, it will receive fewer accounts.

::: experimento Measure your last ten accounts
(1) Take the ten most recent. (2) For each, mark yes or no: does it give the duration the public felt? does it say how long it took to notice? does it say who noticed? does it have an action with an owner and a date? did anyone come back later to say whether it was done? (3) Ask someone from outside to do the same without seeing your marks. (4) Compare the disagreements. (5) Add up the columns. The column with fewest "yes" shows what your organisation prefers not to tell. Do not use the count to appraise whoever wrote them.
:::

# linhas
## The grammar of responsibility
Rute's sheet said, at minute 47, "a setting was deleted". The sentence protects Beto. If every sentence in the account is like that, it starts to protect something else. A good revision looks at the subject of each verb and applies a different rule to each kind of sentence.

| Kind of sentence | Who should be the subject | Example |
|---|---|---|
| What the public lived through | The public | "Readers went 55 minutes without being able to book" |
| The act at the keyboard | The system, or the role, if necessary | "The screen allowed the setting to be deleted with one click" |
| The condition that already existed | The organisation | "We had no alert for bookings" |
| The earlier decision | The organisation, with the reason at the time | "In 2024 we decided to postpone the alert in order to replace the catalogue" |
| The change | A person, with a date | "Rute creates the alert by 15 March" |

The fourth row is the rarest. Almost every condition was once a reasonable choice by somebody with power. Telling it is the test of an account that does not hunt for culprits: if it only avoids naming people at the bottom, it is not impartial, it is hierarchical.

Two words deserve an automatic search in the draft. **"Should have"**: it describes a world that did not exist and almost always accuses. Replace it with "what was on the screen was". **"Human"**, in "human error": it closes the investigation at the point where it would become interesting. Every screen, rule and rota was made by people too.

## A real account, read slowly
In October 2023, a cyber-attack took down most of the British Library's systems. In March 2024, it published 18 pages on what had happened, with the declared purpose of helping other institutions to learn [@bl2024, p. 1]. It is worth reading as one studies a method. What follows separates what the text does from what it costs.

**It says what it does not know.** On how the attackers got in, the investigation concluded that the exact point cannot be known for certain, because servers were destroyed and traces erased. The text then points to what it considers likely, a remote access server, and keeps the two things apart [@bl2024, p. 6]. Many accounts would have promoted the likely to the cause.

**It tells the decision, with the reason at the time.** That server did not require a second identity check. The account says why: in 2020, for reasons of practicality, cost and effect on other programmes, it was decided to leave that part out until the infrastructure was renewed. It also says that the risk was raised at the time and that its consequences were perhaps underestimated [@bl2024, p. 6]. No name. No sentence without an owner.

**It admits what was already known.** The growing number of suppliers with access to the network had been noted by an internal group in late 2022, and a review was planned for 2024. The attack came first [@bl2024, p. 6].

**It marks its own bias.** The section on lessons warns that, with the benefit of hindsight, there is much they wish they had understood or prioritised differently [@bl2024, p. 17].

**It tells the cost of silence.** The tight control of information in the first weeks, meant to avoid helping the attackers, frustrated researchers and hurt staff morale. The text records this [@bl2024, p. 3]. And it records a courtesy that can be copied at no expense: staff saw external statements **before** the public [@bl2024, p. 12].

Now the suspicious reading. The institution is writing about itself. Lesson 8 asks for regular investment, and lesson 9 for priority for older systems [@bl2024, p. 18]: these are reasonable conclusions, and also convenient ones for anyone who depends on funding. The text anticipates the suspicion and says that, up to then, it had not asked the government for extra money [@bl2024, p. 9]. The 16 lessons have no owner and no date. And the text does not say what it cost the researchers who lost months. It is a very good account, and it is not complete. None is.

## Two editions, one set of facts
Rute's library needs a text for the board and the readers, and another for the people who maintain the system. They may differ in detail. They may not differ in fact.

| Item | Public edition | Internal edition |
|---|---|---|
| Impact and duration | Yes, in the first sentence | Yes |
| Minutes without noticing | Yes | Yes, with the reason |
| Conditions | In ordinary language | With screens, logs and versions |
| Uncertainty | What is not yet known | What is known, and how |
| Who deleted it | No | The role, if it helps understanding; the name, no |
| Security weakness still open | "One point is being corrected" | Description, with restricted access |
| Actions | Owner by department, date and how to check | Owner by name, date and proof |
| January's near miss | Only with the agreement of the person who told it | Yes, without a name |

A plain test tells an edition from a cover-up: **if the internal version leaks tomorrow, will anyone feel deceived?** If the public one leaves out a technical detail, nobody. If it says "isolated failure" and the internal one says "third time this term", everybody.

## The text Osvaldo signs
This is the library's account, finished. The case is fictional.

::: exemplo Bookings down on 6 March
**What readers lived through.** On Thursday 6 March, nobody could book between 10.02 and 10.57. That was 55 minutes. Twenty-three people tried, according to the logs. Anyone who gave up without trying does not appear in that count.

**When we noticed.** At 10.40, because a reader told us at the desk. For 38 minutes, we did not know. We thank her.

**What allowed it.** The administration screen deletes the setting with one click, without asking. There was no alert for bookings. The recovery manual described an old version. In 2024, we chose to renew the catalogue before creating alerts; that choice played a part here.

**What we do not know yet.** Whether any booking made at 10.01 was lost. If you booked at that time, speak to us; your place in the queue will be kept.

**What changes.** By 15 March, an alert will tell the team within 5 minutes. The systems department answers for it. By 20 March, the screen will ask for confirmation. The systems department answers for it. By 30 March, the manual will be rewritten and tested by someone who did not write it. The coordination team answers for it.

**When we return to this subject.** On 21 March and on 1 April, on this page, saying what has been done and what has not.

Osvaldo, director.
:::

Compare it with the three obligations. **Exact:** it says how many people, where the number came from and whom it does not count. **Useful:** anyone who lost a booking knows what to do. **Fair:** Beto does not appear, the 2024 decision does, and the person signing is the one who took it.

The sentence about 2024 was the hardest to approve. Osvaldo asked for it to come out. Rute asked what the board would think if it learned of it from somebody else. He let it stay.

## The timeline has a margin of error too
"At 10.40" looks like a fact beyond dispute. Where did it come from? The library's account contains three clocks. The start and the end came from the system's logs. Minute 38 came from the memory of whoever was at the desk, rounded. And minute 47, "the cause is found", is a judgement: was it when somebody suspected, when they confirmed or when they told the others?

The remedy costs one column.

| Moment | Time | Where it came from | Leeway |
|---|---|---|---|
| Bookings stop | 10.02 | Last booking recorded | May have been a little later |
| Somebody notices | 10.40 | Memory of the desk | About five minutes |
| The cause is confirmed | 10.49 | Message in the team's group | Exact, for the message |
| Bookings return | 10.57 | First booking recorded | May have been a little earlier |

With five minutes of leeway, noticing took from 33 to 43 minutes. The argument survives: at both ends, it is the longest stretch. Write the leeway down when it is larger than the difference you want to show. If the dispute were between "finding the cause, 9" and "repairing, 8", the margin would swallow the conclusion, and the honest thing would be to call it a draw.

## Four readings of the draft, each with a question
A draft reread four times in the same way has been read once. Divide the readings. The sequence is this lesson's proposal.

1. **Someone who was harmed** reads the first sentence. *Does this describe what happened to me?* If there is no way of asking one of those people, ask whoever serves them.
2. **The person at the keyboard** reads all of it. *Is there something wrong here, or something only I know?* That is how January's near miss came out. This person may correct facts and ask for a sentence to go. They do not have to approve the conclusion.
3. **Someone from another department**, who does not know the system, reads the names and the verbs. *Who acts in each sentence? Who vanishes?*
4. **The person who will follow it up** reads the actions. *How will I know, on the 21st, whether this was done?* An action that fails this question goes back to the draft.

The lawyers, when there are any, read at the same time as the second reading, and not after the fourth. A text cut at the end tends to lose its most useful sentence, because there is no time left to find another wording.

## The promise needs a second meeting
The account above contains a line that almost nobody writes: the date on which the text will be **continued**. It costs little and changes the nature of the promise. Mohammad Farhad Peerally and colleagues, reviewing what is known of root cause analysis in healthcare, quote estimates that between 45% and 70% of recommended actions are in fact implemented, with few incentives to check [@peerally2017]. From outside, the reader has no way of knowing which half they are in.

A short return is enough: three lines, at the same address as the original account. "The alert has been working since the 14th. The confirmation has slipped to 2 April, because the first version annoyed people who use the screen all day. The manual is ready." A delay told with its reason increases the credibility of what is ready. That last sentence is the lesson's judgement.

## An apology is a text within the text
Osvaldo did not write "we apologise". Should he have? It depends on what the apology does. Peter Kim, Donald Ferrin and colleagues found, in the laboratory, that apologising restores more trust when the failure is one of **competence**, and that, if the accusation is of dishonesty, denial worked better. With a condition that is often forgotten: when proof of guilt appeared later, those who had apologised came out better; those who had denied did better only if the proof was of innocence [@kim2004, abstract]. It is not a manual for denying. It is one more reason not to deny what is true.

The library failed through competence. An apology is in place. What kind? Corey Adams and colleagues heard from 80 residents of the state of Victoria, in Australia, about the law that obliges hospitals to disclose serious events and to apologise. Those who had been through it distinguished two things. The sincere apology came with listening, a clear explanation and an acknowledgement of the organisation's responsibility. The formal one, read from a script, was heard as self-protection and wore trust down further. Only 26% of those who had a meeting were satisfied [@adams2026].

An apology worth having has four parts, in this lesson's reading: what we did, whom it affected, what has changed and what we offer. "We apologise for any inconvenience" has none of them. "Any" even suggests that perhaps nobody was affected.

# quebre
## The sentence that fits every case
The Central Bank of Brazil publishes a notice when data linked to Pix keys, the identifiers used in the country's instant payment system, are exposed by a participating institution. That the notice exists is an advance, and the text invokes the principle of transparency. We read three of them, on three institutions and different dates [@bcb5; @bcb10; @bcb16].

All three explain the cause in the same words: there were isolated failures in the institution's systems. All three list the data obtained and what was **not** obtained. All three warn that nobody will make contact by telephone or message. The most recent gives the period of the improper access; the other two do not.

By the lesson's four questions, the result is uneven. What people may suffer is well said, and the warning against fraud is useful: it changes what the reader does. One of the notices says that the failures have already been corrected; the other two, that the correction is under way. None says what was corrected. The condition that allowed it is blank: with "isolated failures", anyone who reads all three cannot tell whether it was the same defect or three different ones.

There are defensible reasons for this. Detailing the failure may teach an attacker, and a regulator that communicates in series needs a standard text. The trouble is what repetition teaches. A notice template with a field reading "what allowed it, in a sentence that would not fit another case" would cost little. We do not know what was required of the institutions by other routes; the notice does not say.

::: limite What three notices allow us to say
They were chosen because they opened in the search, and not at random. The Central Bank's page has others. This is a reading of the text, and not of the inquiry, which may have been rigorous.
:::

## The name that got in out of kindness
On 31 January 2017, an engineer at GitLab deleted the production database by mistake. The company did something rare: it opened its working document to the public and broadcast the recovery on video, with about 5,000 people watching at once. The final account estimates the loss of at least 5,000 projects, 5,000 comments and 700 users, and tells how the planned backups failed one after another [@gitlab2017].

The open document contained the engineer's name. The engineer had written it there and did not mind. In the account, the company records the decision it took afterwards: in future cases it will cover the names, because another person may not feel comfortable [@gitlab2017].

The reasoning deserves to be copied whole. Beto's consent does not settle the question, for two reasons. The internet does not forget, and he does not know today who will search for his name ten years from now. And the next person, newer to the team, will see that the rule of the house is to appear.

The account of Hawaii's false alert shows the opposite road. The federal agency did not publish the name of whoever sent the message. A footnote, however, repeats from the state's report that colleagues had had concerns about that person's performance for more than ten years [@fcc2018, p. 14]. The fact may be relevant, because it leads to the question "why was someone in that position alone at that screen?". In the text, it is attached to the person's mistake, and not to the choice of whoever drew up the rota. The same information, with another subject, would be a condition of the organisation.

## The investigator appears in the text too
Civil aviation is the example everyone gives of accounts without blame. It is worth seeing what happens when somebody reads dozens of them in a row. Rafael Hespanhol, in a master's dissertation at the University of Brasília, classified final reports on accidents in Brazilian general aviation between 2005 and 2013, of which 71 had complete data on the pilot's experience. His aim was to find patterns with machine learning. Along the way, he noted problems of wording [@hespanhol2016, p. 61-64].

He found a report in which the number of people on board in the narrative did not match the one in the table of injuries. He found the same category of person, the parachutist, counted as a passenger in one text and as a third party in another. And he found something more delicate: two cases in which the pilot came from the same force that runs the investigating body, and in which the text, in his opinion, dealt gently with what other reports would have noted. In one, a military background appeared as a sign of sufficient experience, without the hours flown.

This is one researcher's reading, of a few documents, and the body was not heard in the dissertation. It points to two things that can be checked in any house. The first: **a number that does not match, even an unimportant one, contaminates all the others.** The second: the account shows whom the author is close to, above all when the author does not notice. Hespanhol suggests that, in such cases, somebody from outside should sign. The same goes for the director who took the 2024 decision and now writes about it.

In the midst of the criticism he records a good practice. One of the reports heard the owner, the pilot **and** whoever had refuelled the aircraft, and said that it had. When the list of people heard appears, the reader can see who was missing.

## Twelve exact pages, and nobody inside
On 19 July 2024, a CrowdStrike security update brought down Windows computers all over the world. On 6 August, the company published the technical analysis: 12 pages. As engineering of an account, there is much to admire. The cause is described as a **confluence** of three conditions, and not as a single one: the code expected 21 inputs and received 20, a bounds check was missing, and no test covered that case. Each finding comes with its correction and the date on which it went live [@crowdstrike2024, p. 2-3].

Now ask the first of the four questions: what did people live through? The document says that 99% of sensors were back online by 29 July [@crowdstrike2024, p. 1]. Sensors. We searched all 12 pages and found no mention of those left without a flight, an appointment or a till. The text deals with a technical part and refers to an earlier report, so the absence does not prove indifference. It shows a risk of the genre: **the better the explanation of the machine, the more likely one is to forget to say who was on the other side.**

The repair is small. One sentence at the start, with a human subject, and one number that speaks of people.

## How long did it last? It depends who closes the count
On 12 June 2025, an automatic change in a system that checks quotas brought down calls to dozens of Google products across the world. The public account has rare qualities. It begins with an apology and says that the defect would have been caught in testing if the change had carried the house's usual protection. It has a whole section on how the company communicated, and it is no eulogy: the first notice came out about an hour after the start, because the notice page had gone down as well [@gcp2025].

Now look for the duration. At the same address there are three.

| Where it is written | From the start until | Duration |
|---|---|---|
| Full report, slowest region | The quota system came back | Up to about 2 h 40 min |
| Preliminary report | "Incident end", 13.49 | 3 hours |
| Update on the same day | The last product came back, 18.18 | About 7 h 30 min |

```svg alt="A timeline from 10.49 to 18.18 with three bars: quota system, about 2 hours 40; declared incident, 3 hours; last product back, about 7 hours 30" legenda="The three bars start at the same point. Always ask which of them an account is quoting when it says how long it lasted."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="32" font-size="15" fill="#e6edf3">the defect, in the slowest region</text><rect x="16" y="42" width="131" height="24" rx="4" fill="#34d399"/><text x="156" y="60" font-size="15" fill="#e6edf3">2 h 40</text><text x="16" y="98" font-size="15" fill="#e6edf3">the declared incident</text><rect x="16" y="108" width="147" height="24" rx="4" fill="#facc15"/><text x="172" y="126" font-size="15" fill="#e6edf3">3 h</text><text x="16" y="164" font-size="15" fill="#e6edf3">the last product to come back</text><rect x="16" y="174" width="368" height="24" rx="4" fill="#fb8b8b"/><text x="200" y="192" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">7 h 30</text><text x="16" y="226" font-size="15" fill="#a9b7c6">10.49</text><text x="384" y="226" font-size="15" text-anchor="end" fill="#a9b7c6">18.18</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M16 205H384"/></circle></svg>
```

All three may be right. Each measures something: the defect, the declared incident, the return of the last service. A reader who quotes only the first is speaking of an episode less than half as long as the one another customer lived through.

Amazon's account of the outage of 19 and 20 October 2025, in its Virginia region, handles this another way. In its very first paragraph it separates three periods, each with a start and an end. The database service where it all began had errors for less than three hours. The whole event ran from 23.48 to 14.20 the next day, more than fourteen [@aws2025]. Someone who reads the cause first may leave with the smaller number. Someone who reads the opening leaves with both.

Neither account says how many customers were affected. The promised changes are concrete, and carry neither a delivery date nor the name of who answers for them. By this lesson's measure, two of the four answers are missing from texts written by excellent teams. **What is missing is more likely to be what nobody asked than what nobody knows.**

## The end that only one side declared
The previous lesson told the story of the British air traffic failure of August 2023. What matters here is the aftermath. The independent panel heard the same complaint from almost everyone: formal communication ended when the restrictions were lifted, while airlines and airports went on for days with aircraft and crews in the wrong place. In the following weeks, the airlines expected a conversation with the management to understand the cause and what would change. Up to the time the panel interviewed them, there had been none [@caa2024, p. 20-21].

The service had come back for those who run it. It had not come back for those who depend on it. The library's 55 minutes end at minute 55 for the system. For someone who needed the book on Friday and lost their turn, they end when somebody sorts out that turn. **Ask the people who suffered when the incident ended, and use that time in the account.**

## The second lens
A hospital did everything that is asked. In a cataract operation, the wrong lens was implanted; it was noticed promptly and corrected. The analysis found that there were two lenses in the room and that the double check had failed. There followed a protocol on the surgeon's individual responsibility, training, documentation and a poster. A year later, in the same hospital, another surgeon implanted the wrong lens in another person [@peerally2017].

The case opens the article by Peerally and colleagues on the problems of root cause analysis. They begin with the name: "root", in the singular, promises one cause and pushes the text towards a straight-line story. They also point to what they call political hijack: reports that stop at the **cause of mutual convenience**, the one nobody at the table needs to dispute, and that leave out whatever would lie beyond the group's reach. The result, they say, can become a tombstone: it serves to remember that something was done [@peerally2017].

The first pass contained three actions. Put each under the lens. "Pay more attention" is a poster. "Ask for confirmation" changes the screen, and may become a second automatic click within two weeks. "Create an alert" prevents nothing and shortens everything. Say in the account what each action does **not** solve. It is the sentence the technical reader looks for first, and the one that protects you when the second lens turns up.

## Does apologising bring a lawsuit?
Lawyers often ask for the apology to be cut. There is evidence on both sides, and it is good enough for a grown-up conversation.

**In favour of candour.** The University of Michigan's health system began to tell patients about errors and to offer compensation. Allen Kachalia and colleagues compared before and after, between 1995 and 2007. Lawsuits fell from 2.13 to 0.75 a month per 100,000 patient encounters, and the time to resolve them shortened. They issue the warning themselves: the design does not prove cause, and claims had already been falling in the state [@kachalia2010, abstract].

**Against the idea that "I am sorry" is enough.** Many American states passed laws so that a doctor's apology could not be used as evidence. Benjamin McMichael, Lawrence Van Horn and Kip Viscusi examined data from an insurer, with almost 75,000 physician-years in one specialty. For those who operate, the law changed almost nothing. For those who do not, the chance of a lawsuit **rose** by 1.2 percentage points, about 46% above the average. The proposed explanation: sometimes the patient only discovers the error because of the apology [@mcmichael2019, p. 342, 377].

The two results may fit together, in this lesson's reading. Michigan changed a **programme**: tell, investigate, pay. The laws protected a **sentence**, and most of them only the part that expresses sympathy, without admitting the fault. The study acknowledges that its result does not, at first sight, square with that of the programmes, and suggests why: they run in teaching hospitals, together with other efforts, and do not isolate the effect of the apology [@mcmichael2019, p. 348]. An apology without redress tells people that they were harmed and leaves them alone with it.

In Brazil, Thiago Romano and colleagues consulted 995 healthcare professionals. Faced with an imaginary case, 77.9% fully agreed that what happened should be told, both after a death and where there was no permanent harm. And 92.7% agreed, wholly or in part, that a lawsuit was possible when the outcome was death [@romano2022]. People know what is right and are afraid, at the same time. It was a convenience sample, by online form.

There is a second fear, about the **actions**: does publishing that the screen now asks for confirmation not confess that it was defective before? American law answered with a rule of evidence: an improvement made afterwards may not be used to prove fault. One of the official reasons is social, to avoid discouraging anyone from repairing. The other comes from a 19th-century judge: that the world grows wiser as it grows older does not mean it was foolish before [@fre407]. The rule holds there, and has exceptions. How Brazilian aviation handles the matter is in [aula:itil]. For your company, the answer belongs to whoever acts as its lawyer. The question to bring is better than "may I publish?": **"which part of this text would you cut, and what would the reader no longer be able to do?"**.

## Without blame can turn into without an answer
The word "blameless" caught on in the industry. In the company Reed studied from the inside, it came up in every interview. He records, quoting David Woods, a confusion: many organisations that call themselves blameless are in fact without **sanctions**, and even that is hard to keep up always [@reed2018, p. 79-80]. They are different ideas. One is about how things are explained; the other, about what happens next.

Peerally and colleagues go to the point. The great majority of errors come from defects in the system. When there is blatant transgression or neglect, however, it is wrong to erase responsibility from the picture. And the "no blame" on the poster lives alongside disciplinary processes that everybody knows about [@peerally2017]. The inconsistency teaches more than the poster.

And the alternative, a **just culture**, which separates error from bad faith? A 2026 review gathered 36 interventions in healthcare, from training to restorative policies. It found reports of improvement in climate and in reporting. It also found it hard to identify **which** activity produced what [@brown2026]. It is a field with good reasons and weak measurement.

What should the account say, then? The first pass already has the right sentence: bad faith and rule-breaking follow another route. Add that this route exists, that it is separate and that it will not be described there. To promise "nobody will be held responsible" is to promise something the writer does not control.

## More than one person is hurt
Beto slept badly. Healthcare has a name for someone who makes an error and falls ill over it, the second victim. A meta-analysis on intensive care staff found five studies. In them, 58% reported the experience, with guilt and anxiety common, and about 20% took more than a year to recover or did not recover [@naya2023]. These are questionnaires answered by those who chose to, in work where an error can kill, and the pooled calculation uses data from a single country, Germany. Do not carry the number over to a software team. Carry the question: did anyone speak to the person before the text went out?

The term is open to challenge as well. Calling the person who caused the harm a victim may sound wrong to the one who suffered it. In the Victoria study, half of the people who had lived through a serious event said that staff were **not** open with them, and more than half had no meeting at all [@adams2026]. An account that looks after Beto and forgets the reader at the desk has swapped one injustice for another.

The order this lesson suggests fits on a slip of paper. First, those who were harmed receive the news, and do not discover it on the page. Then, the person at the keyboard reads the draft and can correct what is wrong. Only then does the text go out.

## The account nobody rereads
Suppose it has all been well written. The text goes into a folder. And then?

Dharun Anandayuvaraj and colleagues interviewed ten people who write software at a national space research centre, and five more in similar organisations, all places where failure costs a great deal. Learning from failures was informal and depended on each person's memory. All of them said they had faced the same kinds of problem more than once. One summed up the mechanism: the lesson works only if the person who did the repair still works there [@anandayuvaraj2026, p. 1, 7, 8]. It is a small number of interviews, chosen from one kind of house.

Jonathan Sillito and Matt Pope begin their study with a scene that explains the other half. After a failure that hit millions of people, a team wrote the lesson in the report: configuration is code. Over lunch one day, engineers from the team debated what the sentence meant, frustrated because configuration changes went on causing incidents. Individual problems had been repaired. Nobody could say whether the lesson had been learned [@sillito2024, p. 1].

The library too may end up with a fine sentence. "Every dangerous screen should ask for confirmation" is a lesson. Who applies it to the collections screen, which did not fail? The remedy is to give the lesson the same treatment as the actions: a person, a date and a place where it will be **found by someone who does not know it exists**. The best place is rarely the folder of accounts. It is the list the team opens when it is about to build the next screen.

## When not to publish an account like this
- **The incident is still open.** Use the messages in [aula:primeirahora]. An account ahead of time becomes a retraction.
- **There is an investigation by the police or an authority.** What to say and when is a joint decision. Publish that there is an investigation and the date on which you will return to the subject.
- **The text would expose someone who was harmed.** In a small group, "a reader aged 80" is a name.
- **It was three minutes, and nobody was harmed.** One line in the history is enough. Too many accounts also hide things.
- **The decision to change nothing has already been taken.** Then write that: "we know the risk and have chosen to live with it until December". It is short, honest and has an owner.

# agora
## Exercises, from the sentence to the examining board
::: exercicio 1. Who acts in each sentence?
A fictional health centre spent a morning unable to make appointments. For each sentence of the draft, say who acts, who vanishes and what you would change. (a) "The receptionist forgot to renew the system's certificate." (b) "The certificate expired at 7." (c) "Any inconvenience has been remedied." (d) "In January, we decided to postpone the automatic expiry warning." (e) "The team should have noticed earlier."
:::

::: solucao
(a) The receptionist acts. Whoever left a critical date in one person's memory vanishes. Replace it with: "renewal depended on one person remembering the date". (b) The certificate acts. The sentence is exact and serves the timeline, because there the question is "when". It must not be the whole explanation. (c) Nobody acts and nobody suffers. "Any" denies what is known. Replace it with who could not book, how many and until what time. (d) The organisation acts, with a date. It is the most valuable sentence in the draft; the reason at the time is missing. (e) "Should have" accuses and does not inform. Replace it with what was on the screen: "no warning appeared between 7 and 9.20".
:::

::: exercicio 2. When the counterfactual test acquits everyone
A school has two independent fire alarms. Both had no battery. There was smoke, and neither rang. Apply the test "but for X" to each alarm, supposing that one alone would be enough to warn everybody. Then explain what this teaches about an account.
:::

::: solucao
Call the failures of the two alarms $A$ and $B$. The silence occurs when both fail: $S = A \wedge B$. Had the first been working, there would have been a warning: $A$ passes the test. The same holds for $B$. So far, the lesson's theorem.

Now change the question. Take the harm, and not the silence: suppose the exit was locked as well and that, on its own, it would have caused the whole delay. The harm occurs if there is silence **or** a locked door: $D = S \vee P$. Take away $P$: the harm remains, because of $S$. Take away $S$: the harm remains, because of $P$. Neither passes, and the test says that nothing caused the harm.

The test errs by excess when there are several necessary conditions and errs by default when there are two sufficient ones. In an account, the dangerous sentence is "even with the alert, the result would have been the same". It may be true of each condition, one at a time, and all of them will stay open. Ask about the **set**: what would happen if both were closed?
:::

::: exercicio 3. The presentation that promises more than exists
A service goes down 6 times a year, 40 minutes each time. A team proposes three actions: the first halves the frequency; the second halves the duration; the third cuts the duration by a further 20%, on whatever is left. (a) Work out the saving from each, on its own, and the sum. (b) Work out the saving from all three together. (c) How much does the third add after the other two? (d) Generalise.
:::

::: solucao
(a) The loss is $6 \times 40 = 240$ minutes. On their own, they save 120, 120 and 48. The sum is 288, more than the 240 that exist. (b) What remains is $240 \times 0.5 \times 0.5 \times 0.8 = 48$. The saving is 192. (c) Before the third, 60 remained; after it, 48. It adds 12, and not 48.

(d) If each action $i$ multiplies the loss by $m_i$, the joint saving is $L(1 - \prod_i m_i)$, and the sum of the separate ones is $L\sum_i (1 - m_i)$. The first never exceeds the second, by induction: it holds with one action; and if it holds for a set with product $M$, adding one more with factor $m$ gives $1 - Mm = (1 - M) + M(1 - m) \le (1 - M) + (1 - m)$, because $M \le 1$. The order matters for how much each one "adds", and not for the total. Whoever presents last looks useless. Show the total and what happens if each one is taken away.
:::

::: exercicio 4. Fewer accounts, more safety?
After names began to appear in the accounts, a company went from 40 to 22 accounts a year. The director celebrates. Show two very different worlds that produce the same numbers, and say which data would separate them.
:::

::: solucao
The number of accounts is the number of incidents times the chance of each being reported: $R = I \times q$.

*Good world:* 80 incidents fall to 44, with the same chance of 50%. That gives 40 and 22. *Bad world:* the 80 go on, and the chance falls from 50% to 27.5%. That gives 40 and 22 as well. The accounts, on their own, do not tell the two apart.

What separates them is a measure that does not depend on the will to tell: customer complaints, failures recorded by machine, calls to the supplier. If those fell in the same proportion, the good world gains strength. Another sign is the mix. If the near misses vanished and the cases the public saw remained, people stopped telling whatever they could hide. The article cited in the first part of the lesson starts from the same concern: teams differ in how many errors they make **and** in how many they notice [@edmondson1996, abstract].
:::

::: exercicio 5. Criticise the study that supports the lesson
In the study of the three accounts, 27 of 98 actions proposed by readers of the traditional account were aimed at people, against 8 of 100 and 5 of 97 in the others. The authors run a statistical test on the 295 answers. Point out the problem, say in which direction it pushes the conclusion and propose a better analysis.
:::

::: solucao
Each person gave about three answers, and the three resemble one another: someone who blames in one tends to blame in the rest. The test used assumes 295 independent observations, when there are 93 people. Counting similar answers as if they were new makes the uncertainty look smaller than it is.

The direction is known, the size is not. With three answers per person and a similarity $\rho$ between them, the variance grows by a factor of $1 + (3-1)\rho$. If $\rho = 0.5$, the factor is 2, and 295 answers are worth about 148. The difference between 28% and 8% would still be large. The difference between 8% and 5%, already fragile, supports nothing.

A better analysis: one score per person (how many of the three are aimed at people) and a comparison of the three groups on that score, or a model that treats the person as a factor. And, to learn whether it is tone or information that acts, a fourth account: linear and blaming in tone, with all the information of the second.
:::

::: exercicio 6. Rewrite it
A fictional bus company published: "Last Friday, owing to human error in loading data, passengers may have been charged twice. The employee has been given guidance and the process, reinforced. The amounts will be refunded shortly." Facts: 1,840 people charged twice, between 6 and 11.30 am; a passenger noticed, at 9.50; the day's file was loaded twice, and the system does not recognise a repeated file; every refund was made on the Saturday. Write up to 110 words.
:::

::: solucao
"On Friday, between 6 and 11.30 am, **we charged 1,840 people twice for their journey**. Everyone was refunded on Saturday, to the same card. If yours has not arrived, ring us: we will sort it out without asking for proof.

We did not notice. A passenger told us at 9.50, and it took us until 11.30 to stop it. The day's file went in twice, and our system does not recognise a repeated file.

By the 30th, it will refuse the second one. By the 15th, an alarm will ring for any double charge. The ticketing department answers for it. On the 1st, we will say here what is ready."

The original's "shortly" was wrong against the company itself: the refund had already been made. Notice too the 1 hour 40 between the warning and the end. The draft did not mention it, and it is the question an attentive reader will ask. The dates of the actions are invented here; in real life, whoever answers for them has to agree first.
:::

## A qualifying case: the November warning
::: exercicio 7. Four requests about the same paragraph
You are writing the account for a fictional electricity cooperative. On 12 February, a district was without power for 6 hours after a wrong switching operation at a substation. Facts on the table:

- The operation was carried out by a technician with eleven years in the house. The diagram on the wall had been out of date since October.
- On 18 November, she wrote to the management: "the diagram does not match the site; somebody will get it wrong". The reply was: "it goes into next year's budget".
- The distributor's record says 2,100 homes; the residents' association counted 2,600. A resident who uses a breathing device was taken to hospital and is well.
- The union asks for the November warning to be cited, to protect the technician.
- The lawyers ask for it **not** to be cited, because of the risk of a lawsuit.
- The manager who replied in November asks to be heard first.
- The technician says: "you can put my name in. I warned them".

Write: (1) the paragraph on what allowed it; (2) what you answer to each of the four; (3) how you treat the two numbers and the resident; (4) what would make you change your decision.
:::

::: solucao One defensible answer, with comments
**(1) The paragraph.** "The diagram used in the operation had been out of date since October. Our technical staff warned the management in writing on 18 November. We decided to update it in the following year's budget. It was our choice, and it played a part here. The diagram was corrected on 14 February." The one who acts is the cooperative. The warning appears as an act of the staff, and the decision as an act of the house.

**(2) The four answers.** *To the union:* the warning goes in, because it explains what allowed the outage. It protects the technician better that way than with her name. *To the lawyers:* the sentence is true, it is in a document other people hold, and silence may cost more if it comes out later. This is a question, and not an order: which wording reduces the risk without erasing the decision? If the answer is that the law or the proceedings forbid it, the account goes out saying that there is a point that cannot be told yet, and when it will be. That is for the management to decide, with professional advice, and not for the writer. *To the manager:* yes, before publishing. Perhaps she asked for the money and was refused higher up. In that case the decision moves up a floor, and the text changes. *To the technician:* thank her and leave it out. Today's consent does not cover an internet search ten years from now, and the next person to give a warning may not want to appear.

**(3) The numbers and the resident.** "Between 2,100 and 2,600 homes, depending on the count; we are checking with the association." Choosing the smaller number in silence would be the first thing the residents noticed. The resident goes in only with his permission, and even then without the detail that identifies him: "one person needed treatment and is well". Before the text, somebody visits him. The question he raises becomes an action: are people who depend on a device on a priority list?

**(4) What would change the decision.** If the November warning concerned another diagram. If an authority's investigation asked for confidentiality. If the manager showed that the repair had been approved and was delayed for another reason.

**Another answer stands up:** publish a short text now, without the warning, with the sentence "there is a point about earlier warnings that we are looking into; we will be back on the 1st". It buys time to hear the manager. The cost is the appearance of hiding something, and it pays off only if the 1st is kept. What does not stand up is the version in which the warning vanishes and nobody learns that it did.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Who acts | "Operational failure" | The cooperative | Shows the decision, the date and the reason at the time |
| November warning | Omits it in silence | Cites it | Cites it without turning the manager into the new culprit |
| Lawyers | Obeys or ignores them | Negotiates the wording | Separates advice from decision, and says whose the decision is |
| Numbers | Picks one | Gives both | Gives both, with their origin, and says when it will be settled |
| People | The technician's name as a tribute | No names | Looks after the resident before the text and creates the priority list |

## For Monday: one page and eight questions
Copy the page. It serves for an incident of twenty minutes and for one of twenty hours.

1. **What did people live through?** Who, how many, from what time to what time, from what source. Whom the count does not reach.
2. **When did we know, and through whom?**
3. **What allowed it?** At least two conditions, with the organisation as the subject.
4. **Which decision of ours, taken before the day, played a part?** With the reason at the time. "None" is an accepted answer, in writing.
5. **What do we not know yet?**
6. **What changes?** Owner, date and how someone from outside can check.
7. **What do these changes not solve?**
8. **On what day do we return to this subject?**

The strength of the evidence behind the page is uneven. Putting the organisation in the person's place has experiments in its favour, with small samples. Admitting the internal cause has a correlation. Setting the second meeting has indirect support: we know that many actions are not done, and not that a published date settles it. Question 4 is this lesson's proposal.

## A research project that fits in a term
**Question.** In Brazilian Portuguese, does the form of the verb change the blame and the recommendation of someone reading an incident account?

**Method.** An experiment with a fictional case and four versions, allocated at random: "the employee deleted the setting", "the setting was deleted", the reflexive form that Portuguese allows, close to "the setting deleted itself", and "we allowed the setting to be deleted without confirmation". Same impact, same conditions, same length. Each person reads **one** version, gives one mark of responsibility to the person and another to the organisation, and writes one recommendation.

**Analysis.** Register beforehand the prediction and the smallest effect of interest. Two people classify the recommendations without knowing the version. To see, with an 80% chance, a difference of 0.3 standard deviations between two versions, about 175 people per version are needed, or 700 in all. With 40 per version, a result of "no difference" would mean nothing.

**Threats to validity.** The fourth version changes the verb and the information at once; compare it with the others only as a package. People answering online do not work with the person who made the mistake. And an isolated sentence weighs more in a short text than in a two-page account.

**Ethics.** A fictional case, free participation, no names collected. Say at the end that the case was invented.

# lembrar
## What is firm and what is a bet
| Statement | Standing |
|---|---|
| The counterfactual test does not choose between necessary conditions | Proved in this lesson |
| Savings from actions that multiply do not add up | Proved in this lesson |
| Readers look for the broken norm and call it the cause | Measured in an experiment, with everyday cases |
| The size of the harm changes the verdict on the person | Measured several times, with a preregistered replication |
| The account changes the reader's recommendation | One experiment, 93 people; tone and information mixed |
| A verb with an agent increases blame | Repeated in English; mixed in Croatian; no study in Portuguese in this search |
| Telling the error and making amends reduces lawsuits | Before and after at one hospital; no proof of cause |
| Protecting only the apology by law reduces lawsuits | The data we read point the other way, in one specialty |
| A public account without culprits improves safety | In this search we found no study that measures it |

The last row deserves to be said aloud. There are good reasons to tell without blaming, of fairness and of information. Proof that this, on its own, reduces incidents we did not find.

## What is in dispute today
::: debate No names, ever?
**No names.** The outside reader does nothing with the name, the internet keeps it and the next person to make a mistake learns to hide. It is the decision GitLab took after living through the case [@gitlab2017].

**Names, of those who decide.** Removing every name also protects those with power. The Piracicaba reports had hardly a doubt about the worker, and the working conditions, which somebody had chosen, stayed in the background [@vilela2004, p. 575-577].

**Where each is right.** The rule does not have to be symmetrical. The person at the sharp end is not named. The person who answers for the organisation signs, with their position, and the text says which decision was theirs. Osvaldo's signature is the name that was missing.
:::

::: debate Should the public read the same as the team?
**Yes.** Two versions become two stories, and the internal one leaks. **No.** People who know the text will be public write less frankly, and technical detail may help an attacker.

The British Library chose a middle way: it published 18 pages and explains that, during the crisis, it held back details that could have helped the attackers [@bl2024, p. 12]. This lesson's rule is the leak test: the public version may contain less, never the opposite. We found no study comparing the candour of teams with and without publication. It is an open question, and the opinions are much firmer than the data.
:::

::: debate Can a machine write, or read, the account?
**Read, already.** Xiaoyu Chu and colleagues gathered more than 3,000 accounts from three large providers and asked six language models to extract service, times, symptom and cause. Accuracy lay between 75% and 95%, depending on the set [@chu2026, p. 1-2]. The article is work in progress, and one wrong field in ten is a lot for anyone about to calculate durations.

**Writing is another matter.** A model readily produces a calm, well divided text with no subject, perhaps because there are so many like that to imitate. It is version B, with perfect grammar. One use this lesson defends: the machine receives the finished draft and only points. Which sentence has nobody acting? Which action has no date? Which number appears with two values? Whoever signs answers.
:::

## Open questions, and how to investigate each
::: aberto Does a team err less than one person when judging?
Lea and colleagues tested individuals and ask for studies with groups, which may soften the weight of the outcome or add other biases; they also ask for tests of hiding the outcome from the investigator [@lea2025]. **How to investigate:** the same case for groups of four, half of them not knowing how it ended. **Data:** recommendations, by type. **Threat:** in real work everyone knows the outcome, and the meeting begins with it. **What would change:** if hiding the outcome works, the first page of the account should reach the team last.
:::

::: aberto Does the effect of the verb exist outside English, and how large is it?
Tonković and colleagues conclude that the effect may exist in Croatian, with its size still to be determined [@tonkovic2022]. The project in the section "Your turn" is one possible answer for Portuguese. **What would change:** if the voice of the verb carries no weight there, text revision should spend its time on the missing information, and not on grammar.
:::

::: aberto Which part of a just culture has the effect?
The review by Brown and colleagues could not separate which activities explain the improvements reported, and asks for better definitions [@brown2026]. **How to investigate:** introduce one practice at a time, in units drawn by lot and on different dates, for instance only the rule of not naming. **Data:** near misses reported and, separately, failures recorded by machine. **Threat:** reporting more may look like getting worse, as in exercise 4.
:::

## What would make this lesson change its advice
If an experiment in Portuguese showed that naming the organisation as the subject does not change what the reader recommends, the advice on grammar would fall there, and the advice on information would remain. If teams that publish proved less frank on the inside, the public edition should be born after the internal one, by another hand. And if a serious case appeared in which naming the person at the sharp end helped the public to protect itself, the rule would gain a written exception.

## Take this with you on Monday
- **When they ask for the name:** "I can give you two, with dates: who changes the screen and who creates the alert".
- **When the draft says "human error":** "whoever made the screen is a person too. What did it allow?".
- **When there is only one cause:** "if we take this one away, do the other doors stay open?".
- **When they promise savings:** "and both together, how much do they give?".
- **When they think the text is ready:** "on what day do we say what did not get done?".

Go back to the theatre step. A good account is one that lets the person who fell return the following week, look up and check the lamp.
