# ideia
## A trap pays first and charges later, and charges someone else
Igor said in the meeting that the shops love the team. It is true, and that is why he took so long to see the problem. If the counter were unpleasant, nobody would get stuck at it.

The three situations in the first pass have the same shape. A gesture brings a quick, visible gain to whoever makes it. The cost shows up later, spread out, and falls on someone who was not in the room. Repeated many times, the gesture changes the place: leaving becomes more expensive than staying.

::: definicao Trap, in this lesson
A pattern of work with four marks: each step is **sensible** for the person taking it; the praise arrives **before** the cost; the one who pays **is not** the one who praises; and, with each turn, the pattern **eats up** the time that would be used to get out of it.
:::

The fourth mark separates a trap from an ordinary defect. A slow report is a defect: it can be mended in an afternoon. A team with no afternoon in which to mend it, because it spends its days answering what the report would answer, is in a trap.

| Trap | What is praised | What it costs | Who pays | When it shows |
|---|---|---|---|---|
| **Request counter** | "They answer the same day!" | Nothing improves; the same question comes back | The shops themselves, through the questions nobody asked | In months |
| **Hero** | "Bianca sorts everything out" | Cancelled leave, knowledge in one head | Bianca, and then everyone | At the first absence |
| **Unused tool** | "What a lovely dashboard!" | Hours of building and of upkeep, for ever | The team that maintains it, and whoever looks for the right dashboard among twenty | Hardly ever, because nobody complains |

The last cell explains why the third lasts longer. A crowded counter makes a noise. A tired hero stops, one day. A dashboard that nobody opens bothers no one. It sends no notice of its own death.

Four neighbours are confused with it, and each has a different remedy.

| It looks like | What it is | What solves it | What is left out |
|---|---|---|---|
| **Overload** | More work than hours | Cut or share | A trapped team may have room to spare on paper |
| **Bottleneck** | One slow point that holds back the rest | Relieve that point | The trap is fast; what is missing lies outside it |
| **Technical debt** | A shortcut that charges interest | Pay off the shortcut | The counter left no shortcut behind, only absence |
| **Lack of priority** | Everything counts the same | Put the queue in order | A well-ordered queue of repeated questions is still repeated |

The test that tells a trap from the others is a question about the future: **if nothing changes and nobody makes a mistake, shall we be in the same place a year from now?** Overload blows up before then. The bottleneck shouts. The trap answers "yes" and gets a compliment as well.

## The counter seen from both sides
Melanie Tory and colleagues interviewed 20 people from 18 organisations: 13 who use dashboards at work and 7 who build them or give support [@tory2023, p. 5]. What they tell is the best description we found of the counter from the inside.

**On one side,** those who need the number. When the dashboard does not answer, people copy the data into a spreadsheet, patch something together by hand, ask someone to do it, or give up. Asking someone to **do it** is far more common than asking for help or trying to learn, above all in larger organisations. The reason most often given is lack of time. And the request takes a while: one person says they beg and, perhaps six months later, may get it [@tory2023, p. 10-11].

**On the other,** those who serve. One analyst describes being flooded with small, tedious requests that are not difficult at all [@tory2023, p. 11].

Both ends are unhappy at the same time, with the same queue. A senior manager in the study imagines the analyst thinking "why does he not do it himself?", and answers with the clock: it is half past five, and there are two or three hours of work still ahead [@tory2023, p. 9]. Nobody there is lazy. The counter is the sum of two hurries.

The older portrait already showed the part. In 2012 Sean Kandel and colleagues heard 35 analysts from 25 organisations. **Twelve** of them depended on the technology department to write the query and hand over the file [@kandel2012, p. 2919]. The request the shop makes of the data team, the data team makes of someone else. There are counters in a row.

## A counter is also a serious profession
Before treating the counter as an illness, it is worth visiting a place where it is a speciality. Libraries have the reference desk. In 1968 Robert Taylor wrote an article on what happens there. The journal published it again in 2015, almost half a century later.

The question that reaches the desk, he said, has already passed through four states. First it is a need the person **feels** and cannot put into words. Then, something they are **conscious** of. Then, a **formalised** question. Finally, the **compromised** question: the one the person thinks the desk can answer [@taylor2015].

The name of the last state deserves a pause. "I want sales by shop" is what the manager imagines the data team knows how to do. Her need may be another one: deciding which salesperson goes to the shopping centre on Saturday. Whoever answers the compromised question quickly delivers the right number for the wrong problem. And she comes back tomorrow with another piece of it.

Taylor proposed that the librarian negotiate the question. What is it about? What is it for? What do you expect to find? [@taylor2015] Whoever serves like that is at the counter and out of the trap. The difference between the two fits in one line: **a counter that learns from the queue shrinks the queue.**

::: debate Should the data team answer requests?
**No, say many market texts.** The team that serves does not build. Close the counter, offer self-service and look after products.

**Yes, says the evidence on how people ask.** Ten data scientists who serve clients told Sean Kross and Philip Guo that **all** of them talk before analysing, to find the problem beneath the request. One interviewee sums it up: there is always a question under the question [@kross2021, p. 13]. Those who close the counter lose that conversation and start guessing.

**Where the lesson stands.** The mistake is not in serving. It is in serving **without memory**: answering 14 times without the fifteenth becoming cheaper. And there are teams whose mandate is to serve. For them the queue is the product, and this lesson's question changes: what is it teaching?
:::

## The hero is the trap with a face
Of the three, it is the only one people defend with affection, and rightly: to criticise it seems to be criticising someone. The lesson [aula:heroi] shows why the company produces heroes and what can be put in their place. What matters here is what belongs to a data team.

Knowledge about data is hard to see from outside. One of the analysts heard by Kandel describes the company's documentation as out of date and says that the best thing you can learn there is **whom to ask**. The knowledge circulates like folklore, passed by word of mouth to those who arrive [@kandel2012, p. 2921]. In the same study, 17 of the 35 spent a lot of time only on finding the right data.

In such a place, knowing where things are is power, prestige and burden, all at once. Bianca kept no secret. She answered questions for three years, one at a time, and each answer made her the right person for the next. The senior manager interviewed by Tory noticed this in the middle of the conversation with the researcher: he saw how much he depended on a single analyst and decided, there and then, to train a second [@tory2023, p. 9].

That is how the counter makes the hero. Each request answered by whoever already knows is faster today and more concentrated tomorrow.

## Five ways for a tool to have no use
"Nobody opens it" brings together situations that call for opposite remedies. A small, recent study helps to separate them. Researchers heard four professionals, three who make dashboards and one who uses them, on what happens after launch. The reasons that came up: a poor dashboard, lack of training, data that is not trusted and **not knowing the dashboard exists** [@an2026, p. 4].

| What you see | What it may be | What to do |
|---|---|---|
| No visits at all | Nobody knows it exists | Tell five people, with an example; look again in four weeks |
| Opened once and never again | It does not answer, confuses or gets it wrong | Sit beside whoever opened it |
| Opened little, and always in January | It is rare and necessary | Leave it in peace, with an owner and a date |
| Opened and exported to a spreadsheet | The dashboard is the door, and not the answer | Ask what is done in the spreadsheet |
| There was never a request | It was the team's own idea | Find a decision, or close it |

The last row is Goodwood Furniture's "Forecast". Two months of work, nobody, and the silence after Lourdes's question. The fourth misleads in the other direction: the visit exists, the dashboard looks alive, and the decision lives elsewhere. What a click proves and does not prove is in [aula:vaidade] and [aula:metricadado].

## Centralise, distribute or mix: the house pushes too
Part of the trap comes from the team's place on the organisation chart. Robert Grossman and Kevin Siegel describe three models. The **centralised** one gathers people, standardises and stays far from those who decide. The **distributed** one stays close and loses mass: each department with one person, and each person alone. The **mixed** one keeps a core and spreads out the rest. None is perfect, and the authors say so clearly [@grossman2014, p. 22].

The reading that follows is the lesson's. Each model has its favourite trap. The distant centre becomes a **counter**, because it only receives ready-made questions. The person alone in a department becomes a **hero**, because there is nobody to share with. And the core that builds without listening to anyone fills the house with **tools**. If your house changed its chart and the problem changed its name, perhaps that was why.

## What belongs to the neighbouring lessons
Why the company produces heroes and how to put a process in their place is [aula:heroi]. How many people know each thing, and how to train the second, is [aula:pessoachave]. Self-service, failure demand and the measure of autonomy are in [aula:plataformatime]. Ordering a queue by criteria is [aula:podatab]; writing a complete request, [aula:pedido]. The load that exhausts people is [aula:burnout], and separating what was planned from what falls out of the sky, [aula:cargatrabalho]. This lesson keeps the **recognition**: how to see the three early, without being fooled by your own thermometer, and what they do to one another.

# imagine
## The sign is not free
**Where it is right.** A baker who serves well has no reason to suspect herself. The queue moves, the customers smile and the till balances. What is missing, the new recipe, does not complain. That is what a trap is: everything you hear is good.

**Where it misleads.** The price of a cheese bread fits on a sign and changes twice a year. A data question is rarely like that. "How much did shop 7 sell?" depends on what is called a sale, on which shop is number 7 after the refurbishment and on when the day closed. A sign with the wrong price is worse than a queue. A page that answers by itself needs a definition, an owner and someone to mend it. It is a new recipe, and not a piece of paper on the wall.

It also misleads about the oven. An idle oven takes up space and loses value, and that is all. An idle dashboard goes on **eating**: each change at the source breaks something in it, and someone mends it without anyone seeing.

**What it hides.** The baker did not choose to be alone at the counter. Someone decided how many people work there, and that person is usually the one who most praises the speed. When you read "the team fell into a trap", ask who designed the floor.

# preveja
## "If we answer quickly, the queue will end"
Igor predicted this, and almost everyone does. The queue is treated as a box with a fixed number of questions. Empty it fast, and the afternoon is yours.

Public health services tested this idea on a large scale. An English study of primary care brings together what happened when walk-in clinics were opened to take people out of hospitals. About **16%** of those who used them would not have sought any care at all had they not existed. And opening alternatives to the emergency department did not reduce attendance there: it added to it [@walley2019, p. 7].

None of this is bad faith on the patients' part. A quick service invites questions that were not worth the wait before. Many are good ones. The point is that the length of the queue **depends** on the speed of the counter, and a sum that treats the length as fixed always errs on the same side. The section "Watch it unfold" measures by how much.

## "Let us keep slots for the urgent ones"
The second prediction is about the remedy. The team sets aside part of the day for urgent requests, and the ordinary queue waits. The same study tells how that ended in English surgeries. Some held back up to **70%** of their slots for the same day. Anyone who needed an appointment for the following week learnt to ring at eight in the morning and say it was urgent. Researchers called the arrangement access by denial [@walley2019, p. 5, 9].

Read this as someone with a data queue. If the only way to be served in less than two weeks is to write "urgent", in three months every request will be urgent. Nobody lied. People read the rule.

## "One person answered 40% of the alarms: she is the hero"
The 40% threshold in the first pass is an invented starting point. How wrong is it? Suppose a perfect team: three equally capable people, each alarm falls at random on one of them, and the month has 30 alarms. Nobody is a hero. In how many months will someone go over 40%?

In **half** of them: 49%. Chance alone hands 13 alarms or more to someone almost every other month.

```svg alt="Bars with the chance of a false alarm: 40 per cent threshold, 49 per cent of months; 50 threshold, 6 per cent; 60 threshold, 0.2 per cent" legenda="Three equal people, 30 alarms a month, shared out by lot. The 40% threshold lights up in half of the months with nobody concentrating anything. Exact calculation by the lesson."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">months with a false alarm, in a team of equals</text><path d="M40 206H376" stroke="#94a3b8" stroke-width="2"/><rect x="62" y="59" width="66" height="147" rx="3" fill="#fb8b8b"/><text x="95" y="51" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">49%</text><text x="95" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">over 40%</text><rect x="170" y="188" width="66" height="18" rx="3" fill="#facc15"/><text x="203" y="180" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">6%</text><text x="203" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">over 50%</text><rect x="278" y="203" width="66" height="3" rx="3" fill="#34d399"/><text x="311" y="195" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">0.2%</text><text x="311" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">over 60%</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">threshold for suspecting one person</text></svg>
```

A thermometer that shows a fever in healthy people every other month does two bad things. It spends conversation for nothing. And it teaches the team to ignore it in the month when the fever is real. Bianca's 70% leaves no such doubt: in a team of equals, 21 alarms or more for one person would happen in about **1 month in every 7,500**.

The section "Line by line" mends the threshold. For now, take the habit with you: before using a signal, ask how often it lights up when there is nothing there.

## "A good launch guarantees use"
The team behind "Forecast" predicted that a handsome dashboard, announced in a meeting, would find its audience. It is a prediction about attention, and it tends to fail because those who build imagine the person **looking** at the tool. She is looking at the shop.

Tory and colleagues show what lies on the other side of a launch. One of the people interviewed puts reports together by hand, in a spreadsheet and in a text document, with data that already exists in a dashboard. The reason is not the dashboard. It is the person's manager, who wants to receive it that way [@tory2023, p. 12]. No training mends that, and no access log explains it.

Before launching, make a prediction in writing: "in four weeks, these **three** people will have opened it, on such a day, to decide such a thing". If you cannot write the three names, the launch has nobody to go to yet. And if you write them and are wrong, you have learnt something no ceremony teaches.

## "Sixty per cent of companies' dashboards are not used"
You will read this number, or 70%, or 90%, in presentations by those who sell the solution. We looked for its origin and **did not find**, in this search, a study with a published method that supports it for companies in general. What we found with a name and a method is small. In the study with four professionals, one person estimated that 70% of the dashboards created where they work are idle. Another, in the same study, estimated **20%** [@an2026, p. 4].

These are two estimates from memory, from two departments of the same university, and they already lie 50 points apart. That is enough for a practical conclusion: other people's number is no use to you. Yours is in the access log, and takes an afternoon.

The third interviewee adds a caution. She uses half of the dashboards she has and keeps the other half as a **library**, for when she needs them [@an2026, p. 4]. A book nobody borrowed this year is not a useless book. It is a book that needs a shelf, and not a shop window.

# rodar
## What a day for your own work costs, in days of waiting
Lourdes agreed one day a week for the team: a hundred of the month's 500 hours. She needs to tell the shops what will change. The model below gives the answer with a single idea: each day of waiting makes part of the questions **give up**.

These are invented numbers. With a same-day answer, the shops request 310 hours a month. For each day of waiting, 15 of those hours stop arriving.

```python rodar
WOULD_ASK = 310  # hours requested if the answer came same day
GIVE_UP = 15  # hours that vanish with each day of waiting


def counter(hours, would_ask=WOULD_ASK):
    missing = max(would_ask - hours, 0)
    spare = max(hours - would_ask, 0)
    return round(missing / GIVE_UP, 1), spare


print("hours at the counter | days of waiting | spare hours")
for hours in (310, 260, 210, 160):
    print(hours, *counter(hours), sep=" | ")
print("another team, where 500 hours would be requested:")
for hours in (310, 435, 560):
    print(hours, *counter(hours, 500), sep=" | ")
```

The first four lines are Igor's team. With 310 hours at the counter, the answer goes out the same day and nothing is left over. If Lourdes takes a hundred hours for improvements, 210 remain, and the wait settles at **6.7 days**. That is the price. It fits into an e-mail: "from today to next week".

The last three lines answer the idea of hiring more people for the counter. Another team, whose shops would request 500 hours if they were served at once, has 310 and a wait of almost 13 days. With one more person, 125 hours, the wait falls to 4.3 days. And the hours left over for improving are still **zero**. The team grew by a quarter, the shops were pleased and the trap stayed the same. Only with two more people does anything begin to be left over.

::: teorema The counter eats every new hour until the queue is gone
Suppose the volume requested falls by $\beta$ hours for each day of waiting, starting from $D_0$ hours when the answer is immediate. If the team gives $c < D_0$ hours to the counter, the wait settles at $W^* = (D_0 - c)/\beta$, all $c$ hours are consumed, and one more hour at the counter shortens the wait by $1/\beta$ with nothing left over, until $c$ reaches $D_0$.
:::

::: demonstracao
With a wait of $W$, $D_0 - \beta W$ hours of requests arrive. If more than $c$ arrives, the queue grows and $W$ rises; if less, the queue shrinks and $W$ falls. The point where it stops satisfies $D_0 - \beta W^* = c$, and so $W^* = (D_0-c)/\beta$, positive because $c < D_0$. At that point exactly $c$ hours arrive: nothing is left over. Adding $h$ hours, with $c + h \le D_0$, the wait becomes $(D_0-c-h)/\beta$, that is, $h/\beta$ less, and $c+h$ hours arrive. What is left over is still zero.
:::

The theorem has a consequence that tends to surprise. Reserved time **does not come** out of the team's growth. It only exists if someone takes it off the table before the queue arrives. "When we have some slack, we will improve" is a sentence the model forbids.

## Are the questions that give up the least important ones?
The model treats giving up as relief. In real life it is a selection, and it is worth asking whom it selects.

Who waits seven days? The question that was worth little goes away, and that is good. So does the question from the trainee, who does not know she may insist. The director's does not wait: he rings Igor. The shop far from head office, which never met anyone in the team, gives up first. A queue with no rule does not separate the important from the superfluous. It separates those who have a telephone number from those who do not.

So the wait has to come with two things. A **written rule** on who goes to the front, which is the subject of [aula:podatab]. And a list of the requests that were abandoned, read once a month. If all the abandoned ones come from the same three shops, they are the ones paying the price of the improvement.

## The page that pays for itself, or not, according to who opens it
In the first pass, the sales-by-shop page cost 30 hours, plus 2 a month, and saved 21. It paid for itself in two months. The sum assumed that everyone would stop asking. Let the take-up vary.

::: teorema The take-up threshold
If the page costs $K$ hours to build and $m$ a month to maintain, if the answers by hand consume $S$ hours a month and a fraction $p$ of them stops arriving, the time until it pays for itself is $K/(pS - m)$ months when $p > m/S$. If $p \le m/S$, it never pays for itself.
:::

::: demonstracao
Each month the page saves $pS$ and spends $m$. The balance after $n$ months is $n(pS - m) - K$. If $pS - m \le 0$, it never rises above $-K$. If it is positive, it reaches zero at $n = K/(pS-m)$.
:::

| Fraction that stops asking | Hours saved per month | Months until it pays for itself |
|---|---|---|
| All | 19 | 1.6 |
| Three in four | 13.75 | 2.2 |
| Half | 8.5 | 3.5 |
| One in four | 3.25 | 9.2 |
| One in ten | 0.1 | 300 |

The threshold is $2/21$, close to 10%. Below it, the page is the third trap with good intentions: one more dashboard to maintain, and the same counter. The same construction, with the same code, is remedy or disease according to **what happens after the launch**. And what happens afterwards is rarely in the plan.

## The collection grows by itself and charges rent
One dashboard is little. The trouble is the total. Suppose the team delivers two a month, each needs two hours of care a month, and none is retired.

```svg alt="Two lines over 36 months. With nothing retired, upkeep rises for ever and passes 100 hours in month 25. With a life of one year, it stops at 48 hours" legenda="The red line crosses a fifth of the 500 hours in month 25. The green one follows the same rule and was only given an end date. Invented numbers."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M46 40V206H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M46 96H384" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 6"/><path d="M46 206.0L370 48" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M46 206.0L154 153H370" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="9 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M46 206.0L370 48"/></circle><text x="300" y="62" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">nothing is retired</text><text x="384" y="176" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">each lives for a year</text><text x="52" y="88" font-size="15" fill="#a9b7c6" text-anchor="start">a fifth of the team</text><text x="46" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><text x="154" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><text x="271" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">25</text><text x="370" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">36</text><text x="214" y="249" font-size="15" fill="#a9b7c6" text-anchor="middle">months</text><text x="46" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">upkeep hours per month</text></svg>
```

::: teorema The size of the collection
If the team creates $k$ dashboards a month and each lives for $L$ months, the collection settles at $kL$ dashboards and the upkeep at $kLm$ hours a month. If nothing is retired, upkeep grows by $km$ hours every month, without limit.
:::

::: demonstracao
After $L$ months, exactly those created in the last $L$ are alive: that is $kL$. Each needs $m$ hours. With no retirement, in month $t$ there are $kt$ dashboards, and the upkeep is $kmt$. This is Little's law, which relates arrivals, time spent and stock.
:::

With $k = 2$ and $m = 2$, upkeep eats a fifth of the 500 hours in **25 months**. It is about then that managers tend to say "the team has got slower". If each dashboard lives a year on average, there are 24 dashboards and 48 hours, less than 10% of the time, for ever.

Notice which variable to touch. Reducing $m$ is engineering, and tiring. Reducing $k$ is saying no, and it hurts. Giving $L$ a value is the cheapest of the three and the one least often seen: **every dashboard is born with a date on which someone asks whether it still helps.**

## One trap feeds another
The three sums use the same 500 hours, and that is where they meet.

1. The counter answers the same day, and there is no time to share the alarms. Bianca is left alone.
2. Bianca sorts it out, and nobody sees that the failures repeat. The cause stays.
3. To get away from the counter, the team makes a dashboard in a hurry, without asking who it is for. Nobody opens it.
4. The idle dashboard breaks and needs mending. The one who mends it is Bianca.
5. There is less time left, and the shops, with no answer in the dashboard, go back to the counter.

```svg alt="Three boxes in a triangle: the counter leads to the hero and to the tool, and the tool leads to the hero. In the centre, a circle with reserved time" legenda="Follow the arrows: the counter takes away the time to share and the time to listen; the badly made tool comes back to the hero. Reserved time sits in the centre because it reaches all three. Drawn for the lesson."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><path d="M150 74L82 200" fill="none" stroke="#a9b7c6" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M150 74L82 200"/></circle><path d="M250 74L318 200" fill="none" stroke="#a9b7c6" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M250 74L318 200"/></circle><path d="M246 234H156" fill="none" stroke="#a9b7c6" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M246 234H156"/></circle><path d="M164 227l-10 7l10 7M79 188l2 14l12-6M307 196l12 6l2-14" fill="none" stroke="#a9b7c6" stroke-width="3"/><rect x="132" y="20" width="136" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="200" y="43" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">counter</text><text x="200" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">same-day answers</text><rect x="10" y="208" width="136" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="78" y="231" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">hero</text><text x="78" y="251" font-size="15" fill="#e6edf3" text-anchor="middle">mends it alone</text><rect x="254" y="208" width="136" height="54" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="3"/><text x="322" y="231" font-size="17" fill="#c084fc" text-anchor="middle" font-weight="700">tool</text><text x="322" y="251" font-size="15" fill="#e6edf3" text-anchor="middle">built in a hurry</text><circle cx="200" cy="146" r="49" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="6 5"/><text x="200" y="143" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">reserved</text><text x="200" y="162" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">time</text><text x="8" y="120" font-size="15" fill="#a9b7c6" text-anchor="start">no time</text><text x="8" y="139" font-size="15" fill="#a9b7c6" text-anchor="start">to share</text><text x="392" y="120" font-size="15" fill="#a9b7c6" text-anchor="end">no time</text><text x="392" y="139" font-size="15" fill="#a9b7c6" text-anchor="end">to listen</text><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">breaks, needs mending</text></svg>
```

The cycle explains why attacking only one tends to fail. Hiring a helper for Bianca, without reserving hours, puts the helper at the counter. Buying a self-service tool, without an agreed definition, creates dashboard number five. So where do you get in? At the point where one hour spent gives others back: the **reserved time**. It is Lourdes's decision, and it is the only one of the causes the team cannot change without her.

## Six weeks later, at Goodwood Furniture
The first reserved Wednesday lasted until ten in the morning. A manager rang Igor, and Igor answered. It took twenty minutes. By eleven there were three more.

Lourdes did not tell anyone off. She put her own number in Wednesday's automatic reply and went to work in the same room. In the second week she took two calls. In the third, none.

In the fourth week, sales by shop got a definition. It took an hour and a half of conversation between the shop, finance and Farida, because an exchange counted as a sale for one and not for the other. The page, after that, was ready in 26 hours.

In the sixth week, the month's sheet said: one-off requests, 230 hours; alarms, 95; improvements, 130; own analysis, 45. Bianca had answered 14 of 31 alarms. The others went to Igor and Farida, with her beside them in nine. One colleague in a shop wrote that the team "had got slower". It was true, and it was in the plan.

The "Forecast" dashboard was taken down. Nobody asked for it back. Yara, from the harbour shop, asked whether it was possible to know in March how many tables would be missing in May. "That is a forecast", said Igor. This time, somebody was asking.

# linhas
## Line 1: the queue counted in requests tells one story; in hours, another
"Sales by shop" is 47% of the queue. That is the number in the repaired headline, and it is right. Now count the same queue in hours. There are 14 answers of an hour and a half: 21 hours. The month had 310 hours of one-off requests.

| | Requests | Share of requests | Hours | Share of hours |
|---|---|---|---|---|
| Sales by shop | 14 | 47% | 21 | 7% |
| Everything else | 16 | 53% | 289 | 93% |

The question that repeats most is nearly half the queue and about **one fifteenth** of the time. The page is worth building, because it pays for itself in two months. What it does not do is give the team its afternoon back. The other 16 requests take 18 hours each on average, and they are the ones nobody mentioned in the meeting.

```svg alt="Two bars. Counting requests, sales by shop is 47 per cent. Counting hours, it is 7 per cent" legenda="It is the same month and the same queue. The top one measures interruptions; the bottom one, time. Figures from the lesson's case."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="20" y="36" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">in requests</text><rect x="20" y="44" width="360" height="44" rx="3" fill="#334155"/><rect x="20" y="44" width="168" height="44" rx="3" fill="#facc15"/><text x="104.006" y="73" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">47%</text><text x="20" y="118" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">in hours</text><rect x="20" y="126" width="360" height="44" rx="3" fill="#334155"/><rect x="20" y="126" width="24" height="44" rx="3" fill="#facc15"/><text x="54.372" y="155" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">7%</text><rect x="20" y="194" width="14" height="14" fill="#facc15"/><text x="42" y="206" font-size="15" fill="#a9b7c6" text-anchor="start">sales by shop</text><rect x="200" y="194" width="14" height="14" fill="#334155"/><text x="222" y="206" font-size="15" fill="#a9b7c6" text-anchor="start">everything else</text></svg>
```

This does not overturn the first pass. It completes it. Requests measure **interruptions**: 14 times a month someone stopped what they were doing. Hours measure **capacity**. Whoever wants peace and quiet looks at the first column. Whoever wants a day a week looks at the last. Take both to the meeting, always side by side.

And be wary of both numbers when they are round. A person who writes down the hours on Friday afternoon writes down the week they remember. Four categories, noted at the end of each day for two weeks, give more than twelve categories for a quarter.

## Lines 2 and 5: a threshold that respects chance
The hero signal needs a threshold that hardly ever lights up in a team of equals. The program works out the exact chance and looks for the smallest number of alarms that a draw would give someone in fewer than 6% of months.

```python rodar
from math import factorial


def chance(alarms, people, least):
    """Chance that someone gets `least` or more, by lot."""
    ways = [1.0] + [0.0] * alarms
    for _ in range(people):
        new = [0.0] * (alarms + 1)
        for so_far in range(alarms + 1):
            for x in range(min(least, alarms - so_far + 1)):
                new[so_far + x] += ways[so_far] / factorial(x)
        ways = new
    total = factorial(alarms) / people**alarms
    return 1 - ways[alarms] * total


print("3 people, 30 alarms, 13 or more:", end=" ")
print(f"{chance(30, 3, 13):.0%}")
for people in (3, 4, 5):
    for alarms in (30, 60):
        n = 1
        while chance(alarms, people, n) > 0.06:
            n += 1
        print(people, "people,", alarms, "alarms:", end=" ")
        print(f"be suspicious from {n}, {n / alarms:.0%}")
```

With three people and 30 alarms, the honest threshold sits at **53%**, and not at 40%. With two months of records, it comes down to 48%. With five people and two months, 33% is already odd. Two habits follow: put two months together before judging, and fit the threshold to the size of the team.

The sum assumes independent alarms and interchangeable people. Real alarms come in bursts: one bad night produces eight, all of them for whoever was on call. With bursts, chance concentrates even more, and the threshold should be higher. If the rota puts one person on each week, count **weeks**, and not alarms.

When the signal truly lights up, the next question is not "who?". Lourdes changed the name to "one person, 70%" before the meeting, and was right to. It is: **what does only she know?** Two or three answers usually explain everything. Which module to teach first, and to whom, is the sum in [aula:pessoachave]. If the 21 alarms are of three kinds, then instead of training Igor in everything and Farida in everything, train Igor in one, Farida in another, and leave a third for both. The chain design, in which each covers their neighbour, yields almost as much as everyone knowing everything. The research that showed this, in factories, is in [aula:capreal].

## Lines 3 and 6: fewer than five people is few for what?
Five people may be the whole audience. The use signal only makes sense with a denominator: **how many of those who should** have opened it?

In a network of clinics in the United States, researchers counted visits to a prevention dashboard made for 120 professionals. In five months, 31 never opened it. The median was two visits [@twohig2019]. By the "five people" threshold, that dashboard is a success: 89 opened it. By the denominator, one in four never went in. And what mattered, the improvement in the indicators, bore no relation to the visits. The whole case is in [aula:metricadado].

One record per dashboard, filled in within five minutes, sorts them better than any threshold.

| Field | "Forecast" | "Shop mood" |
|---|---|---|
| Who should use it | Nobody knows | The people manager |
| Which decision it changes | Nobody knows | Where to open a conversation this month |
| Opened in the last 60 days | 0 | 1 of 1 |
| Hours of care per month | 6 | 1 |
| What happens if it vanishes tomorrow | Nothing | The manager telephones |
| Verdict | Close, with notice | Keep, with a review date |

"Shop mood" lit the signal with a single person. The record shows that this person is the entire audience. The first two rows are worth more than the others. A dashboard with no audience and no decision cannot have any use, however handsome it is.

## Line 4: the thirty-minute triage
Triage is the place where the counter learns. It is not there to refuse. It is there so that Taylor's compromised question can become a question again. This script is the lesson's. Thirty minutes, twice a week, with one person from the team who changes every month.

1. **Read the request aloud.** Two minutes. If nobody understands it, it goes back with a question, and not with a no.
2. **Ask the question underneath.** "What do you do right after receiving this?" If the answer is a decision with a date, it sets the deadline. If it is "have a look", the deadline is the queue's.
3. **Search the list of answers.** Have we answered this already? If so, send the answer with its date, and put a tally mark beside the subject.
4. **Three marks become a task.** A definition, a page, or a conversation about why the question exists.
5. **Write down the destination.** Answered, in the queue with a date, passed on, or "we will not do this", with the reason.

Step 2 has a bad version, which sounds like an interrogation. One of the data scientists heard by Kross and Guo describes the care needed: explaining that she is not questioning the person or their job, and that she needs to know what it is for in order to deliver the right thing [@kross2021, p. 14]. Another prefers to ask about the result: "lay out the table you would like to see" [@kross2021, p. 14]. Drawing takes less effort than justifying.

## What kind of request is this?
Not every repeated request is solved with a page. When the tally marks pile up, look at the **cause** of the repetition. The list adapts for data the categories of avoidable contact that the British government used in its services [@walley2019, p. 6].

| The request | The likely cause | What ends it |
|---|---|---|
| "How much did shop 7 sell?" | No access to the number | A page, with a definition |
| "Is this number right?" | Two sources disagree | A single definition, and the end of the other |
| "What does *net sale* mean?" | The name does not explain | The text beside the number |
| "What about my request?" | The queue is invisible | A public list with dates |
| "Can you redo it? That was not it" | The question underneath was not asked | Step 2 of the triage |
| "Is it worth opening by the beach?" | It is a real question | People, time and conversation |

The first five rows are work the team itself created by leaving something undone. The last is the reason it exists. Add up the hours of the five and of the last, separately. If the last gets less time than "is this number right?", you have found what is holding the team back, and it was not the number of people.

The second row deserves attention in houses that already have self-service. Six people who implement these tools told a Swedish master's dissertation that it is common for two departments to answer the same question with different numbers, and that meetings turn into arguments about which is right [@gustavsson2022, p. 59-60]. They also said that people build duplicate reports because they do not know they already exist [@gustavsson2022, p. 59]. The tool took the team away from one counter and created another: the checking counter.

## The definition comes before the page
A page that answers "sales by shop" with a definition nobody agreed gives the queue back under another subject: "why does it not match mine?". An hour with the right people saves months. The script is the lesson's.

1. **Call those who disagree,** and not those who decide. The shop, finance and whoever writes the query.
2. **Bring three odd cases,** and not a finished definition. "Sold on Friday and returned on Monday: which day does it count for?" An abstract definition is approved by everyone and understood by nobody.
3. **Write the sentence** that settles all three. "A sale is what was paid, less what was returned within seven days, on the date of payment."
4. **Name what was left out.** If finance needs the other sum, it exists, under another name. Two sums with the same name are where the queue comes from.
5. **Put the sentence on the page,** beside the number, with the name of whoever answers for it.

Step 4 saves the most. Many meetings try to choose the winning definition. Nearly always there are two legitimate questions, and what was missing was to stop calling them by the same word. The full technique is in [aula:glossario].

## The reserved time, and who defends it
A day a week for your own work tends to last until the first difficult Wednesday. What keeps it standing is not the team's discipline.

- **It has an owner.** Lourdes, and not the team. Whoever wants to break into it talks to her.
- **It has content.** "Wednesday: share the stock alarm." Empty hours are the first to go.
- **It has a declared price.** "The wait goes from zero to about seven days." A hidden price becomes a broken promise.
- **It has one written exception.** "If the till does not balance, we stop." One. Two exceptions are a new rule.
- **It shows a result within four weeks.** A request that vanished, an alarm Igor answered alone.

The last item is what buys the fifth month. Without it, reserved time looks, from outside, like a team that got slow and did not explain why.

## Closing a dashboard without losing trust
Deleting is the part everyone fears, and that is why the twenty dashboards become forty. One of the people in the 2026 study has a system: every two years he looks at the use of all of them; the idle ones stay **archived for six months** before they disappear [@an2026, p. 4]. The lesson's version has five steps.

1. **Ask** those who requested it and those who opened it in the last twelve months: "which decision does it support?".
2. **Give notice** on the dashboard itself: "goes offline on 30 April; if you use it, talk to Farida".
3. **Hide it** for thirty days, with a button to bring it back. Those who need it turn up in the first week.
4. **Archive** the query and the definition, with the date and the reason. The knowledge stays, and the upkeep ends.
5. **Count** the hours given back at the monthly meeting. Closing is a delivery.

Before step 1, set aside those that do not qualify: regulatory requirements, annual use, emergency dashboards. They stay on a separate list, with an owner. The criterion for them is not visits. It is "what happens on the day someone needs it and it is not there?".

## The message to the shops
The shops will feel the change before they see the improvement. Lourdes wrote to them.

::: exemplo Message to the shops
"Until today, we answered nearly everything the same day. That cost us the time to mend what keeps repeating: this month, the same question arrived 14 times.

From 3 March, requests are read on Tuesdays and Thursdays, and the answer goes out in about a week. If the till does not balance or a shop is at a standstill, ring me: we will deal with it at once.

In April, sales by shop and delivery time will each have a page. Two shops will try them first; who wants to be one of them?

The list of requests, with dates, is open to everyone. If the wait gets in the way of a decision of yours, the fault lies with my rule, and not with whoever answers you. Talk to me."
:::

The last paragraph protects Farida, who will hear the first complaint. And the invitation in the third changes the page's fate: two shops that helped to design it have a reason to open it.

## Five sentences that will come up, and what is inside them
**"It will only take five minutes."** For the one who asks, it will. For the one who answers, it is five minutes plus the time it took to get back to what they were doing. Answer with the list: "noted, it goes out on Thursday". If it really takes five minutes, Thursday settles ten of them in one go.

**"The director asked for it."** Sometimes he did. Sometimes he made a remark in the corridor. Ask him directly what he does with the number, respectfully and once only. Many board requests die at that question, and the director is often the most relieved.

**"If I teach them, they will get it wrong."** They will, at first. Bianca's sentence is care, and it is fear as well. Agree on what may go wrong without harm, and start there.

**"But someone may need that dashboard."** They may. That is why there are thirty days hidden and six months archived. The sentence is good for postponing the deletion, and not for postponing the question.

**"It is the shops' fault, they never learn."** Go back to Tory: the reason most often given is the clock. A shop that asks 14 times is telling you where the missing information lies. It is the cheapest consultancy the team will receive this year.

None of the five is ill will. Each protects something of value: the relationship, the hierarchy, the quality, the caution, the pride. Answer what it protects, and the sentence loses its strength.

## How to know the way out is working
| A signal that misleads | A signal that counts |
|---|---|
| Fewer requests | Fewer **repeated** requests, with the rare ones steady or rising |
| Bianca's share fell | Igor solved two alarms of the kind only she knew |
| The page had 60 visits | The shops that opened it stopped asking |
| The team says things are better | An improvement went live, and someone outside noticed |
| We closed ten dashboards | Nobody asked for any of them back, and the hours went elsewhere |

The first row has a catch. Fewer requests is also what happens when the shops **give up** on the team. The difference is in the rare ones. If the price study, the difficult request, has stopped arriving too, the counter was not cured. It was abandoned.

## When the counter is the contract
There are teams created to serve: customer support, a hospital's statistics, a local authority's data. To tell them that serving is a trap is to be in the wrong lesson. For them, three swaps.

The target stops being "fewer requests" and becomes "fewer **returns** per request". Reserved time is smaller, perhaps a day a fortnight, and goes to the collection of answers. And merit changes its name: the best month is the one in which someone asked something that had never been asked, and was well served.

The library's reference desk lives like that. Nobody says it has fallen into a trap.

# quebre
## A country measured the avoidable request and gave up
This lesson's idea has already been public policy. In England, in 2008, the government asked local authorities to count **avoidable** contact: the call to make sense of a badly written letter, the repeated visit, the "where is my request?". It became a national indicator, number 14. The councils began measuring in October and were to send the first result the following April [@walley2019, p. 6].

In March 2010 the indicator was withdrawn, without fanfare. The public reason was technical: the cost and difficulty of collecting it. Those who studied the case add that some staff were reluctant to report the right number and that there was doubt about what the councils gained from it [@walley2019, p. 6-7].

The idea's own author, John Seddon, criticised continuous measurement. For him the count is a **snapshot** for finding defects in the system. Sent upwards every month, it makes people look after the report and not the defect. The researchers agree: it serves for diagnosis and does not serve as a target [@walley2019, p. 10-11].

Translate that for Goodwood Furniture. "62% on one-off requests" is an excellent snapshot. "Target: 40% by June" is an invitation to call a request a project. The number falls, and the week stays the same. Count for two weeks, mend things, put the spreadsheet away. Count again in three months.

::: limite Where the large percentages come from
Seddon wrote that failure demand runs from 20% to 60% in financial services and can exceed 80% in local authorities and police forces [@walley2019, p. 3]. These are claims by the person who created the method and offers it. The study that quotes them calls them bold. Use his **question** in your team. Do not use the percentage.
:::

## The tool that exists for the inspection
José Eduardo Xavier studied the use of data analysis in eight Brazilian organisations, in a doctoral thesis at the Federal University of São Carlos. One of them was a court. There, once a year, the team extracted data from **five** different databases, corrected mismatches by hand and produced the reports requested by Brazil's National Council of Justice. The use of analysis was limited to meeting that request [@xavier2018, p. 138, 193].

By the access log, the tool was in use. It even had a very important audience. And those who worked there hardly used it to decide. The author reports one exception: the redistribution of staff among the courts, done with data, and also because of a rule from the council [@xavier2018, p. 193].

It is a fourth situation, next door to the unused tool: the **accountability tool**. It should not be closed, because the obligation is real. The mistake is to stop there. The heavy work, gathering and correcting five databases, has already been paid for. What is missing is a question from the house itself: "which decision of ours would fit into the same data?".

The same thesis holds the contrast. In other organisations the dashboards were on the walls, the operation was trained to read them, and decisions passed through them [@xavier2018, p. 193]. The tool was similar. What changed was what the managers did with it in front of others. It is a case study, with interviews, and it does not compare results.

## Why projects like this are born
If the dashboard with no audience is so common, someone ought to learn. Two explanations help, and neither speaks of incompetence.

**The conversation at the start is missing.** A survey of 112 experts from eleven industries asked why data projects disappoint. The reason most often given was not understanding the business context and what people need. After that came the quality of the data and access to it [@ermakova2021]. It is the opinion of those who work in the field, and those who work in the field tend to blame the other side. Even so, the order of the reasons matches Lourdes's scene: nobody had requested "Forecast".

**Asking for information and displaying it has a value of its own.** Martha Feldman and James March noted, in 1981, that organisations gather more information than they use and go on asking for more. The use of information, they say, is tied to social norms and is highly symbolic [@feldman1981]. A dashboard on the meeting-room screen says "we are serious", even if nobody reads it. The reading for our case is the lesson's: when the dashboard's job is to **seem**, measuring visits gives offence. Find that out before proposing its closure in front of whoever displays it.

## Self-service moves the work somewhere else
The way out most often sold for the counter is to give people the tool. The gain can be large, and the sum tends to hide one side.

The Lund dissertation describes why the promise attracts. In the old arrangement a few specialists receive everyone's requests, and each new question starts the round again from the beginning, as on a merry-go-round. The more people want to decide with data, the more slowly it turns [@gustavsson2022, p. 8]. Tory shows the other side of the counter. People ask someone to do it because they have no time, and not because they do not know it can be learnt [@tory2023, p. 11].

Imagine the manager of shop 7. Before, she sent a message and waited a day. Now she goes into the tool, chooses the filters, doubts the result, exports it to the spreadsheet and spends forty minutes. The data team saved an hour and a half. Forty managers spent twenty-six. Nobody added it up.

This does not condemn self-service. It calls for a sum with **both columns** and a criterion for dividing: what is asked every week, in the same form, can go to the page. What is asked once a quarter, by someone from another field, stays with people. The whole subject is in [aula:plataformatime].

## What if a machine answers at the counter?
The new version of self-service is an assistant that receives the question in plain language and returns the number. It answers quickly, at any hour, without complaining. Read that sentence with the definition of a trap beside it.

The four people in the 2026 study raised doubts. One fears that each person will come to have **their own** view of the data and that meetings will grow longer. Another notes that each request may give a different result, and that it would be hard to trust any one version [@an2026, p. 5]. These are the opinions of four people about something they were not yet using in earnest. They are worth having as questions.

The lesson's question is this: does the assistant **count** what it is asked? If it does, it is the best counter there has ever been, because it never forgets a tally mark. If it does not, it hides the repetition better than Farida, who at least laughed about it. And it always answers the compromised question. The one underneath, it rarely asks.

## Four ways of getting out wrong
Every trap has a way out that is another trap.

| Fleeing from | You fall into | How to recognise it |
|---|---|---|
| Counter | **Fortress**: a 20-field form, an answer in a month | The shops hire an analyst of their own |
| Hero | **Everyone knows a little**: nobody solves the difficult case | Repair time doubles and does not come back down |
| Idle tool | **Nothing ventured**: only what was requested gets built | A year without a single new question |
| All three | **Reorganisation**: six months of rearranging, no delivery | The plan is more detailed than the result |

The first is the most frequent and the hardest to see from inside, because it is comfortable. The team breathes, the queue vanishes, and the sales department now has three spreadsheets nobody knows about. The second appears when sharing is mistaken for **diluting**: Igor and Farida need real cases and someone beside them, and not a presentation. The third deserves an explicit defence. "Forecast" was a mistake of process, and the will to propose something nobody requested is precious. Give it a size: two weeks, one person who wants to try it, a date to stop.

::: debate Is it worth persisting with dashboards?
**It is.** Ron Berman and Ayelet Israeli studied more than 1,500 online shops that adopted a descriptive dashboard. Weekly revenue grew by **4% to 10%**, and the gain went to those who **used** it [@berman2022]. An open dashboard can pay very well.

**It depends, and little is known.** In the case of the clinics, opening the dashboard bore no relation to improving [@twohig2019]. In English health services, a quality dashboard was set aside where there was already more current local data, and setting it aside was a sensible decision [@alvarado2021].

**What separates the cases.** In the online shop, whoever reads the number also changes the price, the advertisement and the page, on the same afternoon. In the clinic, between the number and the improvement there are appointments, staff and patients. The dashboard helps those who **can act**. Before building, ask what the person can change by Friday. The discussion of measured effects continues in [aula:execpainel].
:::

## The request that jumps the queue without asking leave
Every rule in this lesson meets, in its second week, an important person in a hurry. What happens there decides whether the rule exists.

Kross and Guo name what is at stake: whoever asks usually has **more power** than whoever analyses. One of the people they heard describes trust as a balance. It builds up with right answers and is spent on the day you have to say "this cannot be done" [@kross2021, p. 10-11]. Seven of the ten told something similar.

If the balance belongs to each analyst, the newest person can never say no. The way out is to change whose account it is. The exception belongs to Lourdes, and its price is in plain sight: "I will do it today, and the delivery-time page slips by two days; do you confirm?". The question is not a barrier. It is an exchange, said aloud, by someone with the position to say it. And it is written down. Four exceptions in a month, all from the same department, are a subject for the meeting, and not a fault in the team.

Notice what this rule does for the manager of the distant shop. She too can ask for an exception, by the same path and in the same words. It is the only part of the system that does not depend on knowing someone.

## What each person loses when the trap ends
Getting out costs somebody, and the one who loses rarely says so.

- **Igor** loses the thanks. Every day fifteen people liked him. Now he works for three weeks on something nobody will see. Give the new work an audience: a demonstration, a name, a letter from someone who was helped.
- **Bianca** loses the place of the one who knows. The conversation with her is not about relief. It is about what comes next, with a date, and it is in [aula:heroi].
- **Farida** loses the calm of familiar work. Answering by heart is a rest as well.
- **The manager of the distant shop** loses the only contact she had with head office. For her, the weekly request was also a conversation. The page does not ask how the refurbishment is going.
- **Lourdes** loses the sentence "my team answers everything the same day", which she used in two reviews.

A change that does not acknowledge these losses meets a resistance nobody can explain. The new form "does not work". The page "has something odd about it". Nearly always, it is a sense of loss.

## What the studies in this lesson do not show
Taken together, the ground is thinner than the text may make it seem. The interviews with people who work with data add up to 20, 35, 10, 6 and 4 people. They describe well **how** things happen and say nothing about how often. Several used the researchers' own networks. Kandel heard mostly people in Northern California and warns that he did not measure how frequent anything was [@kandel2012, p. 2918].

The numbers with more weight, on demand and waiting, come from English public health. Patients are not shop managers. The bridge between the two is the lesson's.

We did not find in this search a study that measured the **three** traps together in data teams, nor one that tested a reserved day a week with a comparison group. The classification into three is a good tool for conversation. A team may have a fourth.

# agora
## Exercises, from the signal to the proof

::: exercicio 1. Trap or work?
Apply the four marks in the definition: (a) a support team closes 200 tickets a month, and the subjects change every month; (b) an analyst rewrites the same report every Monday, because the source changes format; (c) a tax specialist does the year's three tax analyses alone, with her leave up to date; (d) a dashboard for the audit has two visits a year.
:::

::: solucao
(a) Work. The queue teaches, because the subjects change; it remains to see whether anyone keeps what was learnt. (b) A counter trap with a single customer: each Monday is sensible, the praise is "it never fails", and Monday morning is the one that would serve to agree the format with the source. (c) Concentration, with risk, and no trap in sight: nothing there eats up the way out. A second person to shadow one of the three is worth having. (d) Neither trap nor problem. It is rare and necessary. Give it an owner, a date and a yearly test before the audit.
:::

::: exercicio 2. The price of reserved time
The shops would request 240 hours a month with an immediate answer, and 12 hours stop arriving per day of waiting. The team gives 240. (i) What will the wait be if 60 hours are reserved? (ii) Management accepts at most three days. What is the largest reserve? (iii) A page now answers 40 of the 240 hours. Redo (ii).
:::

::: solucao
(i) $W^* = (240 - 180)/12 = 5$ days. (ii) $c \ge 240 - 3 \times 12 = 204$: the reserve goes up to 36 hours. (iii) Now $D_0 = 200$, and $c \ge 200 - 36 = 164$. The reserve rises to $240 - 164 = 76$ hours, less the upkeep of the page. The page did more for the reserve than any speech: each hour of requests that disappears for good becomes a free hour with the **same** wait.
:::

::: exercicio 3. The thermometer
Four people answered 24 alarms in a month. One answered 10. (i) In a team of equals, the chance of someone getting 10 or more is 22%. What do you conclude? (ii) The following month, the same person answered 11 of 25. Does that change anything? (iii) You find out that she was on call for three of the four weeks of the first month. What now?
:::

::: solucao
(i) Nothing. One month in five would be like that by lot. (ii) It does. The question is no longer "did someone concentrate?" and has become "did **she** concentrate again?", which is far more demanding. In a team of equals, the same person topping the list twice is unusual. It is worth a conversation. (iii) The rota explains it. The question becomes one about the rota: why three weeks? Count on-call weeks, and compare each person's alarms per week.
:::

::: exercicio 4. Requests and hours
A team recorded: 40 requests for "delivery status", of 15 minutes; 12 for "margin by product", of 3 hours; 3 studies, of 30 hours. (i) Work out each one's share in requests and in hours. (ii) Which subject would you tackle first if the problem is interruption? And if it is lack of time? (iii) What would you **not** do with the studies?
:::

::: solucao
(i) That is 55 requests and $10 + 36 + 90 = 136$ hours. Delivery: 73% of requests and 7% of hours. Margin: 22% and 26%. Studies: 5% and 66%. (ii) Interruption: delivery, with an open list of statuses. Time: margin, because it repeats **and** weighs; a definition and a page may give back part of the 36 hours. (iii) I would not treat them as waste for being two thirds of the time. They are probably the most valuable work. I would ask whether all three were used in a decision. If they were, the good news is that the team spends 66% of its time on what matters.
:::

::: exercicio 5. Proof
A team has two queues: repeated requests, which a page eliminates for good, and rare requests. Show that, in the lesson's model, eliminating $r$ hours of repeated ones and **keeping** the same wait frees exactly $r$ hours. Then show that, if the team keeps the same hours at the counter, the wait falls by $r/\beta$ days and nothing is freed. What does this say about the day after the launch?
:::

::: solucao
Without the repeated ones, $D_0$ becomes $D_0 - r$. To keep the wait at $W^*$, the counter needs $c' = D_0 - r - \beta W^* = c - r$ hours. That frees $r$. If the team keeps $c$, the new wait is $(D_0 - r - c)/\beta = W^* - r/\beta$ (as long as it is positive), and all $c$ hours are still consumed.

Both results start from the same page. What decides is a choice made **on the day of the launch**: either someone takes the $r$ hours away from the counter, or the queue receives them back as faster answers. The second path is pleasant, earns praise and leads back into the trap. Agree the withdrawal before launching.
:::

::: exercicio 6. Rewrite
"Our team is a benchmark for agility: 98% of requests answered within 24 hours! And, thanks to Talita's dedication, we launched 14 dashboards this quarter." Point out what the sentence hides and write another, in no more than five sentences.
:::

::: solucao
**It hides:** how many requests were the same one; who made them; what was not done; whether anyone opened the 14; and that "Talita's dedication" is a risk with a name.

**One version.** "We answered 210 requests, and 90 were three repeated questions. Two of them already have a page, and the third is waiting for a definition from finance. Of the 14 new dashboards, five are used every week; the others have a conversation booked by the 20th. Talita made eleven of them, and from this month Caio works with her. Next quarter we want to answer less and launch less."
:::

::: exercicio 7. Self-service in two columns
A page saves the team 1.5 hours per request. Whoever uses it spends 20 minutes more than they spent asking. There are 14 requests a month, and the convenience takes the lookups to 60 a month. (i) How many hours does the company gain or lose? (ii) Are the 46 new lookups waste? (iii) How would you find out?
:::

::: solucao
(i) The team saves 21 hours. The shops spend $60 \times 20$ minutes, 20 hours. The balance is one hour, before two of upkeep: the company **loses** an hour a month. (ii) The sum cannot tell. Before, those questions were not asked, because asking was expensive. Some may have prevented a wrong purchase. (iii) Choose ten new lookups and ask those who made them: "what did you do next?". If three of the ten changed a decision, the lost hour is cheap. If none did, the page is serving as a distraction, and twenty minutes times sixty is a lot of shop time.
:::

::: exercicio 8. The case
Cooperativa Rio Claro, fictional, sells dairy products and has five people in data: Noemi (manager), Dário, Selma, Yuri and Paola. The board wants to "fix the team's slowness" and proposes buying a tool with an assistant that answers questions. You receive:

- 420 hours in the month: 250 on requests, 60 on alarms, 80 on dashboard upkeep, 30 on improvements.
- 48 dashboards. 11 were opened by someone in the last 60 days. One of them, "Batch recall", has never been opened. It is there in case of contamination.
- 52 requests. "Litres by producer" appeared 20 times, at 45 minutes each. Three versions of the number are in circulation, because the field team counts rejected milk and finance does not.
- Alarms: 32 in the month. Dário 12, Selma 9, Yuri 8, Paola 3. Paola joined six weeks ago.
- Selma made 40 of the 48 dashboards. She is on leave from next month, for five months.
- A survey of the departments gave the service a score of 9.1.
- The tool's supplier promises to "reduce requests by 70% in 90 days".
- In six weeks the peak season begins, and requests double.

Write, in no more than two pages: (1) which traps exist and which do **not**, with the evidence; (2) what to do before Selma's leave; (3) what to do with the 48 dashboards; (4) what to answer about the tool; (5) what to tell the departments; (6) which numbers to take to the board in three months, and what they do not prove.
:::

::: solucao
**There is no single answer.** A good one arrives at something like this.

**(1) Traps.** Counter, yes: 60% of the time on requests and 7% on improvements. The score of 9.1 confirms it instead of denying it: praise is part of the definition. Unused tool, yes, and it is the most expensive: 80 hours of upkeep, 19% of the month, with 37 dashboards not opened recently. Hero **on alarms**, no: Dário has 12 of 32, 38%, and among four people that is compatible with chance, all the more so with a newcomer. Hero **on dashboards**, yes, and nobody mentioned it: Selma made 83% of them.

**(2) Before the leave.** Do not ask Selma for forty explanations. Choose with her the three or four dashboards the peak season uses, and have Yuri mend one of them with her beside him. Record the reasons behind the definitions. Do not contact her during her leave. Put that in writing, because someone will want to.

**(3) The 48.** Set "Batch recall" apart: it stays, gains an owner and a **test** before the season, since nobody knows whether it works. Fill in the record for the other 36. Hide those with no audience, with a button to bring them back. Delete nothing until the season ends. The target is in hours, and not in dashboards: from 80 to 50.

**(4) The tool.** "Not now", with the reason. The three versions of "litres by producer" would make the assistant give three numbers with the same confidence. The definition comes first and does not depend on a supplier. Ask the seller for the sum behind the 70%: in which companies, measured how, with which definitions ready. Reopen the conversation after the season.

**(5) To the departments.** The definition agreed between the field team and finance, with both sums visible (delivered and accepted). The litres page in three weeks. During the season, the answer to other requests takes a week. And a request: "tell us what you have stopped asking".

**(6) In three months.** Upkeep hours; repetitions of "litres by producer"; how many dashboards were mended by someone who did not make them. They do not prove that the team got better: the season changes everything, and the fair comparison is with last year's season, if there are records.

**Marking criteria.** More marks for those who: do not call Dário a hero; notice that Selma is the hidden concentration; protect the dashboard that was never opened; see that "litres by producer" is 15 hours, 6% of the time spent on requests, and **still** tackle it first, because of the three versions; respect the leave; read the 9.1 with suspicion. **Marks are lost** by those who buy the tool to "gain time", who close 37 dashboards in a week, who propose hiring for the counter without mentioning reserved time, and who present the drop in requests after the season as a result.

**A different, defensible answer.** Someone may propose freezing everything until the season ends and securing only Selma and the batch recall. In six weeks, with the team at its limit, that is prudent. It has to come with the date on which the change begins and the name of whoever will ask for it.
:::

## A research project that fits into a semester
**Question.** Does reserving a day a week reduce repeated requests without driving away the rare ones?

**Design.** Between six and ten data teams, in more than one company. Each begins the reserved day on a date **drawn by lot**, and those that wait serve as the comparison.

**Data.** The text of the requests, without names, classified as repeated or rare by two people who do not know the date of the reserve. Measure how far they agree. Add the wait and the abandoned requests, by department.

**Threats.** Teams that agree to take part may already have a manager who protects them. The classification may drift over time. And a fall in requests may be people giving up: that is why the rare ones are the main outcome, and not the repeated ones.

**What would make a difference.** If the repeated ones fall and the rare ones stay, reserved time works as the lesson suggests. If both fall together, the lesson is wrong on an important point, and the team has built a fortress.

# lembrar
## What is firm, what is reasonable and what is still to be measured
- **Firm, within the model:** while there is a queue, the counter consumes every new hour; reserved time only exists if it is taken out first; with no end date, upkeep grows without limit; a page with low take-up never pays for itself.
- **Firm, by calculation:** with three people and 30 alarms, the 40% threshold lights up in half of the months of a team with no hero at all.
- **Described in interviews:** dashboard users ask someone to do it, for lack of time; those who serve feel flooded; there is always a question under the question; knowledge about data travels by word of mouth.
- **Measured in another sector:** opening a quick service created new demand; keeping slots for emergencies turned ordinary requests into urgent ones.
- **This lesson's inference:** the cycle among the three, the five-minute record, the triage, the closure in five steps.
- **Not found in this search:** a reliable measure of how many dashboards lie unused in companies, and a test of the reserved day a week.

## The underlying debate: serve or build?
**Serve.** A data team exists so that other people can decide better. When it stops listening to them, it builds for itself. "Forecast" was born like that.

**Build.** An answer helps one person, once. A definition helps everyone, for years. Whoever only answers never gets to the definition.

**What the argument hides.** The two activities need each other. The queue is the best research on what to build, and what gets built is the only way for the queue to change. Trapped teams did not choose to serve too much. They lost the **link** between the two: the tally mark that becomes a task.

## Three open questions
::: aberto How many of a company's dashboards still serve a decision?
The estimates we found come from memory and differ by 50 points [@an2026, p. 4]. **Question:** in several companies, what share of the collection had at least one decision tied to it in a year? **Data:** the access log plus a sample of conversations. **Threat:** those who agree to open the log may already look after the collection. The rarely used library counts as use, and that has to be defined beforehand.
:::

::: aberto Were the questions that give up good ones?
The model says how many vanish, and not which. **Question:** when the wait grows, who stops asking? **Data:** requests by shop and by role, before and after, and a conversation with those who stopped. **Threat:** those who gave up leave no record. Look for the silence, and not for the complaint.
:::

::: aberto Does an assistant that answers at once shrink the queue or multiply it?
The case of the clinics suggests the second answer, in another sector [@walley2019, p. 7]. **Question:** after an assistant arrives, how many questions are new, how many are repeated and how many become decisions? **Data:** the record of the conversations, with consent. **Threat:** in the first months, people ask in order to test it.
:::

## What would make this lesson change its advice
- A study with a comparison group showing that teams that answer the same day, with no reserved time, improve as much as those that reserve it.
- Proof that demand for data answers does **not** grow when the wait falls.
- Evidence that closing dashboards makes departments trust the team less than keeping twenty idle ones does.

## For Monday
1. For two weeks, put a tally mark beside each repeated subject. Add up requests **and** hours.
2. Put two months of alarms together. Compare the largest share with the threshold for the size of your team, and look at the rota before speaking of a hero.
3. Open the access log. For each dashboard with no visits in 60 days, write down the audience and the decision. If both lines stay empty, book the conversation.
4. Choose a question with three tally marks. Agree the definition before building the page.
5. Ask management for a day a week and state the price in days of waiting.
6. Give the next dashboard a review date before it is born.
7. At the next request, ask: "what do you do right after receiving this?".
