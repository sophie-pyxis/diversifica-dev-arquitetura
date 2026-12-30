# ideia
## The map is a hundred years old and changed its name on the way
On the first pass the map arrived ready-made: follow a request, write down the times, look for the waiting. The idea is a good deal older than the name, and the history explains what it is for.

In December 1921 Frank and Lillian Gilbreth presented the **process chart** to the American Society of Mechanical Engineers. Their argument fits into one sentence: every detail of a process affects the others, so the whole must be visible at once before any part is changed [@gilbreth1921, p. 3]. The list of symbols includes operations, transport, inspections and also the paper sitting in a file, waiting. The couple were already saying that the method served sales, accounting and finance, and helped to settle mismatches between departments [@gilbreth1921, p. 3-4].

Toyota developed its own version decades later, and called it a diagram of the **flow of materials and information**. An article from the Project Production Institute traces the route. The technique was used by a small group of specialists, mainly with suppliers, and reached the United States through one of the company's support centres. James Womack and Daniel Jones coined the expression "value stream", and Mike Rother and John Shook taught people to draw it in a workbook that spread around the world [@ppi2018].

The same article recovers a warning from Art Smalley, who worked at Toyota: such maps are hardly ever seen on the walls there, because the tool was made for one kind of problem, the flow of materials and information. It was not designed to reveal defects, lack of training, machines that break down or safety issues. The success of the book persuaded many people that it was a lens for everything [@ppi2018].

Keep both halves. The map sees very well what happens **between** the steps. It sees poorly what happens **inside** them.

## One request, four marks on the clock
The table on the first pass has a start and an end for each step. A third mark is missing, the most forgotten one: the moment when the step **could** have started, because everything it needed already existed. Katsiaryna Lashkevich and colleagues, at the University of Tartu in Estonia, put the definition precisely: the waiting time of a step runs from the moment it becomes available to the moment somebody starts it [@lashkevich2022, p. 3].

::: definicao The value stream of one case, in this lesson
A **case** is a request followed from an agreed beginning to an agreed end. In each step $i$ there are three moments: **ready** $d_i$, **start** $c_i$ and **end** $f_i$. The **work** is $p_i = f_i - c_i$. The **wait** is $w_i = c_i - d_i$. When the steps follow in a row, without overlap, each step becomes ready at the end of the one before, and the **total time** of the case is

$$ L = \sum_i w_i + \sum_i p_i $$
:::

```svg alt="Timeline of one step: the previous step ends and this one becomes ready; after a long wait somebody starts; then it ends" legenda="Read from left to right. The wait runs from when the step could have started to when somebody started it. Systems tend to keep only the last two marks, and the wait disappears."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Three marks for every step</text><rect x="24" y="96" width="80" height="46" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="64" y="124" font-size="15" fill="#34d399" text-anchor="middle">previous</text><rect x="104" y="96" width="176" height="46" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="192" y="124" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">waiting</text><rect x="280" y="96" width="96" height="46" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="328" y="124" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">work</text><path d="M104 142V170" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="104" cy="142" r="5" fill="#e6edf3"/><text x="104" y="190" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">ready</text><text x="104" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">it could start</text><path d="M280 142V170" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="280" cy="142" r="5" fill="#e6edf3"/><text x="280" y="190" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">start</text><text x="280" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">taken</text><path d="M376 142V170" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="376" cy="142" r="5" fill="#e6edf3"/><text x="376" y="190" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">end</text><text x="376" y="210" font-size="15" fill="#a9b7c6" text-anchor="end">done</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 84H376"/></circle><text x="200" y="66" font-size="15" fill="#a9b7c6" text-anchor="middle">the clock of the person asking never stops</text><text x="200" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">Almost every record loses the first mark.</text></svg>
```

The sum holds only under those conditions. If two steps run at the same time, adding counts the same hour twice. If the request comes back for correction, the step appears again, with another wait. And "ready" is a decision. In the case of the card, did printing become ready at hour 20.5, when the check ended, or only when the file arrived? Ciro chose the second answer, which is why he said he started at once. The client would choose the first. Write down which one you used.

The share of the total time in which somebody is working, $\sum p_i / L$, is called **cycle time efficiency** in the literature [@lashkevich2022, p. 2-3]. For the card, 2 in 60, or 3%. It is useful for showing that a problem exists. Further on you will see why it makes a terrible target.

## Five words that change meaning from one trade to the next
| Word | In this lesson | Take care |
|---|---|---|
| Total time, *lead time* | From request to delivery, by the clock of the person asking | Say where it starts and where it ends |
| Working time, *touch time* | Somebody has the request in hand | Leaves out the program that runs by itself, unless you decide otherwise |
| *Cycle time* | We avoid it | In a factory it is the gap between two finished pieces; in many teams it is the lead time |
| Waiting | Ready, and nobody has started | Part of it may be compulsory |
| Pace of demand, *takt* | Time available divided by the quantity asked for | Helps only when demand is regular |

Confusion between rows one and three has kept whole meetings going round in circles. Two people say "the cycle is three days" and mean different things. Write out "from request to delivery" in full. Agreeing the definition before measuring is the subject of [aula:operacional].

## Waiting has causes, and each cause has its own remedy
The first pass treated waiting as a single thing. Lashkevich and colleagues separate it into five causes that can be looked for in the records [@lashkevich2022, p. 9-10]. The sixth row is this lesson's addition.

| Cause | What is happening | At the fictional bank | Remedy that fits |
|---|---|---|---|
| Batch | The request waits for others before moving on | File sent once a day | Send more often |
| Queue | The right person is busy with requests that came earlier | Many cards, one printer | Capacity, or less variation |
| Priority | Somebody who arrived later went ahead | A manager's request | A rule everyone can see |
| Absence | Nobody works at that hour | Night, weekend, public holiday | Change the shift, or accept it and say so |
| External | The cause is not in the record | A document is missing; a system is down | Investigate; it is nearly always information |
| Compulsory | The wait protects somebody | Time to dispute a charge | Keep it, and let the rest run alongside |

The 24 hours between checking and printing were a batch wait. Buying a printer is the remedy for a queue, and there was no queue. Hiring somebody for the night is the remedy for absence. The map shows **where** the wait is. To choose what to do you still have to ask **why**, and the answer often comes in ten minutes of conversation with the people at both ends of the gap.

The last row prevents a serious mistake. In a court case, the time given to the other side to defend itself is waiting on the clock and a right in life. In a bread recipe, letting the dough rest is waiting to the onlooker and work to the yeast. Not all time without hands is waste. The difference between value, obligation, slack and waste was built in [aula:valor].

## The gap has no owner, and that is not carelessness
"It isn't mine," said Vera, and she was right. The sentence does not reveal a lack of commitment. It describes how organisations are put together: each department receives a job, a manager, a budget and a measure. The interval between two departments receives none of these.

Zoe Radnor, Matthias Holweg and Justin Waring heard it in so many words in four organisations of the English public health system. Staff in one of them said that improving a process within a department was easier than between departments, and that for the second case there was not even a formal procedure [@radnor2012, p. 9]. Improvements gathered where somebody could decide alone. The result was local gains, with no effect on the patient's whole journey.

From the side of the person served, Brazilian law does see the journey. Law 13,460 of 2017 requires public services to publish the main steps of the service, the maximum time for providing it and the expected waiting time [@lei13460, art. 7]. Whoever writes that page needs somebody who answers for the whole time. In many places, writing it is the first occasion on which the gaps are added up.

The map helps because it gives an object to a conversation that had nowhere to happen. It does not solve the lack of an owner. If the sheet goes up on the wall without the name of one person who answers for the case from beginning to end, in six months the 24 hours will be back, with another explanation.

## What travels between the steps may be information
In a factory you can see the box standing still. In an office, what the next step is missing tends to be an answer, a number, a signature. That is why Toyota put "information" in the name.

Nauman bin Ali, Kai Petersen and Kurt Schneider noticed that adaptations of the map for software followed the artefacts, such as documents and code, and left out the information people exchange. In a large product at Ericsson, in Sweden, they joined the map to a method that draws this second flow [@ali2016]. For the card, the check produces two things: an entry in the file, which goes once a day, and the certainty that the request is good, which Vera has the minute she finishes. The entry waited 24 hours. The certainty could have gone by another road in one second.

When you draw, use two kinds of line: one for what the request carries and another for what releases the next step. Peter Hines and Nick Rich went further in 1997 and proposed seven mapping tools, to be chosen according to the kind of waste you are looking for [@hines1997]. The drawing in this lesson is a slimmed-down version of one of them, enough to find the waiting.

## Similar neighbours, different questions
| Drawing | Question it answers | What it does not show |
|---|---|---|
| Value stream map | Where does the request spend its time? | Rules and exceptions in detail |
| Process diagram | Which paths can the request follow? | How long it stays at each point |
| Customer journey | What does the person do and feel at each contact? | What happens out of their sight |
| Kanban board | Where are the requests **now**? | The story of a single request |
| Change tracking | Which task produced this alteration? | The time between one thing and another |

The board is the subject of [aula:kanban], and the limit on work in progress, of [aula:wip]. The sum that links quantity, pace and average time is in [aula:littleproc]. When one step holds up all the others, go to [aula:restricao]. The question here comes before all of those: what is the total time of **one** request made of?

# imagine
## What the letter shows and what it hides
**Where it is right.** The letter separates two things that the postwoman, the stamp and the lorry mix together: how much work it received and how long it took. And it shows that the time the lorry leaves, which nobody thinks of as part of the service, decides the outcome.

**Where it misleads.** There is a single road, with no way back. Real requests return because of a wrong address, split in two and meet again. Nor does the letter compete with others for space in this story. At a real post office, if they all reach the sorting table together, removing the wait for the lorry creates a queue at the table.

**What it hides.** The boxes and shelves are nobody's laziness. The lorry leaves once a day because filling it costs less per letter. The order to wait came from a decision about cost, taken far away by a person who never saw your letter. The map finds the place. To change it, you have to find whoever did that sum and do it again together.

# preveja
## Hardly anyone guesses 3%, and the real numbers surprise
People who work in a step know that step well. When they estimate the total time, they add up what they know and put in a margin. The gap stays out because it belongs to nobody's memory. Here are three surveys made by other people, in real offices.

| Where | Work | Total time of the case | Share |
|---|---|---|---|
| Answering memos at an institute of a federal university, Itabira, Brazil | 395 minutes | 56,555 minutes | 0.7% |
| Delivering a database at a technology company, four countries | close to 1 day | almost 32 days | 3% |
| Public purchase by tender at a university, Minas Gerais, Brazil | 558 working hours | 714 working hours | 78% |

The sources are, in order, Carina Ramos [@ramos2024, p. 67, 82-83], Bong Keun Jeong and Tom Yoon [@jeong2016], and Scheirla Santos [@santos2020, p. 65, 69-70]. In the second case the authors report that 97% of the time adds no value, and the work comes out by difference.

The third row seems to contradict the others. Is a public tender a process almost without waiting? The explanation is in the counting. The dissertation recorded as working time the legal periods for publication and appeal, which add up to 256 hours, and whole blocks per department, such as 40 hours for an accounting opinion. The other two estimated the minutes in which somebody was working. All three numbers are right under their own rule, and comparing them with one another means nothing.

The lesson about prediction is double. Expect a small share when the rule is "hands on the request". And, faced with a high share, ask first what was counted as work.

## "The average wait is half the interval" misleads too
The challenge on the first pass ended in a rule: with a file every 8 hours, you wait 4 on average. The rule is right for **equal** intervals. Now predict: the bank promises to send every 4 hours, from 8:00 to 20:00, on working days. What is the average wait for a request checked at any hour of the week?

The temptation is to answer 2 hours. The answer is 13.1. That is worse than one file a day, every day, which gives 12.

The reason has a name: the **waiting-time paradox**. Naoki Masuda and Mason Porter explain it with buses. If they come sometimes 4 minutes apart and sometimes 12, somebody who arrives at random falls more often into the long interval, because it takes up more of the clock. In the authors' example, the naive sum gives 3 minutes and 20 seconds; the true one, 4 minutes and 24 [@masuda2021]. At the bank, the long interval is the weekend: 60 hours, from Friday at 20:00 to Monday at 8:00. More than a third of the week lives in there.

The next part proves the formula. The prediction to keep is this: when you hear "every so many hours", ask about the **longest** interval and not the usual one.

## Speeding up the longest step rarely shows in the total time
The last mistaken prediction is Ciro's. The card's longest step is printing, at one hour. Doubling the speed takes half an hour off 60. Making printing **instant** takes off one. No machine, however expensive, takes off more than that.

The Itabira case shows the same with data. With a program to register incoming requests, the projection was a saving of 7 minutes of work out of 395. The total time of the case would fall by 10,087 minutes, about seven calendar days [@ramos2024, p. 81-83]. Anyone who judged the program by the work it saved would turn it down. The gain lay in nobody forgetting the paper any more.

# rodar
## Waiting for a send, with proof
The team at the bank discovered the rule of half by simulation. It is a special case of a formula that fits on three lines and works for any timetable.

::: teorema Mean wait until the next send
The sends in a period have intervals $T_1, T_2, \dots, T_k$. A request becomes ready at any moment of the period, all equally likely. The mean wait until the following send is

$$ E[W] = \frac{T_1^2 + T_2^2 + \dots + T_k^2}{2\,(T_1 + T_2 + \dots + T_k)} $$

With intervals all equal to $T$, that gives $T/2$. In any other case it gives **more** than half the average interval.
:::

::: demonstracao
Let $S$ be the sum of the intervals. The request falls inside interval $i$ with probability $T_i / S$, because that interval takes up that share of the clock. Inside it, every moment is equally likely, so the mean wait is $T_i / 2$. Putting the cases together,

$$ E[W] = \sum_i \frac{T_i}{S} \cdot \frac{T_i}{2} = \frac{\sum_i T_i^2}{2S}. $$

Let $\bar T = S/k$ be the average interval and $v$ the variance of the intervals. Since $\sum T_i^2 / k = \bar T^2 + v$, the formula becomes $E[W] = \dfrac{\bar T}{2}\left(1 + \dfrac{v}{\bar T^2}\right)$. The bracket is worth 1 when they are all equal and more than 1 when they are not.
:::

The part in brackets is the price of irregularity. Two services with the same number of sends a week can have very different waits. Run it with the bank's timetables and swap in your own.

```python rodar
def wait(gaps):
    week = sum(gaps)
    mean = sum(t * t for t in gaps) / (2 * week)
    return round(mean, 1), max(gaps)


timetables = {
    "once a day, every day": [24] * 7,
    "once per working day": [24] * 4 + [72],
    "every 4 h, without stopping": [4] * 42,
    "8, 12, 16 and 20 h, every day": [4, 4, 4, 12] * 7,
    "8, 12, 16 and 20 h, weekdays": [4] * 15 + [12] * 4 + [60],
}

for name, gaps in timetables.items():
    mean, worst = wait(gaps)
    print(f"{name:30} mean {mean:5} h | worst {worst} h")
```

Compare the first line with the last. The last has twenty sends a week, almost three times as many as the first, and it loses. "Every 4 hours" was a statement about the team's shift and not about the client's week. The decision on the first pass, one send every 4 hours, assumes that the send also runs at night and at the weekend. Write that into the change request, or the ten-hour gain will not appear.

```svg alt="A week with twenty sends bunched on weekdays and a 60-hour gap over the weekend. Below, bars of mean wait: 2.0 hours without stopping, 12.0 with one send a day, 13.1 with weekday sends only" legenda="On top, the service's week; the red block is the weekend. Below, the mean wait of a request that is ready at any hour. Twenty badly spread sends lose to seven well spread ones."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">“Every 4 hours”, on weekdays</text><rect x="248" y="66" width="120" height="52" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><path d="M32 118H368" stroke="#64748b" stroke-width="2"/><path d="M32.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M40.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M48.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M56.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M80.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M88.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M96.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M104.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M128.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M136.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M144.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M152.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M176.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M184.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M192.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M200.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M224.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M232.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M240.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M248.0 72V118" stroke="#6aaeff" stroke-width="3"/><path d="M368 72V118" stroke="#6aaeff" stroke-width="3"/><text x="308.0" y="99" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">60 h</text><text x="32" y="140" font-size="15" fill="#a9b7c6" text-anchor="start">Mon 8:00</text><text x="248.0" y="140" font-size="15" fill="#a9b7c6" text-anchor="middle">Fri 20:00</text><text x="368" y="140" font-size="15" fill="#a9b7c6" text-anchor="end">Mon 8:00</text><text x="140" y="60" font-size="15" fill="#6aaeff" text-anchor="middle">each line is one send</text><text x="200" y="172" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">mean wait for the next send</text><text x="178" y="211" font-size="15" fill="#e6edf3" text-anchor="end">without stopping</text><rect x="188" y="196" width="22" height="20" rx="4" fill="#34d399"/><text x="216.0" y="211" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">2.0 h</text><text x="178" y="241" font-size="15" fill="#e6edf3" text-anchor="end">1 a day, every day</text><rect x="188" y="226" width="132" height="20" rx="4" fill="#6aaeff"/><text x="326.0" y="241" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">12.0 h</text><text x="178" y="271" font-size="15" fill="#e6edf3" text-anchor="end">weekdays only</text><rect x="188" y="256" width="144" height="20" rx="4" fill="#fb8b8b"/><text x="338.1" y="271" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">13.1 h</text></svg>
```

::: limite When the formula does not hold
It assumes that requests become ready at any hour with the same chance. If checks end only in office hours, requests stop falling into the weekend, and the average improves. If they all end at 17:00, shortly before the 20:00 send, it improves even more. In that case do not use the formula: add up the waits of the real requests.
:::

## How many cases to follow, with an honest sum
The team agreed to follow 30 requests after the change. Why 30? The answer depends on what you want to find out.

**To find the paths.** If a detour affects a fraction $q$ of requests, the chance that it appears at least once in $n$ randomly drawn cases is $1 - (1-q)^n$. To see, with a 95% chance, a detour that affects one request in ten, you need 29 cases. For one that affects one in twenty, 30 cases give a 79% chance. A single case has a 10% chance of showing the one-in-ten detour.

**To state the typical time.** Put the 30 times in order. The true median lies between the 10th and the 21st value with about 96% confidence, without assuming any shape for the distribution. The sum uses only the idea that each case has an even chance of falling below the median. If the 10th value is 31 hours and the 21st is 44, you can say "between 31 and 44", and not "37.2".

**For the worst case.** Thirty is few. The slowest request out of 30 is an event and not a limit. To promise a time that almost all will meet, use more history, the subject of [aula:previsao].

The random draw matters more than the quantity. Thirty requests chosen by Vera are thirty requests that Vera remembers. Number the month's requests and draw lots, and then add on purpose one that came back and one that nobody could find.

## A three-hour outline, on your feet
The steps are this lesson's proposal. What supports them is cited in other parts.

1. **Choose a finished request (10 min).** One only, recent, with nothing special about it. Agree where the clock starts and where it stops, from the experience of the person who asked.
2. **Walk from the end to the beginning (60 min).** Start at delivery and ask at each point: "where did this come from, and when did it arrive?". Walking backwards avoids hearing the ideal procedure, because people show what they received.
3. **Write down three times per step.** Ready, start, end. If one of them does not exist, write "don't know". A "don't know" is worth more than a rounded guess.
4. **Draw to scale (20 min).** A strip of paper, one centimetre per hour. The gap has to be the size of the gap.
5. **Give each wait a cause (30 min).** Use the table of six causes, with the people on both sides.
6. **Ask about the information (15 min).** What did the next step need to know, and who already knew it?
7. **Mark what is compulsory (10 min).** Legal period, cooling, drying, right of reply. Bring the article or the reason.
8. **Choose one wait and one change (20 min).** With the expected size of the gain and the date for measuring.
9. **Read the map to the people you followed (15 min).** Correct it in front of them.

The Gilbreths were already in favour of showing the chart to many people before altering anything, so as to use what is known by people in posts considered minor. On the same pages of advice, however, they recommended that the drawing be done by an intelligent observer from outside, whose eye would be free of habit [@gilbreth1921, p. 5-6]. The two recommendations sit badly together to this day. The outline above keeps the first and asks you not to skip step 9.

## How to talk about a gap without looking for someone to blame
The walk tends to stick at one point: the two people at the ends defend themselves. These phrases are this lesson's suggestion, and the order matters.

- **Start with the paper and not the person.** "This request got here on Tuesday at ten. What did it need to move on?" The request is the subject of the sentence.
- **Ask for the rule before the reason.** "Is there an agreed time for sending?" Almost every long wait obeys a rule that nobody wrote down.
- **Ask for the rule's history.** "When did this begin, and what did it solve?" The daily file may date from when there were ten requests a week. People often reach the conclusion on their own.
- **Repeat what you heard, with the number.** "So if the request is ready right after the send, it waits a day. Is that it?"
- **Ask what they would lose.** "If the file went every four hours, what would get worse for you?" The answer is the price of the change, and they are the one who knows it.

Two questions usually close the door: "why does it take so long?" and "who was holding this?". The first asks for a defence. The second asks for a name. If the conversation heats up, go back to the paper and the time.

## The longest wait was on the desk of the person who asked for the map
Ivanildo measured the sheet with the ruler twice. One centimetre per hour: 120 centimetres of paper. Seventy-one of them, with no work at all, lay between the analysis and a signature. The signature belonged to Belmira, the finance director. It was she who had commissioned the map.

The company is a fictional distributor of electrical supplies. The request followed is the registration of a new customer with credit.

| Stretch | Wait before | Work |
|---|---|---|
| Check the documents | 9 h | 20 min |
| Analyse the credit | 22 h | 2 h |
| Sign | 71 h | 10 min |
| Release in the system | 14 h 20 min | 1 h 10 min |

Altogether, 3 hours and 40 minutes of work in 120 hours. Belmira's desk accounts for 59% of the time. She signs on Tuesdays and Fridays.

### Why she signs
Two years ago, a fake customer made off with 180 thousand reais of cable. The analyst of the time was dismissed, and Belmira explained the loss to the board alone. Since then, everything goes through her. Signing on Tuesdays and Fridays was the way to fit it into her diary. None of these decisions is foolish. Together, they make an electrician opening a first shop wait five days, and Jussara, in sales, lose some of them to the competitor.

Ivanildo fears something concrete: the very sheet she requested to "find the team's bottleneck" points at her. Jussara wants the map on the wall now, with the name.

### Before it goes on the wall
He thought of writing "approval step" and letting everyone draw their own conclusions. That would be a kindness that hides: the widest box on the sheet, of all boxes, would have no owner. He thought of showing it only at the meeting. A director caught by surprise in front of the team defends herself, and the conversation changes subject.

The rule he adopted applies to everyone, and so is no favour: **whoever stands on either side of a gap sees the sheet first, corrects the facts and cannot order the gap erased**. He went to checking, to analysis and to her, with the same words. In Belmira's office, the conversation went like this.

- "The request got here on Tuesday, at 3 pm, after your batch. It left on Friday, at 2 pm. Is that right?"
- "It is. Are you going to say that I am the problem?"
- "I am going to say that it waited 71 hours for a rule that has existed since the fraud. What does the rule stop today?"

She did not know. He had counted: of the month's 40 registrations, the signature changed 2, both above 50 thousand. Below that amount there were 31, and none was altered.

Belmira took the sheet to the meeting herself. The new rule: up to 50 thousand, the analysis team signs, with a second reading of one in every ten, drawn at random. Above that, she does, on the same day.

**The price.** Her safety shrank, and one month with 31 clean cases does not guarantee the next. The chance of a small swindle getting through went up, and the people who now sign saw a colleague dismissed over exactly that. The analyst asked, rightly, for a sentence in writing: if the procedure is followed, the loss is the company's. Without it, delegating would only have moved the fear to another desk.

### Why it is hard to let go of the pen
Jeffrey Pfeffer, Robert Cialdini and colleagues put 282 MBA students in the role of someone supervising the design of a wristwatch advertisement. The more control a person believed they had exercised, the better they judged the advertisement [@buell1997]. The article says that the work being judged was identical, and separates two effects: trusting more in what was supervised, and liking more what one had a hand in. A team arrangement reduced both [@pfeffer1998]. We read the article's abstract and the university's news story.

The experiment uses students and an advertisement. It does not say that Belmira's signature was useless. Two cases in 40 were changed, and the existence of the signature may have kept away others that never arrived. What it does justify is distrusting the feeling of the person who signs, and counting.

**One step up.** A principal asks for the map of any flow to include the desks of those who decide, because that is the very measurement that tends to be missing. A director notices what the dismissal of two years ago taught: nobody below her wanted to sign alone again. The 71 hours began there, and it was she who drew them.

::: exercicio The wait is your manager's
You followed a purchase that took 90 hours. Of these, 48 were a wait for the approval of your director, who approves everything on Sundays. Write how you would open the conversation with her, in up to five sentences, and one rule that would apply to every step on the map.
:::
::: solucao
One version: "Before I show the map to the group, I am taking the sheet to each person who appears on it. The request was ready for you on Friday, at 9 am, and left on Sunday, at 9 am: 48 of the 90 hours. Is that right? What does this approval protect us from, and at what amount does it stop protecting? I want to take the data, and if you wish, the proposal goes out in your name."

Rule: "every gap has a cause and an owner in writing; whoever appears checks the facts first; nobody removes a gap".

**Marking, from 0 to 5.** Talks about the request and the hours, with the sum of 48 in 90 (1). Asks what the approval protects (1). Shows it first, without asking permission to show it (1). The rule applies to everybody, including the director (1). Neither accuses her nor disguises whose desk it is (1).
:::

## A completed field sheet
| Step | Ready | Start | End | Wait | Cause | What would release it sooner |
|---|---|---|---|---|---|---|
| Check | 0 | 20 | 20.5 | 20 h | Absence: request at 22:00, team starts at 18:00 | Automatic check for clients with no alert |
| Print | 20.5 | 44.5 | 45.5 | 24 h | Batch: daily file, at 18:30 | Send after each result |
| Dispatch | 45.5 | 59.5 | 60 | 14 h | Absence: dispatch closed at night | A shift that starts earlier, or collection at the branch |

The times are those of the fictional case, with causes invented for the example. Hour zero is 22:00. Notice that the three waits have different owners, and that two equal causes call for different remedies. A single target, "cut the time by 30%", handed to the three departments, would make each of them hurry through its own two hours.

## From today's map to a map of tomorrow that holds up
The drawing of the future tends to come out in ten minutes, with every wait erased. That drawing is of no use. A useful future changes little, says who decides and brings the sum with it. Here are three proposals for the card, with the numbers of the case.

| Proposal | What changes in the case followed | What may go wrong | Who has to agree |
|---|---|---|---|
| A. File every 4 hours, day and night | 24 hours become 4: taken separately, from 60 to 40 | A failure at 3:00 with nobody watching | Vera, Ciro and whoever runs the systems |
| B. Automatic check when there is no alert | 20 hours become minutes in cases with no alert | Fraud that gets through; suspicious cases still wait | The risk department |
| C. Dispatch opens earlier | Nothing, alone: the card was ready at 19:30 | A worse shift for Dalva, with no gain for anybody | Dalva, before anyone else |

Row C deserves attention. In the case followed, the card was ready in the evening. Opening at 7:30 instead of 9:30 would take off two hours if the post also collected earlier, and the post collects at 10:00. **A wait may be tied to the wait after it.** Shortening the first only changes the place where the request stands still.

Proposal A holds a surprise. Taking 20 from 60, the time would be 40. Do it again with the clock in hand. The check ends at 18:30 and misses that minute's send. The next goes at 22:30, the card is printed by 23:30, dispatch opens at 9:30, and it leaves at 10:00: hour 36, and not 40. Dispatch opens only in the morning, so the total time moves in **steps**. A gain of twenty hours became a whole day. In another case, a gain of three hours may turn into zero, if the card goes on missing the same collection.

The next part proves a ceiling for the gain from each change, assuming that the rest stays still. Here the rest did not: the following wait shrank from 14 to 10 hours. That is why the future is worked out by redoing the full timeline, with the new times, for the case followed and for three more, drawn at random. The table above shows the gain taken separately. The timeline is the forecast.

Choose one change. Write down the expected time, the date of measurement and what would make the bank turn back. The test itself, small and dated, is the subject of [aula:pdca].

## The longest wait is not always the first to tackle
The first pass told you to start with the longest wait. It is a good starting rule, and four questions may change the order.

- **How many requests go through there?** A 40-hour wait that affects one request in ten weighs 4 hours per request. A 6-hour wait that affects them all weighs 6.
- **What does that hour cost, and to whom?** Waiting for a card annoys. Waiting for medicine harms. The cost of delay, with the priority sum, is in [aula:wsjf].
- **Who can decide the change?** A smaller wait, under the control of somebody in the room, may go next week and earn credit for the bigger one.
- **What does it hold back after it?** When the next wait moves in steps, as dispatch does, a small gain in the right place is worth a day.

Multiply the first two, in hours per request, and write the other two beside them. If the order by the sum and the order by what is within reach are different, show both to whoever decides. Hiding one of them is choosing alone.

::: experimento Measure a request of your own this week
Choose something you asked for and have already received: an access, a refund, a test. Rebuild the times from emails and messages. Work out the work and the waiting, and write the cause of each gap. Then show it to a person who works in the middle of the path and ask what you got wrong. Their correction is the most valuable part of the measurement.
:::

# linhas
## The ceiling on what each change can gain
A one-sheet map allows a sum that prevents useless purchases. It tells you the **most** each change can yield, before any supplier's promise.

::: teorema Nobody gains more than the size of the piece
In a case where the steps follow in a row, making step $i$ faster, without touching the rest, reduces the total time by at most $p_i$. Removing a wait, without touching the rest, reduces it by at most $w_i$.
:::

::: demonstracao
The total time is $L = \sum w_i + \sum p_i$, with every term greater than or equal to zero. If only $p_i$ changes, to $p_i' \ge 0$, the difference is $L - L' = p_i - p_i' \le p_i$. The same sum holds for $w_i$.
:::

For the card, the ceilings are 0.5, 1 and 0.5 hours for the work, and 20, 24 and 14 for the waits. A proposal that promises to cut ten hours by speeding up printing is wrong before it is tested.

The phrase "without touching the rest" carries all the weight. In the world, a change touches the rest, for better and for worse. The next section shows one case for the better.

## Sending more often gains twice
The first pass counted the gain of sending every 4 hours through the wait for the file: from 12 to 2, on average. There is a second gain, which it only hinted at with a warning about a queue at the printer. When the file arrives once a day, the cards arrive **together**, and form a queue at Ciro's door. The last one in the pile waits for all the others.

Suppose 16 cards a day, spread over the 24 hours, one printer and one hour per card. The program follows 6,400 invented requests and measures the two waits separately.

```python rodar
import random


def simulate(gap, days=400, per_day=16, printing=1.0):
    random.seed(17)
    ends = [random.uniform(0, 24 * days) for _ in range(days * per_day)]
    free = file_wait = queue = 0.0
    for t in sorted(ends):
        arrival = (int(t // gap) + 1) * gap
        start = max(arrival, free)
        free = start + printing
        file_wait += arrival - t
        queue += start - arrival
    n = len(ends)
    return file_wait / n, queue / n


print("sent every | waits for the file | waits for the printer")
for h in (24, 8, 4, 1):
    a, q = simulate(h)
    print(f"{h:8} h | {a:16.1f} h | {q:.1f} h")
```

With the daily file, each card waits 12 hours for the send and another 8.1 at the printer: 20.1. With a send every 4 hours, 2.0 and 1.8: 3.8. The total gain is 16.3 hours, and not 10. The extra 6.3 hours came free, because the smaller batch dissolves the queue that follows.

Now look at the last line. Going from 4 hours to 1 gains another 1.5 hours on the file and 0.8 in the queue. The gain continues and shrinks, while the cost of watching 24 sends a day grows. That is the trade-off the decision on the first pass weighed up.

::: limite Where the good news comes from
The printer in the model is busy 16 hours in 24. If it were busy 23 in 24, the queue would dominate any sending pattern, and the conversation would turn to capacity. Lecture notes from Eindhoven University of Technology give the approximation used in factories: waiting in a queue is the product of three factors, one for variability, one for utilisation and one for the time of each task. The utilisation factor grows without limit as it approaches 100% [@tue2018, p. 70-71]. Before you promise, ask how hard the next step is already working.
:::

## Chained routines add up waits nobody asked for
The same mechanism appears in data systems, where the "departments" are programs with a set time. A late dashboard seldom has a slow program. It has several punctual programs that did not agree their timetable.

::: exemplo A dashboard that updates every hour and arrives three hours old
The numbers are invented. Three routines run once an hour. The first starts at minute 0 and takes 20. The second starts at minute 10 and takes 15. The third starts at minute 20 and takes 10.

The first delivers at 9:20. The second has already run at 9:10 and picks up the result only at 10:10: 50 minutes of waiting. It ends at 10:25. The third has already run at 10:20 and picks it up only at 11:20: another 55 minutes. The dashboard comes out at 11:30.

From the start of the first, at 9:00, to the dashboard, there are 150 minutes: 45 of work and 105 of waiting. Add the time the data waited for the first routine, from 0 to 60 minutes, 30 on average. On average, the age of the data on the dashboard, when it is ready, is three hours.
:::

Change only the times. If the second starts at minute 25 and the third at 45, the dashboard comes out at 9:55. The same programs, on the same machine, deliver 55 minutes after the start, and not 150. If each routine starts when the one before says that it has finished, it is 45, and the margin no longer depends on somebody remembering to adjust the timetable when one of them grows.

The mistake has a cause familiar from this lesson: each owner sees their own routine in green. "It ran on time" is Vera's half hour. The map's question is another: how old is the data when somebody uses it? The drawing with three marks, ready, start and end, works without any alteration on a chain of programs.

## Sometimes the wait only needs a reminder
In software teams, a finished piece tends to stop at review. Chandra Maddila and colleagues, at Microsoft and Delft University of Technology, studied this gap with a design that is rare in the field: a randomised trial. A program predicted how long each review should take. When one ran past the prediction, it found out who was holding the next action and sent **one** reminder, to that person. Some of the overdue reviews, chosen at random, received nothing [@maddila2023, p. 3, 22].

Across 147 repositories, the average duration fell from 197 to 77 hours, about 60% [@maddila2023, p. 26]. Not one line of code was written faster. The wait was not about batches or capacity. It was about attention.

Two details teach more than the number. In a sample of 200 stalled reviews, the next action belonged to the person who **wrote** the code in 130, and to the reviewer in 70 [@maddila2023, p. 14]. The hunch that "review is slow" pointed at the wrong person most of the time. And the version of the reminder that did not know who was blocking was received with irritation: 53% of the replies were negative. The one that knew received 78% positive replies among the people who answered [@maddila2023, p. 24].

The authors record the price frankly. The reminder does not reduce the total effort. It makes a person bring one review forward and put something else off, which did not enter the count [@maddila2023, p. 26]. It is a case where taking waiting out of one flow puts it into another. It was worth it there, according to those who replied. In a team already at its limit, the same reminder is one more demand.

## Averages add up; promises do not
The map invites another mistake when it is time to promise. The average total time is the sum of the averages of the parts, and that always holds. The time that nine requests in ten will meet is **not** the sum of the "nine in ten" of the parts.

::: exemplo Three waits of up to a day
Each wait can last from 0 to 24 hours, with all values equally likely, and none depends on another. In each one, nine requests in ten wait up to 21.6 hours. The sum gives 64.8.

The true total is smaller. The chance that the sum of three waits exceeds $24y$ hours, for $y$ between 2 and 3, is $(3 - y)^3/6$. Setting it equal to 0.1 gives $3 - y = \sqrt[3]{0.6} \approx 0.843$, and $y \approx 2.157$. Nine requests in ten wait up to $24 \times 2.157 \approx 51.8$ hours.
:::

Adding up each department's bad cases produces a promise 13 hours longer than necessary, because it is rare for everything to go wrong on the same request. The opposite mistake appears when the waits move together. If a public holiday hits all three departments, the bad total is almost the sum of the bad ones. The way out is the usual one: measure the time of the whole case, with a single clock, and promise from that.

## Doing it alongside instead of afterwards
There is a change that speeds up no step and removes no wait, and still shortens the total time: altering the **order**. If two steps do not depend on each other, they can run at the same time. The time for that stretch stops being the sum and becomes the longer of the two.

The clearest documented example we found comes from a hospital in Saint Louis, in the United States. A certain type of stroke needs a medicine in the vein as soon as possible, and the clock runs from the door to the needle. In 2011 a team with people from emergency, neurology, nursing, radiology and pharmacy spent two days making the map. It found three things: the patient went to the room, then to the scan and back to the room; tasks were done in series, with available people standing by; and a blood test waited for the laboratory [@ford2012].

The change followed the map. The ambulance began to go straight to the scan. History, neurological exam and preparation of the medicine began to run in parallel, each with its own person responsible. The blood test began to be done beside the patient. The median fell from 60 to 39 minutes, and the share treated within an hour rose from 52% to 78% [@ford2012].

```svg alt="On top, three tasks in a row, with total time equal to the sum. Below, the same three start together, and the time is that of the longest" legenda="An illustrative drawing, without the study's times. The tasks are almost the same size in both cases. What changes is the order, and the price is having the right people there at the same moment."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">One after another</text><rect x="20" y="44" width="110" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="75.0" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">history</text><rect x="138" y="44" width="110" height="40" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="193.0" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">exam</text><rect x="256" y="44" width="110" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="311.0" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">medicine</text><path d="M20 98H366" stroke="#fb8b8b" stroke-width="3"/><path d="M20 92v12M366 92v12" stroke="#fb8b8b" stroke-width="3"/><text x="193" y="120" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">the time is the sum</text><text x="20" y="156" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">At the same time</text><rect x="20" y="168" width="110" height="38" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="75.0" y="192" font-size="15" fill="#e6edf3" text-anchor="middle">history</text><rect x="20" y="214" width="150" height="38" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="95.0" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">exam</text><rect x="20" y="260" width="120" height="38" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="80.0" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">medicine</text><path d="M20 312H170" stroke="#34d399" stroke-width="3"/><path d="M20 306v12M170 306v12" stroke="#34d399" stroke-width="3"/><text x="182" y="317" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">the time is the longest</text><path d="M170 168V306" stroke="#64748b" stroke-width="2" stroke-dasharray="4 4"/><text x="184" y="222" font-size="15" fill="#a9b7c6" text-anchor="start">more people</text><text x="184" y="242" font-size="15" fill="#a9b7c6" text-anchor="start">in the same minute</text></svg>
```

The footnote to the article's figure is worth as much as the result. The team discussed whether telephoning the chief resident was wasted time. They decided to keep it, because the call ensured supervision by somebody experienced [@ford2012]. It is the question from [aula:valor], answered with the stopwatch running.

Working in parallel has a price. You need more people in the same minute, and part of the work is lost when one of the steps shows that the others were not needed. It is worth it when the minute is expensive. For a replacement card, preparing the envelope while the details are being checked would save minutes and throw envelopes away.

## A request that comes back counts again
The map on the first pass is a straight line. At the Minas Gerais university in the tender example, 57% of files arrived with a document missing or wrong and went back for correction [@santos2020, p. 65]. A map drawn from one well-behaved case would show the path of the minority.

The sum for the return is short. If each pass through the check has a chance $q$ of sending the request back, and the attempts are independent, the average number of passes is

$$ 1 + q + q^2 + \dots = \frac{1}{1 - q} $$

With $q = 0.57$ at every attempt, that is 2.3 passes. The assumption is strong: somebody who corrects once tends to get it right the second time, and the dissertation does not say how many rounds each file made. If returns happened only on the first pass, the average would be 1.57. In both scenarios the wait for the check is paid more than once, and the gain from mending the form at the source is larger than a single-case map suggests.

Draw the return. A line going back, with the percentage written beside it, changes the discussion. Preventing the mistake at the source is the subject of [aula:poka].

## The percentage that rises when the service gets worse
With the figure of 3% in hand, somebody will propose the target: reach 10%. Refuse, and show why.

::: teorema Working more slowly improves efficiency
Let $r = P/(P + W)$ be the share of the total time in which somebody is working, with fixed waiting $W > 0$. Then $r$ rises whenever the work $P$ rises.
:::

::: demonstracao
The derivative of $r$ with respect to $P$ is $\dfrac{(P + W) - P}{(P + W)^2} = \dfrac{W}{(P + W)^2}$, which is positive when $W > 0$.
:::

For the card, $P = 2$ and $W = 58$ give 3.3%. If the three departments triple the time of each step, $P = 6$ and the share rises to 9.4%. The client's total time went from 60 to 64 hours. The target was nearly met, and everyone was worse off.

The opposite happens too. In Itabira, the projected share went from 0.70% to 0.83%. It looks like a timid advance, and the total time fell by 18% [@ramos2024, p. 82-83]. Use the share once, to open the room's eyes. After that follow hours, on the scale of the person waiting.

```svg alt="Two bars. The upper one has 2 hours of work and 58 of waiting; the lower one, 6 of work and the same 58. The fraction rises from 3.3% to 9.4% and the total time worsens from 60 to 64 hours" legenda="Green is work; dashed is waiting. The lower bar has the better percentage and the worse total time. A percentage target would reward whoever worked more slowly."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The percentage rose and the client lost</text><text x="24" y="56" font-size="15" fill="#e6edf3" text-anchor="start">today: 2 h of work</text><rect x="24" y="62" width="10" height="32" fill="#34d399"/><rect x="34" y="62" width="302" height="32" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="185.20000000000002" y="83" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">58 h of waiting</text><text x="24" y="150" font-size="15" fill="#e6edf3" text-anchor="start">slower: 6 h of work</text><rect x="24" y="156" width="31" height="32" fill="#34d399"/><rect x="55" y="156" width="302" height="32" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="206.0" y="177" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">the same 58 h</text><text x="24" y="118" font-size="15" fill="#a9b7c6" text-anchor="start">3.3% work, 60 h in all</text><text x="24" y="212" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">9.4% work, 64 h in all</text><text x="200" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">Follow the hours, not the fraction.</text></svg>
```

## Clocks lie sincerely
When the map comes out of system records, and not from the walk, impossible hours appear. The causes are nearly always the same.

| Symptom in the record | What may have happened | How to check |
|---|---|---|
| The next step starts before the previous one ends | Two systems with different clocks or time zones; real parallel work | Compare an event that both record |
| Dozens of tasks end at 17:58 | People record everything at the end of the day | Ask; then measure one day live |
| Work of zero minutes | The system saves only the end | Treat it as "no start" and not as zero |
| A start with no end | An abandoned request, or one closed outside | Count separately; do not delete |
| A huge wait in one department only | That department is the only one that records arrival | Check the department before it |

Lashkevich and colleagues tested their own method for finding causes on 32 simulated records, where they knew the answer. It found every cause that had been put there and accused another 17 that did not exist, a precision of 83%. Some of the errors came from concluding that a person was absent when they merely had few records [@lashkevich2022, p. 11-12]. If that happens with data made to measure, treat the cause named by a program as a hypothesis, and go and ask.

# quebre
## What is known about whether the map works
The first pass cited the review by Marina Nowak, Holger Pfaff and Ute Karbach and its limit: no study with a control group. Read beyond the abstract, it says more. Out of 903 records, 22 studies in care services remained, and only 11 tested their results with statistics. Of the eight that measured time without value, such as waiting, seven found a reduction. Of the nine that measured length of stay, seven [@nowak2017].

On the other side of the sheet, the gaps. Time in direct contact with the person served was measured in two studies, with results that do not agree. Staff satisfaction, in one. The average methodological quality was 5.59 on a scale that goes up to 16. And no study reported a negative effect, which the authors treat with suspicion, because failure is rarely published [@nowak2017].

A later review, by Juan Marin-Garcia and colleagues at the Polytechnic University of Valencia, covered the years 2015 to 2019. It found maps very different from one another and indicators with no standard, almost all about operations [@marin2021]. Without a standard, one study neither confirms nor contradicts another.

The honest reading is this: the map helps to find and reduce waiting in many places, and we do not know under what conditions it fails, how long the gain lasts or whether people end up better. That is enough to try it on one process. It is not enough to promise a board a result.

## Before-and-after also measures the time that went by
Go back to the stroke hospital. The fall from 60 to 39 minutes is large, and the study compares patients from 2009 to February 2011 with those of the following year. What else changed in those years?

A great deal. In 2010 a national campaign with the same aim began. Gregg Fonarow and colleagues followed 71,169 patients in 1,030 hospitals. The share treated within 60 minutes went from 29.6%, at the end of 2009, to 53.3%, in the third quarter of 2013. The improvement, which had been 1.36 points a year, became 6.20 [@fonarow2014].

A rough sum is possible. Between the middle of the first period and the middle of the second, about 19 months went by. At the national pace, that would give close to 10 points. The hospital gained 26. The comparison is this lesson's, assumes the national trend would have applied there and ignores the fact that the hospital started from a better level. Even so, it changes the sentence. Out goes "the map yielded 26 points" and in comes "the hospital gained 26 points, of which 10 or so might have come anyway".

The article itself lists other limitations: a single hospital, a small sample for detecting differences in patients' health, and groups that were not equal at the start. Outcomes at 90 days did not change detectably [@ford2012]. The time improved. The final benefit is likely, from what is known about the medicine, and was not demonstrated there.

::: experimento Give your "before" a trend
Before announcing a gain, take the times from the twelve months before the change. Draw the line and extend it. Compare the result with the extension and not with last year's average. If there is a unit that changed nothing, put its line alongside. The two comparisons cost an afternoon and disarm half the objections.
:::

## A map of the future is not a result
Bong Keun Jeong and Tom Yoon tell of a case close to daily life in technology. At a company with teams in the United States, Mexico, Singapore and Malaysia, delivering a database took almost 32 days. After interviewing 22 people, the authors estimated that 97% of the time added no value. The largest part, 20 days, lay in the approval of the request by several managers. A minimum of 5 days before execution came from one of the company's own rules, and another 3 from the backup team's internal queue [@jeong2016].

It is an excellent portrait. The waits have an owner, a cause and a size. Notice that two of the three are **rules** and not slowness.

Now read the verbs. The time "can be reduced"; "we expect" planning to fall from 20 days to 2. The article describes the future state that was drawn, and not a measurement after the change. The authors themselves point out that it is a single case. And the abstract carries a number that does not add up: it speaks of going from 20 to 3 days, a reduction of 92%. From 20 to 3, the reduction is 85%. The 92% appears when you compare the full time, 32 days, with the sum of the three projected stretches, about 2.4.

We redid the sum because it is the one that reaches presentations. A percentage without the before, the after and the word "projected" turns into a promise. When you quote a case, your own or another's, write all three.

There is a way to test the future before promising it. Aline Pereira studied the processing of invoices at a federal university, where papers moved in batches. She built a simulation, checked that it reproduced the observed times and only then replaced, in the model, the batch with item-by-item sending, together with other changes. The average simulated time fell from 75 to 50 hours of work [@pereira2021, p. 73-77]. It is still a forecast, with one advantage: the model had already got the present right. Ali and colleagues, at Ericsson, report that simulating was useful above all for the conversation, because it challenged certainties about the effect of improvements, and that the numbers alone persuaded nobody [@ali2015].

## The same tender with 22%, 28% or 58% waiting
Go back to Scheirla Santos's dissertation on purchasing at a university in Minas Gerais. It is careful work, with 46 steps and the time of each. The table gives 558 hours and 10 minutes of cycle, 155 hours and 30 of waiting and 713 hours and 40 in total, about 95 working days. The last line says that waiting is close to 28% [@santos2020, p. 69-70].

Do the division again. The 28% is waiting over the **cycle**. Over the total, which is what the phrase suggests, it is 22%. The difference does not change the author's conclusion, and it teaches you to check the denominator of any percentage that turns up in a presentation, including your own.

Now change one definition. Among the steps counted as cycle are three legal periods: other bodies' expressions of interest, at 64 hours; publication of the call, at 64; and the appeal period, at 128. They add up to 256 hours [@santos2020, p. 65, 69-70]. Nobody works on the file during those periods, and nobody can shorten them at will. If they are waiting, the share rises to 58%. If they get a line of their own, "compulsory waiting", the drawing becomes honest: 36% protects suppliers, 22% is waiting to investigate and 42% was with some department.

All three percentages describe the same tender. The one you publish will tell people where to look. With 22%, the conversation is about the departments. With 58%, it becomes an attack on the law. With three lines, somebody notices that the best gain may lie in another number on the same page: 57% of files went back because of an error in the papers at the entrance.

## When the law chooses hour zero
Where the clock starts may be a decision by Congress. Brazil's Law 12,732 of 2012 gives people with cancer the right to begin treatment in the public health system within 60 days, counted from the day the diagnosis is recorded in a pathology report [@lei12732, art. 2]. The choice is defensible: it is a document, with a date, that can be audited.

It leaves out everything that came before. The person felt a lump, waited for the appointment, waited for the referral, waited for the biopsy, waited for the report. For her, hour zero was the lump. A service can meet the 60 days and the patient have waited eight months. The indicator does not lie. It measures the stretch the law chose.

Luciene Melo, in a professional doctorate thesis at the Federal University of Pernambuco, analysed this interval in hospital cancer records from the whole country, from 2000 to 2019. Among the 1,428 cases with the information, the mean was 38.1 days and the **median**, 7.5. In 43.2% of them the interval was zero [@melo2025, p. 44]. Anyone who reads only the mean imagines a patient who waits a little over a month. Hardly anyone is that patient: many began on the same day, perhaps because surgery gave the diagnosis, and others waited a long time.

The thesis found no significant change in the mean after the law [@melo2025, p. 62]. A record that begins at the report would have no way of saying whether the wait **before** the report grew or shrank. When you read any time, ask two questions: what is the first thing it leaves out, and who chose that?

## Eighty per cent of the case in the registry, and the dispute over the name of that time
The best-known Brazilian study of waiting between steps does not use the expression "value stream". Over two years, a team from the Getulio Vargas Foundation and the Brazilian Centre for Judicial Studies and Research followed, for the Ministry of Justice, four court registries in São Paulo, with 92 staff. The law allowed you to work out 209 days for an ordinary case. The average found was 872 [@getulio2008].

The conclusion that travelled the country: case files spend 80% of the time in the registry. The study's coordinator spoke of "dead time", with files that could spend more than a month on a desk or in a pigeonhole. And the registry hardly appeared in the debate on judicial reform [@getulio2008]. The gap was in everybody's sight and outside every speech, which spoke of appeals, laws and judges.

Now the part that is less often quoted. Wagner Brito, in a doctoral thesis on the registries of Rio de Janeiro, transcribes the original report. It speaks of 80% to 95%, and warns that this time cannot always be confused with dead time, because it includes periods that are necessary [@brito2013, p. 31]. The report separated place from waiting. The headline joined the two.

It is the same mistake somebody makes on seeing the card in Ciro's room and saying that Ciro held it for 14 hours. **Where** the request is does not say **why** it is standing still, nor whether it ought to move.

The thesis adds what no record shows. Brito observed the work from the inside and followed one case: the petition that cleared the way to judgment took six months to be added to the file. When he asked why, he heard that the lawyer had to make a scene at the counter, and that the team, already small, had been moved to a joint effort at another court, where the situation was worse [@brito2013, p. 31-32]. He also heard that certain documents arrived with a backdated signature, so that another body would seem up to date [@brito2013, p. 33].

Three lessons for your map. A change of priority has a name and a face: those who shout get through, and those with nobody to shout for them wait. The person who leaves to put out one fire leaves another behind. And a date in a system is a statement made by somebody with interests, and not a fact of nature.

::: limite What these studies do not authorise
Four registries in one state, almost twenty years ago, with cases on paper. The thesis is an ethnography, strong at explaining mechanisms and with no claim to measure frequencies. Digital systems have changed a great deal since then. Use the mechanisms, and not the 80%, as a portrait of the courts today.
:::

## The average hides who waits longest
The law orders priority for older people in court cases. Brito asked a member of staff how that worked. She answered that it could not be done, because there were so many older people that everything else would have to stop; priority went to health cases or to those the judge asked for [@brito2013, p. 93-94]. The rule existed, and the real flow had another.

A map of one ordinary case would not see that, nor would the month's average. Waiting tends to fall more on those with fewer means of chasing: those without an insistent lawyer, those who do not know they can call, those who do not speak the language of the form. When the receptionist jumps the queue to help somebody in distress, she makes a human gesture and sends the bill to somebody she cannot see.

Three precautions fit any map. Draw cases at random within each group that matters, such as age, channel and region, rather than from the whole pile. Show the distribution, with the middle case and one of the slowest side by side. And write the priority rule on the wall: a visible rule can be discussed; an invisible one can only be discovered by those who lost.

## Showing the wait may please without shortening it
One cheap way to improve the experience is to show progress: "your card is being printed". Ryan Buell and Michael Norton tested the idea in five experiments with simulated travel and dating websites. When the site showed the effort it was making, people could prefer the version with a wait to the instant version, with identical results. They call the effect the labour illusion [@buell2011].

For the person waiting, knowing is part of the value. They organise themselves better and call less often. The same result has an uncomfortable side: a well designed screen can leave everybody satisfied with 58 hours of useless waiting. Use transparency while you mend things, and record the two measures separately, the time and the rating. If the second rises and the first does not move, you have improved the waiting room.

## Waiting earns no wages, and that changes the conversation about jobs
When somebody turns up with a stopwatch, people who work think of dismissal. The fear has a history. The very origin of the process chart lies in a movement that studied every gesture to find the one best way of doing the work, an expression the Gilbreths put in their title [@gilbreth1921, p. 3].

The map in this lesson allows an answer that is not kindness. It is arithmetic. For the card, the 58 hours of waiting pay nobody's wages: nobody had it in hand. The two hours of work do. Attacking the waiting shortens the time without taking a task from Vera, Ciro or Dalva. Attacking the two hours touches their jobs and does not show in the total time. The plan that helps the client most is also the one that threatens the team least.

The answer has a limit, and it is better to say so before somebody finds out. Shorter times may bring more requests, or show that one step has people to spare. Changing the time of the send may call for a night on duty, and a night on duty is somebody's life. Say what the management guarantees, in writing, before the first note is taken. If it can guarantee nothing, the team has the right to know that when it opens the door to you.

## The map of requests can become a map of people
The times that reveal waiting also reveal who started at 9:12 and stopped at 9:40. An ordinary event record carries the request, the activity, the time and who did it.

Gamal Elkoumy and colleagues examined the risks to privacy in this kind of analysis. Replacing the name with a code protects little. Anyone who knows that only one person was working at the registration desk that morning discovers who "ResA" is [@elkoumy2021, p. 6-8]. The warning holds for clients and for staff.

There is also an effect that comes before any leak. If the map is used even once to take somebody to task, the next times will arrive tidied up. You are back to the backdated signatures in the thesis. This lesson's rule has three parts: the map puts cases together and hides people; nobody is assessed by it; and this is said before the first time is collected. What can be measured about a team without watching over it is in [aula:metricaspessoas], and the legal basis for handling the data, in [aula:lgpd].

## When the map is the wrong tool
| Situation | Why the map misleads | What to use |
|---|---|---|
| Each request follows a path of its own | There is no typical flow to draw | A board with the age of requests |
| The problem is defects | Waiting is a consequence; the map treats it as a cause | An investigation of the cause, [aula:a3] |
| The work is discovering something new | Going back is part of learning and not of waste | Short test cycles |
| One step is always full | The wait before it is a symptom of capacity | [aula:restricao] |
| The board has already decided | The map becomes decoration | Say so and spare the team |

The Project Production Institute article also criticises the idea that cutting time without value makes the system more efficient by itself. Spare capacity looks useless on the map and is what keeps the queue short when demand varies [@ppi2018]. Thürer, Tomašević and Stevenson call such slack buffer waste: reduce it without reducing the variation, and another appears [@thurer2016, p. 24]. Whoever rubs out all the yellow on the drawing may discover, in the first busy week, what it was for.

::: debate Draw with people or extract from systems?
**By hand, walking.** It finds what no system records: the paper in the drawer, the phone call, the fear. It brings into one room people who have never talked. It ages within weeks and depends on the case chosen.

**From the records.** It sees thousands of requests, including the odd ones, and measures again without effort. A 2026 review of combining the two in industry found 21 studies among 2,682 records, mostly concepts and single cases, still without a mature tool [@teriete2026]. It inherits every defect of the clocks.

**When each is right.** Start by walking, to learn what exists. Use the records to learn how much and how often. Walk again when the two disagree: the disagreement is the place where real work and recorded work part company.
:::

# agora
## Exercises, from recognition to decision

::: exercicio 1. Build the timeline
A refund at a fictional school, in hours since the request. Request: 0. The office checks: from 5 to 5.2. The head approves: from 53 to 53.1. Finance pays: from 77 to 77.2. Work out the total time, the work, each wait and the share. What is the ceiling on the gain if the head approves instantly? And if approval is waived below a certain amount?
:::

::: solucao
Total time: 77.2 hours. Work: 0.2 + 0.1 + 0.2 = 0.5. Waits: 5; 53 − 5.2 = 47.8; 77 − 53.1 = 23.9. Sum: 76.7. Share: 0.5 ÷ 77.2 = 0.6%.

Approving instantly, starting at the usual time, gains at most 0.1 hour. Waiving approval removes the step and the wait before it: up to 47.9 hours, if finance can pay on the day the request arrives. The phrase "faster approval" hides that difference. The head is not slow; she is consulted twice a week.
:::

::: exercicio 2. The pharmacy timetable
A public pharmacy restocks a medicine on Mondays, Wednesdays and Fridays, at 8:00. An item may run out at any moment. Work out the mean wait and the worst. Compare with restocking on Mondays and Thursdays, always at 8:00. What does the third day yield?
:::

::: solucao
Monday, Wednesday and Friday: intervals of 48, 48 and 72 hours. Mean: $(48^2 + 48^2 + 72^2)/(2 \times 168) = 9{,}792/336 = 29.1$ hours. Worst: 72.

Monday and Thursday: 72 and 96. Mean: $(5{,}184 + 9{,}216)/336 = 42.9$. Worst: 96.

The third day takes 13.8 hours off the mean and 24 off the worst case. If restocking costs the same per visit, compare that with what happens when somebody goes without the medicine for three days. The mean may not be the number that decides.
:::

::: exercicio 3. The cause changes the remedy
Say the likely cause of each wait and what you would ask before proposing anything: (a) samples taken in the afternoon go into the machine only at 6:00; (b) an access request waits two days, and the person responsible has 140 on the list; (c) a building site waits 28 days after pouring a slab; (d) a contract spends a week with the legal department, and those of one particular director come out the same day; (e) a parcel stops every time the customer is travelling.
:::

::: solucao
(a) Batch. What does it cost to run the machine more than once? Is there a test that cannot wait? (b) Queue. How many arrive and how many leave per day? If more come in than go out, speeding up one case does not help. (c) Compulsory: concrete gains strength with time; ask the engineer which steps can run alongside. (d) Priority. Is there a written rule? Who was left behind today? (e) External. Does the customer know they need to be at home? Is there another way to deliver?

If you answered "hire people" for more than one, go back to the table of causes.
:::

::: exercicio 4. The efficiency target
A manager gets a bonus if the share of work rises from 4% to 8%. Today there are 4 hours of work and 96 of waiting. Show two ways of meeting the target, one that helps the client and one that harms her, with the final time for each. Write the target you would put in its place.
:::

::: solucao
**Helps:** reducing the waiting. With 4 hours of work, a share of 8% calls for a total time of 50 hours, that is, 46 of waiting. The time falls from 100 to 50.

**Harms:** increasing the work. With 96 of waiting, $P/(P+96) = 0.08$ gives $P = 8.35$. The time rises to 104.35 hours.

**In its place:** "half the requests delivered within 50 hours and nine in ten within 90, from request to delivery, counting every request". Even that can be fooled: somebody may turn away the difficult requests. So publish as well how many were refused or cancelled. The discussion of measures that become targets is in [aula:goodhart].
:::

::: exercicio 5. Two steps side by side
An admission has four steps in a row: documents (3 days), medical exam (2), creating accesses (4) and training (1). The exam depends on the documents. The accesses depend only on a number that the documents department obtains on the first day. Training depends on everything. What is the time today, and what is the shortest time by changing only the order? What may go wrong?
:::

::: solucao
Today: 3 + 2 + 4 + 1 = 10 days. With the true dependency, the exam ends on day 5, and the accesses, which start at the end of day 1, also on day 5. Training ends on day 6. A gain of 4 days without anybody working faster.

What may go wrong: creating accesses for somebody whose documents will be refused. The remedy is to create the access blocked and release it at the end. Notice what unlocked the gain: discovering that the step needed a number and not the whole file.
:::

## A qualifying case: the benefit that takes too long
::: exercicio 6. The travel allowance in Serra Azul
The town of Serra Azul is fictional, and the numbers are invented. It grants a travel allowance to people having health treatment outside the town. The press reported a delay. You receive this data:

- Departments' dashboard: registration, 15 minutes; social assessment, 2 hours; legal, 1 hour; payment, 20 minutes.
- System: average time of 19 days from registration to payment. The median is 12.
- One case followed by a trainee: 23 days. Waits: 6 days until the assessment (weekly meeting), 9 in the legal department, 5 until the fortnightly payment batch, 3 of public holiday and weekend.
- Four requests in ten come back because a receipt is missing. The system restarts the clock when the request comes back.
- The legal department states that municipal law requires its opinion. The law requires an opinion "in cases of doubt about the right".
- A patients' association says that many people give up and pay the fare with borrowed money.
- A technology company offers to automate the social assessment for a sum equal to the yearly wages of two people.

The mayor wants a decision in ten days. Write up to two pages: (1) what is known and not known about the time; (2) the map, with causes; (3) the answer to the company; (4) the first change, with expected gain, price, who has to agree and when to measure.
:::

::: solucao One defensible answer, with comments
**(1) The time.** The dashboards add up to 3 hours and 35 minutes and do not answer the question. The system says 19 days on average and 12 at the median, so there is a tail of very long cases. And the number is wrong on the low side: 40% of requests have had the clock restarted, and the earlier time has vanished. The trainee's case, at 23 days, shows a path and not an average; we do not even know whether it was drawn at random. Those who gave up appear nowhere. The first act, which costs little, is to go back to counting from the first registration.

**(2) The map.** Assessment: weekly batch. One meeting a week gives a mean wait of 3.5 days, if requests arrive evenly; in the case, it was 6. Legal: cause unknown, and it is the longest wait. It may be queue, absence or priority; somebody has to ask. Payment: fortnightly batch, 7.5 days on average, 5 in the case. Weekend: absence. Returns: 40% come back, and part of the whole journey repeats. The waits in the case add up to 23 days; the work disappears in the rounding.

**(3) The company.** Refuse for now. The social assessment takes 2 hours. The ceiling on the gain in time is 2 hours, and the wait before it belongs to the meeting, which automation does not change. There is also a reason that is not about time: having a program decide about a person who is ill calls for human review and a legal basis, which would cost more than the proposal says. Reopen the conversation if the assessment becomes the main queue.

**(4) First change.** Three candidates. *Paying every week:* mean wait from 7.5 to 3.5 days; four days less for everybody; the cost of two more batches a month; it depends on the town's finance department. *A document list checked at the entrance:* it reaches 40% of cases and perhaps the tail; it depends only on the registration desk. *A legal opinion only in doubt:* the greatest potential, up to 9 days in the case, and the most delicate, because it changes how a law is read; it calls for an opinion from the legal department itself defining what counts as doubt.

I recommend the first two now and the third within thirty days, with a written criterion. **Price:** finance works more, and registration takes a few minutes longer per person. **Measurement:** time since first registration, median and nine in ten, for every request over the next 60 days, plus the number who gave up, asked of the association. **Review:** if the median does not fall by at least three days, the main cause is another.

**Another answer also holds up:** starting with the legal department, because it is the longest wait, and accepting the political risk. It is defensible if the person shows that they have read the law and proposes who answers for the cases of doubt. It does not hold up to buy the system because the mayor needs to announce something in ten days.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Time | Uses 19 days without comment | Sees the difference between mean and median | Notices the restarted clock and those who gave up |
| Causes | "Bureaucracy" | Names batch and absence | Separates what they know from what must be asked of the legal department |
| Company | Buys or refuses by taste | Uses the ceiling on the gain | Adds what automation would do to a decision about a person |
| Change | A list of ten improvements | One or two, with the sum | Says who loses, when to measure and what would make them give up |

## A research project that fits into one semester
**Question.** When a team maps a process by walking, how much of the time does it attribute to the right causes, compared with the systems' records?

**Method.** A study in three or four services with electronic records. In each, draw 20 finished cases at random. One pair rebuilds the times and causes with the people. Another, with no contact with the first, extracts times and causes from the records. Compare case by case.

**Data.** Difference in hours per step; agreement about the cause, with the index from [aula:operacional]; a list of what only one side saw.

**Analysis.** Show the differences on a chart, by case, before any average. An average difference of zero can hide enormous errors in both directions.

**Threats to validity.** Neither side is the truth. People's memory favours recent cases, and finished cases exclude the abandoned ones. Services that agree to take part tend to be the best organised.

**Ethics.** Permission from the institution and from the people, codes in place of names, results by step and never by member of staff, with the promise written before the collection.

# lembrar
## What is in dispute today
**Is the map good for everything or for one thing?** Womack, Jones, Rother and Shook opened up its use, and the technique reached hospitals, offices and software teams. Smalley and the Project Production Institute ask for it to return to the flow of materials and information, for which it was created [@ppi2018]. The studies in services prove both right. What improves most often is time, which is the tool's original subject. What nobody has managed to show well are the other benefits credited to it [@nowak2017].

**Is all waiting an enemy?** Those who manage production reply that waiting absorbs variation, and that removing it without dealing with the variation moves the problem elsewhere. Those who study the courts recall that part of it is a right. Those who study people's experience show that knowing why you wait changes the value of the service. This lesson's answer is an order of questions: why is there a wait, who is protected, who pays.

**The drawing or the conversation?** We did not find, in this search, a study that separates the effect of the map from the effect of bringing into one room, for two days, people who had never met. The hospital team did both at once [@ford2012]. If the credit belongs to the meeting, any drawing would do. If it belongs to the drawing, the meeting without it would fail. The doubt matters to anyone about to spend money on a mapping programme.

## Three open questions and how to investigate each
::: aberto Does the gain last?
**Why it is open:** the studies gathered by Nowak and colleagues compare before and after, and the review asks for better methods and attention to context [@nowak2017].
**Method:** a time series with at least twelve months before and twenty-four after, in services that changed on different dates.
**Data:** the time of every case, by the clock of the person asking, and a record of the other changes in the period.
**Threat:** the definition of beginning and end changes on the way, sometimes because of the map itself.
**What would change the conclusion:** if the time returns to its old level when the person who led it leaves, the effect is hers and not the method's.
:::

::: aberto Can the cause of a wait be found without asking anybody?
**Why it is open:** the method by Lashkevich and colleagues gets the causes right in simulated data, with some false alarms, and gathers under "external" everything the record does not explain [@lashkevich2022, p. 10-12].
**Method:** apply the method to real records and, without showing the result, interview those who worked on a sample of the waits.
**Data:** the cause named by the program and the cause told by the person, for the same gap.
**Threat:** the person may not remember, or may protect a colleague.
**What would change the conclusion:** if most of the hours fall under "external", the record is a good clock and a poor detective.
:::

::: aberto Are map and records together worth what they cost?
**Why it is open:** the review by Teriete and colleagues found mostly concepts and cases, and proposes a research agenda [@teriete2026].
**Method:** in similar processes, draw lots for which will be mapped by walking, which by records and which both ways, with the same number of hours of work.
**Data:** waits found, changes made and total time six months later.
**Threat:** processes with good records are also the best looked after.
**What would change the conclusion:** if the walked map leads to more changes made, even while finding fewer waits, its advantage lies in persuading and not in measuring.
:::

## Take this into Monday
Five questions for the next time somebody says that a process is slow:

1. From whose request to whose delivery, and counting since when?
2. What is the longest wait in a real case, and who was on either side of it?
3. Does it exist because of batch, queue, priority, absence, something outside or obligation?
4. How many hours, at most, does the proposed change deal with?
5. What would the time be if we did nothing?

**When not to use it.** If the time is already good and the problem is errors, investigate the errors. If every case is unique, follow the age of open requests. And if somebody asks for the map to find out who is slow, refuse. After the first person is exposed, the times stop being true, and the map loses the only thing it had to offer.
