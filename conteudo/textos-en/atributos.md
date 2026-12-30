# ideia
## A requirement is a ruler that separates designs
The first pass used a practical test: a requirement changes the architecture when it chooses between two designs. That can be said exactly, and saying it exactly settles several arguments in meetings.

Gather in a set $D$ the designs the team takes seriously. A requirement $r$ splits that set in two: those that meet it, $S(r)$, and those that do not.

::: definicao A requirement that chooses
The requirement $r$ **chooses** within $D$ when $S(r)$ is neither empty nor the whole of $D$. If every design meets it, it is true and does not help you decide. If none does, it warns you that designs are missing or that the request has to change.
:::

Three consequences follow from that definition.

**Choosing depends on the list of candidates.** "Confirm within one day" does not choose between the queue and writing directly in Clearhill, because both meet it. It starts to choose if someone proposes receiving enrolments on paper. The question "is this requirement architectural?" is incomplete. It should add: faced with which designs?

**The adjective divides nothing.** "Fast" does not define an $S(r)$. Each person in the room defines their own, in silence, and the meeting ends in agreement because nobody compared the lists.

**An important requirement may not choose.** That the enrolment be kept is essential, and every serious design keeps it. Importance and power to choose are different measures. The architecture text needs to record both, in separate lists.

## The words "non-functional" were born without an agreed definition
For decades, books separated what the system does from how well it does it. The first part became "functional requirement". The second was left with a name made of negation.

Martin Glinz, at the University of Zurich, gathered the definitions in circulation in 2007 and found three problems [@glinz2007, p. 1-4]. One of **definition**: authors used words such as property, attribute, quality and constraint without agreeing what each one meant. One of **classification**: the subdivisions differed from author to author. And one of **representation**, which is the most interesting.

He gives an example about security. "The system shall prevent any unauthorised access to customer data" looks non-functional. So does "the chance of an unauthorised person gaining access to the data shall be below 1 in 100,000". Now write: "the database shows the data only to those who signed in with a username and password". It has become a function. The concern is the same. The way of writing changed.

Glinz draws from this a rule that is useful here: it is the **representation** that determines how the requirement will be verified. What is written in numbers is measured. What is written as an operation is tested. What is in words of quality depends on somebody's opinion [@glinz2007, p. 4]. He proposes calling attribute whatever deals with performance or with a specific quality, and constraint whatever limits the solutions beyond what those need.

Nine years later, Jonas Eckhardt, Andreas Vogelsang and Daniel Méndez Fernández went to look at real documents. They classified 530 requirements labelled non-functional, from 11 industrial specifications. Three quarters of them, 74.7%, described the behaviour of the system, visible from outside or internal [@eckhardt2016, p. 6]. The conclusion is in the title as a question: perhaps non-functional requirements are not non-functional.

The practical consequence is good. If most of them describe behaviour, most can be written as a situation and a response, and checked. That is what the scenario does.

## Ninety people describe what makes a requirement weigh
The expression used in the trade is **architecturally significant requirement**. Lianping Chen, Muhammad Ali Babar and Bashar Nuseibeh, cited on the first pass, built the best known framework for it from interviews with 90 practitioners, who had more than fourteen hundred years of experience between them in over 500 organisations [@chen2013]. The study describes how these people recognise such a requirement. It does not measure whether they are right.

The definition by sets and the description by interviews complete each other. The first says **what it is** to weigh on the choice, and works only with the designs on the table. The second helps before that, while there is no design yet: experience points to the suspects. A usual list of suspects, which is this lesson's own:

- it speaks of a peak, a failure or a deadline that comes from outside;
- it reaches many parts of the system at once, such as recording who viewed each item of data;
- it goes against a habit of the house, such as working without a network;
- it came with the word "never" or "always";
- nobody in the room knows how they would test it.

The last is the most reliable. If the team cannot imagine the test, it has not understood the expected response, and is about to choose a design in the dark.

## Where the six-part scenario comes from
The format on the first pass has known authors. Mario Barbacci and colleagues, at the Software Engineering Institute of Carnegie Mellon University, published in 2003 the third edition of a workshop for discovering quality attributes **before** an architecture exists. The reason appears early on: the attributes are often missing from the requirements document, or are there in vague form [@barbacci2003, p. 1].

A scenario needs, at the very least, a stimulus and a response. The authors insist on the **measure** of the response with an argument from common sense: given enough time and money, any change is possible. Saying that the system "allows a part to be replaced" excludes nothing. Saying that the replacement takes one person less than two weeks forces the architecture to be a certain way [@barbacci2003, p. 4]. In the last step of the workshop, the scenarios with most votes are refined into six parts [@barbacci2003, p. 11].

| Part | Question | In Clearhill |
|---|---|---|
| Source of the stimulus | Who or what triggers it? | Families asking for a place |
| Stimulus | What happens? | The form is submitted |
| Environment | In what situation? | Opening day, 4,000 submissions in 5 minutes |
| Artefact | Which part is hit? | The receiving of enrolments |
| Response | What does the system do? | Keeps the request and returns a number |
| Measure | How do we know it was good? | 95% within 3 seconds, from the button to the number on the screen |

Compare it with the spoken version at the council's first meeting: "enrolment has to be fast even when everybody arrives together". Three parts were there, hidden. Nobody noticed that the other three were missing.

The **environment** is the most forgotten part. A response that is undemanding on an ordinary day can be hard at the peak, and one that is acceptable during maintenance may be unacceptable at opening time. The same requirement, in two environments, is two requirements.

## The opposite route: starting from a catalogue
The workshop starts from people and arrives at qualities. The other direction exists: start from a list of known qualities and ask about each one. The international standards on software quality have lists like that, and some people adapt them to one kind of system.

Joyce França did so in her doctorate, at the Federal University of Uberlândia. She built a quality model for service-oriented applications, based on the ISO/IEC 25010 standard, and used it to guide the architecture decisions of an electronic health record for a public hospital. Specialists assessed the process, and health professionals assessed the tool [@franca2017, p. 151-152].

The two routes err on different sides. The catalogue ensures that nobody forgets security, and invites people to fill in fields without conviction. The workshop brings the real pain of those who use the system, and forgets what nobody in the room has lived through. In practice, use the catalogue **after** the conversation, like someone checking a suitcase before closing it: go down the list and ask whether the silence about each item is a choice or an oversight.

## The name of the attribute matters little; the kind of situation matters a lot
Meetings about quality often spend the first hour on vocabulary. Is a crash caused by too much load a problem of performance, of availability or of security? People who have led dozens of these workshops give a blunt piece of advice: it does not matter what the attribute is called, as long as there is a scenario saying what it means [@barbacci2003, p. 10]. Write the situation and move on.

The same text separates scenarios into three types, and that separation does change the conversation [@barbacci2003, p. 10].

- **Use:** what is expected to happen. "4,000 submissions at 8 a.m. on the first day."
- **Growth:** what is expected to change. "Within two years, the neighbouring district starts using the same system."
- **Exploratory:** what nobody expects, used to find where the design breaks. "What if 40,000 people arrive, because a false message said the places run out today?"

The lists that teams bring hold almost only the first type. The second decides how much change will cost. The third becomes a promise to nobody, and teaches the most: it shows in what way the system fails. Failing with "come back at 10" is very different from failing by losing requests.

## A rival theory: perhaps there are no requirements
Paul Ralph defends an uncomfortable idea with a short argument. Call a requirement a feature that is **necessary** to reach a goal. If there are several possible solutions, the only necessary features are those present in all of them. So the set of requirements is the intersection of the solutions. And the intersection may be empty [@ralph2013, p. 2-3].

His example: a company wants to protect itself from malicious programs and writes the specification for a sophisticated antivirus. Someone asks why not change the operating system. Suddenly, the "requirements" were features of one of the solutions.

Go back to Clearhill. "The system withstands 4,000 submissions in 5 minutes" looks like a requirement. The education office's goal is that every child has a place and that no family loses the night. Opening enrolment by neighbourhood, on different days, reaches the goal without anyone withstanding 4,000 submissions. Drawing lots for the order, instead of rewarding whoever arrives first, puts an end to the 8 a.m. race.

The 8 a.m. scenario, then, carries a policy decision: that the order of arrival matters. People who write scenarios make decisions like that without seeing them. The defence is to ask, for each one, **what goal it serves, and whether there is another way of serving it**. If there is, the scenario is a choice, and the text has to say so.

::: debate Who is right?
Barbacci and colleagues treat the scenario as discovery: the stakeholders know what they need, and the workshop draws it out. Ralph treats it as invention presented as discovery. Both positions have their place. A limit that comes from outside, such as a deadline set by law, is discovered. A "95% within 3 seconds" is agreed. The trouble starts when the second kind is treated like the first.
:::

## What belongs to the neighbouring lessons
This lesson deals with writing the scenario and knowing whether it was met. What to do when two scenarios pull in opposite directions is the subject of [aula:tradeoff]. Turning the scenario into an operating target, with an error budget, is that of [aula:slo]. Understanding why the longest times grow with the number of calls is that of [aula:cauda]. Making the computer check the rule at every change is that of [aula:fitness]. And writing down what the system will not do is that of [aula:naoescopo].

# imagine
## The bridge teaches how to ask, and hides who measures
**Where it is right.** "Two loaded lorries, side by side, in a storm wind" is a complete scenario. It has a load, a situation and a part of the structure. Before building, the engineers can calculate. Afterwards, they can test with real lorries.

**Where it misleads.** The weight of a lorry does not change because the bridge opened. The use of a system does. An enrolment page that works well attracts people who used to go to the counter, and the load grows because of the quality. A software scenario has an expiry date, and the bridge gives no warning of that.

There is another difference. The bridge answers yes or no: it holds or it falls. The system answers with a **distribution**. Some submissions take half a second, others nine. That is why the software scenario needs a proportion, and the bridge does not.

**What it hides.** In the story, someone said "two lorries". Who? If the council asked the people who cross on foot, the scenario would have a pavement, a handrail and lighting. The scenario records the needs of whoever was in the room when it was written.

# preveja
## We look at the fastest and call it the best
The first design has the seven shortest times, and many people bet on it. The bet follows a reasonable rule: in most submissions, it wins. The scenario asks something else. It does not want to know who wins more often, but how many families stay within the limit.

The two questions have opposite answers in this rehearsal, and both answers are right. Before predicting the winner, read the measure aloud.

## The first number in the conversation pulls all the others
The lesson recommends proposing a number and asking whether it is wrong. That works, and it has a known side effect. Amos Tversky and Daniel Kahneman described **anchoring** in 1974: when a value appears before the estimate, people adjust from it, and adjust too little [@tversky1974].

If you say "3 seconds?", the education office answers "oh, 4 is fine". If you say "10 seconds?", it answers "better make it 8". Both numbers seem to come from them.

Three precautions reduce the problem. They are this lesson's recommendation, resting on that mechanism.

- Ask first for the **story**: "tell me about the last time the wait was bad; what did the person do?".
- Then ask for the **two extremes**: "from what point does nobody notice an improvement? From what point do people give up?".
- Only then propose the number, and say where it came from.

The extremes were not picked at random. Björn Regnell, Richard Berntsson Svensson and Thomas Olsson organised a whole method around them. The opening question is whether slightly better performance would be worth much more, and whether much better performance would cost only a little more [@regnell2008]. This lesson's reading is that value goes up in steps: between one step and the next, improving changes almost nothing for the people who use the system.

## Five in a hundred sounds small, until you count per person
"95%" sounds like almost everybody. Two sums correct the impression.

The first swaps the percentage for people: 5% of 4,000 is 200 families, enough to fill four buses. The second swaps the submission for the person who submits several times. If each submission has a 5% chance of being slow, with no relation between them, a family with three children has a $1 - 0.95^3 \approx 14\%$ chance of going through at least one delay. Someone who uses a system twenty times a month has 64%.

The percentage per **submission** describes the system. The percentage per **person** describes the lives of those who use it. A target of 95% per submission in something used all day long promises, in practice, that nearly everyone will have a bad experience each month. That may be acceptable. It has to be said.

## The solution usually arrives dressed as a requirement
Another prediction that fails: that every sentence with "must" is a requirement. "The system must use a queue." "It must run in two regions." "It must have an admin screen." These are designs. Somebody solved a problem in silence and delivered only the answer.

The sign is that the sentence speaks of a **part**, and not of a situation. The remedy is one question: "what bad thing would happen without this?". The scenario usually comes out of the answer. "If a region goes down, enrolment stops" becomes "with one region offline, submissions are back within 15 minutes". Now two regions are one option among others.

There are exceptions. Sometimes the part really is an obligation, because the contract, the law or the team that runs it imposes it. Glinz calls this a constraint, something that limits the space of solutions beyond what the rest requires [@glinz2007, p. 4-5]. A constraint is legitimate. It only has to appear under that name and with whoever imposed it, so that someone can ask, one day, whether it still holds.

## Where the seconds come from
People who write "within 3 seconds" tend to feel that there is a universal standard. There is no number, there is a context.

Fiona Nah studied how long people accept waiting for a page when looking for information. The result was around 2 seconds. And showing that something was happening lengthened the wait they tolerated [@nah2004]. The second half is worth more to architecture than the first: giving feedback changes the requirement.

The experiment is from 2004, on looking for information. A mother trying to secure a place for her child does not leave the page after 2 seconds. She waits, distressed, and opens another three tabs, which increases the load. Tolerance and harm are different things. Use studies like this to raise questions, and your own rehearsal to answer them.

## What is missing from a real document is hardly ever noticed
Return to Eckhardt's 530 requirements. Among those that described behaviour, 13.6% spoke of time. Only 4.6% used some notion of **probability**, with or without time [@eckhardt2016, p. 7]. That is 18 requirements out of 396.

It means that sentences such as "95% of submissions" are rare in industrial documents. The common form is "the system responds within 3 seconds", without saying in what proportion. Read literally, the sentence demands 100%, and no system meets it. Read with good will, each person understands a different proportion.

The same sample brings another fact for this lesson: 21.5% of the behavioural requirements dealt with the architecture, and the larger part, 68.9%, with what appears at the interface [@eckhardt2016, p. 7]. A requirement that changes the structure often arrives dressed as a detail of the screen.

::: limite What those percentages allow us to say
They come from 11 specifications in a few companies, and the authors warn that the data may reflect the sectors chosen. This is not a portrait of every document in the world. It is a reason to open yours and count.
:::

## Each person thinks the others understood the same
Colin Werner, Ze Shi Li, Neil Ernst and Daniela Damian followed three small organisations that were scaling up the practice of delivering software continuously. They found 41 tasks redone because people did not understand a quality requirement in the same way. In 78% of them, the lack of understanding was avoidable [@werner2020, p. 1]. Among the causes most often named were the fast pace, in 33 of the 41 tasks, and the lack of knowledge of the business, in 29 [@werner2020, p. 4-5].

The other 22% teach something too. In part of the cases, nobody could have known beforehand. The understanding emerged when the first version was used. A scenario written early is a hypothesis, and the text should allow it to be corrected.

# rodar
## The number matters only when it passes a design
Teams spend meetings deciding between 3 and 4 seconds. One property of the ruler shows when that argument is worth having.

Suppose the requirement has the form "the measure stays within $L$", and each design $d$ has a measured value $v_d$. Then $S(L) = \{\, d : v_d \le L \,\}$.

::: teorema Between two neighbouring designs, the limit changes nothing
Put the measured values in order: $v_1 \le v_2 \le \dots \le v_n$. If $L$ and $L'$ lie in the same interval $[v_i, v_{i+1})$, then $S(L) = S(L')$.
:::

::: demonstracao
Take a design $d$. If $v_d \le v_i$, then $v_d \le L$ and $v_d \le L'$, because both limits are greater than or equal to $v_i$. If $v_d \ge v_{i+1}$, then $v_d > L$ and $v_d > L'$, because both are below $v_{i+1}$. Since there is no value between $v_i$ and $v_{i+1}$, every design falls into one of the two cases. The sets are equal.
:::

Apply it to the rehearsal. With ten submissions, 95% requires all ten to fit. The queue's worst time is 2.7 seconds, and writing directly has 9.0. Any limit from 2.7 up to a little under 9 seconds chooses the queue. Arguing over whether to agree on 3 or on 5 does not change the design. It changes the promise made to families, and that deserves a conversation, with another agenda and other people.

```svg alt="Time scale with the queue at 2.7 seconds and writing directly at 9 seconds; the band between the two is marked as the same choice" legenda="The circle is the worst time for the queue, and the triangle the worst for writing directly. The yellow bar is the limit in the requirement. While it moves inside the green band, the chosen design does not change."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M24 120H384" stroke="#64748b" stroke-width="3"/><rect x="121" y="96" width="227" height="48" fill="#12302a" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><path d="M24 120H384" stroke="#64748b" stroke-width="3"/><circle cx="121" cy="120" r="9" fill="#6aaeff"/><path d="M348 109l11 20h-22z" fill="#fb8b8b"/><text x="121.2" y="82" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">queue</text><text x="121.2" y="62" font-size="15" text-anchor="middle" fill="#6aaeff">2.7 s</text><text x="358" y="82" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">direct</text><text x="348" y="62" font-size="15" text-anchor="middle" fill="#fb8b8b">9.0 s</text><path class="move" d="M132 150V172" stroke="#facc15" stroke-width="4"><animateTransform attributeName="transform" type="translate" values="0 0;200 0;0 0" dur="6s" repeatCount="indefinite"/></path><text x="222" y="113" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">same choice</text><text x="24" y="166" font-size="15" text-anchor="start" fill="#a9b7c6">0 s</text><text x="200" y="196" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the limit can move along here</text><text x="200" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">and the queue is still the only one that meets it</text></svg>
```

The practical rule: before refining the number, measure the candidates. If none is close to the limit, close the meeting. If one is at 2.9 and the limit is 3, then yes, every tenth matters.

## One missing word changes the wait from zero to four minutes
"Four thousand families arrive together." How long does "together" last? The question sounds like nitpicking. Do the sum with four windows. The writing capacity, 13 per second, is invented.

In 4 minutes there are 240 seconds, and the database writes $13 \times 240 = 3120$ submissions. That leaves $4000 - 3120 = 880$, which take another $880 / 13 = 68$ seconds. That is how long the last person waits.

| Window | Arrivals per second | The last person waits |
|---|---|---|
| 10 minutes | 6.7 | 0 seconds |
| 5 minutes | 13.3 | 8 seconds |
| 4 minutes | 16.7 | 68 seconds |
| 1 minute | 66.7 | 248 seconds |

The model is as plain as it can be: arrivals are uniform, the database writes at a steady pace, and the line grows when more arrives than leaves. With the same 4,000 families and the same database, the last person waits nothing, 8 seconds or more than four minutes. The number of families alone did not describe the load.

Notice 10 and 5 minutes. The window was cut by half, and the system went from comfortable to insufficient. Close to capacity, small changes in arrival have a large effect. That is why the environment of the scenario needs **quantity and time**.

::: limite Where the model fails
Families do not arrive at a uniform pace. Some wait for the clock to turn and arrive in the first second. Those who get no answer try again and become load. With irregular arrival, the real wait is worse than the one in the table. Use the sum to find questions, and a load rehearsal to find answers.
:::

## The queue met the scenario by changing what "finish" means
There is something hidden in the comparison on the first pass. The queue did not make the database faster. The same 4,000 writes still take $4000/13 \approx 308$ seconds. What changed was the moment when the clock stops. In the first design, it stops with the enrolment written. In the second, it stops with the request received.

Is that cheating? It depends on what was agreed. If the family needs to know that the request arrived, the queue complies honestly. If it needs to know that **there is a place**, the queue postponed the answer and passed the test.

A good scenario says where the clock starts and where it stops. Brazil has a public example. The timing manual for Pix, the central bank's instant payment system, defines a percentile and a time for the experience of the payer: 50% of transactions within 6 seconds and 99% within 10. And it defines both instants, by name: when the payer is an individual, the clock starts at $t_{0'}$, the moment when the institution receives the confirmation to send the order, before any security checks. It stops at $t_{6a}$, when the institution reports the result [@bcbpix, p. 9 and 11].

```svg alt="Timeline with three points: button pressed, received and place confirmed; the queue's clock runs to received, and the family's to the place being confirmed" legenda="Read from left to right. The solid green bar is the time the queue shortened. The dashed red one is the time the family lives through, and the queue did not shorten it."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M30 110H372" stroke="#64748b" stroke-width="4"/><circle cx="44" cy="110" r="9" fill="#6aaeff"/><circle cx="150" cy="110" r="9" fill="#facc15"/><circle cx="356" cy="110" r="9" fill="#c084fc"/><text x="30" y="60" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">button pressed</text><text x="150" y="84" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">received</text><text x="376" y="60" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">place confirmed</text><path d="M44 68V98M356 68V98" stroke="#475569" stroke-width="2"/><path d="M44 146H150" stroke="#34d399" stroke-width="6"/><path d="M44 200H356" stroke="#fb8b8b" stroke-width="6" stroke-dasharray="12 5"/><text x="160" y="151" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">the queue's clock</text><text x="200" y="188" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the family's clock</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M44 110H356"/></circle><text x="200" y="238" font-size="15" text-anchor="middle" fill="#e6edf3">Both clocks start together.</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">A scenario has to say which one counts.</text></svg>
```

Read the detail "before any security checks". Without it, an institution could run a slow check, start the clock only then and declare 3 seconds. For companies, the start is a different one, after the checks, and that is written down too. A serious scenario defines the start, the end, the proportion and the exclusions.

For Clearhill, the way out is two scenarios:

1. 95% of submissions receive a reference number within 3 seconds, counted from the press of the button to the number on the screen.
2. 99% of families receive the answer about the place by 6 pm the same day.

The second belongs to the queue as much as the first. Whoever writes only the first leaves the hard part without an owner.

## Why the average lets things through, and what the percentile hides as well
The challenge on the first pass showed that both designs have an average below 3 seconds. An old inequality, attributed to Markov, states the largest amount of damage an average can hide.

::: teorema How many people can wait a long time without spoiling the average
If times are never negative and the average is $\mu$, the share of submissions taking $t$ or more is at most $\mu/t$. And that maximum can be reached.
:::

::: demonstracao
Let $f$ be the share of submissions with a time of at least $t$. Those submissions contribute at least $f\,t$ to the average, and the others zero or more. So $\mu \ge f\,t$, or $f \le \mu/t$. The maximum happens when a share $\mu/t$ takes exactly $t$ and the rest takes zero.
:::

With an average of 3 seconds, up to 10% of families could wait 30 seconds. That is 400 people out of 4,000, and the report would say "within target". The average is good for working out how many machines to buy. For describing what people go through, it fails.

The percentile corrects that and opens another hole. "95% within 3 seconds" says **nothing** about the other 5%. They may take 4 seconds or four hours. That is why the central bank used two points for Pix, the half and the 99%, besides a hard limit: after 40 seconds in the primary channel, the transaction is rejected [@bcbpix, p. 3]. The design of the three numbers is a lesson. The first describes the ordinary case, the second limits the tail, and the third says what happens to whoever went beyond everything.

For Clearhill, the third number would be: "no submission spends more than 30 seconds without a response; after that, the screen says the request was not received and how to try again". A hard limit with a dignified way out is worth more than another nine after the decimal point.

## What going from 95% to 99% is worth
"Why not 99%?" is the question that always comes up. It has an answer in money and in harm, and it is wise to do both sums.

In money, with invented numbers: each family that waits too long rings the education office, and the call costs £3 of staff time. With 95%, that is 200 families and £600. With 99%, it is 40 families and £120. The gain is £480 a year, because enrolment happens once. If the extra capacity costs £1,500, it does not pay **for that reason**.

In harm, the sum changes unit. If waiting meant losing the place, 160 fewer children out of school cannot be compared with £1,500. That is why Tomé, in the dialogue of the next section, asks what happens to those in the 5%. Noêmia's answer, "they try again and do not lose the place", is what allows the sum in money. With another answer, the proportion would stop being a choice about cost.

The right order is this: first change the design so that being left out is **cheap** for the person. Then discuss how many are left out. Keeping the request and the time of arrival turns an unfair wait into an annoying one, and that is worth more than four percentage points.

## Sharing the limit among the parts demands more of each one
A scenario speaks of the whole journey. The team has to tell each part how much it may spend. The Pix manual does that: besides the experience of the payer, there is a limit for the institution that starts the payment, 1.5 seconds in 95% of cases, and another for the one that receives and authorises it, 2.3 seconds in 95% [@bcbpix, p. 10].

It is tempting to add up: if each part meets 95% of its share, the whole meets 95% of the total. It does not, necessarily.

::: teorema What can be guaranteed for the total
A journey goes through $k$ parts. Part $i$ stays within its limit $L_i$ in at least a proportion $1-m_i$ of the times. Then the journey stays within $L_1 + \dots + L_k$ in at least

$$ 1 - (m_1 + m_2 + \dots + m_k) $$

of the times, with no assumption about the relation between the parts.
:::

::: demonstracao
If every part stays within its limit, the sum of the times stays within the sum of the limits. So the journey can overrun only when at least one part overruns. The chance of at least one overrunning is at most the sum of the chances of each. So the journey overruns in at most $m_1 + \dots + m_k$ of the times.
:::

With two parts at 95%, the guarantee for the total falls to 90%. With five parts, to 75%. Read the other way round, the sum says what to ask for: to guarantee 95% on a journey with five parts, without knowing how they relate, ask for 99% from each.

The guarantee is pessimistic, because a quick part often makes up for a slow one. The team can measure the whole journey and discover some slack. The expensive mistake is the opposite: handing out limits at 95%, receiving five green reports and not understanding why families complain.

## Ten submissions within the limit prove little
In the rehearsal, the ten submissions through the queue fitted into 3 seconds. The scenario speaks of 95%. Can we say it was met?

Suppose the true proportion is exactly 95%. The chance of ten submissions in a row going well is $0.95^{10} \approx 0.60$. A system right on the limit would pass this rehearsal six times out of ten. And even a much worse system would pass sometimes. With ten out of ten, the claim that holds with 95% confidence is modest: the true proportion is at least 74%.

::: teorema How many submissions with no failure are needed
If all $n$ independent submissions stay within the limit, we can state with confidence $1-\alpha$ that the proportion within the limit is at least $q$ when

$$ n \ge \frac{\ln \alpha}{\ln q} $$
:::

::: demonstracao
If the true proportion were $p < q$, the chance of seeing $n$ successes in $n$ would be $p^n < q^n$. Asking for that chance to be at most $\alpha$ for every $p < q$ amounts to asking for $q^n \le \alpha$. Taking logarithms, $n \ln q \le \ln \alpha$. Since $\ln q < 0$, dividing reverses the inequality: $n \ge \ln \alpha / \ln q$.
:::

For $q = 0.95$ and $\alpha = 0.05$, it gives 58.4. That is 59 submissions, all within the limit. The same sum, done with the binomial distribution, says what happens when some failures are accepted. It shows a side that hardly anyone looks at: the chance of **failing a good system**.

The first row comes out of a calculator. If the system complies 98% of the time, the chance of 59 submissions in a row within the limit is $0.98^{59} = 30\%$. If it complies 99% of the time, it is $0.99^{59} = 55\%$.

| Late ones accepted | Submissions | Passes, if 98% true | Passes, if 99% true |
|---|---|---|---|
| 0 | 59 | 30% | 55% |
| 1 | 93 | 44% | 76% |
| 3 | 153 | 63% | 93% |
| 10 | 336 | 92% | 100% |
| 38 | 991 | 100% | 100% |

And the lesson's rehearsal, with 10 out of 10? A system that complies exactly 95% of the time would pass it in $0.95^{10} = 60\%$ of cases.

With 59 submissions and no failure accepted, a system that complies 99% of the time is failed in almost half of the rehearsals. The test protects against the bad system and punishes the good one. With 991 submissions and up to 38 late ones, both mistakes become rare. A small rehearsal is not a cheap version of the large one. It answers a weaker question.

```svg alt="Chart of the chance of passing by the true share: the curve for 59 submissions rises slowly, and the one for 991 submissions rises almost like a step right after 95 per cent" legenda="Across, how far the system really complies. Upwards, the chance that the rehearsal passes it. The solid blue line, with 59 submissions, comfortably passes only systems close to perfection. The dashed green one separates well those that comply from those that do not."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M56 30V220H386" fill="none" stroke="#64748b" stroke-width="2"/><polyline points="56,220 64,220 72,220 80,219 88,219 96,219 104,219 112,219 120,219 128,218 136,218 144,218 152,218 160,217 168,217 176,216 184,215 192,215 200,214 208,213 216,211 224,210 232,208 240,206 248,204 256,201 264,198 272,194 280,190 288,185 296,180 304,173 312,165 320,156 328,146 336,134 344,121 352,105 360,86 368,65 376,40" fill="none" stroke="#6aaeff" stroke-width="4"/><polyline points="56,220 64,220 72,220 80,220 88,220 96,220 104,220 112,220 120,220 128,220 136,220 144,220 152,220 160,220 168,220 176,220 184,220 192,219 200,218 208,216 216,211 224,202 232,188 240,168 248,141 256,112 264,85 272,64 280,50 288,43 296,41 304,40 312,40 320,40 328,40 336,40 344,40 352,40 360,40 368,40 376,40" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="10 5"/><path d="M216 34V220" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 5"/><text x="209.99999999999977" y="48" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">agreed: 95%</text><text x="384" y="206" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">59 cases</text><text x="209.99999999999977" y="86" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">991 cases</text><text x="50" y="46" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="50" y="225" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="56.0" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">90%</text><text x="215.99999999999977" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">95%</text><text x="372" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><text x="216" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">true share within the limit</text><text x="200" y="288" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">A small rehearsal fails even good systems.</text></svg>
```

::: experimento Do it with your latest measurement
Take a requirement with a percentage and a test report. Count the submissions measured and those that went past the limit. A spreadsheet has the cumulative binomial distribution ready to use: enter how many went past the limit, how many were measured and the share the requirement tolerates, such as 0.05. If the result is above 0.05, the rehearsal did not prove what the report says. Repeat with twice as many submissions.
:::

The sum assumes **independent** submissions, and that is the most fragile assumption. A thousand submissions made in the same minute, on the same machine, share the same hiccup of the network. They are worth far less than a thousand spread over ten rehearsals, on different days. Always say how many rehearsals were run, as well as how many submissions.

# linhas
## A scenario put together piece by piece
Books show the finished scenario. The work lies in getting to it. This is a fictional dialogue between Noêmia, from the Clearhill education office, and Tomé, from the technical team. On the right, what each answer added.

| Tomé asks | Noêmia answers | What the scenario gained |
|---|---|---|
| Tell me about the last time it went wrong | Last year it froze at 8, and there were mothers crying on the phone | Environment and harm |
| What was the person trying to do? | Submit the form they had already filled in | Stimulus and artefact |
| How many, in how long? | About 4,000. Nearly all in the first five minutes | Load with a window |
| Where does that number come from? | From the total of places; the time I guessed from the phone calls | What is measured and what is a guess |
| What do they need to see in order to relax? | That it arrived. The place can come later | A response in two stages |
| After how long do they give up or ring? | About ten seconds | The bad extreme |
| If 1 in 20 waits longer, what happens to them? | They try again. They do not lose the place | The price of not being 100% |
| And if they are on a phone, somewhere with a poor signal? | Ah. Many of them are | Who is in the 5% |

The fourth question and the last are the ones most often missing. One separates fact from guess. The other opens the next section.

## The 5% left out have names and addresses
"95% of submissions within 3 seconds" allows 5% to wait longer. With 4,000 families, that is 200. The sentence does not say **which**.

::: teorema The overall percentage can hide a whole group
If a share $m$ of the cases may fall outside the limit and a group makes up the share $g$ of the total, the proportion of people in that group outside the limit can reach

$$ \min\!\left(1, \frac{m}{g}\right) $$

without the overall scenario being broken.
:::

::: demonstracao
In the worst case, all the late ones belong to the group. The late ones are the share $m$ of the total, and the group is the share $g$. Within the group, that gives $m/g$, if $m \le g$. If $m > g$, there are enough late ones to cover the whole group, and the proportion reaches 1. The total of late ones is still $m$, so the overall scenario is met.
:::

Do the sum. If 20% of families use a poor connection, up to 25% of them may be left out with the scenario met. If a group is 5% of the total, it may be left out **entirely**.

```svg alt="Two bars: overall, 5 per cent outside the limit; zooming in on the 800 families with a poor connection, 25 per cent outside" legenda="The top bar is the total. The bottom one enlarges its last fifth, the families with a poor connection, in the worst case. The red is the same set of people in both."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">All 4,000 families</text><rect x="14" y="42" width="372" height="34" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="367" y="42" width="19" height="34" fill="#fb8b8b"/><text x="190" y="65" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">95% within the limit</text><path d="M312 76L14 132M386 76V132" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5"/><rect x="14" y="134" width="372" height="44" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="293" y="134" width="93" height="44" fill="#fb8b8b"/><text x="150" y="161" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">75% within</text><text x="339" y="161" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">25%</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">the 800 with a poor connection</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Those left out may all be in the same group.</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Measure by group as well.</text></svg>
```

This stops being a hypothesis when you look at a real country. In Brazil's 2025 household survey on technology, TIC Domicílios, 65% of internet users go online by mobile phone only. In the poorest social classes, D and E, it is 87%, and in class A, 5%. In rural areas it is 83%, and in urban ones, 62% [@cetic2025]. A team that rehearses enrolment on computers, on the office network, measures the service that class A receives.

Remember that slowness is not drawn by lot. It gathers on those with an old handset, a weak signal and little data credit, who are often the people who depend most on the public service. The remedy is small and changes the rehearsal: **repeat the measure by group**. "95% of submissions within 3 seconds, overall and also among those made by phone on a mobile network."

## Not everything is measured in seconds
Time dominates the examples because it is cheap to measure. The format works for any quality, as long as somebody invents the measure. Seven short scenarios, all fictional, show the kind of measure each one calls for.

| Quality | Situation | Response and measure |
|---|---|---|
| Recovery | A machine stops at 8.03 am | No reference number already shown disappears; the service is back in 5 minutes |
| Change | The office creates a new type of place | One person releases it in 3 days, without stopping the service |
| Security | Someone tries to see another child's enrolment | Access is refused and the attempt reaches the team within 10 minutes |
| Privacy | A family asks for deletion after moving away | Within 15 days, only what the law requires is left, with a list of what stayed |
| Use | A person who uses a screen reader submits the form | They finish without help, in at most twice the median time |
| Operation | An alert goes off in the night | The person on call finds the cause in 15 minutes, with the dashboard alone |
| Cost | The number of schools doubles | Monthly spending grows by 1.5 times at most |

Two remarks about the table. The measure of **change** is people's time, and not machine time. That is the form used in the example of the 2003 workshop, in weeks of one person's work [@barbacci2003, p. 4]. And the rows on security and privacy speak of what must **not** happen. There, a rehearsal with zero occurrences proves little, by the theorem on samples. What you verify is the mechanism: the access rule exists, it is applied on every path, somebody receives the warning.

## Choosing which ones deserve work
A workshop produces thirty scenarios. Nobody refines thirty. The 2003 method uses votes: each person receives a number equal to 30% of the number of scenarios and hands them out as they like, in two passes. The four or five with most votes are refined. Before the vote, very similar scenarios are merged, with the agreement of those who proposed them, because two that are almost alike split the votes and may both fall [@barbacci2003, p. 10-11].

Voting is quick and has a blind spot that the section on groups has already shown. If twelve people vote and one of them speaks for those without a phone, her scenario loses by eleven to one. A vote measures how many people in the room care. It does not measure how grave it is for those outside.

A small adjustment, which is this lesson's own: before the vote, take out of the contest whatever is not up for voting. Law, people's safety and anything that excludes a whole group go straight to the list to be refined. Vote on the rest. Then, for each one chosen, answer two questions: how much harm is there if it fails, and how much does the current design suffer to meet it? Start with those that are high on both. Those with high harm and low effort become a check. Those with high effort and low harm deserve a conversation about giving up.

## A set of scenarios has defects that none of them has alone
Good scenarios, added together, can form a bad list. Four defects appear when you read the set.

**The impossible.** Each requirement added keeps or reduces the designs that remain, because $S(r_1) \cap S(r_2) \subseteq S(r_1)$. With enough scenarios, the intersection becomes empty. Find that out on paper. Go down the list of designs and mark which ones survive each scenario.

**The useless.** A scenario that every design meets takes up room in the meeting. Keep it as a check for the future and take it off the agenda for the choice.

**The repeated.** Three scenarios about performance at the peak and none about coming back from a failure. The 2003 workshop already dealt with this: the facilitators check that there is at least one scenario for each main concern listed earlier [@barbacci2003, p. 9].

**The set that does not happen together.** One scenario for the peak, another for an attack and another for a broken part. Nobody wrote what happens when all three come on the same night. The section on what goes wrong tells of a case like that.

A table settles the reading. For Clearhill, with three designs:

| Scenario | Write directly | Queue at the entrance | Opening by neighbourhood |
|---|---|---|---|
| Reference number within 3 s, 95%, at the peak | no | yes | yes |
| Answer about the place by 6 pm | yes | yes | yes |
| No request received is lost if a machine stops | to confirm | to confirm | to confirm |
| A person without a phone can enrol on the same day | no | no | no |

Row two is useless for choosing and still important. Row three shows work to be done: nobody asked. Row four is the most valuable. No design meets it, and the solution is not on the list. It is a counter with a person behind it.

## What each scenario pulls in the design
A well-written scenario points to families of solutions. The table is not a recipe. It shows that the same sentence opens technical paths and one path that is not technical, and that this last one is the most forgotten.

| The scenario speaks of | Usual technical paths | Path through the business rule |
|---|---|---|
| A short, predictable peak | Queue at the entrance, more machines at that hour, a waiting room | Spread the opening over days or neighbourhoods |
| Failure of a machine | A second machine ready, repeating the request without duplicating it | Accept paper forms for an hour |
| Frequent change | Rules in configuration, parts separated by subject | Reduce the types of exception |
| Queries over a lot of data | A copy prepared for reading, summaries worked out beforehand | Show yesterday's data, with the time written on it |
| Improper access | Fewer permissions, a record of each query | Do not collect the data |

The last row deserves to stay on the wall. Data that was not collected does not leak, needs no access rule and does not enter the deletion request. No technical control comes close.

The middle column belongs to other lessons in the course, with the price of each path. The role of this one is to make sure that the choice between them starts from a situation and a measure, and that the right-hand column was read aloud.

## Every scenario expires
A scenario describes a future imagined by someone on a certain date. Four events make it expire, and it is worth writing them in the footer.

- **The volume went past the forecast.** Define the trigger as a number: above 5,000 submissions at the opening.
- **The environment changed.** The counting of votes left the states and went to a single place, as in the story told below. The sentence of the requirement stayed the same.
- **The public changed.** A school for adult learners joins the network, and the peak moves from 8 am to 10 pm.
- **The measure became routine.** Every month, 99.8%. Ask whether the scenario still tells anyone anything or whether the money would be better spent on another.

When a scenario expires, keep the old version with its date. It explains why the system is the way it is. The team that arrives in three years will find the queue strange, until they read that one day 4,000 families arrived in five minutes.

## When the scenario becomes a clause
A requirement can also be a contract. The Brazilian procurement law allows the pay of a contractor to vary with performance, based on targets, quality standards and deadlines defined in the tender notice and in the contract [@lei14133, art. 144]. "Defined" is the word that does the work. A target written as "agile service" adjusts no payment at all, because the two sides read it in opposite ways on the day of the bill.

With money tied to the measure, four fields stop being a detail: who measures, with what instrument, over what period and what stays out. The Pix manual, seen earlier, takes up 35 pages with those fields. That is not excess of zeal. Each definition that is missing is a future dispute.

Contracts and tenders call for a reading by someone with legal training. The contribution of architecture is to make sure that the measure exists, can be collected and means what people think it means.

### How a true clause hides a lost morning
"Monthly availability of 99.9%" is the most common sentence in proposals. A thirty-day month has 43,200 minutes. A thousandth of that is 43 minutes. A system that goes down at 8 am on enrolment day and comes back at 8.40 met the clause. Almost all the families knocked on a closed door.

The number is right, and the environment is wrong. The clause treats every minute of the month as equal, and the education office lives on five of them. Four questions take the problem apart before anyone signs.

| Question | What is usually written | What Clearhill needs |
|---|---|---|
| Is every minute worth the same? | Average for the month | A target of its own for enrolment week |
| Who declares that it is down? | The supplier's dashboard | One test submission a minute, made from outside |
| What stays out? | Planned maintenance, third-party failure | Nothing stays out in that week |
| What happens if it fails? | A discount on the next invoice | Reopening enrolment, and that is up to the council |

The last row is the most serious. No discount gives the place back. The contract divides the loss between companies, and the contingency plan takes care of people. One does not replace the other.

### A promise is tested at the worst minute of the week
A promise about time can be true in the middle of the afternoon and false on Saturday evening.

After enrolment, Clearhill receives requests to change school. Vera, from the education office, said on the radio: "an answer within 5 hours". The program that checks the places runs from Monday to Saturday, at 8 am, noon and 4 pm, and takes 50 minutes.

The sum uses the worst moment, which is the minute after a run begins. The request misses that one and waits for the whole of the next:

$$ \text{worst wait} = \text{longest gap between runs} + \text{length of a run} $$

| the request arrives right after | answer | wait |
|---|---|---|
| 8 am on Tuesday | 12.50 pm | 4 h 50 |
| 4 pm on Tuesday | 8.50 am on Wednesday | 16 h 50 |
| 4 pm on Saturday | 8.50 am on Monday | 40 h 50 |

People who study systems that send updates call this the **age of information**. It grows by one second every second and falls only when something new arrives, in a sawtooth pattern. The peak comes in the instant before delivery [@yates2021, p. 2 and 3]. Whoever measures at 1 pm sees the bottom of the tooth.

Tales shows the table, and the mood drops. "I have already said it on the radio," says Vera. She did not get the sum wrong: nobody told her that there was a sum. Tales knew the running times and kept quiet when he heard the sentence. Ruth, at the school desk, is the one who meets the family on Monday.

| route | gains | loses |
|---|---|---|
| run day and night, every day | the radio sentence becomes true | money and a rota for hours with hardly any requests |
| rewrite the promise | everyone knows what to expect | Vera has to correct herself in public, and the sentence gets longer |
| leave it as it is | nothing to do today | Ruth pays for it, one Saturday at a time |

The team rewrites it: "Requests made from Monday to Saturday, between 8 am and 4 pm, are answered within 5 hours. Outside those hours, the answer comes by 9 on the next working morning, Saturdays included". Before publishing, they check it against three times chosen by Ruth, who knows when people turn up.

Ayelet Gneezy and Nicholas Epley studied hypothetical, remembered and actual promises. Breaking a promise was judged much worse than keeping it. Going beyond it brought almost nothing extra [@gneezy2014]. The lesson for a deadline is a prudent one: promise what holds in the worst case. Delivering in one hour what was promised in five does not make up for a lost Saturday. We read the abstract, and the study is about promises between people. Carrying it over to a public service is this lesson's reading.

In the author's practice, **the rhythm and the promise are decided in the same conversation**, with whoever is going to say the sentence aloud. And the correction has an owner and has company: Vera announces it, and Tales writes beside it that the team knew the running times and did not say.

::: exercicio Find the worst minute
A program runs from Monday to Friday, at 7 am and 2 pm, and takes 30 minutes. The department announced "updated within 8 hours". Work out the worst case within the day and within the week. Then write, in up to three sentences, how to tell the person who made the announcement.
:::
::: solucao
Right after 7 am, the wait is 7 hours until 2 pm, plus 30 minutes: 7 h 30, within the promise. Right after 2 pm on a Tuesday, the next run is at 7 am: 17 h 30. Right after 2 pm on a Friday, it is 65 hours until 7 am on Monday, plus 30 minutes: 65 h 30.

One message: "The 8-hour sentence holds for people who ask in the morning. In the afternoon and at the weekend, it does not. I should have shown you the running times earlier; I have two versions of the sentence for you to choose from".

**Marking, from 0 to 5.** The three sums (3). States the fact without blaming whoever announced it (1). Brings a way out, and not only the problem (1).
:::

**One step up.** A principal asks, for each public promise, who worked out the worst case. A director creates the habit that was missing here: before going on the radio, a two-minute call to the people who run the system, and no punishment for whoever says "that sentence will not survive Saturday".

## A completed record
::: exemplo Scenario CH-04, enrolment on the first day
**Goal it serves.** No family loses a place, or the morning, because of the system.

**Is there another way of serving that goal?** Opening by neighbourhood, over three days. Turned down by the education office in 2026: it would require changing the published rules. Ask again in 2027.

**Source and stimulus.** Families submit the completed form.

**Environment.** First day, from 8.00 to 8.05 am, 4,000 submissions. No machine failures.

**Artefact.** The receiving of enrolments.

**Response.** The request is kept and the person sees a reference number.

**Measure.** 95% within 3 seconds, from the press of the button to the number on the screen, overall and among those sent by phone.

**Where the number comes from.** 4,000: total of places in 2026. Five minutes: a guess, from last year's calls. Three seconds: the team's proposal, accepted by the education office.

**How it will be checked.** Three rehearsals on different days, with 1,000 submissions each, from a mobile network. Accepted with up to 38 late ones in each.

**What happens to those left out.** They wait and receive the reference number. They do not lose their turn.

**Owner and validity.** Noêmia. Review when the network gains a new school or when the real peak passes 5,000.
:::

The field **where the number comes from** is the cheapest and the one that protects most. When the real peak is 9,000, the team will know which line was wrong, instead of looking for someone to blame.

# quebre
## The 2020 elections: the environment changed and the rehearsal was left for later
On 15 November 2020, Brazil voted in the first round of its municipal elections. The adding up of the votes ended at 11.55 pm, about three hours late. According to the Superior Electoral Court, the data from the regional courts arrived normally, and there was no risk to the integrity of the results [@agenciabrasil2020].

What had changed since earlier elections? The **environment** of the scenario. Before, each regional court added up the votes of its own state. In 2020, on a security recommendation from the Federal Police, the adding up was centralised in Brasília [@agenciabrasil2020]. The same expected response, results on the night of the vote, now depended on a machine that received the whole country.

The court's statement, as reported by the press, explains the rest. The equipment was bought in March and arrived in August, because of the pandemic. Of **five tests planned, two were carried out**. On the day, the mechanism that chooses how to run the database queries was not calibrated for that volume, and processing became slow. The court stated that the problem would not recur in the second round, because the mechanism was by then calibrated [@tnh1tse2020].

A newspaper revealed that the commission assessing electronic voting had recommended testing the counting system, in 2016 and again in the following edition. The head of the court put the lack of tests down to the late delivery of the equipment. On an internal audit that listed development problems, the court replied that it dealt with administrative systems, and not with the electoral ones [@agazeta2020].

Read the case in the terms of this lesson. The response and the measure did not change. The artefact and the environment did. When that happens, the old scenario is no longer evidence, however good its track record was.

::: limite What this case does not show
The sources are official statements and news reports, and not a public technical examination of the system. We do not know what the three tests left undone would have found. Nor should anything be drawn from this about the security of the vote: a delay in the count and an error in the count are different properties, and the second was not reported.
:::

The case also shows a real trade. Centralisation was a **security** decision. The price appeared in **performance**. Those who decided for the first did not have, as far as the sources show, a rehearsed scenario for the second.

## The Australian census of 2016: each part had an answer, and the night brought them all together
On 9 August 2016, Australia was collecting its census answers online. The form was taken down at 7.45 pm. The official explanation, given the next day, describes a chain [@computerworld2016].

There was an attempt at denial of service, at the same time as many people were logging on to answer. A regional block, created for that kind of attack, failed. A router became overloaded. A false alarm in the monitoring suggested something worse. The agency decided to shut the form down to protect the data already sent. According to the government, no data was lost.

The minister in charge said the sentence that matters to this lesson: had these events occurred **in isolation**, the system would have been maintained [@computerworld2016].

This is the fourth defect on the list, the set that does not happen together. A load scenario, an attack scenario and an equipment failure scenario, each with its own response, say nothing about all three in the same hour. And the worst moment for an attack is precisely the peak, because that is when it does most harm.

The last link in the chain was not technical. Faced with an ambiguous alarm, someone had to choose between staying online and shutting down. That is a quality scenario too: "with signs of an intrusion and no confirmation, how quickly and by whom is the decision to shut down made?". It is seldom written.

::: limite Source and moment
The account comes from a news report written the next day, with statements from the government, which had an interest in ruling out an intrusion. An independent review came later. We could not open its full text, and so we do not use it here.
:::

## The rehearsal passed, and the opening morning did not
Even with a good scenario and a large sample, the rehearsal can mislead. Five differences between the rehearsal and the street explain a good part of the surprises.

- **There is little data.** The rehearsal runs with a thousand enrolments in the database, and the street with ten years of them. A query that read everything in an instant now takes many. The 2020 case has this shape: the mechanism was not calibrated for the volume.
- **People insist.** A test robot submits once and waits. A person presses again after four seconds. Each delay creates new load, exactly when there is least capacity to spare.
- **The neighbours wake up too.** In the same minute, the postcode service, the messaging service and the sign-in service get their own peaks. The rehearsal usually swaps them for imitations that always answer.
- **The start is cold.** At 8 am, nothing is in memory. The rehearsal, which had been running warm since 7.30, measured another system.
- **The meter stops as well.** If the testing tool waits for a response before sending the next request, it sends fewer requests when the system slows down, and records a calm that does not exist. The lesson [aula:cauda] shows this effect with numbers.

The list does not ask for a perfect rehearsal, which would cost as much as the street. It asks for one honest line in the report: **what this rehearsal does not reproduce**. And it asks for a plan for the opening morning that does not depend on the rehearsal being right, such as limiting entry, showing a waiting room with a position in the line, or opening for some of the schools first.

## What research knows about using scenarios and methods
An honest lesson says how much of what it recommends has been tested. Thomas Olsson, Séverine Sentilles and Efi Papatheocharous reviewed the empirical studies on quality requirements. They started from 530 papers and kept 84 [@olsson2022, p. 1].

- Almost all are small, and the most common kind is the case study, with 43.
- **There is no replication at all.** No group repeated another group's study.
- Some methods show positive signs, usually assessed by the people who created them.
- Long-term costs and effects were not studied.

This does not prove that scenarios are of no help. It says that confidence in the practice comes from argument, experience and cases, and not from repeated experiment. The review itself finds it odd that people with no connection to a proposal hardly ever try to apply it [@olsson2022, p. 13].

In Brazil, Júlio da Silva questioned seventeen architects for a master's dissertation at the Federal University of Rio Grande do Norte. A little over half, 52.9%, did not know any architecture evaluation method, and 70.6% had never used one. What they did use to pursue reliability and performance was automated tests, load tests and measuring tools [@silva2016, p. 47-48]. The sample is small and came through referrals, as the author acknowledges. It suggests that the part of the scenario that has already entered daily work is the measure. What is missing is the conversation that defines what to measure.

Felipe Ramos started from the same complaint: agile teams take good care of functions and leave quality until the end. His thesis, at the Federal University of Campina Grande, built a system that recommends quality requirements from earlier projects. In tests with data from thirteen projects in one company, the measure that combines hits and omissions reached 79%, and four teams found the tool useful [@ramos2019]. Recommending what other projects asked for fights forgetting. It does not discover what only this project needs.

## When writing the requirement does harm
**When it closes too early.** Rahul Mohanani, Burak Turhan and Paul Ralph ran two experiments, with 42 and 34 participants. Everybody received the same list of wishes for creating a product. For one group, the list was called "ideas". For another, "requirements". Those who read "requirements" created designs that were less original and more practical [@mohanani2019, p. 1 and 5]. The text was the same. The word changed what people allowed themselves to think. If you are still looking for alternatives, call the list ideas, and change the name only when it is time to choose.

**When the number becomes the goal.** A target of 3 seconds on the screen can be met by showing the screen before the data. The Clearhill queue could answer "received" without keeping anything. The scenario needs a companion that makes the trick visible: the time until the place is confirmed, the requests lost, the calls to the education office.

**When precision hides the guess.** "99.95%" conveys certainty. If nobody knows where it came from, "we do not know, we will measure in March" is more honest and leads to a better decision.

**When what is not measured disappears.** Response time is cheap to measure. "Did the person understand why they were refused?" is expensive. Glinz observes that, for performance, there is agreement on how to measure, and that for other qualities that agreement has to be built with the people involved [@glinz2007, p. 5]. A list with time scenarios alone does not prove that the rest is going well. It proves that the rest was not discussed.

**When the measure protects whoever wrote it.** Whoever defines the sum defines the result. A supplier proposes measuring the time inside its own server, and the network stays out. A department counts only the completed requests, and the abandoned ones disappear, although they are the worst. None of this takes bad faith. Each party measures what it controls. That is why the clock of the person using the system, from the press of the button to the answer on the screen, should exist alongside the others, even if nobody wants to answer for it alone.

**When the missing voice belongs to those who lose most.** Workshops gather the people who have time to go to workshops. If nobody who uses a screen reader, nobody who shares a phone with three children and nobody from the counter was heard, the scenarios describe a public that was already well served. Write beside the list who was not in the room.

## When not to write a full scenario
A prototype that will be thrown away in two weeks calls for a sentence. A requirement that every design meets calls for a check. A legal rule calls for obedience and a test, without negotiating the measure. And when the team does not yet know who will use the system, six completed fields give a false feeling of knowledge. Write down the question, the date by which there will be an answer and who will go and get it.

# agora
## On Monday: ninety minutes to replace three adjectives
1. **Before.** Choose three requirements from your project that have an adjective and no number. Invite two people who use the system or serve those who use it, one who runs it, one who decides on the money.
2. **Stories (20 min).** For each adjective, ask for the last time it was missed. Note the situation, quantity, duration and what the person did next.
3. **Extremes (10 min).** From what point does nobody notice? From what point does the harm begin? Only then suggest a number.
4. **Six parts (25 min).** Fill in the table. Mark with a G each number that is a guess.
5. **Clock (5 min).** Where does the measure start and where does it end? What stays out of the sum?
6. **Who is left out (10 min).** Who is in the 5%? Is there a group that deserves the same measure separately?
7. **Designs (15 min).** List the options under discussion, including "change the business rule". Mark who meets each scenario. Strike off the agenda the scenarios that all of them meet.
8. **Proof (5 min).** How many submissions, on how many days, with how many late ones accepted? Who does it, by when?

If you leave with one good scenario and two adjectives marked "nobody here knows", the meeting was worth it.

## Five hard sentences and what to answer
**"It has to be 100%."** "I can write 100%. No rehearsal can demonstrate that, and nobody will sign it. Tell me what happens to the person who is left out. If it is grave, let us change the design so that they lose nothing, and then choose the proportion."

**"The same as our competitor's."** "What do you want to bring from it? Let us measure theirs at 8 am, from the same phone, and use that number as a starting point."

**"That is a technical detail, you decide."** "We will propose the number of seconds. Who is in the 5%, and whether the opening can be by neighbourhood, are decisions for the education office. I need ten minutes for those two."

**"We do not have that data."** "Then I will write a guess, mark it as a guess and agree the date on which it becomes a measure. Who can count last year's calls?"

**"Put down that it is fast, and we will see later."** "Later means three months of building. If I choose the queue and you need the place on the spot, we start again. It is six questions."

The tone matters as much as the sentence. The people who receive these questions have often never been consulted about any number. The intention is to share a decision, and not to show that they do not know.

## Exercises
::: exercicio 1. What is missing?
Say which of the six parts are missing from each sentence and propose the question that would bring them.

(a) "The search must respond within 1 second." (b) "If the server goes down, the system comes back in 15 minutes." (c) "The app must be accessible."
:::

::: solucao
(a) It has a response and an incomplete measure, with no proportion. The environment is missing (how many searches at once, over how many records), and so are the start and end of the clock. Question: "at what time of day does a slow search get most in somebody's way?".

(b) It has a stimulus and a measure. The response lacks precision: back with which data? A system that returns empty in 15 minutes meets the sentence. The environment is missing: at 3 am, with whom on call? Question: "how much work done shortly before the crash can we lose?".

(c) It has none. Question: "which task, with which assistive technology, in how long?". One version: "a person who uses a screen reader completes enrolment without help, in at most twice the median time". The number is a guess until people who use screen readers take part in the rehearsal.
:::

::: exercicio 2. Is the number worth discussing?
Three designs were measured in the same rehearsal. The time that covers 95% of submissions was 1.8 s in design A, 2.2 s in B and 7.5 s in C. A costs £2,000 a month, B costs £900 and C costs £200. The board is debating whether the limit will be 3, 4 or 5 seconds. What do you say?
:::

::: solucao
By the threshold theorem, 3, 4 and 5 lie in the same interval, between 2.2 and 7.5. All three limits accept A and B and refuse C. The choice between A and B does not depend on the limit, and B costs less. The meeting can end.

Two questions are worth the time left over. Is any group of people much worse off in B? And what would we do if the limit were 2 seconds, which is where the answer would change, at a cost of £1,100 more a month?
:::

::: exercicio 3. Does the rehearsal prove it?
A team measured 120 submissions and found 4 above the limit. The scenario asks for 95% within it. (a) What is the proportion observed? (b) Does the rehearsal demonstrate the scenario with 95% confidence? (c) What would you do?
:::

::: solucao
(a) $116/120 \approx 96.7\%$.

(b) No. If the true proportion of late ones were 5%, the chance of seeing 4 or fewer in 120 would be about 28%, well above 5%. The highest percentage of late ones compatible with the result, at that confidence, is 7.5%. The system may be at 92.5%.

(c) I would not fail it: the result also fits a good system. I would run more submissions, on other days. The table in the lesson points to 336 submissions with up to 10 late ones, or 991 with up to 38.
:::

::: exercicio 4. Prove it
Show that adding a scenario never increases the number of designs accepted, and give an example in which two possible scenarios, each met by some design, form an impossible pair.
:::

::: solucao
A design accepted by both scenarios is accepted by the first. So $S(r_1) \cap S(r_2) \subseteq S(r_1)$, and the number of elements does not grow.

Example: $D = \{\text{direct}, \text{queue}\}$. Scenario 1, "the place appears as confirmed on the same screen", is met only by direct. Scenario 2, "95% within 3 seconds at the peak", only by the queue. Each has a solution. Together, no design will do. You need a new design, a smaller peak or a conversation about which of the two gives way.
:::

::: exercicio 5. Share out the time
A payment goes through four steps in sequence. The scenario asks for 98% within 4 seconds. (a) What proportion should you ask of each step to guarantee the total, with no assumption about how they relate? (b) The team handed out 1 second and 98% to each. What is guaranteed? (c) All four reports came back green, and the end-to-end measure gave 96%. Did anyone lie?
:::

::: solucao
(a) The sum of the shares that overrun has to fit into 2%. Divided equally, each step may overrun 0.5% of the time: ask for 99.5%.

(b) $1 - 4 \times 0.02 = 92\%$ within 4 seconds.

(c) Not necessarily. Any result from 92% upwards is compatible with four true reports. There may also be time **between** the steps, which no report measures. Measure the whole journey before looking for someone to blame.
:::

## A question at qualifying level
::: exercicio 6. The bus ticket reader
The fictional city of Baía Mansa is going to replace the ticket readers on its buses. The contract says: "95% of readings within 300 milliseconds". Everything here is invented.

- In the rehearsal, 120 readings: 4 went past 300 ms. The four slowest took about 2 seconds.
- Of the 120, 30 were free passes (older people and disabled people), which consult a central register. All 4 late ones were among those 30.
- The company says it has complied: 96.7%.
- Drivers say that 300 ms does not matter. What delays the line is the reader that does not work in the tunnel.
- The transport office wants to sign the acceptance on Friday. Delay in the contract costs £8,000 a week.
- A disabled people's association asked to take part and has not yet had a reply.

Write an opinion of one page at most: accept, refuse or accept with a condition, with the scenarios that are missing.
:::

::: solucao
There is more than one defensible opinion. The elements the panel looks for:

**Reading the number.** 116 out of 120 is 96.7%, and does not demonstrate 95% with confidence: the lower limit is 92.5%, by the sum in exercise 4. The company's sentence describes the sample, and not the system.

**The group.** Among the free passes, 4 of 30 were left out: 13.3%. Among the rest, 0 of 90. If slowness had nothing to do with the type of ticket, the chance of all four falling into that group would be about 0.3%. The overall percentage is covered by the other readings. There is a likely cause, the query to the central register, and therefore an architecture decision: keeping a copy of the register on the bus, with a rule for updating it.

**The wrong measure.** The drivers' account points to an environment that the contract does not describe, the tunnel. There the reader is not slow, it stops. A scenario is missing: "without a network for up to 10 minutes, the reader accepts the ticket and records it later, losing at most so many a day". The number has to come from a measurement in the tunnels.

**The harm.** Two seconds do not ruin the journey. Two seconds with the reader refusing aloud, in front of the line, humiliate an older person. The scenario should speak of the visible response, as well as the time.

**Defensible opinions.** (1) Conditional acceptance: install on the lines without a tunnel, with a new rehearsal of at least 336 readings of **free passes only** and a deadline for the mode without a network. (2) Refusal with a short deadline, if the contract allows the correction to be required without the weekly cost. (3) Full acceptance is hard to defend: it turns the defect into routine and gives up the power to demand a repair.

**Who is missing.** The association comes in before the opinion, and not after. It knows at what moment the reader fails for those who board by the lift.

**Criteria (10 points).** Uncertainty in the sample (2). Result by group, with a cause (2). Scenario for the tunnel, with environment and measure (2). Reversible decision, taking the cost of delay into account (2). Inclusion of those affected (1). Says what it does not know (1).

The contractual side of a real case calls for legal analysis.
:::

## A research project that fits in four months
**Question.** Does asking for the story and the extremes before proposing a number change the number agreed?

**Method.** Forty people who use a familiar service, drawn at random into two groups. In the first, the interview opens with "is 3 seconds all right?". In the second, with the last bad wait and the two extremes. All of them end by stating the limit they would accept.

**Measure.** The distance between the limits of the two groups and the spread within each. In support, measure how long each person actually waits in a recorded task, and compare it with what they said.

**Threats to validity.** The interviewer knows the hypothesis: use a written script and a second person to transcribe. The service chosen comes with expectations of its own. Forty people detect only large differences, so publish the interval, and not only the $p$ value.

**Why it is worth it.** The advice to propose a number is in this lesson and in many others. We did not find, in the searches made for it, a test with quality requirements.

# lembrar
## The debate that goes on: early precision or fast learning
One tradition says: describe the attributes before designing, because the wrong structure is expensive. That is the position of the 2003 workshop, created to take place before the architecture [@barbacci2003, p. 1]. Another replies that part of the understanding is born only from use, and that releasing early is the way to learn. Werner and colleagues show that both live side by side in the same company: most of the reworked tasks could have been avoided by talking, and some were the price of learning [@werner2020, p. 1].

This lesson's way out is to separate by the numbers on the record. What comes **from outside**, such as a legal deadline or the total of places, can be written early and precisely. What is a **guess** goes in with a date on which it becomes a measure. What depends on **watching people use it** becomes an experiment, and not a requirement.

## Language models write scenarios; who checks them?
A language model returns twenty scenarios in a minute. What is known about how useful that is remains little.

Rafael Capilla and colleagues compared Microsoft's Copilot with undergraduate groups that analysed quality scenarios in an exercise, and with the assessment of researchers. The model pointed out more risks than the groups in most cases, of varying severity. The authors conclude that it outperforms people at **generating** candidate risks, and not necessarily at **evaluating** them [@capilla2026, p. 8]. In some trade-offs, it suggested qualities that the exercise had told people to ignore.

This is consistent with what the lesson has seen. Generating a list fights forgetting, as the recommendation system from Campina Grande did. The model does not know that Noêmia guessed the five minutes, nor that the counter serves those without a phone. Use it to ask "which scenario is missing?", and never to answer "which number will do?".

The comparison was with students, in one exercise, with one tool. The result should not be carried over to an experienced team without a test.

## What is still open
**Do scenarios improve the system?** The review of 84 studies found no replications and no long-term follow-up [@olsson2022, p. 1]. To investigate: in an organisation with many teams, draw at random who receives the workshop and compare, a year later, incidents and rework linked to quality. Threat: teams that go through the workshop also receive attention, and attention alone may explain the improvement.

**What proportion to ask for, and for whom?** There is no agreement on when 95% is too little. To investigate: measure the harm by group, as well as the time, in a public service with a peak. Threat: those who suffer most give up and vanish from the records.

**Does the name change the design in real teams?** The experiments on "ideas" and "requirements" used short tasks [@mohanani2019]. To investigate: repeat them with teams and problems from their own work. Threat: few teams, and the novelty of the word wears off.

**What would make this lesson change its advice.** A controlled comparison in which teams with a list of adjectives and weekly cycles reached systems as good as those of teams with scenarios. In that case, the full scenario would be kept for what comes from law, from a contract or from grave harm.

## To take away
- A requirement chooses when it divides the designs under discussion. Always ask: faced with which designs?
- Six parts: source, stimulus, environment, artefact, response and measure. The environment needs quantity **and** duration.
- Say where the clock starts, where it stops and what stays out of the sum.
- Before discussing the number, measure the candidates. Between two designs, the limit changes nothing.
- Ten good submissions prove little. A small rehearsal also fails good systems.
- The overall percentage can hide a whole group. Measure by group.
- Write where each number came from, and mark what is a guess.
- Read the scenarios together: the worst day mixes load, failure and a false alarm.
- Every scenario serves a goal. Ask whether changing the business rule would not serve it better.
