# ideia
## An arrow answers four questions, even when it does not mean to
Two boxes joined by a stroke seem to say little. The reader, though, fills in what is missing. They decide alone who started the conversation, whether anyone stood waiting, what happens if the other side falls, and how old the data was when it arrived. If the drawing does not answer, the person answers for it.

::: definicao Call, event and load, in this lesson
A piece $A$ connects to a piece $B$.

1. **Call.** $A$ needs the answer from $B$ to finish its own work. Until it comes, the work of $A$ stays open.
2. **Event.** $A$ records that something happened in a place that keeps the notice, and finishes. $B$ reads it later, at its own pace.
3. **Load.** A set of data goes from $A$ to $B$ at an appointed time or at each interval. Nobody asked for that set at that moment.

The division into three is a drawing device of this lesson. C4 does not carry this list.
:::

| | Who waits | If the destination is down | Age of the data |
|---|---|---|---|
| Call | Whoever called | The caller has to decide: try again, give up or show less | From now |
| Event | Nobody, while there is room to keep it | Notices pile up | Time in the queue plus time to handle |
| Load | Nobody, until someone opens the report | Yesterday's data stays on the screen | Up to a whole cycle |

The phrase "while there is room to keep it" looks like a detail. In "Break it on purpose", it brings down the login of a great many people.

## "Asynchronous" means two things, and only one matters in the drawing
People who program use the word for code: the program asks for something, does something else meanwhile, and comes back when the answer arrives. People who draw architecture need the other meaning: **does the work finish without the answer?**

The two come apart in an example. The florist's website asks for the card authorisation with asynchronous code, and the server attends to other people in the interval. The code did not block. Clarice did. For her, the sale does not finish before the answer. In the drawing, it is a call.

The opposite happens as well. A program writes a notice to the queue and waits for confirmation that the notice was kept. That is a few milliseconds of real waiting. In the drawing it is still an event, because the wait is for the queue, and not for Deliveries.

The rule that comes out of this: **classify the arrow by what is missing for the work to finish, and not by the library used.** What changes in the code when you wait without blocking is in [aula:async]. What a call over the network leaves in doubt when silence comes is in [aula:falhaparcial]. Choosing between calling and notifying, which is the decision behind the arrow, is in [aula:sincassinc]. This lesson looks after the drawing.

## An event and a command can use the same queue
Microsoft's architecture documentation separates two messages. A **command** asks the receiver for an action. An **event** reports that something happened [@microsoft2026]. "Plan the route for order 81" is a command. "Order 81 has been paid" is an event.

Both may go through the same queue, with the same stroke. The difference shows in who cares about the result. Whoever sends a command usually wants to know whether it was carried out. Whoever announces a fact usually does not. That is why the verb on the arrow matters more than the stroke: "asks for the route" and "reports payment" lead to different on-call questions.

The other divisions of the subject have lessons of their own: [aula:eventos] separates notification, state transfer and command; [aula:eventodominio] deals with the fact recorded inside the domain; [aula:mensagens] brings the vocabulary of channel, router and aggregator.

## The line deserves as much care as the box
The idea is not new. In 1994, David Garlan and Mary Shaw described an architecture as a graph in which the lines are **connectors**, and noted that a connector may be things as different as a procedure call, a notice broadcast to many, a database query or a pipe of data [@garlan1994, p. 6]. Kruchten, a year later, was already listing synchronous messages, asynchronous messages, remote calls and broadcast events as means of communication between tasks [@kruchten1995, p. 5].

Robert Allen and David Garlan went further and treated the connector as something with a meaning of its own: a set of protocols that describes the role of each side and the interaction between them. With that, you can check whether two pieces fit, in a way similar to type checking in a programming language [@allen1997]. Nikunj Mehta, Nenad Medvidović and Sandeep Phadke proposed a broad classification of connectors and observed that, until then, they had been treated inconsistently [@mehta2000]. Of these two works we read the abstract.

Thirty years later, the meeting-room board still has coloured boxes and a single stroke for everything. The good news is that the repair fits in a key.

## The same dashes say opposite things in neighbouring languages
Many people swear that "dashed means asynchronous" is a rule. It is a custom, and it lives alongside others.

| Where | What the stroke or the arrowhead means |
|---|---|
| UML sequence diagram | **Open** head: asynchronous message. **Filled** head: synchronous. **Dashed** line: reply [@uml251, p. 577] |
| BPMN | Dashed line with an open head: a message between two participants, with nothing said about waiting [@bpmn202, p. 119] |
| Structurizr, by the author of C4 | By default, **every** relationship comes out dashed and grey [@structurizr2026] |
| C4 | Nothing. The model prescribes no notation and asks for a key covering line types [@c4notacao] |

Read the first row slowly. In UML, the **head** is what tells them apart. Dashes mark the reply, which exists precisely when there was a synchronous call. Someone trained in UML looks at the florist's dashed arrow and may understand "reply", the opposite of what Jorge meant.

The third row is the most treacherous. In the tool made by the author of C4 himself, anyone who configures nothing gets a drawing that is dashed throughout. The dashes there mean nothing at all. A person who has learned "dashed is an event" reads a system in which nothing waits for anything.

```svg alt="Four identical dashed arrows. In UML it is the reply to a call; in BPMN, a message between participants; in Structurizr, the default with no meaning; in Jorge's key, an event" legenda="The stroke does not change from one row to the next; the promise does. Only the last one says anything about waiting, and only because somebody wrote the key."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">the same dashed line</text><path d="M20 66L110.0 66.0" stroke="#6aaeff" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M120 66L110.0 72.0L110.0 60.0z" fill="#6aaeff"/><text x="134" y="63" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">in UML</text><text x="134" y="84" font-size="15" text-anchor="start" fill="#e6edf3">the reply to a call</text><path d="M20 124L110.0 124.0" stroke="#c084fc" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M120 124L110.0 130.0L110.0 118.0z" fill="#c084fc"/><text x="134" y="121" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">in BPMN</text><text x="134" y="142" font-size="15" text-anchor="start" fill="#e6edf3">a message between participants</text><path d="M20 182L110.0 182.0" stroke="#a9b7c6" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M120 182L110.0 188.0L110.0 176.0z" fill="#a9b7c6"/><text x="134" y="179" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">in Structurizr</text><text x="134" y="200" font-size="15" text-anchor="start" fill="#e6edf3">the default: it says nothing</text><path d="M20 240L110.0 240.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M120 240L110.0 246.0L110.0 234.0z" fill="#2dd4bf"/><text x="134" y="237" font-size="16" text-anchor="start" fill="#2dd4bf" font-weight="700">in Jorge's key</text><text x="134" y="258" font-size="15" text-anchor="start" fill="#e6edf3">an event: nobody waits</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M20 240H112"/></circle></svg>
```

There is a handsome precedent for this confusion in telecommunications. In the 1990s, two drawing languages looked like twins: vertical lines for the parties and arrows for the messages. In the doctoral thesis in which he defined the formal meaning of one of them, Michel Reniers tells us that, in the *Interworking* language, the horizontal arrow stood for **synchronous** communication [@reniers1999, p. 5-6]. In *Message Sequence Chart*, communication is **asynchronous**: the only rule is that a message leaves before it is consumed, and one may overtake another [@reniers1999, p. 22]. Similar arrows, contrary promises. The way out was to write the rule down.

::: debate Is it worth adopting the UML convention?
For: it is public, it is decades old and it uses the head, which leaves the stroke free. Against: an open head and a filled head look almost the same on a small screen, and few people outside the field remember which is which. The C4 guide recommends a key even on drawings made with UML, because not everyone knows the notation [@c4notacao].

The position of this lesson: choose one stroke per type, write the **word** for the type on the arrow, and add a key. The word survives black-and-white printing, the small screen and those who have never heard of UML. How shape and colour help or hinder reading is the subject of [aula:notacao].
:::

# imagine
## Telephone, note and mailbag: where the comparison helps and where it fails
The comparison is right about the body. Whoever is on the telephone stays put. Whoever left the note has already gone. It is the same question the arrow has to answer.

It hides three things.

**The front desk closes too.** The note frees the writer only because there is a place that keeps it. If the note box is full, or the desk is closed, you stand there with the paper in your hand. The event has turned into waiting.

**The note may arrive twice.** Someone who is not sure the message was kept writes another. The chemist who receives two identical notes may set aside two medicines. A telephone call carries the same risk, when the line drops in the middle. How to do something twice and have one effect is in [aula:idem].

**The mailbag does not say that it never left.** Nobody notices that Friday's mailbag is missing until they need a paper that would have been in it. A call that fails shouts at once. A load that fails stays quiet, and that changes what you need to write beside the arrow.

# preveja
## Nina read it correctly: one drawing, one meaning
Nina concluded that the purchase took four and a half seconds. The impulse is to say she does not understand systems. Research on arrows suggests another reading.

Malihe Alikhani and Matthew Stone, of Rutgers University, studied arrows in science drawings for schools. They proposed that the arrow works like a **verb**: it has a side that acts, a side that receives, and a meaning completed by the context. Then they asked hundreds of people to classify the arrows in 1,634 drawings. In 1,571 of them, all the arrows had **only one** kind of meaning [@alikhani2018, p. 3557-3558].

And when a drawing used arrows with different meanings? They nearly always had different shapes or colours. In a test with 23 drawings of that group, 21 were seen as having more than one kind of arrow by appearance [@alikhani2018, p. 3558].

Put Nina in that picture. She saw four identical arrows and assumed one meaning. It is what the drawings around her have taught. **The mistake was drawing three promises with the same appearance.**

::: limite What this study does not cover
They are school drawings about food chains, parts of the body and phases of the moon, in English, assessed by people in the United States. There is no software architecture among them. The link with Nina's case is an inference of this lesson. It is plausible because the proposed mechanism, completing the meaning from the context, does not depend on the subject.
:::

An earlier study points the same way. Julie Heiser and Barbara Tversky showed drawings of machines with and without arrows. Without arrows, people described the structure: which part is where. With arrows, they described the working: what happens and what causes what [@heiser2006]. The mere presence of the arrow invites people to read **time and cause**. Whoever draws an arrow "only to connect the boxes" has already said more than intended. Of this study, we read the abstract.

## Whoever draws is the worst person to test the drawing
Jorge "thought you could tell". You could, if you were him. He knew that Deliveries is notified, and so he saw the notice in a line identical to the others. The drawing confirmed what was already in his head.

It is an honest error and hard to notice from the inside, because nothing seems to be missing. The gap exists only for those who do not know. Rereading the sheet once more does not help; the second reading has the same reader.

The cheap test is what happened by accident in the room. Hand the sheet to someone who took no part, explain nothing, and ask for three written answers: how long does the user wait, what stops if such a piece falls, how old is the data in the report. Do not correct them while they answer. Each wrong answer points to a missing word.

One person already shows the largest holes. One person does not measure how often others would go wrong, and a right answer may be luck. For the sheet that goes on the on-call wall, ask three.

## Dashes may be read as "maybe"
There is a second spontaneous reading of the broken stroke. Anna Sterzik and colleagues asked 18 people to draw lines that showed uncertain information, in eight situations, without colour. Of the 145 drawings handed in, the most used device was dashing, with 113 uses. Width came second, with 77 [@sterzik2023, p. 3-4].

The request already spoke of uncertainty, so the study does not prove that every dashed line is read that way. It shows that the association is close at hand. In an architecture diagram, it creates a concrete risk: the manager looks at the dashed arrow to Deliveries and understands "this is not ready yet" or "this happens sometimes".

Many teams do use dashes for what is planned. If that is your case, choose another sign for the event. And never use the same stroke for "asynchronous" and for "future" on the same sheet.

## Three predictions that the single stroke produces
When everything looks the same, readers fill in with what they know best. The three readings below belong to this lesson and are drawn from the case.

| Who reads | What they assume | The damage |
|---|---|---|
| Management | Everything happens in a line, and the person waits for all of it | They ask to "speed up Deliveries", which delays nobody |
| Whoever programs | Everything is a call, because that is what one does on an ordinary day | They build Deliveries as a call, and the sale falls with it |
| On call | If Deliveries stopped, the sale stopped | They wake people at three in the morning for nothing |

Notice that all three assume a **call**. It is the most familiar type, and the most expensive to assume by mistake.

# rodar
## Waiting is a sum over the arrows that are calls
Clarice's 500 milliseconds come from a rule that works for any drawing. Walk the arrows from whoever is waiting. Only calls count. Calls made one after another add up. Calls made at the same time count as the longest.

$$ E(A) = \begin{cases} \sum_i \big(t_i + E(B_i)\big) & \text{one after another} \\ \max_i \big(t_i + E(B_i)\big) & \text{at the same time} \end{cases} $$

Here $E(A)$ is the wait of whoever is at $A$, $B_i$ are the destinations that $A$ calls, and $t_i$ is the time of each. The program applies the rule to the case and to three variations.

```python rodar
arrows = {
    "Website": [("call", 200, "Shop")],
    "Shop": [
        ("call", 300, "Payments"),
        ("event", 4000, "Deliveries"),
        ("load", 900_000, "Reports"),
    ],
}


def wait(piece, kinds=("call",), together=False):
    parts = [
        ms + wait(target, kinds, together)
        for kind, ms, target in arrows.get(piece, [])
        if kind in kinds
    ]
    return max(parts, default=0) if together else sum(parts)


print("as it is:", wait("Website"), "ms")
every = ("call", "event", "load")
print("reading all as calls:", wait("Website", every), "ms")
arrows["Shop"][1] = ("call", 4000, "Deliveries")
print("Deliveries as a call:", wait("Website"), "ms")
print("calls at the same time:", wait("Website", together=True), "ms")
```

The second line is what Nina would have concluded had she taken the report seriously: more than 15 minutes to buy flowers. The third is the construction mistake of the first pass. The fourth shows a partial repair. Making the two calls at the same time saves only 300 ms, because Deliveries dominates the sum. And it creates another problem: Deliveries starts planning the route before anyone knows whether the card went through.

::: teorema Replacing a call with an event never increases the wait
If, in a drawing without cycles, a call from $A$ to $B$ becomes an event, and the time to store the notice is zero, the wait of every piece stays the same or falls.
:::
::: demonstracao
The change removes one term, which is greater than or equal to zero, from the sum or the maximum that defines $E(A)$. Removing a non-negative term does not increase a sum or a maximum. So $E(A)$ does not grow. The wait of whoever calls $A$ is a sum or a maximum in which $E(A)$ appears as an addend, and sums and maxima do not grow when an input falls. Repeat the argument arrow by arrow, going up to whoever started. With no cycles, the climb ends. $\blacksquare$
:::

The theorem has a useful reverse side: **the wait may not change at all**. If the calls are simultaneous, removing the shortest helps nobody. It is only worth touching the path that rules the time.

## What rules the time is the critical path
That path has a name. At Uber, a group built a tool to find it in real records. The company had about 4 thousand microservices and 40 thousand entry points, and the question was which of them delayed the person who asked for a ride. The critical path is the longest chain of tasks that depend on one another; shortening it is necessary to shorten the wait [@zhang2022, p. 655-656].

In one of the cases, the creation of an order, the risk assessment accounted for about 68% of the median time. Among the ways out that the team foresaw for the long term was to stop waiting for the hold on the card and to notify the person when somebody was available to serve them [@zhang2022, p. 657]. It is the same decision as Jorge's: changing the type of an arrow.

The study offers a clue for anyone who wants to read types from records. In the tool they used, the link between a piece of work and its child indicates that the first waits for the second [@zhang2022, p. 657]. The record keeps the wait. A drawing with a single stroke throws that information away.

## Each call multiplies the chance of failing, and the queue counts too
The first pass worked out 97.0% against 98.0% and warned that the queue had been left out. Let us put it in.

Suppose Shop, Payments and Deliveries work for fractions $a_L$, $a_P$ and $a_E$ of the time, the queue accepts notices for a fraction $q$, and failures are independent.

::: teorema The event helps only if the queue is steadier than the destination
With Deliveries as a call, the sale succeeds $a_L\,a_P\,a_E$ of the time. With Deliveries as an event, $a_L\,a_P\,q$. The event is better exactly when $q > a_E$.
:::
::: demonstracao
As a call, the sale needs all three pieces; as an event, it needs the first two and a queue that accepts the notice. With independence, the probabilities multiply. Divide one expression by the other: the ratio is $q / a_E$, which exceeds 1 exactly when $q > a_E$. $\blacksquare$
:::

| Queue accepts | The sale succeeds |
|---|---|
| 99.99% | 98.00% |
| 99.9% | 97.91% |
| 99% | 97.03%, the same as the call |

The last row is the one that matters. A queue set up in a hurry, on a single machine that nobody watches, gives back everything the event had gained. In the drawing, this asks for one thing: **the queue has to appear somewhere**, with a name, so that somebody asks who looks after it.

And if failures are not independent? The three pieces may share the same network. The chance that everything is up lies between two limits that always hold: at most the smallest of the fractions, and at least 1 minus the sum of what each is missing. With three pieces at 99%, that gives something between 97% and 99%. The independent sum, 97.03%, sits near the worst case. Little is lost by it; much is lost by forgetting a piece.

## The price of the event shows up in whoever comes back too soon
When an arrow becomes an event, the wait vanishes from the screen. It does not vanish from the world. It becomes an interval in which one part of the system already knows the fact and the other does not.

Deliveries takes 4 seconds to handle the notice. Suppose a person opens "my orders" at some moment in the first minute after buying, with equal chance at any instant. The chance of arriving before the route exists is 4 in 60, close to 7%. In a thousand purchases, that would be some 67 people looking at a screen with no time on it. The minute and the equal chance are assumptions for the sum. Measure your own.

The question for the drawing is what those people see. "Delivery time not set yet" is an honest answer. "Order not found" produces a call to customer service. Write the accepted delay on the arrow, and the screen gains somebody who remembers it.

The most delicate case is the person who has **only now done** the action. Someone who returns a book and asks for another straight away; someone who changes their address and opens their profile. That person knows the fact happened, because it was them. A system that denies what they saw looks broken, even when it works as drawn.

## Three notices in the air arrive in six orders
Calls made one after another have a single order. Notices do not. If the Shop sends three notices through different queues, they may be handled in any order: $3! = 6$ possibilities. With five, 120.

| Independent notices in the air | Possible orders |
|---|---|
| 2 | 2 |
| 3 | 6 |
| 4 | 24 |
| 5 | 120 |

A dependency cuts that number. If notice B can be sent only after A has been **handled**, the order between the two is fixed, and half of the possibilities go. A single queue, read by a single reader, fixes them all. Each guarantee of order has a cost, which is the subject of [aula:chave] and of [aula:canal].

In the language studied by Reniers, this is exactly what the drawing means: a figure stands for the **set** of orders that respect two rules, the sequence inside each party and departure before arrival [@reniers1999, p. 22]. The container diagram does not go that far, because it shows no sequence. But it tells you where to look. Count the dashed arrows leaving one piece. If there are three, somebody needs to have thought about six orders, or about why the order does not matter.

## The age of the data rises like a sawtooth
For the load, the question changes from "how long do I wait?" to "how old is this?". Network theory calls this measure the **age of information**: the time since the newest data that has arrived was generated. Between one arrival and the next, age grows one second per second. On arrival, it drops. Drawn over time, it is a sawtooth [@yates2021, p. 2].

```svg alt="A sawtooth chart: the age rises to 24 hours 15 minutes and drops to 15 minutes at each load. The mean is 12 hours 15 minutes. Nina opens it at 17:00 and sees data 15 hours old" legenda="The yellow line rises one hour per hour and drops when the load arrives. Shorter processing lowers the saw a little. Running more often cuts the teeth in half."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">age of the data, in hours</text><path d="M56 44V212H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M56.0 80.0L68.0 66.5L68.0 210.5L196.0 66.5L196.0 210.5L324.0 66.5L324.0 210.5L376.0 152.0" stroke="#facc15" stroke-width="3" fill="none"/><path d="M56 138.5H384" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="20" y="288" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">dashed: the mean, 12 h 15</text><circle cx="146.7" cy="122.0" r="6" fill="#fb8b8b"/><text x="380" y="288" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">dot: Nina, 15 h</text><text x="48" y="217.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="48" y="145.0" font-size="15" text-anchor="end" fill="#a9b7c6">12</text><text x="48" y="73.0" font-size="15" text-anchor="end" fill="#a9b7c6">24</text><text x="76.0" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2:15</text><text x="196.0" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2:15</text><text x="324.0" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">2:15</text><text x="220" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">three nightly loads</text></svg>
```

Let $T$ be the interval between loads and $d$ the time between the snapshot of the data and the moment it appears to the reader. Right after arrival, the age is $d$. Right before the next one, it is $T + d$. Since it rises in a straight line, the mean for someone who opens the report at an arbitrary moment is

$$ \bar{\Delta} = \frac{d + (T + d)}{2} = \frac{T}{2} + d $$

In the florist's report, $T$ is 24 hours and $d$ is the 15 minutes of processing. The age goes from 15 minutes to 24 hours and 15 minutes, with a mean of 12 hours and 15 minutes. At 17:00, it is 15 hours, as in the first pass.

The formula shows two knobs, and which of them wins. Cutting processing from 15 to 5 minutes takes 10 minutes off the mean. Running twice a day takes off 6 hours. Whoever wants fresher data touches the **interval** first. When the interval is so short that the loads almost touch, the conversation becomes one about batch or stream, and it is in [aula:lote].

For the event, age is the time in the queue plus the time to handle. On an ordinary day, that is seconds. On a day with a full queue, it may be an hour, and no stroke shows it. The relation between queue, arrival and waiting is in [aula:little].

# linhas
## What to write on each type of arrow
A different stroke separates the types. It does not say the rest. Each type has a question that only text can answer.

| Type | On the arrow, always | When the decision depends on it |
|---|---|---|
| Call | Verb and protocol: "authorises card [HTTPS]" | Time limit, and what happens when it runs out |
| Event | The fact, in the past, and where it passes: "OrderPaid [deliveries queue]" | Accepted delay, and how long the notice is kept |
| Load | The set and the rhythm: "day's sales, every night at 2:00" | By what time it must finish, and what the reader sees if it fails |

The right-hand column does not fit on every arrow, nor should it. Put it only on the two or three that somebody is going to argue about. The rest lives in the description of the piece or in its contract.

The C4 guide asks for three things that already solve half of this: every line labelled, in one direction only, and a protocol between containers [@c4notacao]. The rhythm of the load and the limit of the call are additions of this lesson.

**A reply gets no arrow.** A call already promises a reply. Drawing the way back doubles the number of lines and suggests that Payments seeks out the Shop on its own account. If the way back happens later, by another route, then it is another arrow, with another type.

## The florist in a table, ready to become a drawing
Jorge's sheet, redone, fits in six rows. This is the list you review. The drawing comes out of it.

| From | To | Type | What goes on the arrow | Note beside it |
|---|---|---|---|---|
| Website | Shop | Call | sends order [HTTPS] | The person waits |
| Shop | Payments | Call | authorises card [HTTPS] | Limit of 2 s; if it runs out, "try again" |
| Shop | Deliveries queue | Event | OrderPaid | Holds a whole day of notices |
| Deliveries | Deliveries queue | Event | consumes OrderPaid | Accepted delay: 1 minute |
| Reports | Shop Database | Load | reads the day's sales, at 2:00 | Ready by 3:00 |
| Nina | Reports | Call | looks up sales [HTTPS] | The screen shows "data up to 2:00" |

The limits in the last column are invented for the case. Three choices need explaining.

**The fifth row changed direction.** In the first pass, the arrow went from the Shop to Reports. Here, Reports fetches. Both forms exist in the world, and the difference matters: whoever starts is the one that needs the credential and the one that notices the failure. Find out which is yours before you draw.

**The fourth row leaves Deliveries.** It is the one that goes to the queue. By the rule that the arrow leaves whoever starts, the head sits on the queue. If your team prefers to show the path of the data, reverse it, and say so in the key. The guide accepts both conventions, as long as the text matches the head [@c4faqdiag].

**Nina came in.** A person who looks up a report makes a call like any other. Without her, the load seems to have no reader, and nobody asks whether yesterday's data will do.

## The queue in the middle hides who talks to whom
The time has come to put the queue in the drawing, and the first idea is usually a bad one. The team draws a large box in the centre, "Messaging", and connects everyone to it.

The author of C4 examines that drawing and considers it incorrect as a model. It does describe something true: the messages do pass through there. But with every arrow arriving at the centre, what matters most disappears, which is the coupling between those who produce and those who consume. His suggestion is to think of **each queue and each topic** as a place that stores data. Each becomes a container, and the message server is left for the deployment drawing [@c4filas].

```svg alt="Above, Shop and Website connected to a Messaging box, connected to Deliveries and Alerts. Below, Shop connects to Deliveries through the paid queue, and Website to Alerts through the visits queue" legenda="Try to say, from the upper figure alone, whether Deliveries depends on the Website. You cannot. Below, you can. The arrows show the path of the notice."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><text x="16" y="24" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">the hub: who talks to whom?</text><rect x="12" y="38" width="84" height="40" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="54" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">Shop</text><rect x="12" y="98" width="84" height="40" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="54" y="123" font-size="15" text-anchor="middle" fill="#e6edf3">Website</text><rect x="150" y="62" width="100" height="52" rx="8" fill="#232c38" stroke="#94a3b8" stroke-width="2"/><text x="200" y="93" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Messaging</text><rect x="296" y="38" width="92" height="40" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="342" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">Deliveries</text><rect x="296" y="98" width="92" height="40" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="342" y="123" font-size="15" text-anchor="middle" fill="#e6edf3">Alerts</text><path d="M98 58L138.7 74.3" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M148 78L136.5 79.9L140.9 68.7z" fill="#2dd4bf"/><path d="M98 118L138.7 101.7" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M148 98L140.9 107.3L136.5 96.1z" fill="#2dd4bf"/><path d="M252 78L285.0 62.3" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M294 58L287.6 67.7L282.4 56.9z" fill="#2dd4bf"/><path d="M252 98L285.0 113.7" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M294 118L282.4 119.1L287.6 108.3z" fill="#2dd4bf"/><text x="16" y="180" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">each queue with a name</text><rect x="12" y="196" width="84" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="54" y="223" font-size="15" text-anchor="middle" fill="#e6edf3">Shop</text><path d="M152 202v32a48.0 9 0 0 0 96 0v-32" fill="#173a30" stroke="#34d399" stroke-width="2"/><ellipse cx="200.0" cy="202" rx="48.0" ry="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="228" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">paid</text><rect x="296" y="196" width="92" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="342" y="223" font-size="15" text-anchor="middle" fill="#e6edf3">Deliveries</text><path d="M98 218L140.0 218.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M150 218L140.0 224.0L140.0 212.0z" fill="#2dd4bf"/><path d="M250 218L284.0 218.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M294 218L284.0 224.0L284.0 212.0z" fill="#2dd4bf"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M98 218H286"/></circle><rect x="12" y="262" width="84" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="54" y="289" font-size="15" text-anchor="middle" fill="#e6edf3">Website</text><path d="M152 268v32a48.0 9 0 0 0 96 0v-32" fill="#173a30" stroke="#34d399" stroke-width="2"/><ellipse cx="200.0" cy="268" rx="48.0" ry="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="294" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">visits</text><rect x="296" y="262" width="92" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="342" y="289" font-size="15" text-anchor="middle" fill="#e6edf3">Alerts</text><path d="M98 284L140.0 284.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M150 284L140.0 290.0L140.0 278.0z" fill="#2dd4bf"/><path d="M250 284L284.0 284.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M294 284L284.0 290.0L284.0 278.0z" fill="#2dd4bf"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M98 284H286"/></circle><text x="200" y="335" font-size="15" text-anchor="middle" fill="#a9b7c6">dashed: event, nobody waits</text></svg>
```

How much disappears, exactly? It can be counted. Suppose senders and readers connected to a central box, and that every sender has at least one reader and every reader at least one sender. How many different stories fit the same drawing?

```python rodar
from itertools import product


def stories(senders, readers):
    total = 0
    for cells in product((0, 1), repeat=senders * readers):
        rows = [cells[i * readers : (i + 1) * readers] for i in range(senders)]
        nobody_mute = all(any(row) for row in rows)
        nobody_deaf = all(any(col) for col in zip(*rows))
        total += nobody_mute and nobody_deaf
    return total


for n in (1, 2, 3):
    print(f"{n} on each side: {2 * n} arrows on the hub,", "possible stories:", stories(n, n))
```

With two senders and two readers, the hub figure is compatible with 7 different systems. With three on each side, with 265. The six arrows are the same in all of them. The question "if I change the format of the Shop's notice, who breaks?" has to be answered in 265 different worlds, and the drawing does not say which one is yours.

::: demonstracao Why there are 7 with two on each side
A story is a choice of which of the 4 sender-reader pairs exist. There are $2^4 = 16$ choices. Remove those that leave a sender without a reader: with the sender fixed, $2^2 = 4$ choices remain; there are two senders, 8 in all, and the empty choice was counted twice, which gives 7. The same holds for readers without a sender: 7. On both lists at once are the choices with at least one mute sender and at least one deaf reader: the empty one and those with a single pair, 5 in all. By inclusion and exclusion, the invalid ones are $7 + 7 - 5 = 9$, and $16 - 9 = 7$. $\blacksquare$
:::

## Two correct forms, and when to use each
The guide accepts two ways out and says neither is better: they tell the same story in different ways [@c4filas]. The choice is about what you want someone to ask. The criteria below belong to this lesson.

| Form | Shows well | Hides | Use when |
|---|---|---|---|
| Queue as a box | That something is stored, with an owner and a size | Makes the path between the two ends longer | Time in the queue, its owner or the backlog is under discussion |
| Name of the queue on the arrow: "OrderPaid, via deliveries queue" | Who talks to whom | That there is a piece to operate | The conversation is about dependency between teams |

For the topic, to which many may subscribe, the guide shows a variation: turning round the subscribers' arrows, so that they point **to** the topic. The drawing then says "Deliveries subscribes to OrderPaid" instead of "the topic sends to Deliveries" [@c4filas]. The advantage is that the arrow leaves whoever chose to depend. The choice between queue and topic is in [aula:canal].

**Whose queue is it?** The guide leaves the question to those who treat each service as a separate system: do the definition of the format and the operation belong to the sender, to the receiver or to a third party? The answer changes the drawing, because it changes which side of the edge the box is on [@c4filas]. There is no general answer. There is the duty to write one down. A queue without an owner is the one that fills up on a bank holiday.

## The contract describes one end; only the drawing joins the two
A team may ask why it should draw, if a message contract already exists. The answer is in the specification of AsyncAPI itself, an open format for describing applications that exchange messages.

The document describes what **one** application does: which channels it reads and to which it writes. The text says that it assumes no architecture, and advises against deriving the receiver's document from the sender's, or the reverse [@asyncapi2024]. Each file is half an arrow.

The role of the drawing is to join the halves. And the halves allow you to check it: for each event arrow, look for one document that says "I send on this channel" and another that says "I read from this channel". A channel with a sender and no reader is wasted work, or a piece that nobody drew. A channel with a reader and no sender is a wait without end. How the format of the notice changes without breaking whoever reads it is in [aula:schemareg].

## When the way back takes another route
Clarice wants to see the delivery time. A common way out is a request that returns "received" at once and the result later. There are three possible drawings, and all three are only half asynchronous.

| Drawing | Arrows | Who still waits |
|---|---|---|
| Asking from time to time | One call to request, several to ask "is it ready?" | Clarice, with the screen refreshing |
| Notice back | One call to request, one event from Deliveries to the Shop | Clarice, until the notice reaches the screen |
| Message later | One event out, one e-mail or notification back | Nobody is looking at the screen |

The HTTP standard has an answer of its own for the start of the first two: code 202 says that the request was accepted and is not yet complete. It warns that the request may end up **not** being acted on, and that HTTP has no way of sending a result code again later. The response is deliberately noncommittal [@rfc9110, section 15.3.3].

In the drawing, then, 202 does not turn the arrow into an event. It **splits it in two**: a short call, "registers route request", and another arrow, with a type of its own, by which the result arrives. Whoever draws only the first promises something that nobody delivers. The ways of getting the result to the screen are in [aula:polling] and [aula:webhook].

::: exemplo The "and then?" test
Read the arrow aloud and ask "and then?". "The Shop asks for the route, and Deliveries answers that it received the request." And then? "Then the route is ready." And how does the Shop find out? If nobody answers, an arrow is missing.
:::

## A queue with published rules: transfers between banks
Would you like to see an arrow with every answer written down? One exists, and it is in a regulation. The Reserves Transfer System, STR in Portuguese, is the system of the Central Bank of Brazil in which institutions transfer funds to one another. Its rules were approved by BCB Resolution No. 105, of 2021 [@bcb105].

An institution sends an order. What does it get back, and when does the transfer count? The text separates the two moments with care.

| Question about the arrow | What the rules answer |
|---|---|
| What does the first return guarantee? | A notice of receipt serves as proof that the order arrived, with a time and an identifier (art. 49). Arriving within hours ensures processing, and not fulfilment (art. 50) |
| When is it done? | When the balances of the accounts change in the records of the Central Bank. From then on it is irrevocable (art. 54) |
| And if there are not enough funds? | The order goes to a waiting queue (art. 52 and 56) |
| In what order does the queue move? | By level of preference and, in a tie, by arrival (art. 57). An optimisation routine may change this (art. 59) |
| And if the day ends? | Whatever is left in the queue is rejected at set times (art. 61) |
| Does it hold for everyone? | No. Certain orders, such as those from clearing houses, do not wait: without funds, they are rejected at once (art. 56) |

It is the same distinction as code 202, with a consequence in money: **received is not done**. Whoever draws the arrow "transfers funds" with a single line erases the difference that the rules spent several articles protecting.

The last row brings another lesson. The same entrance has two promises, depending on who sends. In the drawing, those are two arrows. An arrow that "sometimes waits and sometimes is refused" needs to say which case belongs to whom.

We read the text in force of articles 48 to 61 on 29 December 2026. The table is a summary; to operate, use the regulation and whoever answers for it in your institution. The path of a Pix, which uses another infrastructure, is in [aula:pixreal].

## A load disguised as a call, and the reverse
The type is not in the technology. Four disguises turn up often.

**The call that is a load.** Every hour, Reports calls the Shop over HTTPS and asks for "everything that changed". The protocol is that of the calls. But nobody waits for that answer in order to serve a customer, and the data ages between one round and the next. It is a load with an interval of one hour.

**The load that is a call.** A person clicks on "generate report" and watches the progress bar. Behind it, a batch process runs. For whoever clicked, it is a long call.

**The event that is a load.** Once a night, a program reads the sales and publishes 40 thousand notices to the queue, one per order. The queue is there, and the rhythm is that of a load. Whoever reads the drawing and sees "event" expects notices spread over the day. The queue, which had never held more than ten items, receives 40 thousand at once.

**The copy that nobody called an arrow.** A program reads the change log of the Shop's database and takes each change somewhere else. It is continuous, like an event, and the Shop does not even know it happens. Draw the arrow leaving the database, and not the application. How it works is in [aula:cdc].

The criterion for all of them: **ask the clock and the person.** What sets the arrow off, a fact, a request or a time of day? And who stands still until it finishes?

## From the execution record to the type of the arrow
You can check the types against what the system does. The open standard OpenTelemetry records stretches of work and classifies each one. Among the classes there are two pairs: `CLIENT` and `SERVER` for request and response, `PRODUCER` and `CONSUMER` for deferred execution [@otel2026]. It is the distinction of this lesson, written by another community and recorded at every execution.

| What the record shows | The arrow should be |
|---|---|
| `CLIENT` on one piece, `SERVER` on the other | Call |
| `PRODUCER` on one piece, `CONSUMER` on the other | Event |
| It always starts at the same time, with no request causing it | Load |

The first two rows come from the specification. The third is a clue from this lesson, because the standard has no class for "at an appointed time".

There are traps. In the rules for messaging, sending a message may be classified as `CLIENT` in certain cases, since the program does wait for the queue server to accept it [@otelmsg2026]. Whoever reads without knowing this draws "Shop calls the queue" and concludes that the sale depends on Deliveries. The rules of that part were still marked as in development in December 2026.

The record is also incomplete. In the study of Meta, many paths ended before their end, because of collection limits, lost records or services without instrumentation. Most could not be reconstructed, and the deepest suffered most [@huye2023, p. 426]. **The absence of an arrow from the record does not prove that it does not exist.** It proves the existence of the one that appeared.

## The key that fits on any sheet
All of this ends in four rows in the corner of the drawing. Here is a version that works when printed in black and white:

| Stroke | Word on the arrow | Means |
|---|---|---|
| Solid line | verb and protocol | Whoever is at the back end waits for the answer |
| Dashed line | "notifies", and the name of the queue | Nobody waits; it may arrive later and may arrive twice |
| Double line | set and time | Goes in a batch; between one batch and the next, the data ages |
| All | | The arrow leaves whoever starts |

The word and the stroke say the same thing twice, on purpose. If one is lost in printing, in projection or to tired eyes, the other remains.

And limit the types to three. Each new type asks the person to hold one more code in their head while reading. If a fourth appears, ask whether it changes a decision. "Video stream" may deserve a stroke of its own in a video company. At the florist's, it does not.

# quebre
## The notice that could not stop anyone, and did
The best lesson about asynchronous arrows comes from a public report by Amazon Web Services, about 25 November 2020. Tell the drawing first, as anyone would have made it.

The Cognito service looks after logins for applications. It used another service, Kinesis, to collect information about the use of its own API. The data was useful for operating, and nothing more. It was sent on a **best-effort** basis: if it got there, good; if not, never mind. The servers kept the data in a local area, to cope with delays or short stops of Kinesis [@aws2020].

On the diagram, it is a dashed line. Nobody waits for it.

That morning, Kinesis stopped responding properly, and stayed that way for hours. The local area filled up. An old defect in the code, which had never shown itself, made the Cognito servers **stand waiting for space** in the full area. People outside could no longer sign in to applications [@aws2020].

```svg alt="Above, Cognito sends to a local area with room, which Kinesis reads, and the arrow is dashed. Below, Kinesis is down, the area is full and the arrow from Cognito has become solid" legenda="Compare the first arrow in the two panels. Nobody changed the drawing; the filling changed the type. Drawn for this lesson from the AWS report; the number of blocks is illustrative."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="16" y="28" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">ordinary day: login carries on</text><rect x="12" y="50" width="92" height="56" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="58" y="75" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Cognito</text><text x="58" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">login</text><rect x="150" y="50" width="104" height="56" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="156" y="58" width="12" height="40" rx="2" fill="#34d399"/><rect x="172" y="58" width="12" height="40" rx="2" fill="#34d399"/><text x="202" y="126" font-size="15" text-anchor="middle" fill="#a9b7c6">local area, with room</text><rect x="300" y="50" width="88" height="56" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="344" y="75" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Kinesis</text><text x="344" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">reads</text><path d="M106 78L138.0 78.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M148 78L138.0 84.0L138.0 72.0z" fill="#2dd4bf"/><path d="M256 78L288.0 78.0" stroke="#2dd4bf" stroke-width="2.5" fill="none" stroke-dasharray="7 5"/><path d="M298 78L288.0 84.0L288.0 72.0z" fill="#2dd4bf"/><text x="16" y="182" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">25 Nov 2020: login waits</text><rect x="12" y="204" width="92" height="56" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="58" y="229" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Cognito</text><text x="58" y="249" font-size="15" text-anchor="middle" fill="#e6edf3">login</text><rect x="150" y="204" width="104" height="56" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="156" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="172" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="188" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="204" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="220" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><rect x="236" y="212" width="12" height="40" rx="2" fill="#fb8b8b"/><text x="202" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">local area, full</text><rect x="300" y="204" width="88" height="56" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="344" y="229" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Kinesis</text><text x="344" y="249" font-size="15" text-anchor="middle" fill="#e6edf3">down</text><path d="M106 232L138.0 232.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M148 232L138.0 238.0L138.0 226.0z" fill="#fb8b8b"/><path d="M262 218l28 28m0 -28l-28 28" stroke="#fb8b8b" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M106 78H290"/></circle><text x="200" y="320" font-size="15" text-anchor="middle" fill="#e6edf3">dashed: carries on. solid: waits</text></svg>
```

The team first added capacity, to have more area in which to keep the data. It helped at the start, and at around 7:00 errors rose sharply. The real correction was to reduce the dependency on Kinesis: the change began to be deployed at 10:15, and the service was back to normal at 14:18, Pacific time [@aws2020].

On the same day, something similar happened in another piece. Running functions in Lambda required publishing measurements to CloudWatch, which in turn depended on Kinesis. The agents kept the measurements locally. From 6:15 onwards, the backlog started to compete for memory with the functions themselves, and errors rose [@aws2020].

Two teams, two pieces of code, the same shape. **A dashed line is dashed until the place that keeps things is full.** After that, somebody decides what happens. If nobody decided, the code decides.

## Four endings for a full queue
When there is nowhere left to keep things, only four paths exist. All have a price, and one of them turns the event into a call.

| What to do | What happens to the sender | What is lost |
|---|---|---|
| Wait for space | Stands still: the event became a call | The time of whoever asked |
| Throw away the newest or the oldest | Carries on | Notices, in silence |
| Keep it somewhere larger | Carries on, until that fills up | Money and simplicity |
| Refuse the work that would produce the notice | Returns an error to whoever asked | The sale |

For measuring the use of an API, throwing data away was acceptable: the report itself says the data was best effort. For "order paid", it is not. Each important dashed arrow deserves a line in the description: "if the queue fills up, the order is refused", or "if it fills up, keeps it in the Shop's database".

How long until it fills? If $M$ notices fit, $\lambda$ arrive per second and nobody reads, the answer is $M / \lambda$. With 10 thousand places and 5 notices per second, that is 2 thousand seconds, a little over half an hour. Compare that number with the longest stop the destination has ever had. If the stop was longer, your dashed arrow has a use-by date. What to do so that the queue does not grow without limit is in [aula:pressao].

The case also shows what the usual test does not catch. A short stop passes, because the local area copes. You have to keep the destination down **for longer than $M / \lambda$**, in a test environment, and see who gets stuck.

::: limite What we do not know about the case
The report is by the company itself, written days later. It publishes neither the code nor the drawing the team used. We do not know whether there was a diagram, nor whether anyone had asked about the full area. To say that "a key would have prevented it" would be invention. What the case supports is narrower: a sending that was conceived as free of waiting may start to hold the sender back.
:::

## What confuses people who work with events
Rodrigo Laigner and colleagues, from universities in Denmark, Brazil and the United States, analysed 628 public questions from people who develop microservices with events. Among the problems are notices that are too large, formats that change, order, repetition and the difficulty of following a notice along its path [@laigner2024, p. 1].

Two findings touch the drawing directly. The first: in the questions about observing the system, almost 90% were about **following the flow of notices** between services [@laigner2024, p. 31]. One person asks how to get an end-to-end view, from those who produce to those who consume [@laigner2024, p. 30]. It is the drawing that nobody made.

The second is a short story. One person says that the only way to know whether the payment was processed is when a notice comes back. Since it sometimes does not, they created a new attempt after a while. The attempt brought repeated payments, and they had to deal with those too [@laigner2024, p. 23-24]. Read it with the definitions of this lesson: the system **needed the answer in order to continue**. It was a call, built out of two notices. The drawing with two dashed lines would have hidden that; the question "who waits?" would have shown it.

The study looks at questions on one website. Those with a problem ask, and those without do not appear. It shows **which** difficulties exist, and not how often systems with events go badly.

In Brazil, Pedro Felipe Santos Magalhães dealt with another side of the same problem, in work defended at PUC-Rio: with queues between services, it is hard to repeat a test scenario, because the order of the notices varies. He proposes a library that guarantees the order inside the test [@magalhaes2023]. Of this work, we read the abstract. The link with the drawing is ours: each dashed arrow multiplies the possible orders, and whoever reads the sheet should be able to count them.

## Two defects you can see from the shape alone
Some failures have a portrait. Whoever learns the shape finds the problem before reading the code. The two shapes below are a reading of this lesson.

**The fork.** Two writing arrows leave one piece: a solid one to the database, a dashed one to the queue. Each is right. Together, they ask what happens if the first succeeds and the second does not. The default answer is bad: the order exists, and the world does not know. Whenever you see the fork, look beside it for a note such as "the notice comes out of the database". The problem has a lesson of its own, [aula:duplaescrita], and so does the most common way out, [aula:outbox].

**The wheel.** A notifies B, B notifies C, C notifies A. With calls, a wheel like that usually locks soon, and somebody notices. With events, nobody stands still, and it may turn for ever. A "customer updated" notice makes B update its own records, which notifies C, which notifies A, which updates again. The queue fills with notices about nothing.

The wheel is not forbidden. Deliveries tells the Shop that the route is ready, and the Shop had told Deliveries that the order was paid: it is a wheel and it is fine, because the facts are different and the story ends. Faced with one, ask a question: **what makes this stop?** If the answer is "the second notice goes out only when something really changed", write it on the arrow. When the whole sequence needs a way back, with each step undoing the previous one, the subject is [aula:saga].

## The load that failed quietly
Google's reliability book describes the problems of processes that run from time to time. The custom is to collect measurements during execution and to publish them only at the end. If the process dies halfway, no measurement is left [@dennison2016]. The text also mentions the thundering herd: many workers start at the same instant and swamp the servers they share [@dennison2016].

At the florist's, this has a familiar face. The 2:00 load fails on Tuesday. On Tuesday at 9:00, Nina opens the report and sees numbers. They look fine. They stop at Monday's load. Nothing on the screen says so.

Three phrases, on the drawing and on the screen, solve more than any stroke:

- on the arrow: "every night at 2:00, ready by 3:00";
- in the report: "data up to 2:00 on Monday";
- on the on-call list: who is told if it has not finished by 3:00.

The herd can be read in the drawing too, if the time is written. Five load arrows, from five systems, all "at 2:00", arriving at the same database, are a peak marked in the calendar. With identical strokes and no time, nobody sees it.

## The same sheet in two tools
Jorge draws in Structurizr and configures nothing. Everything comes out dashed, because that is the tool's default [@structurizr2026]. It bothers him, and he changes only the calls to a solid line. Perfect. The following month, somebody else adds a new call and forgets the setting. It is born dashed. **The default of the tool has now told a lie on their behalf.**

The problem can be repaired at the root. Choose as the default the type that **cannot** be read as anything else: a warning colour, with the word "type?". That way, an arrow without a classification appears as one without a classification. Only what has been classified earns a normal stroke.

In C4-PlantUML, another common tool, dashing is a style associated with a tag: you create the tag, choose the line, and the program applies it to every relationship that carries it [@c4plantuml2026]. The approach works for both tools. The team does not paint arrows; it **marks the type**, and the stroke comes from the mark. Changing the convention later means changing one line.

## Replacing the stroke does not replace the system
There is a dishonest use of the dashed line, nearly always unintended. The review asks for "less coupling". Somebody swaps the solid arrow for a dashed one, with a queue in the middle, and the drawing passes.

Check whether the promise really changed, with three questions.

1. **Does the Shop still need something that only Deliveries knows?** If the screen still demands the time, the dependency remains. It is only longer and harder to see.
2. **Does the sender know the format the other one expects?** If each change in Deliveries forces a change in the notice, the two are still tied by the content.
3. **Does anyone look after the queue?** If not, the Shop swapped a dependency that has an owner for one that has none.

The queue separates the two in **time**. It does not separate them in subject, nor in format. What exactly it decouples, and what it leaves tied, is in [aula:canal].

The opposite path deserves respect as well. A team that replaces an event with a call is not going backwards. If the answer is necessary, the call tells the truth, and truth in the drawing is what lets you set a limit, a failure plan and an owner. An event used to pretend that nobody waits is worse than a call that admits it.

## The dashed line that takes away someone's right to say no
One change of stroke does change the system, and changes who is in charge as well. The scene is a composite and fictional, with invented numbers.

In a dairy, Production finishes a batch of cheese and asks Quality: "may I release it?". In the drawing, a solid line. The lorry waits. Haroldo, from Production, is tired of this and proposes: "we announce that the batch is ready, and Quality looks at it when they can". A dashed line. The systems team likes it: less waiting, looser parts. Caíque redraws it in ten minutes.

Filomena, who answers for Quality, looks at the sheet and says: "so I get to know about it". Nobody notices the verb.

There are 48 batches a day, over 22 days. One in every 60 is rejected, some 18 a month. The analysis takes 50 minutes, and the lorry loads and leaves in 30.

| | Question (call) | Announcement (event) |
|---|---|---|
| Who waits | The lorry, 50 minutes | Nobody |
| A bad batch | Stays at the dock | Has been on the road for 20 minutes |
| Quality's "no" | Prevents | Calls it back |
| Who has to prove their case | Whoever wants to release | Whoever wants to stop |

The last row is the one nobody said aloud. **A call gives the other side a chance to refuse. An event reports something already done.** The 18 bad batches would leave every month, and Filomena would go from deciding to complaining. Her name, though, would still be signing the report.

### Two legitimate requests on the same line
Haroldo does not want to sell bad cheese. He pays fines for late delivery, and the drivers take their idle time out on him. Of the month's 1,056 batches, more than a thousand are good and wait all the same. Filomena does not want to hold lorries. She has two people per shift and knows that, with the batch already on the road, the conversation turns into "are you quite sure?". Caíque wanted a better sheet, and nobody told him that the arrow was a signature.

So the team asks what each part of the wait protects, and splits the arrow in two:

1. **Event:** "batch ready" tells the dock, which starts loading.
2. **Call:** "may it leave?" stays with Quality, and the gate opens only with the answer.

The lorry loads while the analysis runs. The wait falls from 50 to 20 minutes. The price has a name: some 18 lorries a month will be unloaded, which is heavy work, by the dock team, who were not in the meeting. Haroldo agrees to pay for those hours from his own budget. Filomena agrees to measure whether the 20 minutes can shrink. Both sign beneath the drawing.

::: exercicio Find the hidden signature
For each change from call to event, say whether someone loses the power to refuse and what you would propose: (a) the website stops waiting for confirmation of the welcome email; (b) Purchasing starts to **tell** Legal about signed contracts, instead of asking first; (c) the hospital starts to notify the pharmacy of the prescription and releases the dose from the cabinet at the same instant. Choose one and write the sentence you would take to whoever loses.
:::
::: solucao
(a) Nobody was refusing: it is a clean improvement. (b) Legal loses its veto. One way out is to split by risk: a contract on the standard template becomes an announcement, and a new clause stays a question. (c) The pharmacy can no longer stop a wrong dose before use. If urgency demands it, list which medicines go ahead without a prior check and who accepted that, with a name from the clinical side. The sentence for Legal: "with this drawing, you will know after signature. For which contracts is that acceptable, and for which do you need to be able to say no?".

**Marking, from 0 to 5.** Separates (a) from the other two (1). Says what shifts from "prevent" to "complain" in (b) and in (c) (2). Proposes splitting the arrow instead of only accepting or refusing (1). The sentence asks rather than informs (1).
:::

### Is the right to stop enough?
A field study puts a grain of sand in this pretty story. Jop Havinga, Kym Bancroft and Andrew Rae spent three months with a water company to understand how crews decide to interrupt a job [@havinga2021, p. 5 of the manuscript]. They did so often, and without drama: on more than half of the days observed there was at least one case [@havinga2021, p. 11 of the manuscript]. What made stopping ordinary was having someone to **hand** the job to. Procedures made crews consider stopping and rarely made them stop. The conclusion goes against the recipe of writing "everyone has the authority to stop" and running a training course: it helps more to offer another way to finish the task [@havinga2021, p. 15 of the manuscript].

It is one organisation, and the article itself warns that it cannot tell how far the findings extend. Applied to the dairy, it says that the solid line does not save Filomena if every "no" becomes a crisis. The gate needs a route for the refused batch: a cold room set aside and someone to fetch it. That route is an arrow too, and it was in neither of the two drawings.

**One step up.** A principal reads every solid line that became dashed and asks "could anyone refuse here?". If so, the change is one of decision rights, and goes to whoever sets those, in [aula:alcada]. The director of the dairy holds Haroldo to account for late lorries and never asks about returned batches. With a single measure, she had chosen the dashed line months before Caíque drew it.

## When it is not worth separating
Three situations in which the distinction gets in the way. The list belongs to this lesson.

- **The context drawing, for people outside the field.** There the question is who uses it and whom we talk to. Three strokes and a key spend the attention of someone who has five minutes. The difference between audiences is the subject of [aula:c4ctx] and of [aula:doisdesenhos].
- **All the arrows are of the same type.** One sentence under the title settles it: "all arrows are HTTPS calls".
- **The question is about order and time.** The container drawing shows types, and not sequence. For "what happened between the request and the confirmation?", use the dynamic one, in [aula:c4din].

And there is a subtler abuse. A team wants to defend event-driven architecture and draws everything dashed, with light arrows that seem to cost nothing. The drawing is right, and it is advertising. The queue to operate, the order to guarantee and the data that arrives late do not appear in the stroke. If you present the choice to whoever will pay for it, write the price beside it: three pieces to watch, a delay of up to one minute, notices that may repeat.

## Who pays when the arrow has no type
The person who drew knows what they meant. The cost falls on those who were not there.

It falls on whoever is on call, who reads the sheet at three in the morning and has to decide whether to wake another team. It falls on whoever answers the phone and hears that the report "is broken", when it is only from yesterday. It falls on Nina, who asks the right question of an incomplete drawing and is still told that she did not understand.

Jorge got it right at the moment he stopped arguing and said "the way I drew it, you are right". When an intelligent person reads wrongly, **the defect is in the sheet until proven otherwise**. That is a working rule of this lesson, and not a research result.

# agora
## Twenty minutes to give types to the arrows of an existing sheet
Take a drawing in use. Bring somebody who is on call. The times are a suggestion of this lesson.

1. **Five minutes: "who stands still?".** Point at each arrow and ask only that question. Mark C for call where the answer is somebody.
2. **Five minutes: "what sets it off?".** For those left: a fact or a time of day? Mark E or L, for event or load.
3. **Five minutes: "and if the destination vanished for two hours?".** For those marked E, find out where the notices are kept and what happens when that place fills up. An "I don't know" is worth more than a quick answer.
4. **Five minutes: write.** Stroke, word and, for loads, the time. Key in the corner.

Keep the list of "I don't know"s. It is usually the best result of the meeting.

## Exercises
::: exercicio 1. Give the type
Classify and say what you would write on the arrow. (a) A bus app asks for the vehicle's position and shows it on the map. (b) The bus sends its own position every 10 seconds, and nobody confirms. (c) A health centre sends the spreadsheet of the day's vaccines at 18:00. (d) A turnstile asks a server whether the card has credit and only then opens.
:::
::: solucao
(a) Call: the person watches the screen until the answer. "Asks for position [HTTPS]". (b) Event, with a rhythm of its own: each position is a fact, and the sender does not wait. "Reports position, every 10 s". The rhythm is worth writing because it defines the age of the data. (c) Load: "day's vaccines, at 18:00". (d) Call, and the most delicate of the four: there is a queue of people behind. Write the time limit and what the turnstile does when it runs out.
:::

::: exercicio 2. Work out the wait
A person books a medical test. The Portal calls Appointments (150 ms). Appointments calls, at the same time, Insurer (800 ms) and Rooms (100 ms), and then notifies Reminders by event (2 s). How long does the person wait? Is it worth making Rooms faster? And taking Insurer off the path?
:::
::: solucao
150 + maximum(800, 100) = 950 ms. The event does not count. Speeding up Rooms changes nothing: it is not on the critical path. Taking Insurer off would bring the wait to 250 ms, but only if the person can leave the screen without knowing whether the insurer approved. That question belongs to the business, and not to the drawing.
:::

::: exercicio 3. The cheap queue
Deliveries works 99.5% of the time. The team can use a queue of its own, which it estimates at 99.0%, or a managed one, contracted at 99.9%. With Shop and Payments at 99%, work out the fraction of successful sales (a) as a call, (b) with its own queue and (c) with the managed one. What do you conclude?
:::
::: solucao
(a) 0.99 × 0.99 × 0.995 = 97.52%. (b) 0.99 × 0.99 × 0.990 = 97.03%. (c) 0.99 × 0.99 × 0.999 = 97.91%.

Its own queue makes the sale **worse** than the call, because it is less steady than the destination. The managed one helps. Two caveats: the number in the contract is a promise, and not a measurement; and the queue brings other gains, such as letting Deliveries work at its own pace, which this sum does not see.
:::

::: exercicio 4. Mean age
A panel of nursery places receives one load at 6:00 and another at 18:00. Processing takes 30 minutes. (a) What are the minimum, maximum and mean age of the data? (b) Nearly all families look between 7:00 and 9:00. Does the mean in item (a) serve them? (c) What time would you propose?
:::
::: solucao
(a) Minimum of 0.5 hours, maximum of 12.5 hours, mean of 6 + 0.5 = 6.5 hours.

(b) No. The formula assumes queries spread evenly. Between 7:00 and 9:00, the 6:00 data is 1 to 3 hours old, with a mean of 2.

(c) For those families, the present time is already good. The sum serves to defend the morning load if somebody proposes swapping it for a single one at night. With one load at 22:00, the age between 7:00 and 9:00 would be 9 to 11 hours.
:::

::: exercicio 5. How many stories?
A drawing has 2 senders and 3 readers connected to a "Messaging" box. Every sender has a reader, and every reader has a sender. How many different systems fit it? Prove it without listing them all.
:::
::: solucao
Think by reader. Each reader chooses a non-empty set of senders: 3 options with two senders. That is $3^3 = 27$ combinations in which no reader is deaf. Remove those that leave some sender mute. Sender 1 is mute when every reader chooses only 2: 1 combination. The same for sender 2: 1. Both mute at once is impossible. That leaves $27 - 2 = 25$.

Check it with the program: `stories(2, 3)` returns 25.
:::

::: exercicio 6. Find the defect
The sheet says: "Shop → Queue (dashed, event) → Deliveries. Shop → Database (solid, SQL)". The description of the Shop says: "writes the order and notifies Deliveries". Each arrow is right. What should the sheet make you ask?
:::
::: solucao
"And if the Shop writes to the database and falls before notifying?" They are two arrows leaving the same piece, for two places that store, with nothing tying them. The order exists, and Deliveries never knew. In the opposite order, Deliveries plans the route of an order that was never written.

The drawing does not solve this, but it shows the place: two writing arrows leaving together. The problem is in [aula:duplaescrita], and the most used solution, in [aula:outbox].
:::

::: exercicio 7. Criticise the stroke
A team uses: blue for call, green for event, red for load, dashes for "planned for next semester" and a thick line for "critical". There is no key, "because it is on the wiki". Give three problems and propose a smaller version.
:::
::: solucao
First, the type is only in the colour, which is lost in black-and-white printing and to some readers. Second, dashes for "planned" will collide with the custom of those who come from another team and read "asynchronous". Third, the key lives somewhere else, and the figure travels alone in presentations.

Smaller version: stroke and word for the type; "planned" written on the arrow itself or in a second drawing; "critical" out of the stroke, because it depends on the question. Key inside the image.
:::

## A qualifying case: the library network and the fine
::: exercicio 8. A case with data that disagree
The Open Reading Network is fictional. A person returns a book at the counter. The Counter system records the return and should free the person for new loans.

The facts. The official drawing shows Counter → Membership with a dashed line, "notifies return". One week of execution records shows the Counter with `CLIENT` stretches to a piece called Bus, 40 ms on average, and Membership with `CONSUMER` stretches. The Counter team says: "it is asynchronous". The assistants say that the screen "sits thinking" on book fair days, sometimes for more than a minute. People who return a book and try to take another straight away are refused "now and then". Management asks for everything to become a call, "to put an end to the problem".

Deliver: (a) the type of the arrow on an ordinary day and on a fair day, with the evidence; (b) the corrected drawing, in words; (c) an answer to management; (d) what you would measure before deciding.
:::
::: solucao
**(a)** On an ordinary day, it is an event: Membership consumes later, and the 40 ms are the time the Bus takes to accept the notice. The `CLIENT` does not prove a call to Membership; it shows the wait for the Bus. On a fair day, a screen frozen for a minute suggests that the Counter is waiting for space or for acceptance. The arrow is behaving like a call **to the Bus**. This second part is a hypothesis: the records cover one week, and the question does not say whether there was a fair in it.

**(b)** Counter → "Returns queue" [event, "book returned"; if the queue does not accept within 2 s, keeps it locally and carries on]. Membership → "Returns queue" [consumes; accepted delay: 10 s]. The queue appears as a box, with an owner. The name "Bus" leaves the centre. The limit and the delay are proposals, to be agreed with those who serve.

**(c)** Making it a call solves the people being refused, because they would be freed at once. In exchange, the Counter stops whenever Membership stops, and the line of people grows on the worst day. A way in between: keep the event, and let the counter allow **that** new loan on the strength of the return it has itself recorded a moment ago.

It is also defensible to make the call, with a short limit and a plan for when it runs out, if the network has few branches and Membership is steady.

**(d)** The age of the oldest notice in the queue, on an ordinary day and on a fair day. The time the Bus takes to accept, in the worst case and not on average. The interval between returning and asking for another book. How many people were refused because of this, and not because of a fine.

**Marking criteria.** Up to 3 points for separating the wait for the queue from the wait for the destination. Up to 2 for treating the fair day as a hypothesis and asking for data. Up to 2 for the drawing with owner, limit and delay. Up to 2 for stating the price of management's option without ridiculing it: their complaint is real. Up to 1 for noticing that the 40 ms mean hides the worst day.
:::

## A research project that fits in one semester
**Question.** Does writing the type on the arrow change what people answer about waiting and failure?

**Method.** An experiment with three versions of the same sheet: single stroke; different strokes with a key; different strokes with a key and the word on each arrow. Assign 60 people at random to the three, half from the technical area and half from management. They all answer the same eight questions, such as "how long does the person wait?" and "what stops if Deliveries falls?".

**Measure.** Correct answers, time and the confidence each person declares. The combination that matters most is error with high confidence.

**Analysis.** Compare the versions, separating technical staff and management. Register the hypothesis beforehand: the word helps management more than it helps the technical area.

**Threats.** Twenty people per version can detect only large differences. People in the field may guess the type from the names of the boxes; for that reason, use neutral names in half of the questions. A single sheet does not represent them all.

**What would already help.** We did not find, in this search, an experiment that compares strokes for calls and events in architecture drawings. Even a null result would tell a team whether it is worth fighting over the stroke or whether the word alone is enough.

# lembrar
## What is firm, what is custom and what is a bet
| Statement | Status |
|---|---|
| C4 defines no stroke for call, event or load | It is in the guide [@c4notacao] |
| Each queue or topic is a piece; the central box hides who depends on whom | Position of the author of C4 [@c4filas], with the count proved here |
| Dashed means asynchronous | Custom. In UML the head is what tells them apart [@uml251, p. 577] |
| Replacing a call with an event never increases the wait | Proved here, without cycles and with the queue time neglected |
| The event protects the sale | Only if the queue is steadier than the destination. Proved here, with independent failures |
| The mean age of data in a load is half the interval plus processing | Proved here, for queries spread evenly |
| Readers expect identical arrows to have the same meaning | Well supported in school drawings [@alikhani2018]; the step to architecture is ours |
| Typed arrows reduce the team's mistakes | A reasonable bet, with no test that we have found |

## The debate: does the type belong to the arrow or to the behaviour?
Some say that the type is a decision, and so belongs in the drawing. "We decided that Deliveries is notified." The sheet records the intention, and the system should adjust to it.

Others say that the type is a behaviour, and so only the system knows. Cognito is the strongest argument on that side: the intention was not to wait, and the servers waited.

Both are right about different things. Intention without checking ages in silence. Behaviour without intention does not say what is wrong: a record that shows waiting does not know whether it was planned. The position of this lesson is to keep the type in the drawing **and** to have a test that brings the destination down for long enough to see whether the promise holds. Turning that rule into an automatic check is the subject of [aula:fitness].

What would change the position: tools that, from the records, showed reliably the arrow that changed type in the last week. The parts exist, since the open standard records the style of communication. What is missing is coverage of the paths that the records lose.

## Open problems
::: aberto Can we detect that an event has become a call before people feel it?
The likely sign is the time the sender spends handing the notice to the queue. On an ordinary day, milliseconds. When the local area fills, it rises. The method: in a test environment, bring the destination down for increasing times, measure that sign and see how far in advance it warns. The threat is that different libraries behave in different ways when they fill up.
:::

::: aberto How do you follow a notice from end to end?
Laigner and colleagues show that this is the dominant difficulty in the questions about observation [@laigner2024, p. 30-31], and the study of Meta shows that recorded paths are lost more often the deeper they go [@huye2023, p. 426]. What is not known is whether a drawing taken from incomplete records helps, or misleads more than no drawing at all.
:::

::: aberto What is the best sign for "nobody waits"?
We know that dashes are readily associated with uncertainty, when the subject is uncertainty [@sterzik2023]. We do not know what they suggest in a diagram of systems, to people in the field and to people outside it. It is a cheap question to investigate, and the project in the previous part is a start.
:::

## Take this to work on Monday
- Open the team's most used sheet and ask, arrow by arrow: "who stands still?".
- Look for a central box called "Bus", "Messaging" or "Kafka". Replace it with the names of the queues or topics.
- Write the time on every load, and on the report's screen write how far the data goes.
- Choose the most important notice and find out how long the place that keeps it takes to fill.
- Put the key **inside** the image. The figure will travel without you.
