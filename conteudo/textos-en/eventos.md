# ideia
## Two questions separate the three messages
"Event-driven" describes how a message travels. It does not say what the message claims, or what it expects from whoever receives it. To separate the school's three messages, two questions are enough.

1. **What does the sentence do?** Does it report a fact or ask for an action?
2. **Can the receiver work with it alone?** Or must they go back to the source?

::: definicao Notification, state transfer and command
Let $m$ be a message and $c$ a consumer with a task $T$.

- $m$ is a **command** when it asks $c$ to do something and the sender needs to know whether it was accepted.
- $m$ is a **state transfer for $c$** when it reports a fact and brings everything $T$ requires, added to what $c$ already keeps.
- $m$ is a **notification for $c$** when it reports a fact and $T$ still requires asking someone something.
:::

Notice the words "for $c$". The names *notification* and *state transfer* do not describe the message on its own. They describe the pair formed by the message and its reader. "Student 7 has changed address" is a notification for Ravi, who needs the street. For a dashboard that counts changes per month, the same sentence is complete. The dashboard adds one and stops. This relative definition belongs to the lesson. It explains why two teams look at the same message, give it different names, and are both right.

The practical consequence is immediate. You cannot decide what goes in a message by looking only at the publisher. You need the list of who listens and what each one's task is, the fourth line of the sheet in the first pass.

```svg alt="Grid with two axes. Vertically, tells a fact or asks for an action. Horizontally, still has to ask or already enough. Notification sits in tells and has to ask; state transfer sits in tells and is enough; command fills the whole bottom row" legenda="The top row splits in two according to what the reader still lacks. The bottom row does not split: in a request, what matters is the receiver's answer, in green."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="146" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">still has to ask</text><text x="312" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">already enough</text><text x="8" y="78" font-size="15" fill="#a9b7c6" text-anchor="start">tells</text><text x="8" y="190" font-size="15" fill="#a9b7c6" text-anchor="start">asks</text><rect x="66" y="38" width="158" height="84" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="145" y="70" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">notification</text><text x="145" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">“she moved”</text><rect x="234" y="38" width="158" height="84" rx="10" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="313" y="70" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">state</text><text x="313" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">“Oak Lane, v. 2”</text><rect x="66" y="138" width="326" height="84" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="229" y="170" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">command</text><text x="229" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">“replace the badge”, and waits</text><text x="229" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">the top row depends on who reads</text></svg>
```

## Four vocabularies for the same three things
The names change from author to author, and the differences show what worried each of them.

**David Garlan and Mary Shaw**, in 1994, called the style *implicit invocation*. Its main disadvantage, for them, is losing control: whoever announces does not know who will react, cannot rely on the order and does not know when the reactions have finished. They also noticed the problem of content. Sometimes the data goes with the event; at other times a shared repository is needed, and performance becomes a serious matter [@garlan1994, p. 10]. The choice between telling and bringing the data was already there.

**Gregor Hohpe and Bobby Woolf** separated three forms of message. The command message invokes something in another program [@hohpewoolf2003, p. 145]. The document message passes data and lets the receiver decide what to do with it [@hohpewoolf2003, p. 148]. The event message announces a change, and in it timing matters more than content: many events are empty [@hohpewoolf2003, p. 152].

**Martin Fowler**, in 2017, reported on a meeting where experienced people realised they were saying "event" for different things. He separated four patterns. Two are the ones in this lesson, notification and state transfer. The other two are keeping events as the source of truth and separating reads from writes [@fowler2017]. They have their own lesson, [aula:sourcing]. The command appears in his text as the contrast and the trap.

**The CloudEvents specification**, from the foundation that looks after Kubernetes, draws the border somewhere else. Events represent facts and therefore carry no destination. Messages convey intent and go from a source to a given destination [@cloudevents].

| In this lesson | Hohpe and Woolf | Fowler | CloudEvents |
|---|---|---|---|
| notification | event message | event notification | event with little data |
| state transfer | document and event in one message | state transfer | event with data |
| command | command message | command, sometimes in disguise | message with intent and destination |

The table is an approximation made by the lesson. Its second row hides an open question. For Hohpe and Woolf, a message that announces the change and already carries the new state is a document and an event at once. They weigh the two modes: carrying the data pays when every listener wants it, and is wasteful when many ignore it; announcing and waiting to be asked needs more channels and more traffic [@hohpewoolf2003, p. 152-153].

Yet the book gives opposite advice for the two halves of that mixture. For the event, guaranteed delivery tends to help little, and an expiry date can help a great deal [@hohpewoolf2003, p. 152]. For the document, delivery is what matters, and expiry probably has no use [@hohpewoolf2003, p. 148]. On those pages we did not find which one applies to the mixture. In Ravi's case, the lesson answers: the document's advice applies. A notice that expired and was discarded would leave the wrong street in place for ever.

Both pieces of advice are right, about different messages. "The temperature is now 21 degrees" loses its value when the next reading arrives. "Student 7 has moved" stays valid until it is applied. The question that settles it: **if this message is lost, does the next one repair the damage?** If so, prefer speed and an expiry date. If not, delivery needs a guarantee, and the subject moves to [aula:entrega] and [aula:sqs].

Kleppmann draws the same line with another example: losing a periodic sensor reading matters little, because another soon follows; losing an event that is being **counted** leaves the count wrong [@kleppmann2017, p. 442]. The dashboard from the start of this lesson, which adds up changes per month, belongs to the second group. The thinnest message of all, which was complete for it, is also one that must not vanish. Size and the importance of delivery are separate questions.

## Telling and asking are different acts, and linguistics already knew it
The border between fact and request was studied far from computing. John Searle proposed, in 1976, a classification of what we do when we speak. Two of his five classes are useful here: *assertives*, which commit to the truth of what they say, and *directives*, which try to get someone to act. One of his criteria is the direction of fit between words and world [@searle1976].

Applied to messages, the criterion becomes a test, and the application is the lesson's own. When the sentence and reality disagree, **which one is wrong?**

- "Student 7 has moved to Oak Lane", and she has not. The *message* is wrong. You repair the message, with another fact that corrects it.
- "Replace the badge of student 7", and the badge is still the old one. The message is not wrong. It is the *world* that has not yet complied.

The test catches the difficult case from "Break it on purpose". "Violin 12 needs to come back" has the form of a statement. If the violin is still out a month from now, nobody will say the sentence was false. They will say nobody did what it asked. It is therefore a request.

The same analysis shows what each message owes its sender. A statement asks for no reply. A request opens a conversation, and the conversation has states: accepted, refused, done, expired. "Line by line" draws that conversation.

The idea has already been used to build programs. In 1986 Terry Winograd proposed designing systems for work from language as action, with an example taken from nursing in a hospital [@winograd1986]. The objection came soon after, from the anthropologist Lucy Suchman, and is told in [aula:resumoreuniao]: whoever defines the categories gains power over those who are fitted into them. Between programs the objection weighs little, because a program takes no offence at being classified. It returns when the command reaches a **person**. "Replace the badge", with a deadline, a status and automatic reminders, organises the day of someone in the library. Whoever designs the message decides whether that person can answer "refused" without paying for it. The application to messages is the lesson's.

## Who pushes and who pulls is another decision
One doubt gets mixed up with the three messages and still needs separating: who takes the first step in delivery. At the school, the office **pushes**. The same notice could sit in a list, and each system could **pull** it when it wanted.

DICT, the directory of keys for Pix, Brazil's instant payment system, uses the second form. Institutions read a list of notifications, in pages of up to 200, with a marker showing where they stopped. The window is 7 days [@dictapi]. An institution that was down for an hour comes back, asks from the marker and has lost nothing. One that was down for ten days has lost something, and the documentation lets it know that beforehand.

The FHIR health standard recalls the price of pulling: queries when nothing has changed, repeated connections and devices that have to wake up to ask [@fhir2023]. Whoever pushes pays another price: they must know the address of every listener and keep trying those who do not answer.

| | Push | Pull |
|---|---|---|
| Who controls the pace | the source | the receiver |
| Cost when nothing changes | none | one question per interval |
| Who remembers where it stopped | the source or the queue | the receiver |
| A listener that was down | the source keeps trying until it gives up | reads again within the window |

The two decisions are independent. You can push a notice, push a state, pull a notice or pull a state. A team that says "our problem is thin events" sometimes has a problem of pace, and changing the content will not solve it. The opposite also happens. Log systems, in which the consumer pulls and keeps its position, are in [aula:logkafka].

## What stays in the neighbouring lessons
This lesson deals with the *meaning* and the *content* of messages. The rest of the subject already has a home.

| Question | Lesson |
|---|---|
| How does a queue take slow work out of the response? | [aula:fila] |
| How do you set up a queue, a topic and a failure rule? | [aula:sqs] |
| How does the log keep and order messages? | [aula:logkafka] and [aula:chave] |
| What do you do with a repeated message? | [aula:idem] |
| How do you publish without losing the fact? | [aula:outbox] |
| What do you do with the message that always fails? | [aula:dlq] |
| Which business fact deserves to become an event? | [aula:eventodominio] |
| Who sees the whole process? | [aula:sagatempo] |
| Call an API or announce with an event? | [aula:sincassinc] |
| How do you draw each kind of arrow? | [aula:assincc4] |

# imagine
## The note gets the intention right and hides three costs
The three notes on the fridge get the essential part right: the paper is the same, and the expectation changes. Whoever reads "Rui, buy milk today" knows a reply is due. Whoever reads "we are out of milk" can get on with life.

The kitchen hides three things. The first is **distance**. Whoever reads "we are out of milk" opens the fridge and checks, for free. In a system, checking costs a question to another program, which may be slow or down. That is the question that "Watch it unfold" turns into a sum.

The second is **shelf life**. The note with the brand and the price is still on the door in March, with January's price. Nobody updates it, and it does not say that it has aged. Every state transfer creates one of those notes in each system that keeps it.

The third is the **audience**. In the kitchen, whoever writes knows everyone who reads. In an architecture, the attraction is not having to know. That is why the note for Rui cannot be pinned to a board where there may be no Rui at all.

# preveja
## Counting questions is the right start, and it usually stops too soon
On the sheet, only the first message forces anyone to ask. The answer is right for that moment. Three hasty predictions tend to follow from it.

**"So bringing the data is always better."** It depends on how many times the data will be used before it changes again. An address that changes once a year and is used every week deserves to be copied. A bus position that changes every second and is looked up twice a day does not. The next part gives the exact number at which the scales tip.

**"So a notification decouples more, because it carries less."** It carries less data and creates more dependency. Patrick Eugster and others sum up what publishing and subscribing separates: the parties in space, in time and in synchronisation [@eugster2003]. See what happens to each separation when the receiver has to ring back.

| Separation | State transfer | Notification with a question |
|---|---|---|
| Space: not knowing the other | kept | lost: you need the address of the source |
| Time: not having to be up together | kept | lost at the moment of the question |
| Synchronisation: not standing and waiting | kept | lost: whoever asks waits |

The notice arrives decoupled, and the task stays coupled. The reading of the table is the lesson's. It also shows the reverse: state transfer ties the two sides at another point, the **format** of the data. If the office renames "street" as "thoroughfare", sheet music and finance break.

**"So the command is the coupled one, and events are free."** The command names its recipient, and that dependency shows in the drawing. The event's dependency is hidden in whoever listens. If Ravi stops listening, nothing tells the office.

## People who do this for a living hesitate too
Rodrigo Laigner and others, including researchers from the State University of Rio de Janeiro, studied questions asked by practitioners on Stack Overflow. They started from more than 8,000 questions about microservices and analysed 628 by hand [@laigner2024, p. 1, 8]. Doubts about **how to model the event** accounted for 19.71% of all the challenges found. One of the examples quoted is exactly the one in this lesson: send only the identifier, or send the data too [@laigner2024, p. 26].

The group compares this with databases. The relational model has a theory that helps you predict the effect of a design. For events, they say, design is still an open problem [@laigner2024, p. 26].

Read the number with care. Whoever asks in a forum is someone who got stuck, not a sample of all teams. The group itself recognises that the single source is a threat to validity [@laigner2024, section 6]. The study shows where people stumble. It does not show how often systems fail because of it.

# rodar
## The tipping point between telling and bringing the data
The story of Oak Lane fits into a model with four letters. A record changes, on average, $\lambda$ times a month. A consumer uses that record, on average, $\mu$ times a month. The notice takes $h$ bytes. A question costs $q$ bytes on top of the answer, and the state takes $S$ bytes.

In state transfer, each change carries $h + S$ to each consumer, whether they use it or not. In notification, the consumer marks its copy as old and asks only **when it is about to use it**. It asks at most once per change.

::: teorema Tipping point
Assume independent uses and changes, each in a Poisson process. In bytes per consumer, notification costs less than state transfer exactly when
$$ \frac{\mu}{\lambda} < \frac{S}{q} $$
:::

::: demonstracao
After a change, the next use arrives after an exponential time with rate $\mu$, and the next change after an exponential time with rate $\lambda$. The probability that the use arrives first is $p = \mu / (\lambda + \mu)$. Only in that case is there a question.

The average cost per change is $h + p(q + S)$ for notification and $h + S$ for state transfer. The first is lower when $p(q + S) < S$. Substituting $p$ and multiplying both sides by $\lambda + \mu$, which is positive:
$$ \mu(q + S) < S(\lambda + \mu) \iff \mu q < \lambda S \iff \frac{\mu}{\lambda} < \frac{S}{q} $$
:::

Read the result in words. On the left, **how many times the data is used between two changes**. On the right, **how many questions would fit in the space of one state**. Data that is small and much used: bring it along. Data that is large and little used: send a notice.

The program compares the formula with a random draw, for a state of 2,000 bytes and a question of 1,000. The sizes are invented. The predicted tipping point is $2{,}000 / 1{,}000 = 2$ uses per change.

```python rodar
import random


def simulate(uses, changes, draw, rounds=20_000):
    before = 0
    for _ in range(rounds):
        next_use = draw.expovariate(uses)
        next_change = draw.expovariate(changes)
        before += next_use < next_change
    return before / rounds


notice, question, state = 300, 1_000, 2_000
draw = random.Random(7)
print("uses per   exact    drawn    bytes    bytes")
print("change     chance   chance   notice   state")
for uses in [0.1, 0.5, 2, 10]:
    p = uses / (uses + 1)
    measured = simulate(uses, 1, draw)
    short = notice + p * (question + state)
    print(f"{uses:7}{p:9.2f}{measured:10.2f}{short:9.0f}{notice + state:10}")
```

With 2 uses per change, the two designs tie at 2,300 bytes. Below that, the notice saves. Above it, the notice spends more, and the spending grows precisely at the source, the piece that must not slow down.

```svg alt="Chart of bytes per change against uses per change. The state line is flat at 2,300. The notice curve starts at 300, rises and crosses the line at 2 uses per change, reaching about 3,027 at 10" legenda="The blue line is the state: it costs the same, used or not. The yellow curve is the notice with a question. To the left of the crossing, telling is cheaper; to the right, bringing the data is."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M52 24V214H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52 84.6H372" stroke="#6aaeff" stroke-width="3" stroke-dasharray="9 5"/><polyline points="52.0,197.1 58.4,169.0 64.8,148.9 71.2,133.8 77.6,122.1 84.0,112.8 90.4,105.1 96.8,98.7 103.2,93.3 109.6,88.6 116.0,84.6 122.4,81.1 128.8,78.0 135.2,75.2 141.6,72.8 148.0,70.6 154.4,68.6 160.8,66.7 167.2,65.1 173.6,63.5 180.0,62.1 186.4,60.8 192.8,59.6 199.2,58.5 205.6,57.5 212.0,56.5 218.4,55.6 224.8,54.7 231.2,53.9 237.6,53.2 244.0,52.5 250.4,51.8 256.8,51.2 263.2,50.6 269.6,50.0 276.0,49.5 282.4,49.0 288.8,48.5 295.2,48.0 301.6,47.6 308.0,47.1 314.4,46.7 320.8,46.3 327.2,46.0 333.6,45.6 340.0,45.2 346.4,44.9 352.8,44.6 359.2,44.3 365.6,44.0 372.0,43.7" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="116" cy="84.6" r="7" fill="#34d399"/><path d="M116 92.6V214" stroke="#34d399" stroke-width="2" stroke-dasharray="3 5"/><text x="52" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="116" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="212" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="372" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="46" y="89.625" font-size="15" fill="#a9b7c6" text-anchor="end">2.3</text><text x="46" y="202.125" font-size="15" fill="#a9b7c6" text-anchor="end">0.3</text><text x="368" y="108.625" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">state</text><text x="368" y="32.625" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">notice and question</text><text x="126" y="196" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">equal at 2</text><text x="212" y="260" font-size="15" fill="#e6edf3" text-anchor="middle">uses per change (height in kB)</text></svg>
```

::: limite What the sum leaves out
It measures bytes. It does not measure the wait of whoever asks, the work of the source in answering, the care needed by a copy of personal data or the damage done by an old copy. And it assumes the late question. If the consumer asks **as soon as the notice arrives**, as Ravi did, then $p = 1$ and the notice always carries more bytes than the state: $h + q + S$ against $h + S$.
:::

The same sum answers the school's constraint, which was not to slow the office down. With the late question, each record receives from each consumer, per month, an average number of questions equal to
$$ \lambda p = \frac{\lambda \mu}{\lambda + \mu} \le \min(\lambda, \mu) $$
There are never more questions than changes, nor more questions than uses. Take invented numbers: 400 records, 10 consumers, one change every 10 months and 4 uses a month. With no notice at all, asking on every use, the office answers $400 \times 10 \times 4 = 16{,}000$ questions a month. With a notice and a late question, about 390. With the state in the message, none. The notice already solves almost 98% of the problem. If load at the source is the only complaint, the remaining 2% may not be worth ten copies of personal data. The average, though, hides the moment when everyone asks together, and that comes up shortly.

The last sentence in the box deserves a pause. Telling and asking at the same moment is the most common notification design, and it is the only one that always loses in this sum. It is justified only by another reason: permission, confidentiality or the need for the current value.

## A case where hardly anyone used the data
The left side of the chart exists in production. The Facebook team described, in 2013, how it kept in-memory copies in front of its databases. When a piece of data changed, the system ordered the copy to be *deleted*, not updated. The stated reason is that deleting can be repeated without harm [@nishtala2013, p. 386]. In another section, the group measures that only 4% of the delete orders found any copy to delete [@nishtala2013, p. 390].

If each order had carried the new value, about 96% of that transport would have replaced no copy at all. The inference is the lesson's. An order to delete a copy is a notification in its leanest form: "what you have is old".

The web reached a similar conclusion. Pei Cao and Chengjie Liu compared three ways of keeping copies of pages: giving them an expiry date, asking on every use and announcing changes. Announcing produced traffic and load similar to the expiry date, without returning old pages. Asking every time was the worst in messages and in waiting [@cao1998].

## The herd that comes back to ask
Notification has a second cost, which the average hides. The notice reaches everyone **at the same time**, and everyone asks together. In the 2013 paper, the group calls this effect a *herd*. For a set of data most prone to it, the peak rate of database queries was 17 thousand a second. With a rule that lets a single client fetch the value while the others wait a moment, it fell to 1.3 thousand [@nishtala2013, p. 388].

Three years earlier, the same company had published its account of an outage of about two and a half hours. A configuration value was saved in a way that programs read as invalid. Each client that saw it tried to repair it, and repairing meant querying the database. There were hundreds of thousands of queries a second. Each failed query was read as another invalid value, and produced more queries. The way out was to switch the site off so that the database could recover [@facebook2010]. The company itself tells the story, hours later, and the text is not a full investigation.

That case was not about messages between systems. The mechanism is the same: a short signal, many listeners and a single place to ask. Whoever chooses notification must answer what happens **in the second after the notice**. Three common remedies: spread the questions over time, let one piece ask on behalf of all, and limit how many the source accepts. The second and third are in [aula:cascata] and [aula:pressao].

## The whole task needs everyone along the way
On the Thursday when the office went down, Ravi worked and whoever had only the notice stopped. The difference has a size.

Suppose the source is up a fraction $a$ of the time, independently of the consumer. With the state in the message, the probability of finishing the task does not depend on $a$. With notification, it is multiplied by $a$. If the task joins data from $k$ sources, it is multiplied by $a^k$. With $a = 99.5\%$ and five sources, $0.995^5 \approx 97.5\%$. That is about 18 bad hours a month, against fewer than 4 for a single source.

Independence is an optimistic assumption. Systems that share a network or a database go down together. The price on the other side also shows on that Thursday: Ravi worked with the street he knew. If Beatriz had moved again during the outage, he would have delivered to the wrong street **with no warning at all**. Availability was traded for freshness, the subject of [aula:cap].

## Asking later shows the present, not the history
There is one difference that is not about cost. Suppose three changes of address in a row, before the consumer opens the queue.

```python rodar
changes = [(1, "Elm Street"), (2, "Oak Lane"), (3, "Elm Road")]
source = {}
notices, states = [], []

for version, street in changes:
    source["student 7"] = (version, street)
    notices.append("student 7")
    states.append(("student 7", version, street))

seen_by_notice = [source[who] for who in notices]
seen_in_state = [(v, street) for _, v, street in states]

print("notice and question:", seen_by_notice)
print("state in the message:", seen_in_state)
print("final copies equal:", seen_by_notice[-1] == seen_in_state[-1])
```

Through the notices, the consumer asks three times and gets the latest address three times. The final copies are equal. The path to them has vanished. For delivering a score, it makes no difference. For charging the postage on a delivery made to Oak Lane, the information needed did not arrive, and asking again does not bring it back.

The rule: **if the task needs the value as it is now, the question is even better; if it needs the value at that moment, it has to travel in the message.** Pat Helland treats the subject with care. All data that leaves a service is a snapshot of the past, and for that reason it needs a version identifier [@helland2005, p. 5]. Choosing what belongs to the fact is in [aula:eventodominio].

The opposite effect also exists. The notice may arrive **before** the data is visible, if the question is answered by a replica that lags behind. The consumer asks, gets the old street and is satisfied. The protection is to carry the version in the notice and refuse an answer older than it, as in [aula:lerescrita].

## Publishing more often can leave the copy older
"I want the freshest copy, so I publish every change." The intuition fails when the consumer has a queue. A line of research in networks measures the **age of information**: how long ago the newest data held by the consumer was generated.

Roy Yates and others gather the result for the most studied queue, with random arrivals and service times. If $\rho$ is the load, the fraction of time the consumer is busy, and the average service takes one unit of time, the mean age is [@yates2021, p. 7]
$$ \Delta(\rho) = 1 + \frac{1}{\rho} + \frac{\rho^2}{1 - \rho} $$

The second term falls when you publish more. The third explodes when the queue fills up.

```python rodar
def mean_age(load):
    return 1 + 1 / load + load**2 / (1 - load)


def best():
    loads = [n / 1000 for n in range(1, 1000)]
    return min(loads, key=mean_age)


print("load   mean age of the copy")
for load in [0.1, 0.3, 0.5, 0.7, 0.9, 0.95]:
    print(f"{load:5.0%}   {mean_age(load):6.1f}")
print("best load:", f"{best():.0%}")
```

```svg alt="U-shaped curve of the mean age of the copy against the consumer's load. It is 11 at 10% load, falls to 3.5 at 53% and rises to 20.1 at 95%" legenda="On the left, the copy ages for lack of news. On the right, it ages because the news waits in the queue. The green dot is the load with the newest copy."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M48 22V206H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><polyline points="68.2,63.0 71.5,82.2 74.9,96.7 78.2,107.9 81.6,116.9 85.0,124.2 88.3,130.3 91.7,135.5 95.0,139.9 98.4,143.7 101.8,147.1 105.1,150.0 108.5,152.6 111.8,154.9 115.2,157.0 118.6,158.9 121.9,160.6 125.3,162.2 128.6,163.6 132.0,164.8 135.4,166.0 138.7,167.1 142.1,168.1 145.4,169.0 148.8,169.9 152.2,170.7 155.5,171.4 158.9,172.1 162.2,172.7 165.6,173.2 169.0,173.8 172.3,174.3 175.7,174.7 179.0,175.1 182.4,175.5 185.8,175.9 189.1,176.2 192.5,176.5 195.8,176.7 199.2,176.9 202.6,177.1 205.9,177.3 209.3,177.5 212.6,177.6 216.0,177.7 219.4,177.7 222.7,177.8 226.1,177.8 229.4,177.8 232.8,177.7 236.2,177.7 239.5,177.6 242.9,177.5 246.2,177.3 249.6,177.1 253.0,176.9 256.3,176.7 259.7,176.4 263.0,176.0 266.4,175.7 269.8,175.3 273.1,174.8 276.5,174.3 279.8,173.7 283.2,173.1 286.6,172.4 289.9,171.7 293.3,170.8 296.6,169.9 300.0,168.9 303.4,167.8 306.7,166.5 310.1,165.1 313.4,163.6 316.8,161.9 320.2,160.0 323.5,157.8 326.9,155.3 330.2,152.6 333.6,149.4 337.0,145.7 340.3,141.5 343.7,136.5 347.0,130.5 350.4,123.3 353.8,114.5 357.1,103.5 360.5,89.2 363.8,70.1 367.2,43.3" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="226.1" cy="177.8" r="7" fill="#34d399"/><text x="82" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><text x="226" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">53%</text><text x="367" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">95%</text><text x="42" y="171" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><text x="42" y="130" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="42" y="49" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="226" y="160" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3.5: the newest</text><text x="100" y="40" font-size="15" fill="#facc15" text-anchor="start">too little news</text><text x="338" y="100" font-size="15" fill="#fb8b8b" text-anchor="end">full queue</text><text x="212" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">how busy the consumer is</text></svg>
```

The newest copy appears with the consumer busy only 53% of the time. Publishing until it is full delivers more messages and older news. The model assumes service in order of arrival and a randomness that your system may not have, so the number 53% does not travel. The U shape does serve as a warning. When the message carries the complete state, there is a repair that notification does not offer: merge the changes to the same record and serve only the last one. That is the idea in [aula:compactar].

# linhas
## Count who has to change together
"Coupled" and "decoupled" become opinion if nobody says in relation to what. A small count helps: for each likely change, how many systems have to be altered? Take the office and $n$ listeners.

| Change | Notice with a question | State in the message | Command to each one |
|---|---|---|---|
| A new listener appears | 1, the new one | 1, the new one | 2, the new one and the office |
| The office changes how it stores the street | 1, if the lookup API does not change | 1, if the message does not change | 1 |
| The meaning of "street" changes | up to $n + 1$ | up to $n + 1$ | up to $n + 1$ |
| A listener starts to need the postcode | 1 or 2 | 2, it and the office | 2 |
| The office moves to another network address | up to $n + 1$ | 1, the office | 1 |

No column wins on every row. The third row is the same for all three: **when the meaning changes, no message protects you**. The count is the lesson's and is meant for a team conversation. Replace the rows with the changes your system went through in the past year, with dates. If the most frequent one is "a listener needs one more field", the lean state will be a nuisance. If it is "one more listener has arrived", the command will.

## Message 1: how much fits in a notice
"Student 7 has changed address" already brings more than the minimum. FHIR, the standard for exchanging health data, separated three levels of content for what it calls a subscription: **empty**, **identifier only** and **full resource** [@fhirassinatura]. The subscriber states which one they want. The chapter still has draft status in version 5, published in 2023, and serves here as vocabulary.

The levels exist for security, not for economy. The standard recommends that the server be able to limit certain clients to the identifier. Whoever receives only the identifier goes back to the server, and permission is checked **at the moment of reading** [@fhir2023]. The notice may leak without the test result leaking with it.

Going back also protects the receiver. A fake notice with the result inside can deceive a hospital. A fake notice with no content makes the hospital ask in the right place. The same standard points to the other side of this: someone may send many fake notices so that clients bring the server down with questions [@fhir2023]. It is the herd from the previous part, provoked on purpose.

Brazil has a public example of the middle level. In Open Finance, the bank tells the company that initiated a payment that its status has changed. In the specification of the notice API, version 1.0.0, the payment identifier goes in the address of the call. The body carries a single field: the date and time of the event [@ofwebhook]. The new status does not come. To learn it, the initiator has to query the bank's API with its own credentials. That last sentence is deduced by the lesson from what the body leaves out.

## Message 2: complete is better than partial, and you can prove it
"Has moved to Oak Lane, version 2" can be written in two ways. The **complete** message repeats the whole record as it now stands. The **partial** one brings only the field that changed. The partial one is smaller and more tempting. The rule from the challenge, "replace only when the version is higher", works with one and fails with the other.

::: teorema The complete message forgives almost everything
If each message carries the version and the complete record, and the consumer replaces its copy only with a higher version, then, after any sequence of deliveries, the copy is equal to the record of the **highest version delivered**. Order, repetitions and losses of earlier versions do not alter the result.
:::

::: demonstracao
Let $v$ be the version kept. The rule makes $v \leftarrow \max(v, w)$ on each delivery of version $w$, and the copy follows $v$, because the winning message brings the whole record. Starting from $v = 0$, after deliveries $w_1, \dots, w_n$, we have $v = \max(w_1, \dots, w_n)$. The maximum of a set does not depend on the order in which the elements appear, nor on how many times each one appears. The record kept is the one that came with that version.
:::

With the partial message, the proof breaks at the phrase "the winning message brings the whole record". The program tests every possible delivery of three versions, with up to four messages, including repeated ones and ones out of order.

```python rodar
from itertools import product

complete = {
    1: {"street": "Elm", "phone": "11"},
    2: {"street": "Oak", "phone": "11"},
    3: {"street": "Oak", "phone": "22"},
}
partial = {
    1: {"street": "Elm", "phone": "11"},
    2: {"street": "Oak"},
    3: {"phone": "22"},
}


def apply(deliveries, messages):
    copy, kept = {}, 0
    for version in deliveries:
        if version > kept:
            copy = {**copy, **messages[version]}
            kept = version
    return copy


def count(messages, needs):
    right = total = 0
    for size in range(1, 5):
        for deliveries in product([1, 2, 3], repeat=size):
            if needs <= set(deliveries):
                total += 1
                end = apply(deliveries, messages)
                right += end == complete[3]
    return f"{right} of {total}"


print("complete, last one arrived:", count(complete, {3}))
print("partial, last one arrived:", count(partial, {3}))
print("partial, all arrived:", count(partial, {1, 2, 3}))
```

With the complete record, receiving the last version settles 90 cases out of 90. With the partial one, the same rule gets 32 right. Even when **all** the messages arrive, it gets half of them right, because an old version that was delayed is discarded and takes with it the field that only it had.

This does not forbid the partial message. It says what more it demands: order, no loss and no repetition, per record. The infrastructure in [aula:chave] and [aula:idem] guarantees that, and the guarantee has a price. The properties used in the proof, and when the highest version is not a good enough criterion, are in [aula:crdt].

Two organisations wrote this choice down as a rule. The public guide from Zalando, a European retailer, tells teams that a data change event must bring the complete entity and explicit ordering information [@zalando]. The W3C's WebSub recommendation requires the distributor to deliver the whole content and allows it to be reduced to a difference only when the content format supports that [@websub2026].

The complete message has a physical limit. GitHub states that its notices are capped at 25 MB, and that an event larger than that **is not delivered** [@github2026]. With no content and no notice, the receiver does not find out what is missing. The CloudEvents specification suggests, for safety between products, not going above 64 KiB [@cloudevents]. For large content, the way out is to store the file elsewhere and send its address. The message becomes a notification again, by decision and not by accident.

## The proof has a hidden condition: only one hand writes
The theorem speaks of the "highest version" as if the numbers came from a single place. If they come from two, it does not apply.

Imagine that finance can also correct the address, when an invoice is returned. The office publishes "Oak Lane, version 2". In the same minute, finance publishes "Elm Road, version 2". Sheet music receives both, in some order, and keeps the first. Transport receives them in the reverse order and keeps the other. Both copies obeyed the rule and they disagree **for ever**. No message was lost.

Using the time instead of the number does not solve it. Clocks on different machines disagree, as [aula:relogio] shows, and whoever has the fast clock wins.

The cheapest way out is to organise, not to calculate. **Each field has a single system that writes it.** Finance, having found a wrong address, sends a command: "correct the address of student 7, the invoice came back". The office decides, assigns the version number and publishes. It is the arrangement of the owner who receives requests, from message 3. The Unisinos paper mentions the same caution, under the name of single writer, as a way to deal with the loss of control over consistency [@lazzari2022, p. 9]. When two really must write at the same time, the problem changes its name and goes to [aula:crdt].

Try the test on your own copy: for each field, write down who may change it. Two answers on the same line are a defect that has not shown itself yet.

## Choosing field by field goes wrong
"Put in the message the fields that are worth it" sounds like complete advice. A team follows it by assessing one field at a time, and the result can be the worst possible. The reason: whoever needs two fields and receives one **still has to ask**.

Suppose three listeners. Sheet music needs street and phone. Finance needs street and class. The badge system needs the photo, and hardly ever. The program calculates the average bytes per change for each set of fields, with the model from the previous part. The numbers are invented.

```python rodar
from itertools import combinations

size = {"street": 60, "phone": 20, "photo": 5_000, "class": 30}
question = 400
listeners = {
    "sheet music": ({"street", "phone"}, 3.0),
    "finance": ({"street", "class"}, 1.0),
    "badges": ({"photo"}, 0.05),
}


def cost(fields):
    total = len(listeners) * sum(size[f] for f in fields)
    for needs, uses in listeners.values():
        if not needs <= fields:
            chance = uses / (uses + 1)
            answer = sum(size[f] for f in needs)
            total += chance * (question + answer)
    return total


def best():
    every = [set(g) for n in range(5) for g in combinations(sorted(size), n)]
    return min(every, key=cost)


for fields in [set(), {"street"}, {"phone"}, {"street", "phone"}, best(), set(size)]:
    print(f"{cost(fields):7.0f}", sorted(fields))
```

With no field at all, 862 bytes. Adding only the street makes it worse: 1,042. Adding only the phone also makes it worse: 922. Anyone testing one at a time would conclude that the empty notice is ideal and would stop there. The two together cost 742, and all three, 587. The photo, which someone adds "since we are changing it anyway", takes the bill to 15,330.

In general terms, each listener brings a saving that appears only when *all* of its fields are present, and each field brings a fixed cost. Choosing the best set means finding the one of highest value in which, to count a listener, you must count the fields it needs. Jean-Claude Picard studied the general form of this problem in 1976, under the name of maximal closure of a graph [@picard1976]. The link with messages is the lesson's.

The rule that follows is short: **decide by whole listener, not by field**. Either the message serves that listener's task completely, or it is not worth carrying part of it.

## Message 3: a command is a conversation
"Replace the badge of student 7" does not end when it is delivered. Between sending it and having the badge ready, there are at least four possible replies.

```svg alt="States of a command. From sent, one arrow leads to accepted and another to refused. From accepted, one arrow leads to done and another to failed. From sent and from accepted, the deadline may expire" legenda="Follow it from the top. Green is the end you want. The red boxes are replies too: without them, whoever asked is left waiting. The clock is a reminder that silence needs a deadline."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="130" y="14" width="140" height="42" rx="10" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="41" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sent</text><path d="M166 56L104 98" stroke="#a9b7c6" stroke-width="2.5"/><path d="M114.9 96.4L104 98L109.5 88.5" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-linecap="round"/><path d="M234 56L296 98" stroke="#a9b7c6" stroke-width="2.5"/><path d="M290.5 88.5L296 98L285.1 96.4" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-linecap="round"/><rect x="24" y="102" width="140" height="42" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="94" y="129" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">accepted</text><rect x="236" y="102" width="140" height="42" rx="10" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2.5"/><text x="306" y="129" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">refused</text><text x="306" y="166" font-size="15" fill="#a9b7c6" text-anchor="middle">“nobody responsible”</text><path d="M74 144L74 190" stroke="#a9b7c6" stroke-width="2.5"/><path d="M78.8 180.1L74 190L69.2 180.1" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-linecap="round"/><path d="M130 144L228 190" stroke="#a9b7c6" stroke-width="2.5"/><path d="M221.1 181.5L228 190L217.0 190.1" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-linecap="round"/><rect x="14" y="194" width="130" height="42" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="79" y="221" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">done</text><rect x="182" y="194" width="130" height="42" rx="10" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2.5"/><text x="247" y="221" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">failed</text><circle cx="352" cy="214" r="19" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><path d="M352 202V214L361 220" fill="none" stroke="#c084fc" stroke-width="2.5" stroke-linecap="round"/><text x="352" y="254" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">deadline</text><text x="160" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">silence needs an end too</text></svg>
```

Three confusions are expensive here.

**Delivered is not accepted.** The queue's confirmation says that the message is stored. It says nothing about whether the library has anyone who replaces badges. In the violin case, the useful reply was "refused, nobody responsible", and it exists only if the command has a destination that knows how to refuse.

**Accepted is not done.** Whoever accepts now and works later has to give the request a number, so that both sides talk about the same thing tomorrow. The fact "badge replaced" can then circulate as an event, with the request number inside. A command on the way out and an event on the way back make a good pair.

**Silence is not refusal.** With no reply, whoever asked does not know whether the message was lost, the work is under way or it has already finished. That is the subject of [aula:falhaparcial]. The deadline does not remove the doubt. It decides what to do about it.

The command also changes **who writes the contract**. The format of an event belongs to the publisher, who knows the fact. The format of a command belongs to the receiver, who knows what is needed in order to act. At the school: the office decides how it describes a change of address; the library decides what it must be told in order to collect a violin.

Helland showed the full arrangement with the same example as this lesson. In what he calls a *shared collection*, such as the customer register, a single service owns the data. It publishes versions from time to time and receives **requests** for change, which it may refuse. Changing a customer's address, he recalls, is not rewriting a field: it may affect tax, sales district and deliveries on their way [@helland2005, p. 6]. Commands go in, versioned state comes out. The other systems have a copy and do not have a pen.

## Deadline and identity change with the message
The three messages age in different ways, and the infrastructure does not know that by itself.

| Message | It arrived a day late: what do you do? | What to check about the sender |
|---|---|---|
| Notification | ask for the current value, which covers the delay | whether it really came from the source |
| State | apply it if the version is higher | whether it came from the **only** source allowed to write |
| Command | **do not run it** without looking at the deadline | whether the requester has **permission** to ask |

The last row prevents accidents. "Collect the violin by Friday", read the following Monday because the queue was stopped, may already have been settled by telephone. A late fact is still true. A late request may no longer be wanted. Every command should carry an expiry date, and the receiver should answer "expired" instead of obeying.

The third column separates two security questions. For an event, **authenticity** matters: did this really happen? For a command, **authorisation** matters too: may this person order it? A system that treats everything as an event tends to check only the first. If "delete student 7" comes in through the same pipe as the news, any program with permission to publish has gained permission to delete.

## Who listens: the list the drawing does not show
The fourth line says who listens and what they need. In a real system, that list usually does not exist. The publisher does not know it, by design. Garlan and Shaw already pointed out the consequence: the effect of announcing depends on which links exist at that moment [@garlan1994, p. 10-11].

For a fact, not knowing is a quality. For a change of format, it is a risk. The two can live together if the list lives **outside the code**: a record with the name of the message, who publishes, who listens, for which task and which field they use. Zalando's guide follows this path and treats the definition of an event as part of the service's public interface, with compatibility rules [@zalando]. How the format evolves is the subject of [aula:schemareg].

## A new listener arrives with no past
In March, the school buys a transport system, which also needs the students' addresses. It starts listening today. Which street does it have for Beatriz? None, until she moves again.

With notification, the problem stays at the source: the new system asks 400 questions on its first day, and the office has to cope. With state transfer, an initial load is missing. The doubt is frequent: replaying past events, because of a new service or a failure, accounted for 8.96% of the challenges counted by Laigner and others [@laigner2024, p. 22].

The initial load has an ordering trap. If the new system copies the 400 records and *then* starts listening, it loses whatever changed during the copy. If it starts listening and *then* copies, the copied record may overwrite a newer change. The version rule settles the second case with no extra effort: start listening, copy, and replace only with a higher version. The same proof of the complete message guarantees the result, because the load is one more delivery out of order.

The New York Times chose to keep everything in the log, and a new consumer reads from the beginning [@svingen2017]. Keeping only the last version of each record is another option, cheaper and better for personal data: [aula:compactar].

## Whoever loses a message does not find out alone
The fifth line speaks of the cost of asking. There is a greater cost: not knowing that you need to ask. The challenge ended with a clue, noticing the jump from version 1 to 3. The clue works until the last message.

::: teorema The last loss is invisible
A consumer that observes only the messages it receives cannot detect the loss of the **last** change to a record.
:::

::: demonstracao
Compare two histories. In the first, the source published versions 1 to $k$, and all arrived. In the second, it published 1 to $k+1$, and the last was lost. The consumer received exactly the same messages in both. Any rule that depends only on what it received gives the same answer in both. In the first, the right answer is "I am up to date"; in the second, it is "one is missing". The rule is wrong in at least one.
:::

The proof ignores the clock on purpose. If the source promises to speak from time to time, silence becomes information. The way out, then, has to come from the source, and there are three forms: a periodic signal with the latest version, a full load every so often, or a **digest** of everything that exists, for comparison.

The Central Bank of Brazil published a solution of the third kind. DICT is the directory of Pix keys. Each institution keeps its own database with its customers' keys, and the two have to match. Each key, with the data attached to it, produces a 256-bit number. The **synchronism verifier** combines the numbers of all the keys of one type with the *exclusive or* operation, bit by bit [@dictapi]. The institution sends its result, and the directory answers whether it matches. If it does not, there is a record of changes and a file with all the numbers, for finding the difference. The correction is made in the institution's database, because the directory's is the one that counts [@dictmanual, p. 61-62].

The manual's version history records that the check does not have to be daily: the maximum interval is 36 hours [@dictmanual, p. 129]. Whoever designed the arrangement accepted in writing that copies diverge, and set how often that has to be found out.

The program imitates the idea with the school's 400 records, 32-bit numbers and the 12 lost changes from "You decide". It is a simulation, with no connection to DICT.

```python rodar
from hashlib import sha256


def mark(student, street):
    text = f"{student}&{street}".encode()
    return int(sha256(text).hexdigest()[:8], 16)


def digest(copy):
    total = 0
    for student, street in copy.items():
        total ^= mark(student, street)
    return total


def register():
    return {n: f"street {n % 40}" for n in range(1, 401)}


def different(a, b):
    return [n for n in a if mark(n, a[n]) != mark(n, b[n])]


source, copy = register(), register()
print("at the start:", digest(source) == digest(copy))

for student in range(1, 13):
    source[student] = "New Street"
print("12 lost:", digest(source) == digest(copy))
print("records to correct:", len(different(source, copy)))

running, new = digest(copy), mark(401, "Sun Street")
print("added once, changed:", running ^ new != running)
print("added twice, changed:", running ^ new ^ new != running)
```

One small number exposed the difference, and the record-by-record comparison found the 12. No need to move 400 addresses to ask "are we the same?".

The last two lines show a trap. *Exclusive or* does not care about order, which is excellent. And adding the same number twice undoes the addition. Whoever updates the digest on each message and receives a repeated one ends up with the wrong digest and the right copy. The protection is to decide first whether the message is new, with the version rule, and only then touch the digest.

How reliable is the "it matches"? If the databases differ, the numbers left over, for being in one and not in the other, would have to cancel out. Treating those numbers as independent, uniform draws of 256 bits, the result of the operation is also uniform, and the probability of getting zero is $2^{-256}$. With the 32 bits of our program, it would be one in 4.3 billion.

# quebre
## The request dressed as news has a name and has signs
The violin nobody collected is a trap described by Fowler: the source expects someone to act, should send a command, and writes the message as an event [@fowler2017]. It is common in practice. In the questions analysed by Laigner and others, the second most frequent use of events was driving a process across several services, with 66 questions. The group observes that, in this use, the event works as a command, and whoever sends it expects the work to finish [@laigner2024, p. 15-16].

Four questions expose the disguise before the violin disappears.

1. If **nobody** listens, will anyone complain? Whoever complains is the one who should have asked.
2. Is the name in the imperative, in the future or with "needs to"? A fact is written in the past.
3. Is there **one** right listener, and would two cause damage? Two would go for the same violin. A request has one destination.
4. Does the source keep a state such as "waiting" after publishing? Whoever waits has asked.

One yes is a warning. Two are almost a diagnosis. The list is the lesson's and has not been validated in a study.

The opposite defect also exists, and little is said about it: the **fact dressed as a request**. The office sends "update the address of student 7" to each of the three systems. Those are three commands, and the office is back to knowing everyone. If a fourth system appears, the office changes. If the receiver's reply does not matter to the sender, it was a fact.

## Three serious organisations recommend the opposite of one another
Whoever looks for "the best practice" finds opposite advice, written by competent people. The pages were read on 29 December 2026.

| Who | What they recommend | Who they publish for |
|---|---|---|
| Stripe, payments | thin notice: type, identifier and address to query | client companies, outside the house |
| Zalando, retail | complete entity and explicit order | teams and the data platform of the same company |
| Open Finance Brasil | identifier and time | different institutions, with consent |
| Pix API, Central Bank of Brazil | the data of the Pix received | the company that received the money |

Stripe offers both formats and points to the thin one for new integrations. It gives three reasons: the content may be old by the time it is read, the full format ties the client to a version of the interface, and the query brings the current value [@stripe2026]. Zalando asks for the opposite, and the stated reason is to rebuild each service's data somewhere else [@zalando]. In the Pix API, the notice carries the list of payments received, and the schema of each requires an identifier, an amount and a time [@pixapi].

::: debate Thin notice or complete state?
**For the thin one.** A single source. Permission checked on every read. A format that hardly ever changes.

**For the complete one.** Nobody depends on the source being up. The history arrives whole. The source does not have to serve the herd.

**What separates the two sides, in the lesson's reading.** Whoever recommends the thin one publishes for *strangers*: they do not control how many there are, which version they use or what they will do with the data. Whoever recommends the complete one publishes for *members of the household*, who need to work without them. The Pix received is a case apart: the fact is small, no longer changes, and the receiver's task, handing over the product, fits inside it. None of the four was wrong. Each answered a different question.
:::

Microsoft's guidance on the style sets out the two prices side by side and recalls that you can mix them in the same system when you control who consumes [@microsoft2026]. That is what the school's design does: state for the address, a notice for what is rare or delicate.

An intermediate way out combines the two: send the notice with the version and the fields that **everyone** uses, and leave the rest for a query. It inherits the best and the worst of both. It works when the list of tasks is known. Without the list, the "fields everyone uses" grow until they become the complete state, without anyone having decided it.

## A newspaper that swapped notices for state, told by those who did it
The New York Times published in 2017 how it changed the distribution of what it publishes. Before, each producing system had an API for queries and a channel of notices about new items. Whoever consumed received the notice and went back to fetch. It is message 1 on our sheet, at newspaper scale.

The account lists the problems. The APIs came from different teams and periods, with different names for the same thing. Each consumer had to know them all. And whoever needed the whole archive, such as search, had nowhere to rebuild it from with past and present together [@svingen2017].

The change was to publish each item in a single, ordered log, with everything since 1851, in a common format. Consumers began to build their own copies by reading from there. There is also a second log, in which each article travels with everything it depends on, for those who do not want to join the parts [@svingen2017].

Three caveats. The one telling the story is a director of engineering at the newspaper, on the site of the company that sells support for Kafka, the tool used. The text brings no measure of cost or defects. And the archive had a rare quality: under 100 GB, almost all of it public, with nobody asking to be forgotten. Beatriz's address does not have that quality.

## What has been measured about events and maintenance
Luan Lazzari and Kleinner Farias, from Unisinos, in southern Brazil, built the same application twice, with events and with REST calls, and added one feature at a time over five scenarios. They compared ten metrics.

The version with events separated concerns better: fewer classes and lines touched in each change, with average differences of 40.74% and 48.72%. On the third separation metric, which counts operations, it did worse: 15.2 against 11.8 on average. The REST one had less coupling, with differences of 70.37% and 85.19% in the two dependency metrics, and came out smaller and less complex [@lazzari2022, p. 7-9]. The paper itself warns that it is a first study, with a single application, and that a rigorous statistical analysis is missing [@lazzari2022, p. 10].

The finding unsettles the usual talk. "Events decouple" was true for how far each change spread and false for the count of dependencies. The paper notes that the dependency values with events are already very high in the first version, and points to the helper classes that the services share. The dependency did not vanish; it moved into the message and the code that handles it.

An account from inside a real project points the same way. A group at PUC-Rio replaced an old system that tracked lorry fleets with event-driven services. Maintenance and fault isolation improved. The number of technologies and the complex data flow were felt as drawbacks [@laigner2020]. The method here is action research, in which those who study also build.

## The copy many people make without the protection
Transferring state requires a version and a replacement rule, as the proof showed. Is that done? Laigner and others examined the code of open microservice projects. Of the nine they analysed for replication through events, in seven they found passages that assume weak delivery guarantees. Updates to the same object tended to leave in order, and nothing guaranteed the order between different objects [@laigner2021, p. 5-6].

These are few projects, and open projects may be more for teaching than those in production. The finding works as a checklist. In every copy in your system, look for the version number. If it does not exist, the copy depends on luck.

The other slip is one of language. In his thesis, Laigner notes that the messages between components sometimes correspond to data and sometimes to operations someone must carry out, and all of it is called an event [@laigner2025, p. 2]. A single word hides two different obligations.

## "A few seconds of delay" has to become a promise you can measure
The decision in the first pass accepted "a few seconds of delay" between the copies. Put like that, nobody knows when the promise has been broken. Three questions turn it into something you can check.

**Delay of what?** There are two clocks. *Delivery delay* runs from the fact to the copy being applied. *Age of the copy* is how long it has been since the last sign that it is up to date. A record that has not changed for two years has a delivery delay of two seconds and may have been wrong for a month, if the last change was lost. Measuring only the first hides precisely the invisible loss.

**Delay for whom?** Sheet music can bear an hour: deliveries leave twice a day. Finance can bear a day. A single promise, "five seconds for everyone", is expensive and helps nobody. Write one per task.

**What happens when it is exceeded?** If Ravi's copy has gone three hours without confirmation, he can deliver anyway, ring the office or wait. The choice is a business one, and it has to be made before that Thursday.

A completed example, with invented numbers: "In 99% of address changes, sheet music applies the change within 10 minutes. The copy is checked every 24 hours. With no check for 36 hours, the delivery label comes out with the note *confirm address*." The sentence has a measure, a deadline and a consequence. The first two parts also appear in the DICT arrangement. How to write this kind of target is in [aula:frescor].

## The test that passes with the wrong message
Each message fails in its own way, and the usual test does not see it. The usual test publishes a message, waits and checks the result. It passes in all three designs and proves nothing about any of them.

| Message | The missing test | What it reveals |
|---|---|---|
| Notification | publish with the source switched off | does the task stop, repeat or vanish? |
| Notification | publish three changes before the consumer starts | did the history matter? |
| State | deliver in the wrong order, twice, and skip one | does the copy end equal to the source? |
| State | delete a message and wait | who notices, and how soon? |
| Command | send it with nobody on the other side | does the requester find out? |
| Command | deliver it after the deadline | is it carried out anyway? |

The third row fits in a program, like the one for the complete message: generate every order of three or four messages and compare the end. The fourth and fifth need a working environment and a person watching the clock. Do those two once every six months, on a set date. The question "who found out?" tends to have an uncomfortable answer the first time.

## Each design sends the bill to a different team
The content of the message distributes work, and that is seldom said out loud.

- With **notification**, the source pays. It answers the questions, sizes the service for the peak after the notice and is woken up when the query fails.
- With **state transfer**, the consumer pays. It keeps, protects, compares and corrects the copy.
- With a **command**, the receiver pays for the reply, and the sender pays for following it up.

A prediction follows, and it is the lesson's: if each team chooses alone, the source will prefer to publish the complete state and be rid of the questions. The consumer will ask for "one more field", which to them is free. Both pressures push the message in the same direction, that of growth, and nobody is being careless. The cost left over, of exposing personal data and of a format that can no longer change, belongs to no team.

There are three possible counterweights. The first is an agreed size cap. The second is a person who answers for the message and may say no. The third is a yearly review in which each field needs a listener to defend it. The design of the teams usually beats the design of the system, as [aula:conway] shows. It is worth agreeing the counterweight before choosing the content.

## The change was announced to three listeners, and there were four
A beekeepers' cooperative receives drums of honey. The scales publish "batch weighed", with the producer and the kilos, and whoever needs it listens. The story below lasted nine days. The cooperative, the people and the numbers are fictional.

- **Day 1.** Germano, in reception, fixes an old annoyance: the `kg` field carried the gross weight, drum included. It now carries the net weight. He gave three weeks' notice to the three listeners on the register: stock, laboratory and transport.
- **Days 2 to 6.** All normal on the dashboards.
- **Day 7.** Belmiro, a producer, weighs his honey at home before delivering it. He rings: "18 kilos are missing from every drum". The person who answers says the system is right.
- **Day 8.** Eleven more calls. Cleonice, in payments, stops and rereads her own program. For two years she has listened to "batch weighed" and taken off 18 kilos for the drum. Now the deduction is made twice.
- **Day 9.** The total: 212 drums, 3,816 kilos, £45,792 that 64 families did not receive.

This lesson's sheet asks "who listens and what for". It had been filled in. Cleonice was missing.

### Why she had not registered
Joining the list required a form and the approval of a committee that met every three weeks. Two years earlier the harvest was coming in, and reading the event needed nobody's permission. She solved a real problem in an afternoon and told a colleague who later left.

Germano did what the rule required, and did it well. On learning of the fourth listener, he said: "if it isn't on the list, it isn't my problem". The sentence is hard and has its logic: whoever listens without saying so takes away the publisher's chance to take care.

Christopher Bogart and colleagues heard the same conversation in 28 interviews with people who maintain open source packages. Most avoided breaking other people's programs when they could. Many gave notice, kept both versions or contacted people one by one. And one of them said that whoever suffers in silence, not knowing how to reach him, is like the tree that falls in the forest without making a sound [@bogart2016, p. 5 and 6]. The authors compare three communities and show that each shares out the cost of change differently: in one, whoever changes works more; in another, users look after themselves [@bogart2016, p. 6 and 7].

Those are public packages, where the publisher cannot oblige anyone. Inside a cooperative, the distribution can be **chosen**. Germano and Cleonice were arguing about a rule the house had never written.

### Pay first, then decide who takes care
The money came first. The families received the difference within two days, with a letter that gave the cause and the sum for each drum. Only then was the rule discussed.

Germano wanted: an unregistered listener runs their own risk. Cleonice wanted: nobody changes a field without everyone's acceptance. The first spares the publisher and lets the error fall on Belmiro, who chose nothing. The second protects Belmiro and gives any listener the power to freeze the scales.

They chose a path with more work. A change of meaning gets a **new field**: `kg_gross` and `kg_net` live side by side for 60 days. Registering now takes five minutes, with no committee. And there was an amnesty week: "say what you listen to, and nobody will ask why you did not say so before".

Five more listeners turned up. One of them fed the report that the board shows to the bank.

The cost stayed with Germano. It means 60 days with two fields, and the scales have nine destinations to consider instead of three. He said he would rather not have known. It was an honest sentence: his ignorance was comfortable, and somebody else was paying for it.

**One step up.** A principal treats every hidden listener as a defect of the register, and measures how many minutes it costs to come forward. A director remembers that the three-week committee was born from her own request for control. The control existed on paper, and six areas had learned to go round it in silence. Had the amnesty turned into punishment, the list would have gone back to three names, and every report would have said it was complete.

::: exercicio The amnesty message
Write the notice inviting the areas to declare what they listen to. Up to six sentences. The reader has to believe there will be no blame.
:::
::: solucao
One version: "Last week, 64 families were paid too little because one reading of the scales event was not on our list. The fault lay with the register, which took three weeks. It now takes five minutes. By Friday, tell us which event your area reads and what for; whatever is declared gets 60 days' notice of changes. We will not ask since when, or why it was not mentioned, and the director signs this message with me. After Friday, changes follow the list, and anyone left off it may be caught by surprise."

**Marking, from 0 to 5.** Tells what happened without naming who was listening (1). Owns the old rule's share (1). Says what the person gains by coming forward (1). A promise of no blame from someone who can keep it (1). Says what changes after the deadline (1). If you suspect misuse of personal data, the promise is not yours to make: the matter goes to the person in charge of data protection.
:::

## Whoever pays for the copy is not the one who asked for it
Miguel asked what happens when Beatriz asks for deletion. Brazil's data protection law, the LGPD, answers part of it. Processing must be limited to the minimum necessary for its purpose. Whoever processes the data must tell **immediately** those with whom it was shared about a correction, deletion, anonymisation or blocking, so that they repeat the procedure, unless this is proven to be impossible or would require disproportionate effort [@lgpd, art. 6, III, and art. 18, § 6].

Read the obligation with this lesson's vocabulary. "Beatriz asked for deletion" is a fact. "Delete Beatriz's data" is a command: there is a duty to act, and someone needs to know whether it was done. Publishing the first and hoping is repeating the violin case with a legal obligation. The classification is the lesson's, not the law's. If sheet music and finance are departments of the same school, the sharing that the paragraph speaks of may not even exist, and the duty to delete still belongs to the whole school. The person in charge of data protection decides that. The foundations are in [aula:lgpd], and the technique for deleting what has already been published, in [aula:kafkaseg].

Brazilian research has also worked on the technical side. Leandro Silva, in a thesis at UFCG, proposed a publish and subscribe model with extra pieces for access control, integrity checks and key management, and applied it to energy meters and mobile phone data, which reveal habits [@silva2019]. The message that is quickest to copy is also the hardest to call back.

The cost is spread unevenly. The sheet-music team gains autonomy. The office gains peace. The risk of a leak in three places instead of one stays with Beatriz, who was not at the meeting. That is why the form that closes this lesson has a line for her.

::: limite When none of this is your problem
A single program, with a single database, settles the student's address with one query. There is no copy, no version and no notice. Before choosing between the three messages, ask whether separating the systems is necessary: [aula:monolito] and [aula:micro]. And if Dalva's screen is waiting for the answer, a direct call is clearer than a command followed by an event.
:::

# agora
## From classification to the examining board
::: exercicio Classify it for each listener
A neighbourhood library publishes: "Book 88 has been returned." Three systems listen: (a) the dashboard that counts the day's returns; (b) the system that tells the next person on the waiting list, and that keeps the list itself; (c) the public catalogue, which shows which shelf the book is on. For each listener, is the message a notification or a state transfer?
:::

::: solucao
(a) It is enough: add one. State transfer for the dashboard. (b) The system keeps the list, and the book number says who is next. It is also enough. (c) The shelf is missing. The catalogue has to ask: notification. The same sentence got two names. If only the catalogue needs the shelf, putting the shelf in the message serves one listener and makes the others carry it.
:::

::: exercicio Find the tipping point
A taxi cooperative publishes the position of each car, which changes 1,800 times an hour. A control room looks up each car 6 times an hour. A register report uses the driver's record 40 times a day, and it changes once every 100 days. The position takes 100 bytes, the record 5,000, and the question 1,000. Which design spends fewer bytes in each case?
:::

::: solucao
Position: $\mu/\lambda = 6/1{,}800 \approx 0.003$ and $S/q = 100/1{,}000 = 0.1$. As 0.003 is less than 0.1, the notice spends less. In practice, not even the notice pays: the control room can ask when it needs to, with no message at all.

Record: uses per change $= 40 \times 100 = 4{,}000$, and $S/q = 5$. As 4,000 is greater than 5, bringing the data spends far less. The sum does not decide alone: the record has personal data, and the next question is which fields the report uses.
:::

::: exercicio The partial message that arrived late
The copy is at version 4. The partial messages 6 ("phone 33") and 5 ("Sun Street") arrive in that order. The rule is to replace only with a higher version. What is left in the copy? Give two repairs and the price of each.
:::

::: solucao
Message 6 is applied, and the copy goes to version 6. Message 5 is ignored, and Sun Street is lost. What remains is the street from version 4 with phone 33: a record that **never existed** at the source. Repair 1: complete messages. Price: more bytes and more personal data in transit. Repair 2: hold message 6 until 5 arrives. Price: waiting, memory and a decision about how long to wait when 5 does not come. A third, keeping one version per field, works if no field depends on another.
:::

::: exercicio Prove what the digest does not see
Every night the consumer compares its *exclusive or* digest with the source's. Show that comparing once a night does not detect a copy that went wrong at 10 a.m. and was corrected at 6 p.m. Does it matter?
:::

::: solucao
At 10 p.m., the sets of numbers are equal, and the digest is a function of the set. Equal sets give equal digests, and the comparison says "it matches". It carries nothing about the middle of the day. It matters if there was a delivery between 10 a.m. and 6 p.m. The digest measures the **state**, not the path. For the path, record the time of each replacement in the copy and the version used in each delivery.
:::

::: exercicio Rewrite it as a conversation
"EnrolmentNeedsRoom" is published by the office of a technical school. The room system listens and books. Sometimes there is no room, and the class starts in the corridor. Rewrite it with the right messages and say who writes each contract.
:::

::: solucao
A command, "book a room for 30 people, Tuesday at 7 p.m.", with a request number and a deadline, sent to the room system. The contract belongs to the room system, which knows what it needs: capacity, day, resources. Replies: accepted with the room, or refused with the reason. Then the room system publishes the fact "room 12 booked for class 4", with the request number. That contract is also its own, because the fact is its own. If the deadline passes with no reply, the office knows that it **does not know**, and acts before Tuesday.
:::

## Qualifying question: the register everyone copies
::: exercicio The Vale do Ipê clinic network
A fictional network has 12 clinics and 9 systems. The patient register is the source. Today it publishes the complete record, with 46 fields, on every change. Data from the past month, invented:

| Fact | Value |
|---|---|
| Changes per patient | 0.2 a month |
| Systems that read more than 5 fields | 3 of 9 |
| Systems that use the allergy alert | 2, one of them in the emergency department |
| Outages of the register | 2, of 40 and 90 minutes |
| Diverging copies found by sampling | 1.5% |
| Requests for deletion or correction | 31; confirmed by all 9 systems: 4 |

The security management wants to replace everything with notices carrying only the identifier. The head of the emergency department refuses: "I cannot depend on the register being up". Give a one-page recommendation. Say what was not measured.
:::

::: solucao
**There is no single answer.** A strong answer recognises that the two sides are talking about different tasks, not about a technical preference.

*A defensible recommendation.* Divide by task. The allergy alert travels with the state, version and time, to the two systems that use it, because the task has to work with the register down. The six systems that read few fields start receiving a notice with identifier and version, and query when they need to. The others receive a message with the fields they can show they use. Correction and deletion stop being an event: they become a request to each system, with confirmation and a deadline. A digest comparison, daily for the allergy alert and weekly for the rest, finds divergence.

*Another, also defensible.* Keep the state for everyone for six months, with the 46 fields reduced to those in use, and first tackle the 31 requests without confirmation and the 1.5% that diverge. Changing the format in 9 systems at once is a risk of its own.

*What does not hold.* Notices for everything: the emergency department stops with the register, and the record shows two outages in the month. Complete state for everything: 6 systems keep health data they do not use, and 27 of 31 requests went without confirmation.

*What was not measured.* Which fields each system actually uses. The age of the allergy copy at the time of care. Whether the 1.5% are spread out or concentrated in one system. How many queries a minute the register can take after a notice.

**Marking criteria (10 points).** Separates by task and names the consumer: 3. Treats deletion as a request with a reply: 2. Proposes a way of finding divergence that does not depend on the consumer: 2. Uses the numbers given, with the sum: 1. Says who is left with the risk, including patients: 1. Says what would change the recommendation: 1. Choosing a single pattern for everything caps the mark at 5.
:::

## A research plan that fits in one semester
**Question.** In event-driven systems, what part of the content of messages is read by any consumer?

**Why it is worth it.** The tipping point depends on how often the data is used, and that is seldom measured. We did not find, in this search, a study that counts the fields read per consumer.

**Method.** Choose 10 to 15 open projects with at least three services and messages with a schema. For each message type, list the fields published and, by analysing the consumers' code, the fields read. Classify each pair of message and consumer as enough or not. Two people classify 20% separately, to measure agreement.

**Measures.** Fraction of fields read by at least one consumer. Fraction of pairs in which the consumer goes back to ask. Presence of a version in the message.

**Threats.** An open project is often an example, not production. A field that is read and stored without use counts as read. A consumer in another repository does not show up. The answer holds for those projects, and the comparison with a company would be the next step.

# lembrar
## The discussion has moved from "events or calls" to "what each message promises"
For years, the conversation was about choosing between API and event. The sources in this lesson show another layer. Two companies that use events can have opposite architectures, because one sends notices and the other sends states. The name of the style tells you little. The promise of each message tells you a lot.

Those who hold you to it have changed too. The Central Bank of Brazil writes in a manual how often the copy has to be checked. The law tells you to pass the correction on. The content of an event is no longer a detail for programmers alone.

## A form for one message, to use on Monday
Choose the most used message in your system and fill this in with the publisher and one consumer. If a line stays empty, it is the subject of the meeting.

| Field | Example from the school |
|---|---|
| The sentence, out loud | "Student 7 has moved to Oak Lane" |
| Does it tell or ask? | It tells |
| Who listens and what for | Sheet music, deliver; finance, send the invoice |
| Enough for each task? | Yes for both |
| Uses per change | About 40; the state pays |
| Complete or partial | Complete: street, number, town, postcode |
| Version | Increasing number per student |
| If the last one is lost, who finds out? | Digest compared every night |
| Who writes the contract | The office |
| How long the copy lives | End of the school year |
| What Beatriz can ask for, and who confirms | Correction and deletion; each department confirms within 5 days |

The form has not been tested in a study. Its lines come from the results in this lesson: the second from the distinction between fact and request; the fifth from the tipping point; the sixth and seventh from the proof of the complete message; the eighth from the proof of the last loss.

## Changing the content with the system running
A team discovers that it sends notices and should carry the state. Switching overnight breaks whoever was not consulted. A sequence that does not depend on luck:

1. **Add the version to the current notice.** Nobody breaks, and from here on you can measure losses.
2. **List who listens and for which task.** Use the access logs, not memory. Someone forgotten always turns up.
3. **Publish the new message next to the old one.** New name, complete content, only the fields defended by some listener.
4. **Move one listener and compare.** For two weeks, it builds its copy from the new message and keeps asking. The answers have to agree. Each difference is a defect found without harm.
5. **Switch off that listener's question.** Keep the digest comparison.
6. **Retire the old message** when the list from step 2 is empty, on an announced date.

The reverse path, from state to notice, has one more step: deleting the copies left behind. It tends to be forgotten because nothing breaks when it is. The care needed with two versions living side by side is in [aula:schemareg].

## Three signs that the choice has aged
- **The notice has gained fields.** Each one came in to save a question. When half the listeners no longer ask, you have a state transfer with no version and no deadline.
- **The source slows down right after publishing.** It is the herd. Measure the queries in the minute after each notice.
- **Someone created a "pending" table next to an event.** There was a request in there.

## Open problems
::: aberto A theory for designing events
Laigner and others point out that events lack a formal foundation for predicting the effect of adding or removing an attribute, such as tables have [@laigner2024, p. 26-27]. *How to begin:* extend the tipping point to several consumers with different uses and ask which set of fields minimises the total cost. *Data:* read logs per field. *Threat:* the cost of a leak does not fit in bytes, and without it the model recommends copying too much.
:::

::: aberto Measuring the coupling that moved into the message
The Unisinos study found more dependencies in the version with events, with one application [@lazzari2022, p. 10]. *Question:* does the result hold when notice, state and command messages are separated? *Method:* repeat the experiment with three versions of the same system and count, in each change of format, how many services had to change together. *Threat:* whoever builds the versions knows the hypothesis.
:::

::: aberto Which style suits money that changes hands
Maicon Luz, in research at Unisinos, proposed a style of its own for chains of events in finance, with asynchronous messages and blockchain. The stated reason is the lack of studies on modern styles aimed at the scale, consistency and integrity that the field requires [@luz2021]. We read only the abstract, and do not know how the proposal compares with those in this lesson. *The question that remains:* does the demand for proof change the choice between notice and state, or does it only add a signature to each?
:::

## What would make this lesson change its mind
The lesson argues that content is decided by the listener's task, not by a house standard. One result would overturn it: measurements in several companies showing that a single standard, either of the two, produces fewer incidents and less divergence than choosing case by case. It is plausible. A single standard is quicker to teach, to test and to inspect, and the gain from deciding well may be smaller than the loss from deciding many times. We did not find anyone who has measured it.
