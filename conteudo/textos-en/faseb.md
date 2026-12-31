# ideia
## A phase that asks how the work moves before asking which system to use
The first pass followed one request for five days and found an hour of work. Phase B starts there, and it has more to do than hold a stopwatch. It needs to describe **how the business works today, how it would have to work to keep the phase A promise, and what is missing between the two**. Only then does the conversation move to data, systems and machines.

The order looks like method bureaucracy. The first pass showed the reason for it. Caio arrived with a project that touched 30 minutes out of a time of 2,400. If the meeting had started with the system, nobody would have found that out, because the question "which system?" already assumes that the time is lost inside it.

::: definicao Business architecture, in this lesson
A description of an organisation's work made to support a decision. It answers five questions: **what** needs to be done; in what **order** it reaches whoever asked; **who** does it and who decides; what **passes** from one person to another; and how much **time** each thing waits. The definition is ours. A description that changes no decision is documentation, and it can be left for later.
:::

The TOGAF standard belongs to The Open Group, with rights reserved. On 29 December 2026, we tried to open the phase B chapter, and the page asked for registration. So we do not cite what it says or list its steps. The page of the value streams guide is public, and it treats that concept as a piece of business architecture, in a document that also asks for registration [@g178]. And there is the reading of someone who studied an earlier edition: a dissertation from the Federal University of Rio de Janeiro sums up phase B as mapping the business processes and people, the relationships between them and the environment, and the principles that govern how they evolve [@fagundes2011, p. 35].

## Four maps of the same bank, and each one hides a different loss
When someone says "let's map the business", four different drawings may come out. They do not compete. Each answers one question and is blind to the others.

| Map | Question | At Banco Alameda | The loss it does not show |
|---|---|---|---|
| **Capabilities** | What can the bank do? | "Verify identity", "assess risk" | How long the request waits between two of them |
| **Value stream** | What does the person receive, and in what order? | Request, check, assessment, account, notice | Who is in charge of each hand-over |
| **Process** | Which tasks, under which rules? | "If the photo is illegible, send it back" | Whether the task needed to exist |
| **Organisation** | Who reports to whom? | Davi in operations, Rita in risk | The whole request, which reports to nobody |

The last row matters most in this lesson. Each area on the organisation chart has a boss, a budget and a target. The path of the request crosses four areas, and no line on the chart follows it. The losses live at the crossing: the capability is good, the task is right, the person works well, and the request is sitting on a desk that belongs to nobody.

Capability has a lesson of its own, in [aula:capacidade]. The craft of drawing and measuring the stream is in [aula:vsm]. What matters here is what happens when the four maps are laid on top of one another.

## "Losing time" means three things, and the room mixes them up
Davi, Rita and the person who asked for the account all agree that "operations lose time". Each is talking about a different clock.

- **The time of whoever waits.** That is the 2,400 minutes. It is what the phase A promise measures.
- **The time of whoever works.** Those are the team's hours spent on something that did not need doing, such as the repeated check in the challenge of the first pass.
- **The time of the serving machine.** It is capacity that exists and goes unused, or that is missing when everyone arrives together.

The three losses can move in opposite directions. A team with no slack at all uses every minute of its time, and it is precisely the one that makes others wait longest. An assessor who drops everything to open each request as it arrives shortens the wait and may lose the thread of her own work. When someone says "we lose time here", the first question is: whose time?

## The longest wait and the bottleneck may not be the same place
The first pass told you to start with the longest wait that can be reduced. The advice serves well. It does not find the bottleneck, and the two words are used as if they were one.

In production engineering, the **bottleneck** is the **busiest** station: the one where arrivals come closest to what the people there can handle. It sets how much the whole can deliver in a day [@tue2018, p. 52]. The longest wait is something else: the stretch where a request stands still for most time, for whatever reason.

| | Longest wait | Bottleneck |
|---|---|---|
| Measures | Minutes standing still per request | Share of the time people are busy |
| Common cause | Working agreements, batches, shifts, notices nobody sends | More requests than hands |
| Remedy | Change the rule of the hand-over | More people, less work per request, less rework |
| If you attack the wrong one | The time does not change | The amount delivered does not change |

One place can be both at once. It can also have an enormous wait with people who have time to spare. The "Watch it unfold" section does this sum for Banco Alameda's four steps, and the result changes the conversation with Davi, who swears that they are short of staff.

## Dividing the work created the hand-overs, and theory explains why
Why four teams to open one account? The answer tends to be linked to Adam Smith and is more than two centuries old: dividing a task into parts makes each person faster at theirs. The gain is real, and the "Watch it unfold" section brings a measurement of it in a bank. The price shows up elsewhere. Each division creates a border, and each border asks for an in-tray, an out-tray and a way of telling the next person. Whoever divides sees the gain inside their own part. The cost falls in the gap, which nobody measures.

Thomas Malone and Kevin Crowston gave this a general language. **Coordinating is managing dependencies between activities**, and different kinds of dependency call for different ways of coordinating: sharing something everyone uses, passing what one makes to whoever needs it, doing two things at the same time [@malone1994]. We read the abstract of the work. The idea allows a better question than "how do we speed up this step?". The question is: **what dependency exists here, and is this the cheapest way of looking after it?**

The end-of-day batch is an answer to a dependency. Someone, years ago, decided that passing requests one at a time interrupted people too much. It was a good answer for the volume of that time. Today it costs days, and it is still there because nobody owns it.

## What stays with the neighbouring lessons
Drawing the stream, counting cases and working out the ceiling on a gain belong to [aula:vsm]. Queues, stock and the division that links them belong to [aula:littleproc]. How the design of teams shapes systems is in [aula:conway]. The promise we are trying to keep was negotiated in [aula:fasea], and the data and systems it asks for belong to [aula:fasec] and [aula:fasecapp].

Four subjects stay here: **telling the wait caused by lack of staff from the wait caused by a working agreement; finding the owner of each hand-over; choosing a change knowing what it makes worse; and handing the following phases a list of gaps in which not everything becomes a system**.

```svg alt="Four areas side by side, each with its step, and a line crossing them all; before each step there is a question mark" legenda="Above, the organisation chart. Below, the path of the request. The losses live in the question marks, which belong to none of the blue boxes."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Areas: each with a boss and a target</text><rect x="8" y="38" width="90" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="53" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">Operations</text><rect x="21" y="86" width="64" height="32" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="53" y="107" font-size="15" text-anchor="middle" fill="#e6edf3">check</text><rect x="106" y="38" width="90" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="151" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">Risk</text><rect x="119" y="86" width="64" height="32" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="151" y="107" font-size="15" text-anchor="middle" fill="#e6edf3">assess</text><rect x="204" y="38" width="90" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="249" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">Set-up</text><rect x="217" y="86" width="64" height="32" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="249" y="107" font-size="15" text-anchor="middle" fill="#e6edf3">create</text><rect x="302" y="38" width="90" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="347" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">Service</text><rect x="315" y="86" width="64" height="32" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="347" y="107" font-size="15" text-anchor="middle" fill="#e6edf3">notify</text><path d="M8 168H392" stroke="#34d399" stroke-width="3"/><circle cx="20" cy="168" r="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="20" y="173" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="102" cy="168" r="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="102" y="173" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="200" cy="168" r="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="173" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="298" cy="168" r="12" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="298" y="173" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M8 168H392"/></circle><text x="200" y="206" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">The request crosses four areas</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#fb8b8b">? = hand-over with no owner</text></svg>
```

# imagine
## What the shoe repair shop shows and what it has no way of showing
**Where it is right.** Twenty minutes of glue and four days on the shelf. The proportion is that of an office, and anyone who has waited for a repair needs no lesson to see that a faster press does not solve it.

**Where it misleads.** In the repair shop, the same person glues, shelves and phones. The shelf is theirs. If they decide to call as soon as the shoe is ready, the wait ends the same day. At the bank, the shelf sits **between** two people with different bosses. Shortening it takes an agreement, and an agreement cannot be bought.

**What it hides.** One of the four days was the owner of the shoe taking her time to approve the quote. Whose day is that? If the shop counts it as its own delay, it will hurry the customer. If it does not, it will advertise "repairs in three days" to someone who waited four. The question comes back further on, with figures from a bank and from a government.

And there is a shelf that serves a purpose. The glue needs a night to dry. Whoever cuts that wait hands over a shoe that comes apart in the rain. Not every delay is waste, and the map, on its own, cannot say which is which.

# preveja
## Three teams read the same log and found three culprits
Before measuring, each person in the room at Banco Alameda blamed a place. You would expect data to settle the argument. There is a public case in which it did not.

In 2017, a Dutch bank that preferred not to give its name opened the log of its loan applications from the previous year, and an international contest invited anyone who wished to analyse it [@bpic2017]. There were 31,509 applications and more than a million events with a time stamp [@vanderham2017, p. 4]. The bank's first question was direct: how much of the time is the **bank** taking, and how much is the **person** who applied? Three of the teams answered like this:

| Who analysed it | Average time | Answer |
|---|---|---|
| KPMG consultants, winners among professionals | about 22 days | Half is the bank's working time; half is waiting for the applicant [@kpmg2017, p. 2] |
| Ube van der Ham, consultant | about 21 days | Work: 0.05 days. Bank idle: 3.55 days. Applicant: 17.56 days [@vanderham2017, p. 9] |
| PUC-Rio, a Brazilian university, winner among academics | 21.8 days | Most bottlenecks are tied to delay by the applicant [@pucrio2017, p. 1, 24] |

```svg alt="KPMG splits the time half to the bank and half to the applicant; van der Ham, 17% and 83%; the PUC-Rio team ties the bottlenecks to the applicant" legenda="Compare the size of the blue in the two bars. The log did not change; what each team called the bank's time did."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Same log, two ways to split it</text><text x="14" y="56" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">KPMG</text><text x="386" y="56" font-size="15" text-anchor="end" fill="#a9b7c6">half and half</text><rect x="14" y="64" width="184" height="28" rx="6" fill="#6aaeff"/><rect x="200" y="64" width="184" height="28" rx="6" fill="#facc15"/><text x="14" y="130" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">van der Ham</text><text x="386" y="130" font-size="15" text-anchor="end" fill="#a9b7c6">17% and 83%</text><rect x="14" y="138" width="61" height="28" rx="6" fill="#6aaeff"/><rect x="77" y="138" width="307" height="28" rx="6" fill="#facc15"/><rect x="14" y="196" width="18" height="16" rx="3" fill="#6aaeff"/><text x="40" y="209" font-size="15" text-anchor="start" fill="#6aaeff">the bank's time</text><rect x="206" y="196" width="18" height="16" rx="3" fill="#facc15"/><text x="232" y="209" font-size="15" text-anchor="start" fill="#facc15">the applicant's</text><text x="14" y="240" font-size="15" text-anchor="start" fill="#a9b7c6">PUC-Rio gave no percentage:</text><text x="14" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">bottlenecks tied to the applicant</text></svg>
```

The log is the same. The difference lies in a decision taken before the sum: what to call work. KPMG counted as the bank's time the whole period in which an item was open on someone's screen. Van der Ham separated the stretches when someone was working from the stretches when the item was open and standing still, and he studied only car loans. The team from Rio de Janeiro classified each transition by a written assumption: if the next step depends on something the person has to send, the wait is theirs [@pucrio2017, p. 24-25].

Nobody got the sum wrong. For anyone predicting the result of a measurement, the lesson is uncomfortable: **the definition picks the culprit before the clock starts**. At Banco Alameda, it is worth writing on the wall, before the first note is taken, what counts as "someone working on it".

## The customer's clock runs at night and on Sunday
The first pass found 2.5% of work. Van der Ham found 78 minutes in 21 days, or 0.26%. Is the Dutch bank ten times worse?

There is no way to say. Our clock runs only during office hours: a day is worth 480 minutes. His runs all the time: a day is worth 1,440. The applicant's 17 days are in his sum too, and they are not in ours, because Banco Alameda's clock starts at the complete request. If you take out the wait for the applicant, his 78 minutes are 1.5% of what remains.

| Clock | What it shows well | What it hides |
|---|---|---|
| Office minutes | What the team can change | That five working days are a whole week in the life of whoever waits |
| Elapsed time | What the person lives through | That part of the delay is night and weekend |

Show both. What you must not do is compare the percentage of one with that of the other, or use your neighbour's to feel better.

## "The team is busy" does not mean "the request is moving"
Davi swore that a request took a whole day of work. It is the natural prediction of someone who spends the day working without a pause. The mistake lies in swapping the point of view: the team always has a request in hand, and each request almost never has anyone from the team.

The swap explains why two proposals win nearly every meeting. One is to hire. The other is to buy a tool that speeds up the task. Both attack what can be seen: busy people. The wait shows on no desk, because nobody is doing anything with that request.

An undergraduate final project at the Federal University of Uberlândia, in Brazil, tested the intuition of moving people around. Isadora Gallo and João Paulo Ciabati simulated the back office of a mortgage company, with 12 people and 2,037 applications a year. Moving one person from one group to the other changed **nothing**: 1,485 applications completed before, 1,485 after, run by run [@gallo2026, p. 51]. Both ends of the swap had slack. The "Break it on purpose" section returns to this case, because it holds an even better trap.

## A "typical" request tends to be the one people remember best
Nina chose a typical request. Typical according to whom? People who work with requests remember those that gave trouble. People who answer the phone remember those that ran late. The case that comes to mind first is almost never in the middle.

Keep that suspicion for the next section. The 960 minutes of waiting before the risk step came from **one** request. Using nothing more than the rule the team described, we are going to find out whether it was the one in the middle.

# rodar
## How much of the wait does lack of staff explain?
Nina's sheet has 2,340 minutes of waiting. Davi says they are short of staff. Rita talks about the batch. You can separate the two with a sum, without measuring anything else.

The question is this: **if requests passed from one desk to the next at once, how long would they still wait because people are busy?** Whatever goes beyond that is not the fault of the number of people.

We need figures that the first pass did not give. They are made up, like all of Banco Alameda's. Twenty-four requests arrive a day. We already count the two people lent by the branches under the agreement in [aula:fasea], and the assessment of ordinary cases now has two people, with 450 useful minutes each. The other steps use the whole day, 480.

| Step | Work per request | People | Share of the time busy |
|---|---|---|---|
| Check documents | 20 min | 2 | 50% |
| Assess risk | 30 min | 2 | 80% |
| Create the account | 5 min | 1 | 25% |
| Notify the person | 5 min | 1 | 25% |

The assessment figure comes from $24 \times 30 = 720$ minutes of work a day, divided by $2 \times 450 = 900$ minutes available. It is the busiest of the four, and so it is the bottleneck.

Queueing theory says how long you wait at a desk with $m$ people, average work $t$ and utilisation $u$, when arrivals and durations vary a good deal, the way chance varies [@tue2018, p. 73-74]:

$$ \text{wait} = \frac{Q}{1-u} \times \frac{t}{m} $$

$Q$ is the chance of finding everyone busy. With two people, $Q = 2u^2/(1+u)$. For assessment, $Q = 1.28/1.8 = 0.71$, and the wait is $0.71/0.20 \times 15 = 53$ minutes.

| Step | Measured wait | Wait that utilisation explains | The rest |
|---|---|---|---|
| Check documents | 600 | 7 | 593 |
| Assess risk | 960 | 53 | 907 |
| Create the account | 480 | 2 | 478 |
| Notify the person | 300 | 2 | 298 |
| **Total** | **2,340** | **63** | **2,277** |

```svg alt="Measured waits of 600, 960, 480 and 300 minutes; lack of staff explains 7, 53, 2 and 2" legenda="The dashed bar is the measured wait. The green strip, on the same scale, is the part that would exist only because people are busy."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Minutes waited before each step</text><text x="14" y="54" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Check</text><rect x="14" y="60" width="174.0" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="14" y="60" width="3" height="22" rx="2" fill="#34d399"/><text x="196.0" y="77" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">600</text><text x="386" y="54" font-size="15" text-anchor="end" fill="#34d399">7 from lack of staff</text><text x="14" y="106" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Assess</text><rect x="14" y="112" width="278.4" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="14" y="112" width="15.37" height="22" rx="2" fill="#34d399"/><text x="300.4" y="129" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">960</text><text x="386" y="106" font-size="15" text-anchor="end" fill="#34d399">53 from lack of staff</text><text x="14" y="158" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Create account</text><rect x="14" y="164" width="139.2" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="14" y="164" width="3" height="22" rx="2" fill="#34d399"/><text x="161.2" y="181" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">480</text><text x="386" y="158" font-size="15" text-anchor="end" fill="#34d399">2 from lack of staff</text><text x="14" y="210" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Notify</text><rect x="14" y="216" width="87.0" height="22" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="14" y="216" width="3" height="22" rx="2" fill="#34d399"/><text x="109.0" y="233" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">300</text><text x="386" y="210" font-size="15" text-anchor="end" fill="#34d399">2 from lack of staff</text></svg>
```

**Less than 3% of the wait comes from a lack of hands.** The other 97% comes from working agreements: when things are gathered, when they are opened, who tells whom. Hiring one more person for assessment, with the batch in place, would trim part of the 53 minutes and would not touch the 907.

That is also why the decision on the first pass assumed that some 60 minutes of waiting would remain once the batch was gone. That remainder is the queue that no reorganisation removes with this team and this volume.

::: limite What this sum assumes
That people do only this, that requests arrive one by one through the day, and that durations vary a great deal. If the same person also answers the phone, the true utilisation is higher, and the explained part grows. Ask before presenting the number. The sum helps you know which way to look, and not to promise 53 minutes to anyone.
:::

## Rita's explanation does not add up, and arithmetic notices
Rita said that she receives everything at the end of the day and opens it the next morning. Everyone accepted it. Iara, the architect, tests the sentence with numbers.

Suppose the day's 24 requests sit in a pile, handed over at 5 pm. The next morning, two people open one request each, every half hour. The last pair starts 330 minutes after opening time. What is the **worst** possible wait? That of the request that was ready at 9 am the day before, waited through the 8 hours of the day and was then the last to be opened: $480 + 330 = 810$ minutes.

Nina's request waited 960. **Not even the unluckiest case under the rule Rita described gets there.** There are 150 minutes missing. Someone forgot to mention something.

Nina goes back to the risk room, this time without asking "why does it take so long?". She asks: "show me what happens to a request that is ready at three in the afternoon". She discovers two rules nobody had mentioned, because nobody thinks of them as rules.

- **The pile closes at 2.30 pm.** The system generates the list at that time. Whatever arrives later goes into the next day's pile.
- **The pile is opened from the top down.** Whoever arrived last is on top. Whoever arrived first is at the bottom.

Now the sum works. A request that is ready right after 2.30 pm waits 150 minutes until the end of the day, plus the 8 hours of the following day, and goes to the bottom of the pile: $150 + 480 + 330 = 960$.

::: exemplo What Iara did, as a rule
When someone explains a delay, work out the **worst case** that the explanation allows. If what you measured is greater, a cause is missing. If it is smaller, the explanation may be right, and it is not proved yet.
:::

## The "typical" request was the worst of all
With the full rule in hand, you can work out the wait of **every** request in a pile, and not only of the one Nina followed. Suppose arrivals are spread evenly through the day.

| Order of opening the pile | Shortest wait | Average | Longest wait | Wait up to one working day |
|---|---|---|---|---|
| From the top down, as today | 160 | **555** | 950 | 10 of 24 |
| In order of arrival | 490 | **555** | 620 | none |

```svg alt="Wait for 24 requests: in order of arrival, all between 490 and 620 minutes; from the top down, from 950 for the first to 160 for the last" legenda="Each position is a request in the pile, in minutes. The green line is one working day. Both orders have the same average, 555."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M46 206H392" stroke="#2a3441" stroke-width="1" /><text x="40" y="211.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M46 124H392" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="40" y="129.39999999999998" font-size="15" text-anchor="end" fill="#34d399">480</text><path d="M46 43H392" stroke="#2a3441" stroke-width="1" /><text x="40" y="47.79999999999998" font-size="15" text-anchor="end" fill="#a9b7c6">960</text><rect x="50.0" y="100.6" width="10" height="105.4" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="55.0" cy="44.5" r="4.5" fill="#facc15"/><rect x="64.4" y="104.0" width="10" height="102.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="69.4" cy="47.9" r="4.5" fill="#facc15"/><rect x="78.8" y="102.3" width="10" height="103.7" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="83.8" cy="56.4" r="4.5" fill="#facc15"/><rect x="93.2" y="105.7" width="10" height="100.3" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="98.2" cy="59.8" r="4.5" fill="#facc15"/><rect x="107.6" y="104.0" width="10" height="102.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="112.6" cy="68.3" r="4.5" fill="#facc15"/><rect x="122.0" y="107.4" width="10" height="98.6" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="127.0" cy="71.7" r="4.5" fill="#facc15"/><rect x="136.4" y="105.7" width="10" height="100.3" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="141.4" cy="80.2" r="4.5" fill="#facc15"/><rect x="150.8" y="109.1" width="10" height="96.9" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="155.8" cy="83.6" r="4.5" fill="#facc15"/><rect x="165.2" y="107.4" width="10" height="98.6" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="170.2" cy="92.1" r="4.5" fill="#facc15"/><rect x="179.6" y="110.8" width="10" height="95.2" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="184.6" cy="95.5" r="4.5" fill="#facc15"/><rect x="194.0" y="109.1" width="10" height="96.9" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="199.0" cy="104.0" r="4.5" fill="#facc15"/><rect x="208.4" y="112.5" width="10" height="93.5" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="213.4" cy="107.4" r="4.5" fill="#facc15"/><rect x="222.8" y="110.8" width="10" height="95.2" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="227.8" cy="115.9" r="4.5" fill="#facc15"/><rect x="237.2" y="114.2" width="10" height="91.8" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="242.2" cy="119.3" r="4.5" fill="#facc15"/><rect x="251.6" y="112.5" width="10" height="93.5" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="256.6" cy="127.8" r="4.5" fill="#facc15"/><rect x="266.0" y="115.9" width="10" height="90.1" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="271.0" cy="131.2" r="4.5" fill="#facc15"/><rect x="280.4" y="114.2" width="10" height="91.8" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="285.4" cy="139.7" r="4.5" fill="#facc15"/><rect x="294.8" y="117.6" width="10" height="88.4" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="299.8" cy="143.1" r="4.5" fill="#facc15"/><rect x="309.2" y="115.9" width="10" height="90.1" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="314.2" cy="151.6" r="4.5" fill="#facc15"/><rect x="323.6" y="119.3" width="10" height="86.7" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="328.6" cy="155.0" r="4.5" fill="#facc15"/><rect x="338.0" y="117.6" width="10" height="88.4" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="343.0" cy="163.5" r="4.5" fill="#facc15"/><rect x="352.4" y="121.0" width="10" height="85.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="357.4" cy="166.9" r="4.5" fill="#facc15"/><rect x="366.8" y="119.3" width="10" height="86.7" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="371.8" cy="175.4" r="4.5" fill="#facc15"/><rect x="381.2" y="122.7" width="10" height="83.3" fill="none" stroke="#6aaeff" stroke-width="1.5"/><circle cx="386.2" cy="178.8" r="4.5" fill="#facc15"/><text x="50" y="228" font-size="15" text-anchor="start" fill="#a9b7c6">arrived first</text><text x="392" y="228" font-size="15" text-anchor="end" fill="#a9b7c6">arrived last</text><circle cx="22" cy="250" r="5" fill="#facc15"/><text x="34" y="255" font-size="15" text-anchor="start" fill="#facc15">from the top down</text><rect x="206" y="242" width="10" height="14" fill="none" stroke="#6aaeff" stroke-width="1.5"/><text x="224" y="255" font-size="15" text-anchor="start" fill="#6aaeff">in order of arrival</text></svg>
```

Three things come out of this table, and none of them was on the original sheet.

**Nina's request was not typical.** It was the unluckiest in the pile. The average is 555 minutes. So ending the batch removes close to 900 minutes from **that** request and about 500 from the average one. The first pass worked out the gain with the case it had. To promise anything to anyone, use the average of many and the share that goes past the limit.

**Changing the order does not change the average.** The pile has the same work and the same two people. The order decides only how the delay is shared out. From the top down, the lucky wait less than three hours, and the unlucky wait two days.

**A percentage target prefers the unfair order.** If the promise were "up to one day at this step", opening from the top down meets it in 10 of 24. Opening in order of arrival, which looks fairer, meets it in none. Someone who needs to improve the percentage without touching the batch will find that out quickly. It is one more reason for the report to carry the longest wait beside the rate.

Does this happen in real banks? In the Dutch log, van der Ham noticed that evening and Sunday applications took longer than the closed hours could explain, and that the team seemed to serve first those that had arrived last [@vanderham2017, p. 10]. He inferred this from the times, without speaking to the team.

## Once the batch ends, Davi starts to be right
The bank changes the hand-over. Each checked request moves on at once. The bottleneck, which had been hiding behind the working agreement, appears.

See the wait for assessment as volume grows, with the same two people:

| Requests a day | Utilisation | Average wait | Wait up to 420 minutes |
|---|---|---|---|
| 24 | 80% | 53 min | 99.7% |
| 26 | 87% | 91 min | 98% |
| 27 | 90% | 128 min | 95% |
| 28 | 93% | 203 min | 86% |
| 29 | 97% | 428 min | 63% |
| 30 | 100% | grows without end | |

```svg alt="Curve of the wait for assessment: 53 minutes at 24 requests a day, 128 at 27 and over 400 at 29; the red line marks 30" legenda="The height is the average wait in minutes, with the pile gone. The curve looks calm up to 26 and changes temper soon after."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M52 214H382" stroke="#2a3441" stroke-width="1"/><text x="46" y="219.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M52 134H382" stroke="#2a3441" stroke-width="1"/><text x="46" y="139.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><path d="M52 54H382" stroke="#2a3441" stroke-width="1"/><text x="46" y="59.0" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><path d="M52.0 204.4 L55.3 204.2 L58.6 204.0 L61.9 203.9 L65.2 203.7 L68.5 203.5 L71.8 203.3 L75.1 203.1 L78.4 202.9 L81.7 202.7 L85.0 202.5 L88.3 202.3 L91.6 202.0 L94.9 201.8 L98.2 201.6 L101.5 201.3 L104.8 201.1 L108.1 200.8 L111.4 200.6 L114.7 200.3 L118.0 200.0 L121.3 199.8 L124.6 199.5 L127.9 199.2 L131.2 198.9 L134.5 198.6 L137.8 198.3 L141.1 197.9 L144.4 197.6 L147.7 197.2 L151.0 196.9 L154.3 196.5 L157.6 196.1 L160.9 195.8 L164.2 195.4 L167.5 194.9 L170.8 194.5 L174.1 194.1 L177.4 193.6 L180.7 193.2 L184.0 192.7 L187.3 192.2 L190.6 191.6 L193.9 191.1 L197.2 190.5 L200.5 190.0 L203.8 189.4 L207.1 188.7 L210.4 188.1 L213.7 187.4 L217.0 186.7 L220.3 186.0 L223.6 185.2 L226.9 184.4 L230.2 183.6 L233.5 182.8 L236.8 181.9 L240.1 180.9 L243.4 179.9 L246.7 178.9 L250.0 177.8 L253.3 176.6 L256.6 175.4 L259.9 174.2 L263.2 172.8 L266.5 171.4 L269.8 169.9 L273.1 168.3 L276.4 166.6 L279.7 164.8 L283.0 162.8 L286.3 160.8 L289.6 158.6 L292.9 156.2 L296.2 153.6 L299.5 150.9 L302.8 147.9 L306.1 144.6 L309.4 141.1 L312.7 137.2 L316.0 132.9 L319.3 128.2 L322.6 122.9 L325.9 117.0 L329.2 110.4 L332.5 102.9 L335.8 94.4 L339.1 84.5 L342.4 72.9 L345.7 59.3 L349.0 42.9" fill="none" stroke="#facc15" stroke-width="3"/><path d="M382 30V214" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="52" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="118" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">22</text><text x="184" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="250" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">26</text><text x="316" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">28</text><text x="382" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="217" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">requests a day</text><circle cx="184" cy="193" r="6" fill="#34d399"/><text x="178" y="178.66666666666666" font-size="15" text-anchor="end" fill="#34d399">today: 53 min</text><circle cx="283" cy="163" r="6" fill="#6aaeff"/><text x="273" y="150.84210526315786" font-size="15" text-anchor="end" fill="#6aaeff">last to keep 90%</text><text x="372" y="24" font-size="15" text-anchor="end" fill="#fb8b8b">two people cannot pass 30</text></svg>
```

Why 420? The promise is one working day, 480 minutes, and the work takes 60. That leaves 420 for all the waits. Assuming that the other three steps stay close to zero, assessment can use almost all of it.

Read the table with the phase A sheet beside it. The promise is 90%. With 27 requests a day, it holds. With 28 it does not, although the **average**, 203 minutes, still looks excellent. And the pilot was signed with up to 10 new requests a day, which would take the total to 34. Two people can manage 30.

**The cap negotiated in phase A does not fit.** Three new requests a day fit, and not ten. With a third person in assessment, 34 a day would mean 76% utilisation and an average wait of 24 minutes, and the promise would fit again.

Davi said that they were short of staff, and the sum in the first table proved him wrong. Now he is right. The two statements were about different moments: **while the batch exists, more people do not help; when it ends, people become the limit**. Iara takes the line back to the table that signed the promise. That is what the cycle allows you to do, as [aula:iteracao] shows: phase B does not obey phase A in silence. It checks.

## The average of the day hides the hour when the queue is born
The table assumes that requests arrive spread out. It is almost never so, and a dissertation from the Federal University of Itajubá, in Brazil, shows the effect in a real bank branch.

Fabiano Leal mapped and simulated the service at a branch of Caixa Econômica Federal, a state-owned bank, with data gathered over two months. The queue was born right at opening time, and in some cases it was not absorbed until the doors closed to new customers. His conclusion about staff is precise: **extra tellers were not needed all day**. They were needed at the start, and afterwards those people could go back to other tasks [@leal2003, p. 200]. For someone who came to collect a benefit, the time being served was less than 5% of the total time in the branch [@leal2003, p. 200].

Take this to Banco Alameda. If half of the 24 requests arrive between 9 am and 11 am, average utilisation stays at 80%, and that of the early morning goes past 100%. The answer stops being "one more person" and becomes "two hours of one more person". It is cheaper, and it shows only to those who measure by the hour.

## Rita's morning counts as well
Rita's objection still has to be heard: with requests arriving all day, she loses the quiet morning for the difficult cases. The first pass solved it with protected time. Research helps to design that time, and it does not confirm the comfortable version of either side.

Bradley Staats and Francesca Gino analysed two and a half years of transactions on the line that processes home loan applications at a Japanese bank. **Within a day**, repeating the same task went together with higher productivity. **Over several days**, those who varied their tasks did better [@staats2012]. Rita is right about the morning, and not necessarily about the month.

Maria Ibanez and colleagues looked at 2.4 million radiology readings. Doctors changed the order of the queue on their own initiative, grouping similar scans or bringing short ones forward. That **reduced** productivity: choosing takes time too. Yet when similar ones already arrived together, with nobody choosing, there was a gain [@ibanez2018]. We read the abstracts of both studies.

Together, the two suggest a design, which is our inference: **the grouping should come ready-made in the queue, and not be hunted for by whoever serves it**. At Banco Alameda, the system separates the difficult cases on arrival and hands them to Rita in a block, from 9 am to 10.30 am, with no phone. The ordinary ones flow all day to the two assessors, in order of arrival. Rita keeps the quiet, the pile ends, and nobody spends the morning choosing.

## One queue for everyone or one queue for each person?
If there are two assessors, should each have her own requests, or should both pull from the same queue? The formula answers without hesitating. With 12 requests a day for each, in separate queues, the average wait would be 120 minutes. In a single queue, 53. Pooling stops one from standing idle while the other piles up.

Hummy Song, Anita Tucker and Karen Murrell found the opposite in an emergency department. When each doctor had their own patients, the average length of stay was 17% **shorter** than with the shared queue. The interviews suggest the reason: someone who owns the patient looks after their path, chases the test, frees the bed [@song2015].

Was the formula wrong? It assumes that the work per request is the same in both arrangements. In the hospital, having an owner changed the work itself. At Banco Alameda, the task of assessing is well bounded, and the single queue should win. The task of **seeing the request through to the end** belongs to nobody, and there an owner may be worth more than any formula. That is the next question.

# linhas
## Line 1: the ruler decides what can be seen
"A working day has 480 office minutes." The sentence looks like a detail of conversion. It takes the night, Sunday and the bank holiday out of the sum. It is a good choice for whoever is going to change operations, because nobody at the bank is going to work at three in the morning.

The same choice would be a poor one on the poster. Five working days, counted from a Thursday, end on the following Thursday. The person counts seven days, and is right. A phase B sheet should carry both columns: **office minutes**, to find the cause, and **calendar days**, to remember whose they are.

## Lines 2 to 5: each wait has a type, and the type says who needs to be in the room
Katsiaryna Lashkevich and colleagues propose five causes for the wait between two activities, and a method for finding them in the log. When two causes appear in the same interval, only the dominant one is counted, and the batch comes first: if the person is away **and** the pile has not closed, the wait belongs to the pile, because nothing would start in any case [@lashkevich2022, p. 6].

The description of the causes is in [aula:vsm]. For phase B, what matters is the column the paper does not carry, and which is ours: who can change each one.

| Cause | At Banco Alameda | Who can change it | Does it need a system? |
|---|---|---|---|
| Batch | The 2.30 pm pile | The two teams, together | Perhaps, to change the time of the list |
| Contention for the same person | The 53 minutes of assessment | Whoever controls staffing | No |
| Priority | The pile opened from the top down | Whoever sets the order | No |
| Person outside working hours | Account created by one person only, until 4 pm | Whoever sets the shifts | No |
| Outside the log | Illegible photo sent back by email | Nobody knows yet | First, ask |

The right-hand column tends to surprise the room. Of the five causes, three can be solved without touching technology.

In the real log on which the method was tested, from a factory with 225 cases, the wait was divided like this: 57% because the person was outside working hours, 22% from batches, 9% from priority, 8% from external factors and **4% from contention** for the same person [@lashkevich2022, p. 13]. It is a single case, from another sector, and the proportions do not travel. What travels is the question: the part of the wait that more people would solve may be the smallest of all.

## Line 6: Davi's note is a decision with no owner
"Requests go to assessment in a batch, at the end of the day." Read the sentence looking for its subject. Who decided it? Since when? Who could undo it? The voice of the sentence is that of a natural phenomenon, like the tide.

Every hand-over between teams contains a decision, and it is almost always written that way, when it is written at all. The sheet below forces the sentence to acquire a subject.

| Question | Hand-over from checking to assessment, today | How it will be |
|---|---|---|
| What passes? | The request and a free "remarks" field | The request and three fixed marks: complete, legible photo, ordinary case |
| When does it pass? | At 2.30 pm, in a pile | As soon as checking ends |
| Who hands it over? | Nobody: the list comes out by itself | Whoever checked it |
| Who receives it, and how do they know? | Whoever opens the list in the morning | The queue shows the arrival; nothing stays more than an hour without acceptance |
| What goes back, and why? | "Something is missing", by message | Only for one of three fixed reasons, counted every week |
| Who decides to change the rule? | Nobody knows | Davi and Rita, together; Iara records it |

```svg alt="Checking hands over the request, assessment accepts within an hour; it goes back only for one of three counted reasons; Davi and Rita own the rule" legenda="Read the yellow arrow from both sides: handing over and accepting. The dashed one is the return, which needs a rule as well."
<svg viewBox="0 0 400 204" font-family="system-ui"><rect width="400" height="204" fill="#0f1419"/><rect x="10" y="48" width="112" height="74" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="66" y="80" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Checking</text><text x="66" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">hands over</text><rect x="278" y="48" width="112" height="74" rx="6" fill="#2b2140" stroke="#c084fc" stroke-width="2"/><text x="334" y="80" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Assessment</text><text x="334" y="102" font-size="15" text-anchor="middle" fill="#e6edf3">accepts</text><path d="M122 85H268" stroke="#facc15" stroke-width="3"/><path d="M278 85l-14 -7v14z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 85H266"/></circle><text x="200" y="70" font-size="15" text-anchor="middle" fill="#facc15">within 1 hour</text><text x="200" y="28" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Owners of the rule: Davi and Rita</text><path d="M334 122V164H66V132" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M66 122l-7 14h14z" fill="#fb8b8b"/><text x="200" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b">goes back for one of three counted reasons</text></svg>
```

The fourth row deserves attention. A hand-over has two sides: **handing over** and **accepting**. When only the first exists, the request can sit in a place where checking believes that it has gone through and assessment does not know that it has arrived. Neither is wrong, and it belongs to nobody.

## The four maps, one on top of another, in a table
"The idea" section promised to lay the maps on top of one another. That fits in a matrix. Each row is a step the person lives through, and the columns carry what the other three maps say about it.

| Step | Capability used | Who does it | Who decides the rule | Who answers for the wait **before** it |
|---|---|---|---|---|
| Check documents | Receive and validate | Operations | Risk | Nobody |
| Assess risk | Assess risk | Risk | Risk | Nobody |
| Create the account | Register account | Account set-up | Technology | Nobody |
| Notify the person | Communicate | Customer service | Sales | Nobody |

Read the last column from top to bottom. The bank has an owner for each step and for none of the gaps. The 2,340 minutes fit entirely in that column.

The fourth column tells another story. In three of the four steps, whoever does the work is not whoever decides the rule. Operations check against a criterion set by risk, and discover that it has changed only when requests start coming back. Someone else's rule is a hand-over too: what passes is an instruction, and it can get stuck on the way as much as a request can.

Filling in this matrix takes an afternoon. When two people put different names in the same cell, you have found a dispute that already existed and that nobody had seen.

## No pair of changes keeps the promise
The first pass compared three changes, one at a time. None reached one working day. What about two together?

| Changes, at best | Time that remains | Does it fit in 480? |
|---|---|---|
| Pass on at once | 1,500 | no |
| Pass on at once and automate account and notice | 720 | no |
| Pass on at once and receive the request already checked | 900 | no |
| Automate account and notice, and receive it checked | 1,020 | no |
| All three | 120 | **yes** |

The sum uses Nina's request. It is the first serious piece of news that phase B takes back: the one-day promise does not cost **one** project. It costs three, and the gain shows for the person waiting only when the third is finished. Whoever approves the first needs to know that on the day of the approval.

It is worth repeating the table with the **average** of many requests before giving up on the promise or confirming it. One unlucky case exaggerates the size of each piece. The conclusion may change from "three changes" to "two", and the difference is a whole budget.

## Thirty known ways of changing a process, and what each one spoils
Redesign does not start from zero. Selma Limam Mansar, Farhi Marir and Hajo Reijers gathered thirty practices that consultants and researchers already used, and arranged them by what each one touches: the person served, the tasks, the order, the organisation, the information, the technology, the outside world [@limam2003, p. 118]. The same authors use an idea from another pair, the **quadrangle** of time, cost, quality and flexibility: in general, improving one side weakens another [@limam2003, p. 119].

Eight of the thirty suit the case. The plain names and the last two columns are ours.

| Practice | At Banco Alameda | What improves | What may get worse |
|---|---|---|---|
| Remove a task | Drop the second check of the same data | Time and cost | Quality, if the first one fails |
| Combine tasks | Whoever checks also creates the account | One hand-over fewer | Mistakes by those who are still learning |
| Separate by type | Ordinary and difficult cases in separate queues | Time for ordinary ones | Difficult ones become second class |
| Do it alongside | Prepare the account during assessment | Time | Work thrown away if the request is declined |
| Change the order | Do first the check that declines most | Work in the later steps | The person hears no before being known |
| Give the case an owner | One person follows the request to the notice | The person knows whom to ask | Holidays, and uneven load |
| Move the check to the start | The form refuses an illegible photo | Fewer returns | Blocks those with a basic phone |
| Automate | Account and notice created by the system | Time and typing errors | The odd case is left with nobody |

The last column is not a reason for doing nothing. It is what should be written beside the decision, with the name of whoever will keep an eye on it.

The authors offer the practices as a repertoire for recalling solutions to similar cases, and not as a list ranked by effectiveness. They themselves record that, in the field, redesign tends to come out of experts' experience, and not from a method that works out the best option [@limam2003, p. 116]. Treat the table as a menu.

## One owner for the whole case: what you gain and how far the idea can slide
The sixth row has a history. In the 1990s, it was the banner of those who wanted to end the paper assembly line: instead of several desks, one person or a small team looks after the request to the end. At Banco Alameda, the gain shows quickly. The person who asked for the account knows whom to talk to, and someone notices when the request stops.

Hans Pruijt, a sociologist, retells one of the favourite examples of the authors who launched re-engineering, that of a United States telephone company that connected customers to long-distance carriers. The plan had three steps. First, a team would look after the whole case. Then, one person alone, with new technology. Finally, a system in which **the customers themselves would do the work**. The expected cut in labour cost was 93% [@pruijt1998, p. 263].

Read the three steps as an architect. The first ends hand-overs. The second concentrates the load on someone. The third does not end the task: it changes who does it, and takes it off the company's clock. Each step may be a good decision. What must not happen is the room approving the first without knowing that there is a plan for the third.

| Design | Hand-overs | Who carries the weight | Question before approving |
|---|---|---|---|
| Four teams, as today | Four | Whoever waits | Who answers for the gaps? |
| Whole-case team | None inside the team | The team, which has to learn everything | Where do those who do not fit the new role go? |
| One person owns the case | None | One person | What happens during their holidays? |
| An owner of the **follow-up**, with the four teams | Four, watched | Little new weight | Can they press the teams, or only warn them? |

At Banco Alameda, the fourth row is the cheapest to try. Nobody changes jobs. One person a week receives the list of what has been stuck for more than an hour at a hand-over, and has the right to phone whoever should receive it. If the list is short within a month, the new role does not even need to exist.

The argument in favour of having an owner comes from the emergency department in the previous section, and there the owner was the one doing the work [@song2015]. Whether it holds for someone who only follows up, we do not know. It is one of the open questions at the end of this lesson.

## What phase B delivers: a list in which not everything is a system
The output of phase B is the difference between today and what is needed, with a name and a destination. This is Banco Alameda's.

| Gap | Today | Needed | Who closes it | Goes to |
|---|---|---|---|---|
| Hand-over to assessment | Pile at 2.30 pm | At once, with acceptance | Davi and Rita | New rule, this week |
| Order of opening | From the top down | By arrival | Rita | New rule, this week |
| Capacity with the pilot | 30 a day | 34 a day | Whoever approves staffing | Back to phase A |
| Complete request on entry | Checked by a person | Checked on sending, with a human way out | Digital product | Data and applications |
| Account and notice | Two manual steps | No waiting | Technology | Applications |
| Clock at the hand-over | Does not exist | Time of handing over and of acceptance, recorded | Nina and technology | Data |
| Repeated check | Two teams, same data | One, with a record the other accepts | Risk and operations | Data |

There are seven gaps. Two close with a conversation. One returns a decision to those who signed the promise. Four go down to the data and applications phases, and they arrive there with a **why**.

Compare this with the beginning of the story. Caio had a project ready: replace the assessment system. It does not appear in any row. The technology work that did appear is smaller, is somewhere else, and has someone to serve.

# quebre
## The bottleneck that existed only in the model
The first pass broke by optimising the wrong part. Here the mistake comes earlier: finding a bottleneck that does not exist.

In the Uberlândia study of a mortgage back office, the first version of the simulation showed a glaring problem. More than 500 applications were piling up at document checking, and only 1,142 were finished in the year [@gallo2026, p. 39]. Anyone who saw that dashboard would have hired people for checking the same day.

The queue was false. When nobody says how many applications a step handles at the same time, the simulation program assumes **one**. The step had four people, and the model kept three of them idle. With the value corrected, the queue vanished, without any data having changed [@gallo2026, p. 39-40].

The authors found out because they **compared the model with the operation** before drawing conclusions. The company had no such pile-up. It is the same attitude as Iara's towards Rita's explanation: when the sum and the world disagree, one of the two is incomplete.

Once the model was corrected, what mattered came to light. At the end of the year, 554 applications were still open, and 552 of them were at the property survey or with the legal team, steps **carried out by third parties** [@gallo2026, p. 19, 41-43]. Inside the company, the average wait at checking was a second and a half [@gallo2026, p. 60]. Cutting returned paperwork by half saved 259 hours of work a year and added nothing to the number of applications completed [@gallo2026, p. 8, 60].

| Question | Quick answer | What the study shows |
|---|---|---|
| Where is the queue? | At checking, which is always full of work | Outside the company |
| Does moving people help? | Of course | Nothing changed |
| Does reducing returns help? | It will speed everything up | It saves work, and does not shorten the time |

::: limite What this study allows you to say
It is an undergraduate final project, with one company, inside a simulation. The model was adjusted until it reproduced the figures of an earlier paper about the same process, which was yet to be published. Activities such as answering customers' questions were left out, and the authors warn that the low utilisation of one of the groups does not authorise cutting anyone [@gallo2026, p. 74].
:::

The question that remains for phase B: **does your map end at the company's door?** If the longest wait comes after it, the subject is contracts and agreements with third parties, and no internal reorganisation will reach it.

## A country measures how long it takes to open a company, and the ruler does not see those who wait
Brazil's federal government publishes how long it takes to open a company in the country. The number has fallen a great deal: 5 days and 9 hours in January 2019, 1 day and 16 hours in April 2022 [@mapa2022, p. 19]. It is a real change of process, with automatic analysis of the name and the address in place of people reading requests.

The dashboard's manual, updated in June 2026, explains what the clock counts. It adds the analysis of the address and the name to the analysis of the registration. The periods in which the person gathers documents, corrects a mistake or meets a requirement are **not included**. Saturdays, Sundays and national holidays are left out as well [@mapamanual, p. 3]. The manual says in so many words that the result does not correspond to the whole journey of whoever opens the company.

The number is honest, because it comes with its definition beside it. The risk lies with whoever repeats it without one. Take a made-up case: the requirement is badly written, the person takes nine days to understand what is missing, and the clock records a few hours. The delay was caused by the public body, and it shows, if it shows at all, as the citizen's delay. No dashboard will report a confusing form. You also need to measure **how many times the request goes back, and for what reason**.

The national average hid places too. Between the end of 2022 and April 2023, the country's time rose by 6 hours, to 1 day and 6 hours. The state of São Paulo doubled, from 1 day and 1 hour to 2 days and 2 hours, while the state of Sergipe recorded 7 hours [@mapa2023, p. 1, 25].

And the ruler changed. From December 2025, a step for tax information began to happen **before** the company number is issued. The measured times went up, and the manual itself warns that the series has to be read with that break in mind [@mapamanual, p. 3]. Moving a task into or out of the measured stretch changes the number without changing anyone's life in the same proportion. At your bank, before celebrating a fall, ask what left the stretch.

## Checking more is a hand-over too
The Dutch bank had opened its logs once before, with data from 2011 and 2012. The comparison brings a surprise. The average time rose from **8 to 22 days** [@vanderham2017, p. 7]. Between one log and the other, the process gained new events for suspending, resuming and interrupting, a sign of a monitoring system that had not existed. The work on the loans stayed the same [@vanderham2017, p. 5].

It would be tempting to conclude that the checking slowed everything down. The author does not go that far, and neither do we: volume grew a great deal in the period, the types of loan may have changed, and he says himself that a fair comparison would need adjustments. What can be stated is more modest. **A system built to monitor the work did not shorten the time by existing.** Measuring the hand-over, as our sheet asks, costs one more record. If nobody uses that record to change a rule, it will be one more step and nothing else.

## Two correct clocks that, together, are wrong by two days
Marcio Romero, in a doctoral thesis at Universidade Nove de Julho, in São Paulo, used enterprise architecture, process drawing and log mining in Brazilian companies. One of the cases could have been written for this lesson.

Customers who had already paid kept appearing as debtors. The finance system processed the payments. The customer service system received the data from finance. Each had its own routine, and both worked. But the clearing of payments was synchronised **after** the cycle that updated customer service. What should have been visible within 24 hours appeared after 48, and the answer to the person could take 72 [@romero2021, p. 148].

It is the 2.30 pm pile with machines in place of people. Anyone looking at each system would see nothing but green. The wait lived in the order between the two. Automating the hand-over, then, does not end the batch: it can hide it in the timetable of a routine that nobody in operations knows exists.

The thesis reports that the combined method cut mapping time by 60%. The author asks for caution with that number, because part of the survey was already done when the comparison was made [@romero2021, p. 148]. It is the kind of warning that disappears when someone copies the abstract.

## Half to seventy per cent fail, according to those who were selling
The idea of redesigning processes had a loud name in the 1990s: re-engineering. It is worth knowing what went wrong, because phase B walks on the same ground.

Hans Pruijt, a sociologist at Erasmus University Rotterdam, separated four things that went around under that name: a consultancy fad; a new version of the management that decides everything from the top; a polite word for redundancies; and a serious practice of looking at work along the customer's path [@pruijt1998, p. 260-264]. The first three spoiled the fourth. When the word came to mean cuts, people stopped telling how the work really happened, and without that no map is worth having.

The most repeated number of the time is that 50% to 70% of projects failed. Pruijt recalls where it came from: it is an **estimate by the very authors** of the book that launched the fad [@pruijt1998, p. 260]. It is not the result of a survey. If you hear "70% of transformations fail" in a meeting, ask who counted, and what they counted as failure.

He also brings a case about deliveries. A company sped up its rounds and tightened supervision. It found out afterwards that the people served cared less about the exact time than about talking to whoever delivered, and it stepped back [@pruijt1998, p. 266]. The example is told second-hand, with no data. The question it leaves is a good one: **what do operations do today, without it appearing in any process, that will vanish when the process gets lean?**

At Banco Alameda, Davi had the answer. His team phones people who seem lost. It takes six minutes and is on no sheet. Nina did not write it down, because it was not a step. If phase B does not write that line, the next version of the process will cut it without noticing.

## The map pointed to a place, and someone read a name
The Dutch logs identified each person by a number. More than one team used those numbers. Van der Ham wrote that some users "may be bottlenecks" and suggested checking whether they were overloaded [@vanderham2017, p. 12-14]. The team from Rio listed people with little participation and suggested that their work, seen as low in value, be passed to others. On the same page, in a footnote, it acknowledged that some of those people had left or joined in the middle of the period [@pucrio2017, p. 14].

These are two ways of reading the same drawing. The first asks what is happening to that person. The second already carries the verdict. And neither team could ask anyone, because all they had was the log.

A rule for the phase B sheet: **the map carries roles and hand-overs, and never names tied to times**. When someone's queue is long, the first hypothesis is that too much is being sent there. How to stop the map of requests from becoming a map of people is a subject for [aula:vsm].

## "This map is not for cutting anyone"
Aurélio, principal architect at a fictional crop insurer, said that sentence to 14 loss adjusters, in a barn, before the first interview. They visit crops lost to hail and frost. A claim takes 31 days, and the promise of phase A is 15.

The sentence worked. Zilda, the most senior adjuster, told him what no system recorded: one claim in four needs a second trip, because the cooperative sends the wrong photograph. Others filled in the rest. Counting the road, each adjuster loses about 6 hours a week.

The map turned out very well. That is 14 × 6 = 84 hours a week that a list of photographs would give back. Heitor, the finance director, read the sheet the same day and wrote in the margin: "84 ÷ 40 = 2 posts".

**Nobody betrayed anybody, and the promise was already broken.** Aurélio was sincere, and he promised something that was not his. An architect decides what goes into the map. He does not decide what the company does with it. Heitor did the sum his job expects of him: premiums rose by 18% in two years, and some farmers are giving up insuring the harvest. All Zilda knows is that she told the truth, and that the truth fits into a division.

### The case in which improvement led to redundancies
John Sterman, Nelson Repenning and Fred Kofman studied Analog Devices, a maker of circuits in the United States. A quality programme cut defects by a factor of ten and production time by half. The company was left with spare capacity before it had new products to fill it. In 1990 it carried out the first redundancies in its history and reduced its workforce by nearly 12%. Until then, the number of improvement teams had been growing. Afterwards, the programme stalled. The person in charge explained it: people did not want to improve so much that their own job would disappear [@sterman1994, section 2].

It would be convenient to stop here. The authors also simulated a promise never to lay anyone off. People's commitment held up, and the short-term financial result came out **worse**, with a risk that the company would be taken over before it could reap the gain [@sterman1994, section 6]. It is one case and one model. It does not say "never cut". It says that the productivity gain arrives first, that what happens to the slack has to be decided beforehand, and that those who do not decide find out from the margin of a sheet.

### Three things Aurélio could do
**Hide the sum.** Taking the 84 hours off the sheet protects the adjusters for a month. It also protects the second trip, which is paid for by the person waiting.

**Say that the use of the map is not his business.** That is true, and the next map will be made with people who keep quiet.

**Go back to both.** That is what he did, and he began with Heitor, with another sum. At harvest time, the company hires 3 temporary adjusters for 4 months, which makes 12 months of work, or one post a year. And one adjuster retires in March. Together they add up to the two posts, without dismissing anyone who was in the barn. The money appears over twelve months, and not this quarter. Heitor accepted, with a date for checking.

Then Aurélio went back to the barn, and that was the hard conversation:

"I said this map was not for cutting anyone. I had no power to promise that. What I have now is signed by Heitor: until March next year, no dismissal comes out of this map. The temporary adjusters will not be called for the next harvest, and that affects people you know. After March, I don't know. When I do, I will come and say so here."

**The price.** Three temporary workers lost four months' income, and none of them was in the barn. Heitor will have to explain to the board a saving that takes a year. And Zilda heard it all and did not reply. The following week, she told him less.

::: exercicio Rewrite the promise
You are about to interview eight people in the stores. Their manager asks, at the door: "is this going to end in cuts?". You do not know. Write the answer, in up to five sentences, and say whom you would ask before starting.
:::
::: solucao
One version: "I don't know, and I am not the one who decides. I asked the operations director, and she has authorised me to say that no decision about people comes out of this work before June. The map shows tasks and hand-overs, without names. You read it first and correct it. If the director's answer changes, I will tell you the same day." The question to the director comes **before** the first interview, in writing: "what will we do with the time that is freed?".

**Marking, from 0 to 5.** Does not promise what is outside their control (2). Brings the word of whoever does control it, with a date (1). Says what the map shows and what it does not (1). Agrees how to give notice if something changes (1). "Don't worry" scores zero for the whole question.
:::

**One step up.** As a principal, Aurélio adds a line to the phase B sheet, above the bottleneck: "what will be done with the time this work frees, and who signed that". The insurer's chief executive finds the origin further back. The target she gave Heitor counts heads, and the target she gave Aurélio counts days. As long as the two belong to different people, every improvement will reach the field looking like a notice of dismissal.

## Some waits belong to the person waiting
At the Dutch bank, most of the time came after the offer: the person received the proposal and took, on average, 12 days to answer [@vanderham2017, p. 10]. A hasty reading calls that waste. The KPMG report recommends quicker and more frequent contact after the offer, and also warns that too many calls can be intrusive [@kpmg2017, p. 3-4].

Think of who is on the other side. The person compares with another bank, talks it over at home, redoes the month's budget. Those are twelve days of work that the log does not see, and that protects the person from a bad contract. Squeezing that stretch improves the bank's average time and may worsen the decision of whoever signs.

| Wait | What it is for | What to do |
|---|---|---|
| Person deciding | Comparing and thinking | Do not hurry them; say until when the offer stands |
| Fraud check | Protecting both sides | Say that it exists and how long it takes |
| Legal period | Someone's right | Respect it, and do not hide it inside "review" |
| The 2.30 pm pile | It once had a purpose; today, nobody knows | Investigate and, if it has none, end it |

Phase B goes wrong when it treats the four rows as equal. The criterion is not the size of the wait. It is who loses if it disappears.

::: debate Describe first, or change first?
**In favour of describing everything beforehand:** without today written down, the change repeats the defect somewhere else. And nobody can prove that it got better.

**In favour of changing first:** the 2.30 pm pile could end on Monday. Three months of maps cost three months of people waiting, and much of the drawing is out of date before anyone reads it.

**Where each side is right:** describe in detail the stretch where an expensive decision will be taken. Elsewhere, one line per step. And if the change can be undone in a day, run the trial in place of the map, with the clock on before and after.
:::

# agora
## Banco Alameda's phase B sheet, filled in
One page. It answers the phase A sheet, line by line, and returns what did not fit.

| Part | Text |
|---|---|
| Promise we are serving | 90 in every 100 eligible requests within one working day |
| Stretch observed | From the complete request to first access, ordinary cases from the app |
| What counts as work | Someone with the request open and acting on it |
| Today | 2,400 minutes in the case followed; 60 of work. Average of many cases: being measured, ready on the 30th |
| Bottleneck | Risk assessment, 80% busy with 24 requests a day |
| Longest wait | Before assessment. Cause: the 2.30 pm pile, opened from the top down |
| Wait that lack of staff explains | 63 of 2,340 minutes |
| Hand-overs with no owner | Four. Sheets attached |
| Changes needed | Three, and no pair reaches one day |
| Back to phase A | The cap of 10 new requests a day does not fit with two people. Three fit. With a third person, all 10 fit |
| Down to data and applications | Time of handing over and of acceptance; check on sending; account and notice; single check |
| Who loses from this | Rita, the free morning; those with a basic phone, sending without help |
| What operations do that is not in the process | Davi's phone call. It stays |
| We check again in | 30 days |

The numbers are made up. The line "who loses from this" rarely appears in architecture documents. Writing it costs a minute and stops the person from finding out at the launch meeting.

## Two days to make the first version
This script is the lesson's suggestion, for a process with up to half a dozen steps.

1. **First hour: write the ruler.** What is work, what is waiting, when the clock starts and when it stops. Two people read it and say what they understood.
2. **Morning of the first day: follow five requests.** Choose them by lot, and not by reputation. Include one that has not finished yet.
3. **Afternoon of the first day: visit the hand-overs.** For each one, the question is "show me what happens to a request that arrives at three in the afternoon".
4. **Morning of the second day: do the two sums.** How much of the wait does utilisation explain? Does the worst case of each explanation reach what was measured?
5. **After lunch: read the sheet to those who do the work.** Ask what is missing, and who loses.
6. **Last hour: split the list.** What closes with a conversation, what goes back to whoever promised, what goes down to data and systems.

## One minute to tell this to the board
Whoever approves the money is not going to read the whole sheet. These five sentences fit in a minute, and each one can bear a question.

1. "A request takes five working days, and one hour of that is work."
2. "Lack of staff explains less than 3% of the wait. The rest is working agreements between teams."
3. "Two of them change this week, with no system cost."
4. "To promise one day, it takes three changes. Two are not enough."
5. "The cap we signed, ten new requests a day, fits only with one more person in assessment. We need to decide that today."

Notice the order. The good news comes before the request, and there is only one request. Sentence 5 is the most uncomfortable, because it corrects something the board itself signed. Said now, it costs a decision. Said after the launch, it costs the promise.

Prepare the answer to the question that always comes: "what if we buy the assessment system?". Answer: "it touches 30 minutes out of 2,400. I will look at it again when assessment goes past 90% utilisation".

## How to ask someone to give up her own morning
Rita was not wrong. The pile solved a real problem of hers. Three sentences that respect that, and three that ignore it.

| Say | Avoid |
|---|---|
| "What does this pile solve for you that I am not seeing?" | "Why do you people hold requests back?" |
| "If the difficult ones arrive in a block at 9 am, what would still be missing?" | "It's going to be real time from now on." |
| "Let's try it for two weeks. What would make you want to go back?" | "It's the board's decision." |

The third sentence on the left is the most useful. Someone who says aloud what would make her give up is helping to design the trial.

## Exercises, from recognition to proof
::: exercicio 1. Whose time?
Say whether the loss is of the time of whoever waits, the time of whoever works, or serving capacity: (a) Three technicians type the same address into three screens. (b) The report is ready at 10 am and is delivered at 5 pm. (c) The examination room is empty from 7 am to 9 am, and at midday there are twenty people at the door. (d) The doctor rewrites a prescription because the form changed and nobody told her.
:::

::: solucao
(a) The time of whoever works. (b) The time of whoever waits: nobody is doing anything with the report. (c) Capacity: it exists at 7 am and is missing at midday; those who wait lose too, as a consequence. (d) The time of whoever works, and also of whoever waits for the prescription. The cause is a hand-over: someone changed the form and did not hand it to those who use it.
:::

::: exercicio 2. Does the explanation reach?
A team says: "we approve twice a day, at 10 am and at 4 pm; the approval takes a few minutes". Office hours run from 8 am to 6 pm, ten hours a day. You measured a request that waited 19 office hours. Does the explanation reach that number?
:::

::: solucao
Under the rule described, a request that is ready right after 4 pm waits 2 hours until the end of the day and 2 more the next morning, or 4 hours. One that misses the 10 am round waits 6 hours. The worst case is 6, and you measured 19. A cause is missing. Hypotheses to take to the room: the request was sent back without a record, the approval needs two people, or it missed several rounds because it went onto a list nobody looks at. Do not write any of them on the sheet before asking.
:::

::: exercicio 3. Does one more person solve it?
A desk receives 18 cases a day. Each case takes 20 minutes, and there is one person with 400 useful minutes. For a single person, $Q = u$. Work out the utilisation and the average wait. Then say what changes if the measured wait is 185 minutes, and if it is 900.
:::

::: solucao
Utilisation: $18 \times 20 / 400 = 90\%$. Wait: $\frac{0.9}{0.1} \times 20 = 180$ minutes. If you measured 185, utilisation explains almost everything, and hands are missing: a second person, or less work per case, will shorten the queue. If you measured 900, utilisation explains a fifth. Hiring improves that piece and leaves 720 minutes untouched. The same desk calls for opposite remedies depending on the number measured, and that is why the sum comes before the proposal.
:::

::: exercicio 4. The pair that almost gets there
In the Banco Alameda case, suppose that the wait before assessment, averaged over many requests, is 555 minutes and not 960, and that the others stay the same. What is today's average time? Does any pair of changes reach one day? Assume that passing requests on at once leaves 53 minutes of waiting.
:::

::: solucao
Today: $60 + 600 + 555 + 480 + 300 = 1{,}995$ minutes, or 4.2 days. Passing on at once removes $555 - 53 = 502$. Automating account and notice removes 780. Receiving it checked removes 600. Passing on and automating leaves 713. Passing on and receiving it checked leaves 893. Automating and receiving it checked leaves 615. None reaches 480. All three leave 113.

The conclusion "it takes three changes" survives the switch from the unlucky case to the average, and is now firmer. The order of preference does not: with the average, automating account and notice becomes the largest gain from a single change. The first pass chose to pass requests on at once, and the choice is still defensible for another reason: it needs no purchase and can start on Monday.
:::

::: exercicio 5. Prove it
A pile has $n$ requests that take the same time $t$. One person opens them, one after another. Show that the average wait inside the pile is $(n-1)t/2$ in any order. Then say what changes when the durations differ.
:::

::: solucao
The request opened in position $k$ waits $(k-1)t$. The sum of the waits is $t\,(0 + 1 + \dots + (n-1)) = t\,n(n-1)/2$. Changing the order changes **which** request occupies each position, and does not change the list of positions. The sum is the same, and the average is $(n-1)t/2$.

With durations $t_1, \dots, t_n$, in the order in which they are opened, the sum of the waits is $\sum_{k=1}^{n} (n-k)\,t_k$: the duration of the first is counted $n-1$ times, and that of the last, not at all. The sum is smaller when the short ones go first. Swapping two neighbours in which the longer comes first reduces the sum by the difference between their durations, and so increasing order is the smallest of all. That is where the temptation to leave the hard one until last comes from, and [aula:littleproc] shows the price it charges.
:::

## A qualifying case: the renovation permit
::: exercicio 6. Forty-six days
The city of Vila Serena, a fictional one, takes 46 calendar days on average to approve a home renovation. The mayor wants 15. You have ten days to write the phase B sheet. Five requests arrive each working day. Each person has six useful hours a day.

**Planning (Teresa).** Four analysts, three hours per request. "We are at the limit. I need two more people." The stack is opened starting with the plainest cases.

**Environment (Ruan).** One engineer, one hour per request. Every request goes through her. Three in every ten needed to.

**Mayor's office.** The secretary signs on Fridays.

**Customer service (Celeste).** 45% of requests come back at least once, and the person takes 19 days on average to correct them. "Six in ten come back because the plan is out of scale. The form doesn't say what the scale is."

**Official dashboard.** It shows 37 days, "with the citizen's time deducted".

**Supplier.** Offers automatic analysis that cuts planning's three hours to one, with a two-year contract.

**Further fact.** There are 140 requests that have been open for more than 90 days. They are not in the average of 46.

Deal with: (1) where the bottleneck is and where it is not; (2) what utilisation explains; (3) the 19 days; (4) the supplier's proposal; (5) what changes next week, what goes down to systems, and what you say to the mayor.
:::

::: solucao Reading the data
**Utilisation.** Planning: $5 \times 3 = 15$ hours a day, for $4 \times 6 = 24$ available, or 63%. Environment: 5 hours for 6, or 83%. The bottleneck is the engineer, and not Teresa's team. With one person, the explained wait is $\frac{0.83}{0.17} \times 1 = 5$ hours, less than a working day. In planning, less than an hour. **Almost none of the 46 days comes from a lack of hands.**

**Teresa may be right even so.** The three-hour figure is hers. If every returned request is read again, the true work is greater. Ask before contradicting her.

**The bottleneck is made by a rule.** If only three in ten went through the engineer, her utilisation would fall to 25%.

**The 19 days.** Spread over all requests, they come to $0.45 \times 19 = 8.6$ days, the difference between 46 and 37. The dashboard deducts them as if they were the citizen's. Most returns come from a form that does not state the scale. They are days caused by the city and lived through by whoever is renovating.

**The average is optimistic.** The 140 stalled requests are not in it, and the "plainest first" order helps to explain why they exist.

**The signature.** A weekly batch costs 2 calendar days on average, if requests become ready evenly from Monday to Friday. It is small, and a delegation ends it.
:::

::: solucao Two defensible answers
**Answer 1: rules first, system later.** Next week: the scale on the form, with an example; triage that sends to environment only what needs it; signing every day, or delegated; the stack in order of arrival. Measure for 30 days. Decline the contract for now: it touches the step that is 63% busy. **Price:** the mayor will not have 15 days this quarter, and needs to hear it now. **Goes down to systems:** the time of entry and of acceptance at each step, which nobody records today.

**Answer 2: start with the 140.** The same rules, and a three-week task force using part of planning's slack for the oldest requests. The **measured** time will rise, because old requests will enter the average as they finish. The mayor needs to know beforehand, in writing, that the number will get worse for a good reason. **Price:** explaining a chart that goes up. **Goes down to systems:** a dashboard with the age of whatever is open.

Both fall short on one point, and an excellent answer notices: adding up everything the question explains, 8.6 days of returns, 2 of signature and about 1 of queue, more than 30 days are missing. **Nobody knows where they are.** The sheet should say so in those words and ask for someone to follow ten requests. An answer that shares the 30 days out among the teams by guesswork does not stand up.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Bottleneck | Accepts that it is planning | Works out both utilisations | Shows that a rule manufactures the bottleneck |
| The 19 days | Blames the citizen | Points to the form | Questions the dashboard that deducts them |
| Supplier | Buys because it is three times faster | Declines with the sum | Says under what condition it would be accepted later |
| What is missing | Forces the sum to close | Notices that it does not close | Says how many days are missing and how to find them |
| People | Do not appear | Listens to Teresa | Protects Teresa and the engineer from the dashboard of blame |

## A research project that fits in a term
**Question.** In office processes, what part of the wait does people's utilisation explain?

**Method.** Choose three processes from different organisations, with a time record at each step. For each step, estimate utilisation through interviews and work out the wait predicted by the formula. Compare it with the measured wait. Then visit the hand-overs with the largest difference and classify the cause.

**Data.** For each step, the measured wait, the explained wait and the cause found on the visit. Two people classify the causes without talking to each other.

**Threats to validity.** The same person works on several processes, and the stated utilisation may be wrong in either direction. The formula assumes random arrivals, and offices have peaks on Mondays. Organisations that agree to take part may be the tidiest.

**What the result allows you to say.** Three processes do not represent the country. They show whether the distance between measured and explained is large enough to deserve a bigger study, and which causes appear more than once.

**Ethics.** Agree in writing that times per person will not be handed to managers, and present the results first to those who were observed.

# lembrar
## What is firm and what is a bet
**Firm, because it can be proved.** Changing the order of a pile of equal tasks does not change the average wait. The worst case of an explanation has to reach what was measured. Speeding up a step does not shorten the time by more than that step takes.

**Firm, within the assumptions.** The wait caused by lack of staff grows slowly up to about 80% utilisation and shoots up close to 100% [@tue2018, p. 73-74]. That is why a team with no slack is a broken promise with a date on it.

**Reasonable, with research alongside.** Choosing the order on one's own initiative costs productivity [@ibanez2018]. Having an owner for the case may be worth more than the single queue, when the owner changes the work [@song2015].

**This lesson's bet.** That the sum "how much does utilisation explain", done before any proposal, avoids useless hiring and purchases. It is cheap, and we did not find a study that tested it as an architecture practice.

## Three open questions
::: aberto Does doing phase B change the result, or only the conversation?
**Why it is open:** Romero's thesis measures mapping time and promises to assess the effect of the redesign six months later [@romero2021, p. 146]. We did not find that assessment.
**Method:** follow for a year redesigns with and without a written business architecture, in similar organisations.
**Data:** time, returns and work per case, before and after, and how many gaps on the list were closed.
**Threat:** whoever writes the sheet tends to have more support from the leadership.
**What would change the conclusion:** if both groups improve equally, the gain comes from the attention, and the sheet can shrink.
:::

::: aberto Who should own what lies between the teams?
**Why it is open:** the famous cases of single ownership were told by those who were selling the idea [@pruijt1998, p. 263-264], and the best evidence with a comparison that we read is from an emergency department [@song2015], very different from an office.
**Method:** alternate, by weeks drawn at random, a hand-over with an owner and a hand-over with an acceptance rule and no owner.
**Data:** wait at the hand-over, returns, and the load on whoever became the owner.
**Threat:** people try harder when they know about the trial.
**What would change the conclusion:** if the acceptance rule is enough, the owner is a cost with no return.
:::

::: aberto Can a log say whose wait it is?
**Why it is open:** three competent teams gave different answers about the same bank. The method that classifies causes gathers into a single group everything the log does not explain [@lashkevich2022, p. 10].
**Method:** ask several teams to classify the same log, and compare with direct observation of a sample.
**Data:** agreement among the teams, and between them and whoever observed.
**Threat:** being observed changes behaviour.
**What would change the conclusion:** if agreement is high after a common definition, the problem is one of working agreements, and not of method.
:::

## Take this to Monday
1. When we say that we lose time here, whose time is it?
2. How much of the longest wait does lack of staff explain? Has anyone done the sum?
3. Does the worst case of the explanation we were given reach what we measured?
4. Who decides the rule of each hand-over, and who can undo it?
5. Does our map end at the company's door? And the wait?
6. What do we do every day that is in no process and must not disappear?

**When not to use it.** If the process fits in one team and one conversation, have the conversation. If the cause is already known and the change can be undone in a day, change it and measure. And if the decision to cut jobs has already been taken, do not call the drawing that follows business architecture: people will notice, and the next honest question you ask will go unanswered.
