# ideia
## Access, agreement and confirmation are three things
**Access** is a technical permission: the query runs. **Agreement** is a promise about the future: the file will come at 7am, and a change will be announced. **Confirmation** is a statement about the present, made by someone able to make it: the `amount` column is what is still owed, in pence.

Confusing the three is expensive because each one seems to bring the others along. Whoever receives the password thinks they have received the meaning. Whoever has a signed contract thinks the content has been checked.

::: definicao A confirmed dependency
A process **depends** on source data when its result changes if the data changes. The dependency is **confirmed** when, for each property the process uses, there is a record with five parts:

1. the statement, written in a way that could be false;
2. the person or role that made it, with authority over that property;
3. the date;
4. how long it holds, or the fact that would overturn it;
5. how a change will be announced, and to whom.
:::

The first part makes a quiet demand. "The data is reliable" confirms nothing, because no fact contradicts it. "Each row is a monthly fee, and not a student" can be checked tomorrow morning.

The second requires looking at the role, and not at goodwill. Elias, in Finance, answered the phone and was honest: he needed to ask the person who built it. Had he answered from memory, the sheet would have a name, a date and a wrong statement.

## Understanding well enough for what?
Herbert Clark and Susan Brennan studied how two people come to believe they have understood each other. They do not look for perfect understanding. They look for **enough for the purpose of the moment**, and the authors call this a criterion [@clark1991, p. 129].

The idea settles a common argument. "Do we really need confirmation to look at some data?" It depends on the purpose. For exploring, a labelled guess is enough. For calling a family about payment, the criterion rises. The data is the same, and the same sheet can be ready for one use and far from ready for another. That is why a source's sheet has to say **for which use** it was confirmed. A study dashboard that becomes a list of people to chase has changed criterion without changing a line of code.

## People who reuse data prefer to talk to whoever made it
Science has decades of experience with other people's data. Irene Pasquetto, Christine Borgman and Morgan Wofford studied two large research consortia. When somebody wanted to use others' data for comparison, little was needed. When they wanted to **combine it with their own**, which was rare, most preferred to work with the people who had created it [@pasquetto2019]. The authors speak of an advantage held by data creators: the intimate and partly unwritten knowledge they have of their own data. We read the abstract.

This goes against a hope in our trade: that a good catalogue makes conversation unnecessary. A catalogue shortens the conversation. What is in the head of the person who built the data reaches paper only if somebody asks, and the good question tends to come from the person who will use it.

## The Brazilian federal rule changed in December 2026
On 9 December 2026, Brazil's Decree 13,201 created the Data Governance Policy of the federal executive and repealed the 2019 decree that dealt with data sharing [@decreto13201, art. 1 and 54]. It applies to bodies of the federal administration, and not to companies or private schools. It matters to everyone for one reason: it writes down, in plain Portuguese, both sides of this lesson.

| Role in the decree | What falls to it |
|---|---|
| **Provider** (*cedente*), which decides on the request | assess and decide with reasons, look after quality, assess the problem notices it receives [@decreto13201, art. 33] |
| **Recipient** (*recebedor*), which uses | use the data for the stated purpose and **notify the provider** of signs of a quality problem [@decreto13201, art. 2 and 32] |
| **Data curator** | maintain the catalogue and support the correct interpretation of the data [@decreto13201, art. 19] |

Notice the second row. The recipient has a duty too. Finding an error and repairing it silently on your side leaves every other recipient with the error.

Notice also what we did not find when reading the text: an explicit duty to give notice **before** changing the meaning or the format. The operating rules have yet to be issued by a committee [@decreto13201, art. 29 and 50]. Until then, and outside government, that item still depends on somebody asking. This is a reading by this lesson, and not legal advice.

## Neighbours that share the subject
- [aula:contrato] turns what was confirmed into a file a machine can test. Here we are before the file.
- [aula:acordoescrito] deals with writing down an agreement between people; [aula:sla], with promising a level of service.
- [aula:evolucao] looks after what to do when the change arrives without notice.
- [aula:donos] and [aula:papeldado] discuss who should be the owner. Here the owner already exists, or somebody needs to find out that there is none.
- [aula:fatofonte] keeps track of where each statement came from, over time.

# imagine
## The note does not clean the water
The scene at the well gets the main point right: an open tap does not answer the questions. It hides three things.

**The neighbour may not know.** They have used the water to wash the yard for ten years. They never needed to know whether it is fit for lettuce. Yours is the first question of its kind, and the honest answer is "I don't know, let us find out".

**The note says what they believe.** Signing that the water is treated does not treat it. A glass taken to a laboratory checks what the note states. Confirmation and testing are different jobs, and you want both.

**The neighbour gains a problem.** Before the note, they had a well. Afterwards, they have a well and a garden that depends on it. If they decide to empty the well in August, somebody will complain with a piece of paper in hand. Before you find their delay in signing strange, look at what you are asking for.

# preveja
## "I saw it arrive at 7am on two days"
Noemi wrote "seems to be 7am" on the strength of two observations. How much are two worth?

::: teorema What $n$ successes in a row allow you to claim
Suppose the file arrives by 7am with the same chance $p$ each day, independently. If it arrived on time on $n$ days out of $n$, the smallest $p$ that is not ruled out with 95% confidence is $0.05^{1/n}$.
:::
::: demonstracao
If the true chance is $p$, the probability of $n$ successes in a row is $p^n$. A value of $p$ is ruled out when it would make what we saw too rare, that is, when $p^n < 0.05$. The boundary is $p^n = 0.05$, or $p = 0.05^{1/n}$.
:::

| Days in a row on time | Chance that cannot yet be ruled out |
|---|---|
| 2 | 22% |
| 10 | 74% |
| 30 | 90% |
| 59 | 95% |

Two days do not rule out a file that is late almost four times in five. And the sum is generous. It assumes equal days, and the day that matters for a monthly fee is the due date, when Finance reprocesses everything.

The question "what time does it arrive?" is answered in a minute by whoever schedules the delivery. Watching for two months gives a worse answer. **Ask about what somebody decided. Watch what nobody decides.**

## "If it were wrong, somebody would have said"
The second prediction treats silence as an answer. Timothy Vines and colleagues measured silence. They asked for the data behind 516 biology articles published between 1991 and 2011. Among those with an email address that seemed to work, half replied, and that half did not change with the age of the article [@vines2014, p. 4 and 5 of the manuscript]. What changed was something else: each year, the odds of the data still existing fell by 17%, and the odds of finding a working email address by 7% [@vines2014, p. 3 of the manuscript].

These are researchers replying to strangers, and not colleagues in a school. Two lessons carry over all the same. Half of the silence says nothing about the data. And a contact with a person's name ages: record the **role** and the team, with the name beside it.

Brazil's Civil Code also refuses to treat silence as consent as a general rule. Silence counts as agreement when circumstances or custom allow it and the law does not require an express statement [@codigocivil, art. 111]. Between teams, that custom can be created on purpose: "with no reply by Friday, I publish with the provisional label" is an agreed rule. "There was no reply, so I took it to be right" is not.

## "Whoever looks after the data knows what it means"
Amy Heger and colleagues asked 14 practitioners to document a dataset of their own. When they did not know an answer, they often left it blank or wrote that they were unsure, and did not go and find out [@heger2022, p. 340:18]. It is a single company, with machine learning data. It fits with Elias on the phone.

Their blank is information. Noemi was right not to fill it in herself.

# rodar
## Noemi's week, read again as a conversation with two halves
On the Friday of the first pass, the request went out. What happens when the answer arrives is still to be seen. Imagine that Elias writes: "it is what is still owed, go ahead and use it".

It looks like the end. Clark and Brennan would say it is halfway. A contribution has two phases: somebody presents, and the other party shows that they have understood [@clark1991, p. 129 and 130]. They observe that people change technique when the exact words matter. On being given a telephone number, a person **repeats** it. In the British calls to directory enquiries that they cite, this happened over 70% of the time [@clark1991, p. 138 and 139].

Noemi does the same, and repeats it with an example that could fail:

*"This is how I understood it: the family of enrolment 118 had a fee of £400, paid £150, and the column should show 25000, in pence. Is that right?"*

Elias looks at the row. It shows 40000. "Oh. Then it is the amount charged." The statement he had made in good faith, in writing and with his name, was wrong. It was the example that overturned it.

::: exemplo What changed on the sheet in three messages
**Friday.** Meaning: blank.

**Tuesday, 9am.** Meaning: "what is still owed", according to Elias. It looks ready.

**Tuesday, 9:40am.** Meaning: amount **charged**, in pence, checked on enrolment 118 by Elias and Noemi. What is still owed requires deducting the payments table, which is another source and calls for another sheet.
:::

Repeating costs little, and another trade has measured it. In three health organisations in the United States, the laboratory began to ask anyone receiving a critical result by phone to repeat it. In 822 calls, 29 errors appeared, 3.5%, all corrected on the spot. The average time, counting the request and the repetition, was 12.8 seconds per call [@barenfanger2004]. We read the abstract. The study counts errors of hearing, and ours is one of meaning. The gesture is the same: **a confirmation counts only once it has come back**. [aula:pedido] shows the same loop in emergency teams, with a case in which confirming too much gets in the way.

```svg alt="Noemi asks, Elias answers, Noemi returns it with an example and Elias notices the answer was wrong" legenda="Read from top to bottom. The first two arrows look like a complete confirmation. The error only shows at the third, when the answer comes back with numbers."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><circle cx="52" cy="62" r="20" fill="#facc15"/><path d="M22 112q30-34 60 0z" fill="#facc15"/><circle cx="348" cy="62" r="20" fill="#34d399"/><path d="M318 112q30-34 60 0z" fill="#34d399"/><text x="52" y="134" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">Noemi</text><text x="348" y="134" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">Elias</text><path d="M94 42H306M297 36l9 6 -9 6" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="200" y="33" fill="#6aaeff" font-size="15" text-anchor="middle">1. what is amount?</text><path d="M306 76H94M103 70l-9 6 9 6" fill="none" stroke="#34d399" stroke-width="3"/><text x="200" y="67" fill="#34d399" font-size="15" text-anchor="middle">2. what is still owed</text><path d="M94 110H306M297 104l9 6 -9 6" fill="none" stroke="#facc15" stroke-width="3"/><text x="200" y="101" fill="#facc15" font-size="15" text-anchor="middle">3. so 118 gives 25000?</text><path d="M306 144H94M103 138l-9 6 9 6" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="135" fill="#fb8b8b" font-size="15" text-anchor="middle">4. no, it gives 40000!</text><rect x="20" y="172" width="360" height="80" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="197" fill="#fb8b8b" font-size="15" text-anchor="middle">stop at step 2: the sheet is wrong</text><text x="200" y="222" fill="#34d399" font-size="15" text-anchor="middle">go on to 4: amount is what was</text><text x="200" y="242" fill="#34d399" font-size="15" text-anchor="middle">charged, in pence</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M94 110H306"/></circle></svg>
```

## What is it worth to wait three days?
Jonas asks how much the delay costs. It is a good question, and it deserves a sum. The figures are made up.

There are 240 calls. One family in four has already paid. If `amount` is what was charged, 60 families who are up to date get a call about payment. Each wrong call costs the school £40, between handling the complaint and apologising. Each day of waiting costs £150 in payments that come in later. The answer takes three days.

Let $p$ be the chance that the guess is wrong. Starting now costs, on average, $p \times 60 \times 40 = 2400\,p$. Waiting costs $3 \times 150 = 450$. Waiting pays off when
$$ 2400\,p > 450, \quad \text{that is,} \quad p > 0.1875. $$

Someone more than 81% sure of the guess would start today. So far, only the school's pocket has gone in. The family that paid on time and was called at lunchtime loses too, and was not in the room. If that nuisance is worth £60, each error costs 100, and the limit falls:
$$ 6000\,p > 450, \quad \text{that is,} \quad p > 0.075. $$

Now only someone more than 92% certain starts today. **The numbers are open to argument, and the shift in the limit is the point.** The decision flipped because a party that had not spoken entered the sum. It is the first pass's question, "who pays for the guess?", with a greater-than sign in the middle.

The sum also says when **not** to wait. If the dashboard is for Jonas to plan his week, the error costs a redone spreadsheet. The limit rises, and provisional is the right choice.

## A confirmation has a shelf life, and it can be worked out
Does March's answer still hold in September? If Finance announces every change, yes. If it announces them only sometimes, you need to reconfirm from time to time. How often?

::: teorema The interval that balances asking and being wrong
Suppose that **unannounced** changes happen at random, at a rate of $\lambda$ per day; that, after the first one, the data stays wrong until the next reconfirmation; that each wrong day costs $L$; and that each reconfirmation costs $c$. With interval $T$, the average cost per day is
$$ C(T) = \frac{1}{T}\left( c + L\left( T - \frac{1 - e^{-\lambda T}}{\lambda} \right) \right). $$
For small $\lambda T$, the best interval is about $T^{*} = \sqrt{2c / (\lambda L)}$.
:::
::: demonstracao
At time $t$ after a confirmation, the chance that an unannounced change has already happened is $1 - e^{-\lambda t}$. The expected wrong time in the interval is the integral of this from $0$ to $T$, which equals $T - (1 - e^{-\lambda T})/\lambda$. Add $c$ once per interval and divide by $T$.

For small $x = \lambda T$, $1 - e^{-x} \approx x - x^2/2$, and the wrong time is close to $\lambda T^2 / 2$. The cost per day becomes $c/T + \lambda L T / 2$. The derivative, $-c/T^2 + \lambda L / 2$, is zero at $T^2 = 2c/(\lambda L)$, and the second derivative, $2c/T^3$, is positive.
:::

::: experimento What a notice is worth
Two changes a year, £200 per reconfirmation, £50 per day of wrong data. Made-up figures.
```python rodar
from math import exp


def cost(days, rate, ask=200, wrong=50):
    bad = days - (1 - exp(-rate * days)) / rate
    return (ask + wrong * bad) / days


for announced in (0, 0.75):
    rate = 2 / 365 * (1 - announced)
    best = min(range(1, 400), key=lambda d: cost(d, rate))
    print(f"changes announced: {announced:.0%}")
    for days in (7, best, 365):
        print(f"  every {days:3} days: {cost(days, rate):.2f}")
```
:::

With no notice at all, the best choice is to reconfirm every 41 days. Asking every week costs almost the same as asking once a year: one overdoes the conversation, the other the error. When three changes in four are announced, the interval almost doubles, and the cost falls by half.

Take this result into the negotiation. Notice of change tends to be the last item on the sheet, and it is the one that saves most conversation **for both sides**. An owning team that gives notice gets fewer questions from you.

## A clock for silence, agreed beforehand
Noemi put a deadline in the request. What happens on each day of silence still has to be said, because deciding it in anger, on the tenth day, turns out worse. The table is the author's practice, and the days are for you to adjust.

| Day | What Noemi does | What she writes on the dashboard |
|---|---|---|
| 0 | asks, with an example and a deadline | "provisional; request sent to Finance" |
| 3 | changes channel: drops by or calls, once | the same |
| 5 | offers a way out: "if it suits you better, tell me who can answer" | "no reply so far" |
| 8 | takes **the decision**, and not the complaint, to whoever decides the use | "management chooses by day 10" |
| 10 | does what she announced on day 0 | the use that was authorised, and by whom |

Two phrases make a difference. In a report, "reply pending" describes a fact, and "Finance does not cooperate" describes a person who may be closing the month. And on day 8 the question for Paula is "may we call with this doubt?", which is hers to answer. "Can you make Elias reply?" turns the head teacher into a debt collector, and does not help if Elias does not know either.

The clock is fair only if Finance has known about it since day 0. A deadline revealed at the end is a trap.

# linhas
## Lines 1 to 4: the nine questions, and the mark that was missing
Noemi's sheet had four fields. A source that will decide something calls for a few more. The list below is the author's practice, in the order in which one answer tends to open the next.

| Question | What a good answer brings |
|---|---|
| 1. For which use, and who is affected if it is wrong? | the decision the data feeds |
| 2. Who answers for the meaning, and who for the technology? | two roles, with a name beside each |
| 3. What does each row represent, and in which unit? | a sentence that could be false |
| 4. What is left out? | cases the source does not record |
| 5. When does it arrive, and what happens when it is late? | a time that was decided, and not observed |
| 6. What may not leave, by law or contract? | fields and reason |
| 7. How do you get access to test and to production? | two separate requests |
| 8. How is a change announced? | channel, notice period and who receives it |
| 9. Who checks that the number matches, and against what? | a total worked out by another route |

The fourth is the most often forgotten, because a source does not show what it does not have. At the school, it would be the families with a full scholarship: they generate no fee, they do not appear, and the dashboard of "students with no debt" leaves them out without saying so.

Each answer carries one of three marks: **confirmed**, with who and when; **inferred**, with the reasoning; or **gap**. "Seems to be 7am" is inferred. The rule on line 5 of the first pass, blank or filled in, had two drawers for three things, and the inference fell into the drawer for answers.

The open standard for data contracts has sections for schema, quality, support, team and service level [@bitol2026]. It is a good destination for what has been confirmed. The mark for an inference is something you have to add yourself.

## The matrix shows what one answer unlocks
With several sources, the sheet becomes a row in a matrix. Here is the one for a fictional nature park, which wants a crowding dashboard to decide when to close a trail. The survey took three days.

```svg alt="Matrix of six sources by five conditions: 19 confirmed, 3 inferred and 8 gaps. The owner column is empty for counter, parking and weather" legenda="Each row is a source; each column, a condition. The marked column is the one that blocks: without an owner, nobody answers for the meaning or the notice."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="118" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">meaning</text><text x="180" y="26" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">owner</text><text x="242" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">time</text><text x="304" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">access</text><text x="366" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">notice</text><rect x="150" y="34" width="60" height="222" rx="8" fill="none" stroke="#facc15" stroke-width="3"/><text x="8" y="61" fill="#e6edf3" font-size="15" text-anchor="start">counter</text><rect x="92" y="40" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="118" y="61" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="154" y="40" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="180" y="61" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="216" y="40" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="61" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="40" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="61" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="40" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="366" y="61" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><text x="8" y="97" fill="#e6edf3" font-size="15" text-anchor="start">gate</text><rect x="92" y="76" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="118" y="97" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="154" y="76" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="180" y="97" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="216" y="76" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="97" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="76" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="97" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="76" width="52" height="30" rx="5" fill="#3b3413" stroke="#facc15" stroke-width="1.5"/><text x="366" y="97" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">~</text><text x="8" y="133" fill="#e6edf3" font-size="15" text-anchor="start">parking</text><rect x="92" y="112" width="52" height="30" rx="5" fill="#3b3413" stroke="#facc15" stroke-width="1.5"/><text x="118" y="133" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">~</text><rect x="154" y="112" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="180" y="133" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="216" y="112" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="133" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="112" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="133" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="112" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="366" y="133" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><text x="8" y="169" fill="#e6edf3" font-size="15" text-anchor="start">bus</text><rect x="92" y="148" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="118" y="169" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="154" y="148" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="180" y="169" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="216" y="148" width="52" height="30" rx="5" fill="#3b3413" stroke="#facc15" stroke-width="1.5"/><text x="242" y="169" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">~</text><rect x="278" y="148" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="304" y="169" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="340" y="148" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="366" y="169" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><text x="8" y="205" fill="#e6edf3" font-size="15" text-anchor="start">bookings</text><rect x="92" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="118" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="154" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="180" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="216" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="366" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><text x="8" y="241" fill="#e6edf3" font-size="15" text-anchor="start">weather</text><rect x="92" y="220" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="118" y="241" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="154" y="220" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="180" y="241" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="216" y="220" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="241" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="220" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="241" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="220" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="366" y="241" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><text x="70" y="284" fill="#34d399" font-size="15" text-anchor="middle">✓ confirmed</text><text x="205" y="284" fill="#facc15" font-size="15" text-anchor="middle">~ inferred</text><text x="325" y="284" fill="#fb8b8b" font-size="15" text-anchor="middle">? gap</text><text x="200" y="314" fill="#facc15" font-size="15" text-anchor="middle">3 owners open the way to 8 of the 11 gaps</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M180 36V254"/></circle></svg>
```

The tempting summary is "19 of 30 cells confirmed, 63% ready". It misleads in two ways. A source with four good cells and an empty meaning is not 80% ready: it is no use. And the empty cells do not weigh the same.

Read the columns. Three sources have no owner: the trail counter, the car park and the weather station. All three are pieces of equipment. Without an owner, nobody can answer for the meaning or for notice of change. Of the 11 cells that are not confirmed, 3 are about ownership and another 5 depend on it. **One appointment opens the way to 8 of the 11.** It is the first question to take to management, before the other three.

The method fits in one sentence: order the gaps by what each one stops you from asking, and not by how readily each can be answered. Answering ten effortless items gives a feeling of progress and leaves the dashboard stuck in the same place.

One caution about the matrix: it ages like any snapshot. Put the date in the title and, beside it, what has changed since.

## Line 5: a rule that accepts guesses invites guessing
The rule said "a blank field is pending". Think about what it teaches. Someone who leaves a blank, honestly, gets chased. Someone who writes "seems to be 7am" gets through. The rule rewarded the guess.

The correction has two parts. The check now requires a source and a date in every field that is filled in. And "I don't know" becomes an accepted answer, which does not count against the person who gave it. The 14 practitioners in Heger's study left blanks or noted their doubt [@heger2022, p. 340:18]. A sheet that treats both in the same way loses the second piece of information, which is the better one.

## Confirmed is not yet true
A confirmation says what the owning team **believes**. The data says what **is**. The two can disagree, and the four combinations call for different actions.

| | The data matches the statement | The data does not match |
|---|---|---|
| **There is a confirmation** | use it, and set the next review | go back with an example; one of the two has changed |
| **Only an inference** | luck or skill: ask for confirmation before you depend on it | the inference fell, and early |

The top right cell is Elias's. It is the most valuable one, because it teaches both teams something.

How do you check without knowing the source from the inside? Ask for **a total worked out by another route**. If Finance closes the month at £96,000 in its own system, the sum of your column has to explain that number, with the right unit. A total taken from the same file is no use: it repeats the error.

Ayoung Yoon interviewed 38 researchers who reuse other people's data, in public health and social work. Their trust went through phases. The initial one came from reputation and people they knew, **before** they opened the file. The second, provisional, came from examining values and documentation [@yoon2017, p. 949 to 952]. When something did not match, what restored trust was the answer of whoever had created the data. One person said they trusted more someone who admitted the error [@yoon2017, p. 953].

These are researchers, speaking from their own memory. For your next source, the study suggests an order: the owning team's good name is enough to start with, and not to finish with.

## Two sources that agree may be only one
A fictional honey cooperative wants to publish the average price paid to its beekeepers. It finds the number in the customer record, £31.40, and checks it against the board's spreadsheet: £31.40. Confirmed? Nobody asked who writes to the customer record. Every month, a program copies the value from the spreadsheet into it. The comparison put the spreadsheet in front of a mirror.

::: teorema Agreement with a copy tells you nothing
Let $A$ be a source and $B$ a copy of $A$. Whatever the chance that $A$ is right, observing $A = B$ does not alter it.
:::
::: demonstracao
If $B$ is a copy, $A = B$ always happens, whether $A$ is right or wrong. So $\Pr[A = B \mid \text{right}] = \Pr[A = B \mid \text{wrong}] = 1$. By Bayes' rule, the chance that $A$ is right after the observation equals the chance before it.
:::

With sources that were born apart, the same equality is worth a great deal. Two independent errors rarely land on the same number. That is why the ninth question on the sheet says "against what?", and the answer has to show the path of both numbers back to the point where they part. If they never part, you have one source. It is the author's practice to ask **who wrote it** before asking **who has it**.

## The source also has a source
Elias confirms `amount`. But `amount` comes from a table of discounts, maintained by whoever looks after scholarships. If each link in a chain is right with chance $q$, and the links fail independently, the whole chain is right with chance $q^k$. With $q = 0.95$ and three links, $0.95^3 \approx 0.86$. With eight, about $0.66$.

The sum is rough, because links tend to fail together. It helps you decide **how far to go**. Confirming every link brings you to a halt. Confirming only the last one leaves the risk hidden in another. A rule from this lesson: go as far as the link where a person types or decides the value, and confirm there. The links in the middle, where a machine copies, are checked by count and sum. [aula:catalogo] shows how to find that path.

# quebre
## The definition was published, and it aged
In July 2020, the daily numbers of COVID-19 deaths in England were not falling as they were in neighbouring countries. Two professors, Yoon Loke and Carl Heneghan, went to read **how** the public health body counted. The list of people who had tested positive was compared, every day, with the central register of patients. If the person had died, they went into the count. The time since the test did not matter, nor did the cause. By that definition, they wrote, nobody in England could ever recover from the disease [@loke2020].

The government asked for an urgent review. On 12 August, the four nations of the United Kingdom adopted a shared measure: deaths within 28 days of a positive test. The announcement cites the concerns of academics from the centre that published the text [@dhsc2020].

The case is a good one because nobody hid anything, and almost all the faults in this lesson appear in it.

- **The meaning was written down.** People who used the number every day had not read it. Having documentation and having understood it are different things.
- **The definition had a reason.** The body's director explained that it was chosen to avoid underestimating deaths at the start of the epidemic [@dhsc2020]. In March, with few people recovered, counting too many was a small error. In July, with many, it no longer was. The definition stayed the same, and the world changed around it.
- **The new measure makes a choice too.** According to the official analysis, 88% of deaths occurred within 28 days, and 96% within 60 or with the disease on the certificate [@dhsc2020]. The cut-off loses people, and the announcement created a second series, at 60 days, to show it.

The two professors' text states that it was not peer reviewed, and the announcement comes from the people correcting themselves. For your sheet, we draw one line: under "holds until", also write **which change in the world would overturn this definition**. "While there are few old cases" would have called somebody in May.

## The data was born for something else
William Hersh and colleagues gathered the cautions for reusing electronic health records in research. One of them applies to any source: many data have been transformed for a purpose that is not yours, and the most common case is **billing**. They cite a practice in Texas where billing data identified 22.7% of the patients with one kind of cancer and 52.2% of those with another. With other sources and a classifier, this rose to 59.1% and 88.6% [@hersh2013, caveat 3].

Billing was not wrong. It answers "what do we invoice?". Nobody asked it who is ill.

Go back to the school. The fees table exists to issue invoices. That is why `amount` holds what was charged: the invoice needs it. Had Noemi started with "what do you use this table for?", the answer about the meaning would almost have come by itself. It is the cheapest question on the sheet, and the one that looks least technical.

## Three messages with no reply
*3 November. Damaris to Igor:* "Hi, Igor! I need written confirmation of what the trail counter records. Could you answer the nine questions on the sheet?"

*9 November:* "Hi, Igor, did you manage to look? I can't publish the dashboard without it."

*13 November, copied to the director:* "Igor, third attempt. I need the formal confirmation by Monday."

Pedra Fina Park, the people and the numbers are made up. On the public holiday of 20 November, the viewpoint trail fills up. The limit is 220 people at once. The year before, with too many people on the walkway, a visitor fell and broke her arm. Tadeu, the head ranger, wants the dashboard so that he knows when to close the gate.

Damaris already has an explanation for the silence: Igor does not cooperate.

### What the silence was saying
She goes to the workshop on Monday, without the sheet. Igor has a gate in pieces on the floor. The conversation yields four facts that none of the messages had asked for.

- **The counter is not his.** He installed it three years ago, as a favour, on a test computer. It never appeared on anybody's list of duties.
- **He does not know the answer.** He thinks the device counts every passage, in both directions. "But I'm not going to write *I think* in a formal confirmation."
- **Writing has a price.** If the dashboard is wrong and somebody gets hurt, the paper will have his name on it, with a date. The copy to the director confirmed the fear.
- **His manager, Marilda, has two people for 60 pieces of equipment.** She asked that nobody take on a new commitment.

Catherine Connelly and colleagues studied the act of hiding knowledge from someone who asks for it. They found three forms: being evasive, giving a reason for not telling, and playing dumb. All three grew with **distrust** [@connelly2012]. We read the abstract. From a distance, Igor seemed to fit the first. Up close, he was not even hiding: knowledge was missing, time was missing and there was risk to spare. One of the people interviewed by Heger described the same fear from the other side. They wanted documentation so that nobody would be afraid of working with data and ending up before a disciplinary committee over one mistake [@heger2022, p. 340:14]. The paper that protects the reader can expose the writer.

```svg alt="A pair of scales tips towards answering, which weighs with becoming the owner, signing for the risk and losing time; silence hardly weighs anything" legenda="For Igor, answering weighs more than silence. Damaris did not push the pan: she took weight off it, with an hour together and a shared signature."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M200 60v170M150 232h100" stroke="#a9b7c6" stroke-width="5"/><path d="M70 92L330 62" stroke="#a9b7c6" stroke-width="5"/><circle class="pulso" cx="200" cy="77" r="7" fill="#facc15"/><path d="M70 92l-52 92h104zM330 62l-52 92h104z" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M14 184h112q-14 24-56 24t-56-24z" fill="#4b1f24" stroke="#fb8b8b" stroke-width="2"/><path d="M274 154h112q-14 24-56 24t-56-24z" fill="#123a2e" stroke="#34d399" stroke-width="2"/><text x="76" y="24" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">if he answers</text><text x="322" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">if he stays silent</text><text x="8" y="228" fill="#fb8b8b" font-size="15" text-anchor="start">becomes owner</text><text x="8" y="247" fill="#fb8b8b" font-size="15" text-anchor="start">signs the risk</text><text x="8" y="266" fill="#fb8b8b" font-size="15" text-anchor="start">loses time</text><text x="392" y="202" fill="#34d399" font-size="15" text-anchor="end">waits for the</text><text x="392" y="221" fill="#34d399" font-size="15" text-anchor="end">next message</text></svg>
```

### An hour at the gate
Damaris offers to swap the sheet for an hour together, with a clipboard. On Tuesday, from 10am to 11am, they count 38 people going in and 26 coming out. The device shows 64. Igor was right: it counts both directions.

"So we divide by two," says Tadeu, relieved. The previous Saturday, the device had shown 412 by midday. Half is 206, below the limit of 220.

Damaris redoes it with the proportion they saw. Of every 64 passages, 38 were entries: $412 \times 38/64 \approx 245$ entries. People who had already left still have to be deducted, and some leave by another gate, which has no counter. The number of people **on the trail** does not come out of this device. The meaning was confirmed, and the confirmation showed that the data does not answer the question.

It was a Wednesday, with the holiday on Friday. There were three ways out.

**Use the half, labelled "estimate".** Tadeu gets a number for the holiday. The label does not hold anybody back on a walkway, and the number is wrong on the dangerous side.

**Go up to the director and demand an owner.** It is legitimate, and one day it will be necessary. In two days, it would produce a name chosen in a hurry. Igor would learn that a frank conversation turns into an order.

**Count by hand on the holiday and treat the device as what it is.** Two rangers, one at each gate, with radios. The dashboard shows passages, under that name, and does not show crowding.

They took the third. Two rangers gave up the lake patrol for a day, and Tadeu told management so in writing. Damaris delayed the dashboard by a month and was told that "data never delivers". And the counter's sheet came out like this:

::: exemplo A sheet Igor agreed to sign
**What it records:** every passage through gate 1, in both directions. Confirmed by Igor and Damaris in a joint count, 17 November, one hour.

**What it does not record:** people leaving by gate 2. Whether small children are counted: **we do not know**.

**Good for:** seeing at what times traffic rises. **Not good for:** knowing how many people are on the trail.

**Who answers for it:** nobody yet. Marilda takes the request for two hours a month to the December meeting. Until then, the dashboard carries this notice.

**Holds until:** 31 December, or until somebody touches the device.
:::

Compare it with the request of 3 November. The sheet has a "we do not know", a "nobody yet" and a "not good for". They are the three things Igor did not dare to write in a formal confirmation, and the three Tadeu needed most.

### Whoever depends has less power, and can use it well
Damaris needs Igor, and Igor does not need her. [aula:inverter] introduces the theory that reads power as dependence. The weaker side tends to try two things: insisting, or calling someone bigger. Both spend the relationship. There is a third, the one that worked here: **lowering the price of answering**. She swapped nine questions for one hour, took on half the work and shared the signature.

This has a limit. If Marilda says no in December, kindness has run its course, and the question goes up: "does the park want to decide safety with a device nobody looks after?". Going up **with** Igor and Marilda, and not over their heads, is the subject of [aula:escalar2].

::: exercicio The first message, again
Rewrite the message of 3 November. You do not yet know anything Damaris found out in the workshop. Use up to six sentences.
:::
::: solucao
One version: *"Hi, Igor. I am helping Tadeu decide when to close the trail on the holiday, on the 20th, and I heard that you installed the counter at the gate. I don't know whether it is yours or whether you only helped; if it belongs to somebody else, tell me who. I would like to understand what it counts, and 'I don't know' already helps me. I can drop by the workshop tomorrow, for 15 minutes, and I will write down what I understood myself for you to correct. If it can't be done by Friday, I will tell Tadeu that the number is no use for this holiday, with no trouble for you."*

**Marking, 0 to 5.** Says which decision it serves and who is affected (1). Does not assume he is the owner (1). Makes "I don't know" a good answer (1). Takes work off him, instead of sending a sheet (1). Says what happens without a reply, with no threat (1). Lose two points for copying the director on the first message.
:::

**One step up.** A specialist sees that the park's problem was not one counter, and looks for the other equipment installed "as a favour": that is what feeds dashboards without anybody knowing. The person in charge reads the three messages and their own name copied on the last. The director asked for "the dashboard live by the holiday", and nobody said that the request included an owner, two hours a month and a new device at gate 2. The director found out on Wednesday because somebody went to the workshop. Next time, there is a question to ask first: "which things without an owner does this dashboard depend on?".

## On the other side of the counter
Change chairs. You look after the table, and eleven requests for confirmation arrived this month. Each has its own sheet, with different names for the same questions. Answering them all takes two days. What looked like care is, seen from there, a queue.

One of the people interviewed by Heger summed up what they wanted documentation for: to stay out of trouble and stop being interrupted [@heger2022, p. 340:14]. Both motives are legitimate, and the second is the one that moves somebody with too much to do.

Three measures help an owner, and each has a cost.

- **One published sheet, with a date, and a place to challenge it.** The twelfth request becomes an address. It costs upkeep: an old sheet that looks new is worse than none.
- **A list of who depends on it.** Without one, you have nobody to tell about a change, however much you want to. It costs asking people to register, and some will not. Brazil's federal decree requires a record of requests and decisions [@decreto13201, art. 34], and it serves as a model.
- **The right to say no.** "This table is no good for deciding safety" is a complete answer. It costs facing somebody who has already announced the dashboard.

For the person asking, the consequence is to look before asking. If the sheet exists, start with it and ask only for what is missing. And offer something the owner does not have. Users see errors that producers do not: a well-made notice, with a row and an example, pays back part of the time you took.

## When asking in writing does damage
This lesson's advice has a study against it, and it is worth hearing. Deepak Malhotra and Keith Murnighan ran two experiments with contracts. When the contract was **binding**, people attributed the other party's cooperation to the contract, and not to the person. Once the contract was removed, trust fell sharply. With non-binding contracts, cooperation was considerable and trust held up better [@malhotra2002]. We read the abstract. It is a laboratory, among strangers.

The bridge to our case is this lesson's. A record that **describes** ("this is how we understood it, correct us") seems to sit on the side of the non-binding contract. One that **demands** ("confirm formally by Monday") seems to sit on the other. The text can be almost the same. Start with the first. Keep the second for when a deadline, money or risk justifies it, and say why.

::: limite Where this lesson does not reach
In this search we found no study that measures how many errors a written confirmation from the owning team prevents in company dashboards. The argument rests on neighbouring trades: science, health, the laboratory. A source bought from a supplier follows a contract, and the conversation goes through whoever manages it. And there is data you should not ask for, however perfect the sheet turns out: [aula:umpedido] deals with that.
:::

# agora
## Exercises, from the sheet to the qualifying exam
::: exercicio 1. Confirmed, inferred or gap?
Mark each line on the sheet of a chess club that receives entries from another team: (a) "the date is in Brasília time; all of yesterday's entries fell between 8am and 10pm"; (b) "category: under-14, under-18, adult; Lia, from the office, 2 March, looking at three forms with me"; (c) "a cancelled entry vanishes from the table; the former analyst told me"; (d) "notice of change: to be agreed".
:::
::: solucao
(a) Inferred, with reasonable grounds. Ask whether the server records in another time zone and converts.

(b) Confirmed: it has a role, a date and an example. How long it holds is still missing.

(c) A gap with a clue. The former analyst no longer answers for the source, and what they remember may have changed. It is the most dangerous of the four, because a cancellation that vanishes alters any count without leaving a trace.

(d) A gap. "To be agreed" describes an intention.
:::

::: exercicio 2. Write it so that it could be false
Turn these into statements that an example could overturn: "the data is up to date"; "the address is reliable"; "the table has all the members".
:::
::: solucao
One version of each: "at 8am, the table contains every payment recorded up to 11:59pm the day before"; "the address is the last one the person declared, and nobody checks it with the post office"; "each row is a member whose fee is paid or up to 90 days late; people who left do not appear".

The second is less handsome than "reliable", and far more useful. Anyone about to send a recorded letter now knows what can go wrong.

Test: for each sentence, say which row you would look for to prove it is a lie. If you cannot, rewrite it.
:::

::: exercicio 3. What do you take to management first?
A dashboard depends on four sources. Missing are: the meaning of A; production access to B; who owns C; who owns D; notice of change for C; the meaning of D; notice of change for D. Somebody already answers for the meaning of A, and is back from holiday in a week. Access to B depends on a form. Management has ten minutes. What do you take?
:::
::: solucao
The owners of C and D. They are two gaps that block three others: the notice for C, and the meaning and the notice for D. With the two appointments, five of the seven are either solved or have somebody to answer them.

Access to B does not need management: send the form today. The meaning of A has a date. Taking all seven in the order they came up would spend the ten minutes on the two that are already moving.
:::

::: exercicio 4. What an hour of counting is worth
In the joint count, 38 of the 64 passages were entries. On Saturday, the device showed 412. (a) Estimate the entries with a 95% range, assuming each passage is an entry with the same chance, independently. (b) Does the range cross the limit of 220? (c) Which assumption worries you most?
:::
::: solucao
(a) The proportion is $38/64 \approx 0.594$. The standard error is $\sqrt{0.594 \times 0.406 / 64} \approx 0.061$. The range for the proportion goes from $0.474$ to $0.714$, and that for entries from about 195 to 294.

(b) It does. An hour confirms **what** the device counts, and does not estimate well **how many**. They are two questions, and the second needs more hours, on different days.

(c) That the proportion is the same all day. From 10am to 11am people arrive; at 4pm they leave. The range you worked out does not even see that error. It assumes the error does not exist.
:::

::: exercicio 5. How much doubt makes waiting worthwhile?
A cinema chain is going to send a voucher to people who "did not go to the cinema this year", using another team's database. There are 5,000 people. If the database counts only purchases at the counter, 1,500 will receive an £8 voucher they did not need. Waiting for confirmation takes two days and delays a campaign that brings in £900 a day. (a) From what chance of error is waiting worthwhile? (b) What changes if the message says "we have missed you" to someone who went last week? (c) Is there a third way out?
:::
::: solucao
(a) The error costs $1500 \times 8 = 12000$, and the wait, $1800$. Waiting is worthwhile when $12000\,p > 1800$, that is, $p > 0.15$.

(b) A cost enters that the chain does not see in its spreadsheet: the person notices that the cinema does not recognise them. If each case is worth another £4, the limit falls to $1800/18000 = 0.10$.

(c) Yes. Send today only to people who appear in **neither** of the two sources you already have, or send to 200 people and look at the replies. Reducing the size of the error changes the sum as much as reducing its chance.
:::

::: exercicio 6. Qualifying exam: the river seen by another company
The civil defence team of a fictional town wants to send an automatic alert to mobile phones when the river passes 4 metres. The level comes from a sensor belonging to a power company, upstream. Facts: (1) a 2019 document says the measure is in metres above sea level, minus a constant; (2) a technician at the company says, by phone, that it is the height above the river bed; (3) the two readings differ by 1.2 metres; (4) the company's legal team replies in writing: "data supplied without warranty"; (5) the same technician says, in confidence, that last month the sensor froze twice and repeated the last value for hours; (6) the heavy rains begin in 20 days; (7) the town hall has announced the alert for next month; (8) there are two people on the project.

Say what you confirm, with whom, in what order, and what you put live in 20 days.
:::
::: solucao
**What is hidden in the request.** An automatic alert has two possible errors. Not warning can kill. Warning for nothing, a few times, teaches the town to ignore it. The 1.2 metre difference leads to one or the other, depending on who is right.

**The unit is settled by measuring.** Do not choose between the document and the phone call. Ask to go to the sensor with the technician and a gauge, and note the device's reading and the gauge's in the same minute, on two days with different levels. Two points show the constant, and whether it is constant. Record it with a date and both signatures.

**The sensor that freezes changes the design.** An identical value for hours in a swollen river is suspicious. The rule: with no variation for a time agreed with the technician, the system says "no reading", and never "normal".

**The confidence.** Go back to the technician: "I need this information in the project; would you rather tell them, or shall I ask the company for the failure history, without saying where the idea came from?". Staying silent is not an option, because people live on the bank.

**"Without warranty" is an answer.** It means the company does not accept answering for the use. Take it to the town hall: either an agreement is negotiated, with notice of failure and of change, or the town installs its own sensor. The legal text is for somebody qualified.

**In 20 days.** A person on duty receives the sensor's notice, looks at a second source, such as the gauge on the bridge or a phone call, and decides on the alert. The automatic version waits until after a season of comparison. To the town hall: "the alert will be live, with a person in the middle; the automatic one follows when we know how often it is wrong".

**Marking, 0 to 10.** Settles the unit by measurement, and not by authority (2). Treats the repeated value as a failure (2). Puts a person in the path and says for how long (2). Handles the confidence without exposing anyone or staying silent (2). Reads "without warranty" as a real limit and takes it to whoever decides (1). Weighs both errors (1). Anyone who takes the more cautious reading, warns earlier and carries on without going to the river stays below 5.
:::

## A research project that fits in one semester
**Question.** Does asking the owning team to correct an example find more errors of meaning than asking them to fill in a sheet?

**Method.** Choose 20 tables used by teams that do not own them. Draw lots: ten get a blank sheet and ten get the "return with an example", in which the using team writes what it understood and one case with numbers. Then a third person checks each statement against the source.

**Data.** Number of wrong statements found, time spent by those who answer, days until the answer and how many came back blank.

**Threats to validity.** Twenty tables show only large differences. Users may choose examples they already know will work. One owning team talks to the next, and the groups mix. Response time depends on the week: spread the requests across the calendar.

**Care.** The result is about the tables and the way of asking. Do not publish which team made most errors. With that ranking, the next round would come back entirely blank.

# lembrar
## What is firm, and what is a bet
**Proved here, with the assumptions written down.** How much $n$ successes in a row allow you to claim. The interval that balances asking and being wrong. That agreement with a copy tells you nothing. The first two assume equal, independent days, and real life has month-end closing.

**Measured by others, in other trades.** Half of the researchers with a working email address replied to a request for data. Repeating aloud found an error in 3.5% of a laboratory's calls. Neither measures your company.

**Reported in interviews.** Nithya Sambasivan and colleagues heard 53 artificial intelligence practitioners. In 20.8% of cases there was a chain of problems born from a lack of documentation between organisations. One of them lost four months of medical robotics data collection, because a description was missing and collaborators changed the schema without understanding the context [@sambasivan2021, p. 8 and 9].

**The author's practice and this lesson's choices.** The nine questions, the three marks, the order by what each gap blocks, the clock for silence and the return with an example.

**How far we read.** Of the 16 works in this lesson, five were read only in the abstract. They are marked in the sources.

## The debate: generate the description or ask people?
::: debate Should documentation come from the code or from conversation?
**From the code.** Stephany Oliveira, at the Federal University of São Carlos, in Brazil, studied how to generate documentation for data models inside the development cycle itself, and compared tools that do so. The argument is strong: what is written by hand ages, and what comes out of the code follows the change [@oliveira2024]. We read the abstract. The practitioners heard by Heger also asked for as much automation as possible [@heger2022, p. 340:1].

**From conversation.** The code knows that `amount` is an integer. It does not know that it is what was charged, or that scholarship students are left out. The data creators' advantage described by Pasquetto is precisely what is not written down [@pasquetto2019].

**Where each side wins.** Type, actual arrival time, dependencies and date of last change: from the code. Meaning, the use the data is good for and what it leaves out: from people. A good sheet has both parts and shows which is which. Whoever automates the second half gets a fluent sentence, with the face of a confirmation and the origin of a guess.
:::

## Open questions
::: aberto How long does a confirmation remain true?
The interval theorem asks for the rate of unannounced changes, and almost nobody knows it. To estimate it, keep each confirmation with its date and redo them all every three months, for a year. The share that fell, divided by the time, gives a first rate. Threat: the second question may be answered by copying the first.
:::
::: aberto Does a draft written by a model help or numb?
A team can receive a finished text, generated from the table, and only correct it. This lowers the price of answering, which was Igor's problem. It also makes it tempting to approve without reading. A feasible test: plant one error of meaning in each draft and count how many are corrected, comparing with drafts written by colleagues.
:::

## What would make this lesson change its advice
- If the source already publishes a tested contract, with an owner and notice, the sheet becomes a five-minute check.
- If the data changes several times a day and the use tolerates error, confirm the rule that produces it, and not the values.
- If a study shows that the return with an example finds no more errors than the blank sheet, keep the shorter one.
- If the rules under the 2026 decree bring a period and a form for announcing changes, revise the section on the law.

## Five questions for Monday
1. Which data from another team does your most important work depend on, and where is it written what that data means?
2. Who said so, when, and is that person still there?
3. Which field on your sheet is a well-written guess?
4. Whom did you ask for a confirmation that costs more to give than you imagined?
5. Who depends on data of **yours** without your knowing?
