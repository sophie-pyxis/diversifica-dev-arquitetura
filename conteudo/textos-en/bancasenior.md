# ideia
## The panel asks the same question in three languages
Iracema, Rufino and Damião look at the same 47 minutes in July. Each carries a different fear, and the question comes out in the language of that fear.

| Who | What they answer for | What they fear | How they ask |
|---|---|---|---|
| Iracema, operations | The crews on the street and the public | Someone being hurt in an outage, and her explaining it on television | "Will it happen again?" |
| Rufino, finance | The money | Paying twice for the same promise | "What did it cost, and what changed in the bill?" |
| Damião, tech lead | The neighbouring system, which uses the same map service | Inheriting a fragile design | "Why did nobody test it?" |

The table is this lesson's, and the people are invented. It serves for a quick exercise before any panel: write down who will be there and the headline each person does not want to read. The questions almost write themselves.

::: definicao Defending a piece of work
Upholding a claim in the face of questions, while handing those who ask the means to disagree: the figure, its origin, the option turned down and the point where your knowledge ends.
:::

Notice that "winning" does not appear. A panel in which nobody changed anything, neither those who asked nor the one who answered, was a show.

## What an oral exam measures, and what it confuses
Medicine has long used panels to decide who may practise a speciality, and it distrusts them. Muhammed Memon, Gordon Joughin and Breda Memon reviewed the practice and raised serious doubts about three things: whether the panel measures what it claims to, whether another panel would give the same mark and whether it is fair to those who trained in another country. Their conclusion proposes fifteen conditions for the format to work [@memon2008].

Take that to your next panel, on either side of the table. The mark mixes what you know with how much you sound the way people expect. If you are assessing, the same question for everyone and a mark written before the discussion already separate part of it. If you are being assessed, bear in mind that a poor result has more than one explanation.

## The same outage yields different lessons depending on who is in the room
Jonathan Sillito and Matt Pope talked to people who analyse software incidents. Several said that the lesson drawn from a failure is built in conversation: another group, or the same group on another day, would reach different conclusions. One company deliberately held more than one meeting about the same case, with different people in each [@sillito2024, p. 4].

That changes what to expect of the panel. Noemi arrives with seven actions agreed by the team. Iracema, who was not in that conversation, may think an eighth is missing. It is no attack on the work done. It is another person, with another view. The best thing that can happen on a practice panel is to leave with an action nobody had thought of. That time, it was one about closed windows, told further on.

## What stays with the neighbouring lessons
The method of training with a mock panel, with what research says about comments and marks, is in [aula:simulado]. The five things "I do not know" can mean, in [aula:naosei]. Telling a mistake of your own, in [aula:historiaserro]. Trick questions, in [aula:pegadinha]. The file this panel has read, in [aula:dossiesenior]. What stays here is the panel of someone who answers for a running system: the worst day, the figures known by heart and a colleague's name in a director's mouth.

# imagine
## The quay judges the fisherwoman by what she tells first
**Where it holds.** There is one patch, and each person sees something else in it. The fisherwoman who opens with "nobody was hurt" can speak of timber and money afterwards. If she opens with the timber, the crewman's mother hears nothing more.

**Where it misleads.** The three people on the quay are entitled to different answers, and none of them is going to give a mark. On a panel, they talk to one another once you leave. Whatever you say to one will be told to the others. The order may change with who asks; the facts may not.

**What it hides.** Someone is missing from the quay: the crewman at the helm when the boat struck. If the owner asks "who was at the helm?", the fisherwoman will be answering in his absence.

# preveja
## "Whoever speaks with certainty convinces more"
They do, until the first mistake. Elizabeth Tenney and colleagues ran two experiments with testimony. Those who spoke with confidence seemed more credible. When a mistake came to light, the confident person lost more than the one who had shown doubt, and could end up below them [@tenney2007]. Listeners seem to judge whether your certainty **matches** your accuracy.

On a systems panel, the mistake comes to light at once, because Damião does the sums. The practical advice is to grade. "I am certain: 47 minutes." "I believe so, and I have not measured it." "I do not know." Three different tones for three degrees of knowledge. If every sentence comes out in the same tone, the first to fall takes the others with it.

## "Taking the blame settles it"
It depends on what is in doubt. Peter Kim and colleagues compared apology and denial after a breach of trust. Apologising worked better when the failing was one of **competence**. When it was one of **integrity**, denial worked better in their studies; and if evidence of guilt appeared later, the apology had been the better course [@kim2004].

July was a failing of competence: a test was missing. Owning your part is fitting. The study gives nobody leave to deny a true failing of honesty. What it warns is that an apology that is too broad, "it was all my fault", may make the panel wonder what else there is. State the exact size.

## "They talk it over and reach the right mark"
Two studies of group assessment are a disappointment. In Finland, two different panels judged the same 65 research funding proposals. Agreement between the panels was low and stayed the same, with or without the discussion: using the average of the marks given separately would have served as well [@fogelholm2012].

Timothy Hofer and colleagues asked 13 doctors to assess patient records, talk in pairs and assess again. Within each pair, agreement rose a great deal, from 0.46 to 0.71 on one of the questions. Between different pairs, it hardly changed: from 0.36 to 0.40 [@hofer2000]. Talking brings together those who talk. That does not mean it brings them closer to the truth.

For those who assess, the consequence fits in one rule: **each person writes the mark before opening their mouth**. For those assessed, a consolation with grounds: another panel, on the same day, might have decided otherwise.

## "I have already rehearsed it in my head"
In your head, nobody interrupts. William Low and colleagues gathered 14 studies, with 394 people, in which athletes and police officers trained under pressure on purpose. Compared with those who trained without it, they did better when the pressure came, with a medium effect [@low2021]. Almost all the studies measured the result straight after the training, and only one measured again weeks or months later [@low2021, p. 11 of the manuscript].

That is sport and policing. The step to a panel is this lesson's inference. Even so, the message is useful: training more times with nobody watching and training with three colleagues keeping a straight face are different things.

# rodar
## How many people need to give a mark?
Suppose a candidate deserves 3.4 on a scale from 0 to 5, and the panel passes people from 3 upwards. Each person gets the mark right half of the time; a quarter of the time they give one point less, and a quarter, one point more. These are this lesson's guesses. The marks are given separately, and the average counts.

```python rodar
from fractions import Fraction as F
from itertools import product

errors = {-1: F(1, 4), 0: F(1, 2), 1: F(1, 4)}
deserves, cut = F(34, 10), 3


def fails(people):
    total = F(0)
    for case in product(errors, repeat=people):
        chance = F(1)
        for e in case:
            chance *= errors[e]
        if deserves + F(sum(case), people) < cut:
            total += chance
    return total


for n in (1, 3, 5):
    print(f"{n} marking: fails her {float(fails(n)):.0%} of the time")
```

One person alone would fail the candidate one time in four. Three, one in nine. Five, one in eighteen.

```svg alt="Three bars: with one person marking, 25 per cent of unfair failures; with three, 11 per cent; with five, 5 per cent" legenda="Each bar is the chance that the average falls below the cut-off by bad luck, in this lesson's model. The largest drop comes between one person and three. All of this holds only if each mark is given without hearing the others."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">chance of failing someone who should pass</text><path d="M40 190H380" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><rect x="60" y="67.49999999999999" width="72" height="122.50000000000001" rx="5" fill="#fb8b8b"/><text x="96" y="59.499999999999986" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">25%</text><text x="96" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="600">1 person</text><rect x="170" y="136.59" width="72" height="53.410000000000004" rx="5" fill="#facc15"/><text x="206" y="128.59" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">11%</text><text x="206" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="600">3 people</text><rect x="280" y="163.197" width="72" height="26.803" rx="5" fill="#34d399"/><text x="316" y="155.197" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">5%</text><text x="316" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="600">5 people</text><text x="200" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">people marking, without talking first</text></svg>
```

Two caveats change how to use the sum. It assumes **independent** errors. If Iracema, who is in charge, speaks first, the other two marks move towards hers, and three people come to be worth almost one. And it assumes that a true mark exists. When people disagree because they value different things, the average hides a conversation that needed to take place.

Noemi does not control how many people will be at the table. She can ask, beforehand, how the decision is made. The question is legitimate, and the answer tends to improve the process.

## The opening, written out and commented
Seventy seconds, five sentences. On the right, the job each one does.

| What Noemi says | What it is for |
|---|---|
| "Lookout takes reports of a smell of gas to the street crews within a minute." | Whoever has never heard of it knows what is at stake |
| "It receives forty reports a day. In the past year, 9 in 14,600 were late. We accept up to 14." | A figure with a name, and the ruler beside it |
| "When I arrived, nobody knew how to restore the database. Today four people do, in 50 minutes." | What changed, and does not depend on her |
| "Six of the nine late reports are from 14 July. I approved the change that caused it. That is what I want to talk about." | It chooses the hard question and states her own part before being asked |
| "What I have not solved is the night with a crew that is new to the town." | It shows the limit, and offers a conversation she wants to have |

What was left out was chosen too: the technology, the size of the team, the years of service, the thanks for the opportunity. If anyone wants to know, they will ask.

Look at the fourth line. It takes the surprise out of the panel and puts Noemi in the place of the one who leads. The price is that there is no going back: after that sentence, July is the subject. At a hostile table, agree with Solange beforehand whether that is really what you want.

## Twenty minutes, with what goes on underneath
**Minutes 0 to 2.** "Lookout takes reports of a smell of gas to the crews within a minute. In the past year there were 14,600 reports, 9 of them late. I chose to talk about July, because six of those nine come from a single day." Noemi spoke for seventy seconds. She left room for the first question, and in doing so chose what it would be.

**Minute 5.** Rufino: "Nine hundred more a month on copies. Why?". She says how much could be lost before, how much can be lost now and who decided. He writes down Celeste's name. Afterwards, he asks her.

**Minute 8.** Damião: "Two approvals and no test". It is the hardest question for Noemi, because it is the one she asked herself at home. She does not hurry. "Each of us saw the other's approval and assumed. The second signature reassured us both and added nothing."

**Minute 11.** Tobias's name. That is in the next part.

**Minute 14.** Iracema: "And if I need to cut one person from the rota?". The question is not about July. It is about April's budget, and Noemi is the first person to learn of it. She answers with what happens to the nights, and not with indignation.

**Minute 15.** The "I do not know". **Minute 20.** The no.

Between one minute and the next there were silences of three or four seconds. Noemi remembered them as endless. Damião, asked afterwards, did not remember any.

# linhas
## Eight questions, three answers to each
Each excellent answer fits in forty seconds. Read the weak one aloud: almost all of them sound good.

### 1. Iracema: "why did you take nine minutes to tell the Emergency Centre?"
- **Weak (1).** "It all happened very fast, the team was focused on solving it." It describes a mood and hides a choice.
- **Good (3).** "I began by looking for the fault. I should have told them sooner." It is true and complete, and stops there.
- **Excellent (5).** "I began by looking for the fault, because I wrote that part and thought I would solve it in a minute. Today the first step in the script is the call. In the two small failures since then, the Centre knew in under two minutes." It brings the reason without using it as an excuse, what changed and the proof that it did.

### 2. Rufino: "nine hundred a month for a copy that is hardly ever used. Is it worth it?"
- **Weak (1).** "Safety has no price." It does, and he has the invoice in his hand.
- **Good (3).** "Before, we could lose a day of reports; now, 30 minutes."
- **Excellent (5).** "The difference, on the worst day, is from forty reports to fewer than one. Celeste decided it was worth it, with the table of three prices. If she wants to go back to six hours, we save part of that and may lose ten." It puts the choice with whoever owns it and shows that there is a middle ground.

### 3. Damião: "what if the map supplier goes down now, while we are talking?"
- **Weak (1).** "Since July, that no longer happens." The supplier did not sign that sentence.
- **Good (3).** "Lookout goes into the mode without maps and carries on delivering."
- **Excellent (5).** "It goes into the mode without maps by itself within thirty seconds, and the crews get the address in full. We test it with every change. What I have not solved: a crew new to the town takes longer without the route. For that, I have nothing good yet." The last sentence is the one Damião will repeat.

### 4. Iracema: "the other person was Tobias, wasn't it?"
- **Weak (1).** "It was, but he is new, poor thing." It gives him away and belittles him in one go.
- **Good (3).** "The record has both names, mine and someone else's. The problem was the rule."
- **Excellent (5).** "The names are on record. What worries me is something else: any pair would have done the same, because the rule let each assume that the other had tested. We changed the rule. If you like, I can show you how it works today." It denies nothing, points at nobody and offers the director something better than a name.

### 5. Iracema: "if I cut one person from the night rota, what happens?"
- **Weak (0).** "That is out of the question, it would be absurd." It closes the conversation with the person who holds the pen.
- **Good (3).** "We would be left with two people, half of the year each."
- **Excellent (5).** "With two, each is on standby every other week. One case of flu leaves the night with a single person, as it used to be. If the cut is necessary, the option I would examine is promising less at night: only reports of gas wake anyone. That has to go through Celeste. Would you like me to bring both sums?" It takes her problem seriously and shows the price without a threat.

### 6. Damião: "what do you regret in Lookout's design?"
- **Weak (0).** "Nothing, I would do it all again." Nobody who has maintained a system for years believes it.
- **Good (3).** "I tied the delivery of the report to the map service."
- **Excellent (5).** "I tied the delivery of the report to the map, four years ago. At the time the crew came from out of town and needed the route. The reason ended, and the tie remained. I could have reviewed it the year before last, when the crew changed." It shows that the decision had a reason, and when it stopped having one.

### 7. Iracema: "did any of those late reports make things worse for someone?"
- **Weak (0).** "No, not at all." She has not checked. If it is false, it is the sentence that will come back.
- **Good (3).** "I do not know. Nobody was hurt."
- **Excellent (5).** "I do not know, and I should. I know that nobody was hurt and that the longest delay was 11 minutes. The street crew knows whether a house was exposed for longer. I will ask Adão tomorrow and write to the three of you by Thursday." An "I do not know" well said has four pieces: what is known, what is not, who knows and by when.

On Thursday, she wrote. One house had spent eleven extra minutes with its windows shut and an elderly woman inside. She was well. The Centre's rule changed because of that answer: callers are now told to leave the house **before** the report is recorded. The question she did not know how to answer was the most useful one of the panel.

### 8. Damião: "who can see a customer's address today?"
- **Weak (1).** "Only those who need to." Every badly kept system in the world answers like that.
- **Good (3).** "Nine accounts, reviewed every month with security."
- **Excellent (5).** "Nine accounts of people and one of a program. There were fourteen when I arrived, and five belonged to people who had left. Mirtes and I review them on the first working day of the month; she tells me when someone leaves. The weak spot is a tablet lost on the street: we can block it, and that depends on the crew telling us." The figure, the routine, who else looks after it and where it still leaks.

## The sheet of figures, and what each one means
You need few by heart. What brings people down is knowing the figure and getting its name wrong.

| Figure | What it is | What it is **not** |
|---|---|---|
| 99.94% | Reports delivered within a minute, in the year | Time up |
| 47 minutes | How long the outage lasted | How long people waited |
| 11 minutes | The longest delay of one report | The average delay |
| 50 minutes | The time of the last rehearsed return | A promise for any day |
| 14.5 thousand | October's bill | The average for the year |

The third column is the one Damião will explore, and rightly. Practise saying the name before the value: "reports on time: 99.94".

## The panel's rubric
| Mark | What is heard |
|---|---|
| 0 | Denies, invents or blames someone absent |
| 1 | Speaks well and leaves nothing to check |
| 2 | Brings a fact, without saying what it shows |
| 3 | Answers what was asked, with a fact and with their own part |
| 4 | Adds what changed and the limit of what they know |
| 5 | Gives whoever asked the means to disagree or to decide |

Give the mark per answer, and not for the overall impression. Write it before talking to the others at the table. A senior's panel with four answers at 3 and one at 5 is a good panel.

## Forty-five minutes to train with three colleagues
1. **Roles (5 min).** Each colleague draws one: whoever runs operations, whoever pays, whoever builds the neighbouring system. They write the headline they fear. A fourth person, if there is one, only watches the clock.
2. **Opening (2 min).** You speak. Nobody interrupts.
3. **Questions (15 min).** Each role asks two questions of their own. One, agreed in secret, has to be about someone absent. Another, about something you have no way of knowing.
4. **Marks in silence (3 min).** Each person writes the mark for each answer and the **exact sentence** that justified it. You assess yourself too.
5. **Conversation (15 min).** Start with the answer on which the marks disagreed most. That is where there is something to learn.
6. **One change (5 min).** Choose one answer and do it again aloud. Only one.

The seventh step is yours, alone: the questions you could not answer become a list with dates. The training must have real pressure, and that gives nobody leave to humiliate. Agree beforehand on the word that stops everything.

# quebre
## After the panel, there is a conversation nobody asked for
Noemi did not say the name. Even so, Iracema already knew it: her question had the answer inside. On the way out, Noemi went to Tobias's desk.

"They asked who else approved July's change. I said that it is on record and that the rule was the problem. I think Iracema knows it was you. I wanted you to hear it from me, today."

Tobias went pale and then asked: "should I talk to her?". They thought it through together. He preferred to send Iracema, with copies to Noemi and Solange, a short message about the test he himself had written in August. He became the person who had fixed it.

Telling Tobias had a cost: he slept badly. Not telling him would have had a greater one, on the day the conversation reached him by another route. And there is a third interested party. Iracema learnt, without anyone giving her a lesson, that in that team a name is not handed over and information is not hidden.

::: debate Is it honest to protect the name?
**Yes.** The name does not help prevent the next outage, and the absent person is unable to explain. Whoever points once teaches the team not to tell.

**No.** A director is entitled to know who did what in the system she runs. "It is on record" can be an elegant way of sending your superiors to look it up, and always protecting the same people is unfair as well.

The limit this lesson suggests: **always** say where the information is, and say the name when it changes what needs doing. If the person acted in bad faith, hid something or did it again, the channel is another one, with their knowledge and with whoever deals with such things. Never on a panel, by surprise.
:::

## A question with the wrong answer inside
"Since you don't test your changes, how do you vouch for the rest?" Rufino meant no harm. He heard that July was a missing test and concluded that there are no tests.

Answering the "how do you vouch" accepts the premise. Objecting in a wounded tone, "we do test", loses the point. The way through has three steps: correct in one sentence, give the fact, answer what was true in the question. "We test every change. In July, one path was missing from the list: running without maps. How do I know that no other is missing? I do not know for certain; every three months, someone from outside the team tries to find one. The latest find was in November."

Notice that she asked the hardest question herself. That works only when there is an answer.

## Halfway through a sentence, you notice you got the figure wrong
At minute 6, Noemi said that the bill had fallen by "almost 4 thousand". At minute 9, while Damião was speaking, she remembered: 3.5, and 1.4 of that was the supplier's discount.

There are three ways out. Keep quiet and hope. Correct it later, in writing. Correct it there. The third looks the worst and is usually the cheapest: "before I answer, I need to correct something I told Rufino. It is 3.5 thousand, and 1.4 of that was the supplier's discount. What came from our decisions is less than I implied".

It costs ten seconds and a hot face. In return, all her other sentences gain in value, because the table now knows what she does when she is wrong. It is the same behaviour that this step's third sign asks for after an incident, in miniature and live.

A correction in writing will do when you notice only at night. Send it the next day, to everyone who heard, and not only to whoever asked.

## Some things are not answered there, even when you know them
A panel has more ears than it seems, and is sometimes recorded. Two questions call for a refusal, with a way forward.

**"What security flaws does Lookout still have?"** There is one, under repair. "There is an item open with Mirtes. I will not describe it here; she can tell whoever needs to know."

**"At which address was the eleven-minute delay?"** That is a customer's data. "It was in the Palmeiras district. The address is in the system, and the Centre can show it to whoever needs it."

The form is the same: acknowledge that the information exists, say that this is not the place and point to who decides. Refusing without pointing the way looks like hiding.

## A no comes in three forms, and each calls for a question
The practice panel ends with a "not this time", because that is the part nobody rehearses. Noemi received three versions, one from each person at the table.

**Iracema: "I am not confident yet."** It is a no about risk. The question that helps: "what would you need to see, and by when?". If she is able to answer, there is a way. If not, it is a different no, and it is worth finding out which.

**Rufino: "it does not fit in this year's budget."** It is a no about the post. Insisting on your own qualities here is answering the wrong question. "When is the budget discussed again, and who takes the request?"

**Damião: "I liked it, and I thought the answer on the design was weak."** It is the best of the three: it has a place and a size. "What answer would have convinced you?" And pen in hand.

In none of the three cases did Noemi argue. Defending yourself against a no, on the spot, turns the assessor into an opponent. She thanked them, asked, took notes and requested a date for coming back to it. Later, on her own, she was angry. That is part of it too, and it goes better on a walk than in an email.

## What to do when the panel is a bad one
Not every table asks in good faith, and not every difficult person is in bad faith. Some interrupt out of anxiety, and some use the chair to settle an old quarrel with Solange.

- **Serial interruption.** "May I finish this sentence? The figure is still to come." Once, calmly. After that, it falls to whoever is chairing.
- **A question outside work**, such as family plans, age or origin. You do not need to answer. "I would rather stay with the system." Write down what was said, and go to human resources if need be.
- **The joke about your accent, your clothes, your manner.** The silence of those at the table is an answer too. If you are sitting on the other side, it is your turn to speak.

None of this has anything to do with knowing systems, and it weighs on the result. Whoever sets up the panel can prevent a good part of it: the same order of questions, one person with the task of chairing, marks written separately. A survey of 671 people who assess grant proposals shows that 68% considered the chair's work very useful, and that several comments linked it to a balanced discussion [@gallo2020].

## Learning answers by heart is the most expensive way to train
The "excellent" answers in this lesson have a flaw: they are Noemi's. Whoever learns them by heart will use forty perfect seconds on a question that was not asked. Damião notices by the second sentence.

What is worth learning by heart is little: the five figures with their names, the date of the last return and the first sentence of the opening. The rest is trained as conversation. Ask people to put the same question in three ways. If the answer comes out the same all three times, you are reciting.

# agora
## Exercises
::: exercicio The headline nobody wants to read
Choose a real panel you may face: an interview, a review, a meeting with whoever pays. List three people or roles. For each, write the headline they fear and the question that grows out of it.
:::

::: solucao
Check it with three tests. Does the headline speak of the person's world, and not of your system? ("Works halted for lack of parts", and not "response time rises".) Would the question sit well in their mouth, in their vocabulary? Does at least one of the three questions leave you without an answer today? If none did, you chose the questions you like. Show the list to someone who knows one of the people, without asking for secrets about them.
:::

::: exercicio When three are worth one
In the model of the marks, three people fail the candidate 11% of the time. Now suppose that the first to speak is the boss and that the other two always copy her mark. What is the chance? And if only one of them copies?
:::

::: solucao
If both copy, the three marks are the same one, and the chance goes back to that of one person: 25%.

If only one copies, the average is $(2a + b)/3$, with $a$ the boss's error and $b$ the independent person's. The candidate falls when $(2a+b)/3 < -0.4$, that is, $2a + b \le -2$. With $a=-1$, any $b \le 0$ will do, which has a chance of $3/4$: that is $1/4 \times 3/4 = 3/16$. With $a = 0$, it would take $b \le -2$, which is impossible. Total: $3/16 \approx 19\%$, between 11% and 25%.

The lesson for the process is cheap: marks written beforehand, and the person of highest rank speaks last.
:::

::: exercicio The question about the cut
Go back to question 5. Iracema insists: "so you are saying you don't accept the cut?". Answer in up to four sentences.
:::

::: solucao
From 0 to 5, one point per item: (1) it declines the "accept or not" frame without irony; (2) it recognises that the decision is hers; (3) it repeats the main effect in one sentence; (4) it says what you would recommend; (5) it offers something with a date.

One version: "You decide, and I make whatever is decided work. With two people, the present promise for the night does not hold up. Between cutting the person and keeping the promise, I would cut the promise, together with Celeste. I will bring both sums on Wednesday". If you wrote "I make it work" and do not believe it, take it out. Promising to cover the gap with your own nights is the answer that pleases most and hurts most.
:::

::: exercicio Qualifying case: assess this panel
A candidate, Wagner, answers for the queue-ticket system of a fictional health centre. Question: "why was the system down on Monday?". Answer: "It was down for two hours. The update ran at the busiest time because I scheduled it for 8 am, and the colleague who reviews was on holiday. We served people with a paper sheet. Now the update runs at 9 pm. I do not know how many people gave up the queue, and that bothers me". The director of the centre gives him 2: "he seems insecure". The head of IT gives him 5: "he was honest". What mark do you give, and what do you say to each of the two?
:::

::: solucao
**The mark (up to 2 points).** Between 3 and 4 holds up. In favour: size, his own part, what changed and the limit. Against: the colleague on holiday appears as part of the explanation without being needed, and he does not say who could answer about the queue and when.

**To the director (up to 1 point).** Ask for the sentence that sounded insecure. If it is "that bothers me" or "I do not know", show that these are the fourth item of the rubric. If it was the tone of voice, that is not in the rubric and must not enter the mark.

**To the head of IT (up to 1 point).** "Honest" describes the person. Which sentence gave the director the means to decide? Perhaps the new time. The "I do not know" with no date holds the mark below 5.

**What nobody asked (up to 1 point).** What happens if the 9 pm update fails and the centre opens at 7 am? Or who answers at 9 pm. A good person on the panel would put the question to Wagner before discussing the mark.
:::

## A small study, with your own team
**Question.** Does asking each person to write the mark before the discussion change the final decision? **Method.** In the team's mock panels, for three months, alternate by lot: in half, marks written beforehand; in the other half, straight to discussion. The answers are recorded, with permission, and assessed later by two outsiders. **Data.** The distance between the table's mark and the outsiders'. **Threats.** Few panels; people learn over time and the practice leaks from one group to the other; and the outsiders' mark can be wrong too.

# lembrar
## What is firm and what is a bet
**Firmer.** Different panels give different marks to the same thing. Talking brings together those at the same table and, in the two studies cited, did not improve agreement with other tables. Being wrong with great confidence is costly to credibility, in experiments.

**Reasonable.** That training under pressure helps on a panel, by analogy with sport and policing. That owning your part, to the right size, repairs trust after a technical failing.

**This lesson's bet.** The marks from 0 to 5, the eight answers and the way of treating Tobias's name. They are practices defended with arguments, and not with measurements.

**How far we read.** Of the eight works in this lesson, five were read only as abstracts: Memon, Tenney, Kim, Fogelholm and Hofer. That is most of them, and so we kept to what the abstract states.

## One step up
**A specialist or tech lead** will face the same table with another question at its centre: "what does your team decide when you are away?". There, the excellent answer to "who made the mistake?" is no longer hers: it is a rule the team wrote. See [aula:bancaespecialista].

**Those who run the company** should listen to the recording of minute 11. Iracema asked a short question, with the answer built in, about someone who was not there. She did not want to punish anyone. She wanted to know whom to trust. From where she sits, the sentence lasted three seconds. In the team, it was repeated for a month. People with power ask in a louder voice than they imagine. "What allowed this?" costs the same breath as "who was it?" and gives back a better system.

And the sum about the marks is hers as well. If Iracema speaks first, the panel of three becomes a panel of one, and the company thinks it has heard three people.

## For Monday
A card, with two sides.

| Front: by heart | Back: what I do not know yet |
|---|---|
| What the system is for, in one sentence | |
| The target, with the name of the measure | |
| The worst day: how long it lasted, who suffered, my part | |
| What changed, and the proof | |
| What I would do with less money | |

Ask a colleague to put two questions to you today, in the coffee queue. One from the card and one from outside it. Write on the back what you did not know, with the name of who knows and a date. The back is the side that is worth the panel.
