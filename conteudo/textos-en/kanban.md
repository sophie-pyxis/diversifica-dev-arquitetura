# ideia
## The factory card gave an order; the office card tends to give news
The Japanese word *kanban* can be translated as card or signal. At Toyota it named a piece of paper with power. Wallace Hopp and Mark Spearman describe the classic version, with two cards. Whoever needs parts takes a box away. The card that was in it is released and goes to a board. Only then may the previous stage produce another box like it. With no free card, no material or no idle machine, nobody produces anything [@hopp2004].

The article that introduced the system in English came out in 1977, signed by Sugimori and three others. They sum it up in two ideas: make what is needed, when it is needed and in the quantity needed; and respect people, who take part in running and improving their own workshop [@sugimori1977]. The title joins the two, and the second is hardly ever mentioned when somebody buys board software.

Notice the difference from Tereza's board. The card for Third Street moves forward and **reports** what has happened. The factory card goes backwards and **authorises** what will happen. Many teams adopt the first and call it by the name of the second.

```svg alt="At the top, a box of parts goes from the maker to the user, and the card comes back as an order to make another. At the bottom, a card goes from doing to done because someone moved it" legenda="Compare the yellow arrow at the top with the board below. The factory card comes back and authorises work. The office card moves forward and only informs, unless the team adds an entry rule."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">In the factory, the card commands</text><rect x="14" y="44" width="120" height="54" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2" /><text x="74" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">maker</text><rect x="266" y="44" width="120" height="54" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2" /><text x="326" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">user</text><path d="M134 60H256" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M262 60l-10 -6v12z" transform="rotate(0 262 60)" fill="#94a3b8"/><text x="199" y="52" font-size="15" fill="#a9b7c6" text-anchor="middle">box of parts</text><path d="M266 86H144" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M138 86l-10 -6v12z" transform="rotate(180 138 86)" fill="#facc15"/><text x="199" y="108" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">card: make another</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 86H140"/></circle><text x="200" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">No card, no production.</text><path d="M14 156H386" stroke="#334155" stroke-width="2" stroke-dasharray="5 6"/><text x="200" y="184" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">In the office, the card reports</text><rect x="14" y="200" width="120" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="74" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">doing</text><rect x="266" y="200" width="120" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="326" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">done</text><path d="M134 227H256" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M262 227l-10 -6v12z" transform="rotate(0 262 227)" fill="#94a3b8"/><text x="199" y="217" font-size="15" fill="#a9b7c6" text-anchor="middle">someone moved it</text><text x="200" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">The card says what has happened.</text><text x="200" y="308" font-size="15" fill="#a9b7c6" text-anchor="middle">The rule that permits a start is missing.</text></svg>
```

Both functions are useful, and they need different care. A board that informs has to be true. A board that authorises also has to be obeyed. This lesson stays with the first function: what a board has to show to deserve trust. The second, controlling how much work may start, belongs to [aula:wip].

## One word names four things
Many arguments about Kanban are between people who are talking about different objects.

| Sense | What it is | Who uses it | Question it answers |
|---|---|---|---|
| Card | Permission to produce or to move | Production engineering | May I make one more box? |
| Production system | Stages in series, with a limited quantity between them | Operations research | How much stock sits in between? |
| Strategy for flow | Three practices and four measures for any work | The Kanban Guide | What is moving, stuck and ageing? |
| Board with colours | A signal that a stay has passed the expected time | Brazilian public hospitals | Who has been here too long? |

The second sense has a dry definition. For Hopp and Spearman, a kanban system is at heart a serial line with blocking: if the next stage is full, the one before it stops [@hopp2004].

The third is the one in the guide that the first pass used. John Coleman and Daniel Vacanti define it as a strategy for optimising the flow of value, with three practices that work together, and trace its use in office work to a team at a company called Corbis in 2006 [@guide2025].

The fourth surprises people who come from technology. In the teaching hospital that Nara Silveira studied for her doctorate, in the far south of Brazil, "Kanban" is the name of a board with colours. Green is a patient whose stay fits the reference time in the table of the public health system. Yellow goes up to twice that. Red is beyond it [@silveira2024, p. 50-51]. No card comes back and no production is authorised. The board shows **age**, which is exactly what the council's board was missing.

::: definicao Flow board, in this lesson
A shared representation of work in which (1) every open item appears once, (2) an item's position says what it is waiting for now, (3) it is written down what has to be true for it to change position and (4) anyone can see how long ago it started. A board without point 2 is a to-do list. Without point 3, it is a collection of opinions. Without point 4, it is a photograph with no date.
:::

The definition belongs to this lesson. It is narrower than the guide's, which also requires a way of controlling the quantity in progress and a service level expectation [@guide2025]. It was cut down to isolate the question here: what makes a board **show** things.

## The card was the cheap part of an expensive system
The story is usually told like this: Taiichi Ohno saw a supermarket, where the shelf is refilled when somebody takes a product, and put cards in the factory. The middle is missing. A small shelf forces you to produce in small batches, and every change of batch stopped the press. In 1945, setting up a large press took two to three hours. In 1962, 15 minutes. By 1971, some took 3 [@hopp2004].

It took more than twenty years of work on machine set-up for the card to have something to command. Visitors to the factory in the 1980s saw the paper, which was visible, and took the paper home. Hopp and Spearman report that in a 1990 interview Ohno even said the company chose misleading words on purpose, so that the rest of the world would be slow to understand [@hopp2004]. True or a boast, the result was the same: the part that got copied was the part people could see.

The parallel with the council is direct. The tape on the wall cost one morning. What got the inspections moving was the inspector's fixed slot, and that cost a negotiation. **The board shows where to pay. It does not pay.** A team that puts up the wall and changes no wait in two months has an expensive portrait.

## Why seeing changes what people think
Tereza already had all the information. Reading six reports was enough. Even so, only after the tape went up did the team stop asking for more people. What did the board add, if no fact was new?

Jill Larkin and Herbert Simon gave the classic answer in 1987. They compared texts and diagrams that hold the **same** information and asked what it costs to use it. Text is a sequence. A diagram is organised by location. So the things a conclusion needs tend to sit together, in one spot, and facts that you would have to work out from the text appear in the open [@larkin1987].

On the council's board, "four of the six are waiting for somebody outside" was implicit in the sheet. To get there, you had to read six sentences, classify each one, hold the count in your head and add up. On the wall, you see it. The work of classifying was done once, by one person, and everybody else receives it ready.

The article's own title carries a "sometimes". The gain depends on the reader having the right operations for that drawing [@larkin1987]. A colour whose meaning nobody remembers costs more than a word.

## Splitting a column is only worth it when the decision changes
We can now say precisely when a new column helps. Think of a state of the world $s$, which a person does not fully know, and a set of possible actions. A board is a **partition** of the states: it says which group the item is in, and not which exact state. "Doing" puts repair, waiting for a part and waiting for an inspection in the same group.

::: teorema A finer partition is never worth less, and is worth more only if it separates decisions
Let $u(a, s)$ be the gain of action $a$ in state $s$, and $V(\mathcal{P})$ the expected gain of somebody who sees the group and picks the best action. If $\mathcal{Q}$ splits groups of $\mathcal{P}$, then $V(\mathcal{Q}) \ge V(\mathcal{P})$. The two are equal when, in each group of $\mathcal{P}$, one action is optimal in all the parts it was split into.
:::
::: demonstracao
Take a group $B$ of $\mathcal{P}$, split into $B_1, \dots, B_k$. Write $U_i(a) = \sum_{s \in B_i} p(s)\, u(a, s)$. Somebody who sees only $B$ picks one action for the whole group and gains $\max_a \sum_i U_i(a)$. Somebody who sees the part picks one action for each and gains $\sum_i \max_a U_i(a)$. For any fixed action $a$, $\sum_i U_i(a) \le \sum_i \max_{a'} U_i(a')$, because each term on the left is at most the one on the right. It holds for the best $a$ too. Adding over the groups gives the inequality.

If one action $a^*$ is optimal in all the parts of $B$, then $\sum_i U_i(a^*)$ is already $\sum_i \max_a U_i(a)$, and the two sides are equal.
:::

The theorem assumes that looking is free. On a real board, every column costs: somebody moves the card, somebody settles the doubtful case. The practical rule comes from the second half: **create a column when the person looking would do something different on seeing the item there**. "Needs a part" and "needs inspection" call for different telephone calls. "Ladder up" and "ladder down" do not change what Tereza does, however true they may be.

```svg alt="Six items of three shapes mixed in one box. Below, three boxes with two items of each shape, and the name of who can act" legenda="The shape shows the reason for the wait. At the top, the reasons are mixed and a person chooses one action for all. Below, each box points to a different action. That difference is what pays for the new column."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">One column, three reasons mixed</text><rect x="14" y="42" width="372" height="62" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><circle cx="52" cy="73" r="13" fill="#34d399"/><rect x="99" y="61" width="24" height="24" fill="#facc15"/><rect x="158" y="61" width="24" height="24" fill="#facc15"/><path d="M229 59l14 26h-28z" fill="#c084fc"/><circle cx="288" cy="73" r="13" fill="#34d399"/><path d="M347 59l14 26h-28z" fill="#c084fc"/><text x="200" y="128" font-size="15" fill="#fb8b8b" text-anchor="middle">from here, a single action for all six</text><rect x="14" y="148" width="118" height="72" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2" /><circle cx="50" cy="184" r="13" fill="#34d399"/><circle cx="96" cy="184" r="13" fill="#34d399"/><text x="73" y="242" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">repair</text><text x="73" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">more hands</text><rect x="141" y="148" width="118" height="72" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><rect x="165" y="172" width="24" height="24" fill="#facc15"/><rect x="211" y="172" width="24" height="24" fill="#facc15"/><text x="200" y="242" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">part</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">Purchasing</text><rect x="268" y="148" width="118" height="72" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" /><path d="M304 170l14 26h-28z" fill="#c084fc"/><path d="M350 170l14 26h-28z" fill="#c084fc"/><text x="327" y="242" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">inspection</text><text x="327" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">inspector</text><text x="200" y="290" font-size="15" fill="#34d399" text-anchor="middle">each column says who to ring</text></svg>
```

This also explains why one team's good board does not suit its neighbour. The available actions are different. Copying columns is copying the decisions of whoever invented them.

## What a flow board gets confused with
- **A to-do list.** It says what is left to do. It does not say what is stuck, or why.
- **A schedule.** It says when things should happen. The board says where they are. One does not correct the other.
- **A dashboard.** It sums up many items in one number. The board shows each item, and so lets you act on one of them today.
- **A sprint board.** [aula:scrum] starts each cycle with a set of items and empties it. The flow board never starts again: a wait crosses the end of the month and stays in view.
- **A value stream map.** It reconstructs, from time to time, the whole path of a request and how much of it is waiting. That is the subject of [aula:vsm]. The board follows today's items.

# imagine
## Where the workshop is right, and what the tags leave out
**Where it is right.** The tag hangs on the bicycle. Information and object travel together, and nobody has to open another place to find out. Office work does not have that advantage: a street lamp repair, a contract or a text does not hang anywhere. The card is a stand-in, and a stand-in can get left behind. The bicycle leaves the shop and the hook empties itself. The lamp lights up and the card stays where it was until somebody remembers.

**Where it misleads.** In the workshop, whoever reads the tag can usually act. On a team's board, the "waiting for approval" card may hang in a room the customer never enters. The queue became visible to the people who already knew about it.

**What it hides.** The tag "waiting for approval" charges the delay to the customer. Perhaps she never got the quotation. Perhaps she got it and did not understand it. Every waiting tag points at somebody, and whoever writes the tag chooses at whom. In the council's story, the card said "needs a part", Purchasing looked slow, and the order had arrived incomplete. Before you publish a column that carries another department's name, show that department the column.

# preveja
## The average of what has finished always misleads in the same direction
The first pass showed a report with the sentence "the team solves everything in two and a half days". The error is not that month's bad luck. It has a direction.

Suppose that the 20 jobs in the challenge list all start on the same day. By the tenth day, 17 have finished. Their average is $101/17 \approx 5.9$ days. The three that remain will take 14, 19 and 26. The true average, over all of them, is 8. Whoever does the sum on the tenth day is two days too low, with nothing wrong in the arithmetic. The quick ones finish first **because** they are quick, and they enter the average first.

::: teorema The average of those already finished never exceeds the average of all
Take $n$ items that started together, with durations $d_1, \dots, d_n$. At time $t$, let $m(t)$ be the average of the durations that are at most $t$. If at least one has finished, $m(t) \le \bar d$.
:::
::: demonstracao
Split the items into two groups: the $k$ with $d_i \le t$ and the $n-k$ with $d_i > t$. The average of the first group is at most $t$. That of the second, if it exists, is greater than $t$. The overall average is a weighted average of the two, with weights $k/n$ and $(n-k)/n$, so it lies between them. It is therefore greater than or equal to that of the first group.
:::

Statistics calls this problem **censoring**: the observation ended before the event did. Its remedy is well known, and the pocket version fits on a board. Never publish the time of what has finished without putting beside it the age of what is still open.

## Open items look worse than they are
There is an opposite error. Looking at the wall, many people take fright: "everything here is old". That impression has a direction too, and the reason is a lovely one.

A team in a steady rhythm replaces each finished job with another, and the durations are those of the same list. Somebody walks into the room on any given day. Which job does that person find open? A 26-day job stays on the wall for 26 days. A 2-day job, for two. The visit is 13 times more likely to land on the first.

```svg alt="Four rows of bars with different durations. A vertical line, today, cuts four bars, and three of them are among the longest" legenda="The red line is the day of the visit. A long bar takes up more days, so it is more likely to be cut. That is why open items look worse than the average, even when nothing has changed."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Look at the board today, see the slow ones</text><rect x="24" y="52" width="52" height="18" rx="4" fill="#33506f"/><rect x="84" y="52" width="46" height="18" rx="4" fill="#33506f"/><rect x="138" y="52" width="150" height="18" rx="4" fill="#facc15"/><rect x="296" y="52" width="62" height="18" rx="4" fill="#33506f"/><rect x="24" y="84" width="218" height="18" rx="4" fill="#facc15"/><rect x="250" y="84" width="40" height="18" rx="4" fill="#33506f"/><rect x="298" y="84" width="60" height="18" rx="4" fill="#33506f"/><rect x="24" y="116" width="60" height="18" rx="4" fill="#33506f"/><rect x="92" y="116" width="186" height="18" rx="4" fill="#facc15"/><rect x="24" y="148" width="44" height="18" rx="4" fill="#33506f"/><rect x="76" y="148" width="60" height="18" rx="4" fill="#33506f"/><rect x="144" y="148" width="46" height="18" rx="4" fill="#33506f"/><rect x="198" y="148" width="60" height="18" rx="4" fill="#facc15"/><rect x="266" y="148" width="90" height="18" rx="4" fill="#33506f"/><path d="M222 40V182" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><text x="222" y="202" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">today</text><rect x="24" y="222" width="22" height="16" rx="3" fill="#facc15"/><text x="54" y="236" font-size="15" fill="#e6edf3" text-anchor="start">open today</text><rect x="24" y="250" width="22" height="16" rx="3" fill="#33506f"/><text x="54" y="264" font-size="15" fill="#e6edf3" text-anchor="start">finished before or starts later</text><text x="200" y="290" font-size="15" fill="#a9b7c6" text-anchor="middle">Each bar is an item; its length is the duration.</text></svg>
```

The queueing notes by Ivo Adan and Jacques Resing do the general sum. The chance of meeting a duration $x$ is proportional to $x$ and to how often it occurs, and the part that has already gone by, at the moment of the visit, averages $E[D^2]/(2E[D])$ [@adan2015, p. 70-71]. In the notes the subject is the time that **remains**; by symmetry, the time already elapsed has the same average.

::: exemplo With the 20 jobs in the list
The average duration is 8 days. The average of the squares is 96.1. So:

- the average total duration of the jobs somebody finds open is $96.1/8 \approx 12.0$ days, and not 8;
- their average age, at that moment, is $96.1/16 \approx 6.0$ days.

Nothing got worse. It is the same team, with the same list.
:::

The two effects pull in opposite directions. The average of what has finished, over a short observation, is optimistic. The collection of what is open is pessimistic. An honest board shows both numbers and says whom each one speaks of.

## Brazil's courts publish both numbers, and they are far apart
The National Council of Justice, which oversees the Brazilian courts, measures both. In 2025, the cases that closed had lasted, on average, 2 years and 4 months. Those still open at the end of the year had already reached 3 years and 7 months [@cnj2026, p. 610].

Read only the first number, and you tell somebody that their case takes a little over two years. Read only the second, and you conclude that cases are getting slower. The sum above shows that such a gap can exist with no decline at all, provided that durations vary a great deal. If they were all equal, the average age of the open ones would be half the duration. For the average age to be 1.5 times the average duration, as here, times have to be very unequal, with a group of cases that stays for many years.

The report points to where that group is. Take out suspended cases and enforcement proceedings, and the average for open cases falls to 1 year and 10 months [@cnj2026, p. 610]. A column that mixed different things was split, and the question changed from "why are the courts slow?" to "why are these cases stuck?".

The text also carries a warning that is rare in reports. When the backlog shrinks because old cases were decided, the time of the decided ones **rises**, while that of the pending ones falls [@cnj2026, p. 610]. Clearing the queue worsens the average of what came out. A manager who looked only at that indicator would punish the very month in which the forgotten were served.

::: limite What this reading assumes
The formula $E[D^2]/(2E[D])$ holds when arrivals and durations do not change over time. The backlog of the courts has changed size in these years. The comparison helps you to understand the direction and the order of magnitude, and not to estimate how court durations vary.
:::

## People outside the board are wrong for another reason
The last bad prediction is to think that the board answers people who take no part in it. A master's dissertation from the Federal University of São Carlos interviewed 10 people from six start-ups. They value seeing the bottlenecks. They complain that too much information on the board makes it hard to read, and several feel that they spend more effort than they should on keeping it up to date [@santos2022, p. 45-48].

These are ten people, all in technology and all working remotely. The finding does not generalise, and it still deserves a question in your team: are the people who gain from the board the ones who pay for it? If those who move the cards get nothing in return, the board ages, and the prediction that "now everybody will know" fails within weeks.

# rodar
## The same month, told by three boards
Tereza's team split the column in one morning. What it gained only shows over weeks. It is worth following an invented month, with round numbers, to see **when** each way of measuring notices a problem.

Two requests arrive each day. The team repairs 2 a day, and each repair takes one day. The inspector visits 2 a day, on the day after the repair. Everything moves. On the eighth day, half of the inspector's mornings go to another department. He now inspects 1 a day, and nobody says so.

- **The three-column board** shows "doing" growing by one item a day. It looks as though the team has slowed down.
- **The monthly report** adds up the time of what has finished. In the first days after the change, almost nothing shows, because the items coming out have not waited long yet.
- **The board with a "needs inspection" column** has 2 items on the seventh day, 3 on the eighth and 4 on the ninth. The repair column does not change.

```svg alt="Cumulative flow diagram with three rising lines: arrived, repaired and lit. The band between repaired and lit widens from the eighth day" legenda="Read it vertically: the height of each band is how many items are in that state. Arrivals and repairs rise at the same pace. Inspection starts rising at half the pace, and the yellow band swells. The numbers are invented."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The band that swells shows the queue</text><polygon points="44,246 61,237 78,228 95,220 112,211 129,202 146,193 163,184 180,176 197,167 214,158 231,149 248,140 265,132 282,123 299,114 316,105 333,96 350,88 367,79 384,70 384,79 367,88 350,96 333,105 316,114 299,123 282,132 265,140 248,149 231,158 214,167 197,176 180,184 163,193 146,202 129,211 112,220 95,228 78,237 61,246 44,246" fill="#1f5a49"/><polygon points="44,246 61,246 78,237 95,228 112,220 129,211 146,202 163,193 180,184 197,176 214,167 231,158 248,149 265,140 282,132 299,123 316,114 333,105 350,96 367,88 384,79 384,145 367,149 350,154 333,158 316,162 299,167 282,171 265,176 248,180 231,184 214,189 197,193 180,198 163,202 146,211 129,220 112,228 95,237 78,246 61,246 44,246" fill="#7a6312"/><polygon points="44,246 61,246 78,246 95,237 112,228 129,220 146,211 163,202 180,198 197,193 214,189 231,184 248,180 265,176 282,171 299,167 316,162 333,158 350,154 367,149 384,145 384,246 367,246 350,246 333,246 316,246 299,246 282,246 265,246 248,246 231,246 214,246 197,246 180,246 163,246 146,246 129,246 112,246 95,246 78,246 61,246 44,246" fill="#23406a"/><polyline points="44,246 61,237 78,228 95,220 112,211 129,202 146,193 163,184 180,176 197,167 214,158 231,149 248,140 265,132 282,123 299,114 316,105 333,96 350,88 367,79 384,70" fill="none" stroke="#34d399" stroke-width="3"/><polyline points="44,246 61,246 78,237 95,228 112,220 129,211 146,202 163,193 180,184 197,176 214,167 231,158 248,149 265,140 282,132 299,123 316,114 333,105 350,96 367,88 384,79" fill="none" stroke="#facc15" stroke-width="3"/><polyline points="44,246 61,246 78,246 95,237 112,228 129,220 146,211 163,202 180,198 197,193 214,189 231,184 248,180 265,176 282,171 299,167 316,162 333,158 350,154 367,149 384,145" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M44 40V246H388" stroke="#94a3b8" stroke-width="2" fill="none"/><text x="48" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">items added up</text><text x="216" y="266" font-size="15" fill="#a9b7c6" text-anchor="middle">days</text><path d="M333 105.19999999999999V158.0" stroke="#fff" stroke-width="3"/><text x="327" y="143.92000000000002" font-size="15" fill="#fff" text-anchor="end" font-weight="700">queue</text><text x="330" y="232" font-size="15" fill="#cfe2ff" text-anchor="middle" font-weight="700">lit</text><text x="200" y="290" font-size="15" fill="#facc15" text-anchor="middle">Yellow band: waiting for inspection.</text></svg>
```

This drawing is called a **cumulative flow diagram**. It counts, day by day, how many items have passed each point. The height between two lines is the number of items in that state. If items leave in the order they came in, the horizontal distance is the time each one spent there. The relation between the averages of these quantities is Little's law, with its proof and conditions in [aula:littleproc].

## The queue warns about the future; the finished item recounts the past
How late is each measure? We can work it out. Count the days from the change and call $k$ the number of days gone by. The day before, 2 items were waiting, and each one waited a day.

After $k$ days, $2k$ have joined the wait and $k$ have left. The queue holds $2 + k$ items. Whoever joins now leaves only after everybody ahead, at 1 a day. The wait will be about $2 + k$ days.

And the item leaving today? It is the $k$-th to leave since the change. Ahead of it were the 2 from the old queue. So it joined when $k - 2$ new items had arrived, that is, on day $(k-2)/2$. It waited $k - (k-2)/2 = 1 + k/2$ days.

$$ \text{wait of those leaving} = 1 + \frac{k}{2} \qquad\qquad \text{wait of those joining} = 2 + k $$

::: exemplo Ten days later
The job that has now been inspected waited 6 days. The one that has now joined the column will wait 12. The report, which knows only the first, is telling the truth about the past and half the truth about what Lúcia should say on the telephone today.
:::

The conclusion does not depend on these particular numbers. Whenever a stage loses capacity, the time of those leaving grows more slowly than the time awaiting those who join. The column count gets there first. It is the best argument for looking at the queue every day and at the report once a month.

## What age allows you to promise
The expectation from the challenge, 10 days with an 85% chance, holds for an item that **starts** today. Lúcia gets a different question: "the lamp in the square has been out for 9 days; when will it be ready?". The answer means looking at the past jobs that also went beyond 9 days.

In the list of 20, those that went beyond 9 days took 10, 14, 19 and 26. Out of four, one finished by the tenth. The chance of meeting the expectation fell from 85% to 25%, and nobody did anything wrong along the way.

| The item is already at | How many of the 20 went beyond | Finished within 10 days | Days still to go, on average |
|---|---|---|---|
| 0 days | 20 | 17 of 20 (85%) | 8.0 |
| 4 days | 15 | 12 of 15 (80%) | 5.6 |
| 7 days | 8 | 5 of 8 (63%) | 5.9 |
| 9 days | 4 | 1 of 4 (25%) | 8.3 |
| 10 days | 3 | none | 9.7 |

Read the last column from top to bottom. At first, each day that passes brings the end closer, as you would expect. After 7 days, the opposite happens: the older the item, the **more** there is to go. An old item is not a new item that has moved on. It is probably of another kind, and whatever holds it will not let go by itself.

This is the underlying reason for a board to show age. Age changes the forecast, and it changes what to do. At 4 days, wait. At 9, pick up the telephone.

::: limite Four jobs are four jobs
The 9-day row has four cases. "Twenty-five per cent" is too precise a phrase for so little data. The direction of the table is what you take away; the numbers, only after many dozens of items.
:::

## Setting up the first board in an afternoon
The plan below is this lesson's. Where a study stands behind a step, it is cited in the other parts.

1. **Choose one kind of item (15 min).** A job that somebody outside would recognise as a delivery. "Lamp lit" will do. "Buy screws" is a piece of an item.
2. **Mark the start and the finish (20 min).** Write the sentence: "it started when..., it finished when...". Argue about the odd cases now. This is where future reports become honest or not.
3. **List everything that is open (40 min).** Telephone people, open the inbox, walk to the workshop. The list is usually longer than people said.
4. **Ask Lúcia's question about each item (30 min).** "Who has their hands on this one, now?" If nobody, "what is it waiting for, and from whom?".
5. **Group by action (20 min).** Items that need the same telephone call stay together. Each group of two or more answers becomes a column. The solitary ones go to "other wait", with the reason written on the card.
6. **Write the entry rule for each column (30 min).** One sentence, with the why beside it.
7. **Show the column to whoever owns the wait (20 min).** Before publishing. Ask what is missing from the request for that person to be able to act.
8. **Set aside ten minutes a day, and a date to review (5 min).** In the daily talk, begin with the oldest item in the column nearest the end.

Step 8 has its order on purpose. Starting from the end of the board puts first the items that need little more and have already cost a lot. Starting from the person ("what did you do yesterday?") turns the same meeting into an inspection.

::: experimento Measure your board before you trust it
For two weeks, once a day, draw three cards at random and ask the people looking after them where the item **really** is. Note how many match the wall. If 27 cards out of 30 match, you can make decisions by looking at the board. If 18 do, the board is an old story. Note, too, which column the wrong ones are in: there is almost always one move that nobody remembers to record, and it needs a better trigger, not a telling-off.
:::

# linhas
## The six elements the guide requires, filled in for the council
The 2025 guide gives the name **definition of workflow** to the shared understanding that a group writes down about its own work. It asks for six elements as a minimum and says that the board is the visible form of that definition [@guide2025]. The order of writing does not matter. The absence of any one does.

| What the guide asks for | How it turned out at the council | What happens when it is missing |
|---|---|---|
| What the items are | One light that somebody asked to have repaired | "Meeting" and "buy tape" get in, and the count loses its meaning |
| When it starts and when it finishes | Starts at the first visit; finishes with the light on and the inspection passed | Each person measures a different time |
| Which states it passes through | Repair, needs a part, needs inspection | The wait hides |
| How the quantity in progress is controlled | To be agreed; see [aula:wip] | Every request gets in |
| Rules for changing state | Model and date for "needs a part"; photo for "needs inspection" | The card moves by opinion |
| Service level expectation | 10 days, in 85% of cases | Each resident hears a different date |

Two changes in this edition deserve a note. The text became less explicit about **how** to control the quantity in progress, to leave more freedom. And the sentence that declared the method immutable has gone [@guide2025]. The Scrum guide made the opposite choice and still calls itself immutable, as [aula:scrum] tells. They are two ways of protecting an idea: closing the text, or letting it change.

## The start and the finish decide the number
Dag Sjøberg studied a Scandinavian software company that moved from Scrum to Kanban in 2010. When he presents the study, he spends a whole slide on one definition. Lead time is usually counted from the customer's request until the feature is in use. In the study, it was counted from the state "next" to the state "ready for release", because that is what the board recorded. And he warns that, even with objective data, vague definitions lead people to measure the same thing in different ways [@sjoberg2025].

Both ends of an item's life were left out: the wait before somebody picks it, and the wait after it is ready. That does not invalidate the study, which compares the two methods with the same ruler. It only stops you from reading the result as "customers now wait half as long".

At the council, there are three possible starts: when the resident rings, when the request is accepted and when somebody goes to the lamp. Each answers one person. The resident lives through the first. The team controls the last. **Write down both** and publish both times under different names. Choosing only the last and calling it "response time" is the most common way of misleading without saying anything false.

## A rule for moving on can help or police, in almost the same words
"The card only enters the wait for a part with the model and the order date." This rule was born to help Renato. In another office, the same sentence would serve to send requests back and keep Purchasing's queue empty.

Paul Adler and Bryan Borys proposed, in 1996, a distinction that settles many quarrels about bureaucracy. Written rules are neither good nor bad for being written. In a **coercive** logic, the procedure exists to show managers who disobeyed, and every deviation is suspect. In an **enabling** logic, the procedure helps the people doing the work to deal with the unexpected, and a deviation is a sign that the rule needs improving [@adler1996, p. 71]. They also ask that a rule explain its own reason and give its users information about how they are doing [@adler1996, p. 72].

| | A rule that polices | A rule that helps |
|---|---|---|
| Text | "Incomplete orders will be refused." | "To buy today, Renato needs the model and the date. The model is on the plate on the lamp post." |
| Who wrote it | Management, for the team | Davi and Renato, together |
| What a deviation causes | A recorded failure | A question: what was missing from the rule? |
| Who sees the age | The head of department, in the report | Whoever can unblock it, on the wall |

The example from industry is Brazilian. Gustavo Bagni followed the arrival of cards in a factory. One of the passages he records says that all the employees were trained, and that they understood the new tasks only as a way for managers to control their performance. Another tells of somebody coming by every day to check whether the kanban tasks were being done correctly [@bagni2019, p. 88-90]. The card was the same as Toyota's. The logic was the other one.

## A colour is an alarm, and every alarm fails in two ways
The hospital paints red whoever has passed twice the reference. Tereza's team rings Purchasing when an item passes 70% of the expectation. Both rules are **thresholds**, and choosing a threshold is choosing between two errors: calling attention to something that would sort itself out, and letting through something that was stuck.

With the list of 20 jobs and the 10-day expectation, we can measure. Call late whatever took more than 10 days. There are 3.

| The alarm rings when age passes | Times it rings | Late ones caught in time | Rings on items that would finish in time | Room before the deadline |
|---|---|---|---|---|
| 4 days | 15 | 3 of 3 | 12 of 15 | 6 days |
| 7 days | 8 | 3 of 3 | 5 of 8 | 3 days |
| 9 days | 4 | 3 of 3 | 1 of 4 | 1 day |

Every row catches the three late ones. The difference is in the price. At 4 days, the team chases 15 items because of 3, and within a month nobody looks at the colour. At 9, there is hardly a mistake, and one day is left to act. If Purchasing needs three days to get an urgent part, the 9-day alarm is accurate and useless.

So the threshold comes from a sum worked backwards: **how long does the rescue take?** Subtract it from the deadline. What is left is the latest age that still helps. Then see how many false alarms the team can bear. Seventy per cent, or twice the reference, are places to start, and not laws.

## Eighty-five per cent, from twenty jobs, is an educated guess
The challenge in the first pass took the 17th of 20 jobs, which lasted 10 days, and promised 85%. What is the true chance that the **next** job fits in 10 days? It is not known. What we can work out is how much it tends to vary.

::: teorema The coverage of the k-th smallest value
Let there be $n$ independent durations from the same continuous distribution, and let $D_{(k)}$ be the $k$-th smallest. The probability that a new duration does not exceed $D_{(k)}$ is, on average, $k/(n+1)$.
:::
::: demonstracao
Put the new duration together with the $n$ old ones. There are $n+1$ values with the same distribution and no ties. By symmetry, the new one is equally likely to take any of the $n+1$ positions. It is smaller than $D_{(k)}$ exactly when it takes one of the first $k$. The chance is $k/(n+1)$.
:::

With $k = 17$ and $n = 20$, the average is $17/21 \approx 81\%$, and not 85%. The gap is small. The spread is the worrying part: the true coverage reaches 85% or more in only about 35% of the times somebody does this sum with 20 jobs. The chance of its being below 75% is 22%.

| Using the | Time in the list | Average coverage | Chance of really covering 85% |
|---|---|---|---|
| 17th of 20 | 10 days | 81% | 35% |
| 18th | 14 days | 86% | 60% |
| 19th | 19 days | 90% | 82% |
| 20th, the longest | 26 days | 95% | 96% |

The last two columns come from the binomial distribution: the coverage of the $k$-th exceeds $q$ when, in $n$ trials with chance $q$, at most $k-1$ fall below. The list in the exercise has durations in whole days, with ties, and the sum holds as an approximation.

Three uses for this on Monday. Say "about 8 in every 10" and not "85%" while there are few items. Do the sum again each month. And if the promise is to somebody who will be hurt by a delay, use a higher value from the list, and not the guide's.

::: limite What no board statistic can repair
The theorem asks for the next item to come from the same distribution. A team that lost its inspector last week is in another one. The old list is still exact, and it has stopped talking about the present.
:::

## Three checks that fit on a napkin
A board is also a set of states with arrows. Before you tape the wall, draw the arrows and check:

1. **Each open item is in one place, and only one.** If a lamp can wait for a part and an inspection at the same time, either there are two items or a rule is missing about which wait comes first.
2. **From every state there is a path to the end.** "Awaiting definition" tends to have no way out. If nobody can say what takes a card out of there, the column is an archive with a pretty name.
3. **Every wait has a person's name.** "Purchasing" is a department. "Renato, and when he is away Joana" is somebody you can ring.

There also has to be a way out for what will **not** be done. A cancelled request left on the board ages for ever, spoils the average age and hides the living.

# quebre
## The target that punished a hospital for treating those who waited
The flattering report of the first pass has a famous relative, with millions of people inside it.

In England, the public health service promises to start treatment within 18 weeks. Until 2015, targets also used the time of those who had **already been treated**: a high share of the month's treatments had to have waited less than 18 weeks. Think of a hospital with 100 operating slots in the month and a queue in which some people have waited 25 weeks. Each of those it operates on counts as a failure. Each person with a 10-week wait counts as a success. The safe way of meeting the target is to leave the overdue where they are.

In June 2015, the government accepted a recommendation to drop the targets on completed treatments and keep a single one: the share of those **still waiting** who are within 18 weeks. The official report gives the reason frankly. The old targets penalised hospitals for treating patients who had waited more than 18 weeks [@nhs2016, p. 6].

It is the swap from the average of the finished to the age of the open, made by a whole system. It did not end the queue. In March 2016, 91.5% of those waiting were within the limit, slightly under target, and the list was over 3.5 million people long [@nhs2016, p. 1]. A better measure takes away the incentive to forget the oldest. It does not operate on anybody.

And the new measure can be fooled too. A share improves when the denominator grows: many new requests, all a few days old, push up the fraction "within the limit" while the old ones stand still. That is why the council's board shows the oldest item, by name, and not only the percentage.

## When the list becomes a target, somebody touches the list
Fourteen years earlier, the British audit office had looked into another defect. Nine NHS trusts had made inappropriate adjustments to their waiting lists. The audit recommended a closer look at the places where more than 10% of patients were "suspended" and more than 2% had waited over a year. Thirteen trusts met both criteria at the time [@nao2001].

The criterion about the suspended deserves copying. A list with a side exit that nobody owns, where the clock stops, is where awkward cases go. On a board, that exit is called "paused", "awaiting reply" or "blocked". The column itself is legitimate. The warning sign is that it **grows** while the official numbers improve.

Run the auditors' check on your own board: what fraction of the items is in a state where nobody counts the time? If it passes one in ten, read the cards one by one. The 10% cut-off is theirs, for hospitals; use it as a place to start.

We could not open the full report, only the official summary. So we do not tell here how each list was altered.

## The Brazilian hospital improved. Was it the board?
Nara Silveira's thesis offers the largest body of data we found on a board with colours in Brazil: 13,637 records from five units of a teaching hospital, from August 2018 to September 2022. In the emergency care unit, the average stay was 14.2 days before the board and became 7.7 [@silveira2024, p. 47-48].

Almost half. The temptation to write "Kanban halved hospital stays" is strong. The thesis itself brings the reasons for not doing so.

- **The door changed.** The unit stopped taking people who arrived on their own and began to receive only referred patients, which lowered demand [@silveira2024, p. 48 and 58].
- **There was a pandemic in the middle.** The beds in this unit were used for covid-19, and hospitals avoided long stays for fear of infection [@silveira2024, p. 58].
- **There is no comparison.** No similar hospital without a board was followed over the same period.
- **The "before" is a single number.** Without the series of earlier months, there is no telling whether stays were already falling.

The thesis is honest in describing all this, and it speaks of a "significant" improvement without presenting a test for the comparison with the earlier period. What it supports firmly is less showy and more useful: the board revealed enormous differences between units. In trauma, 67% of stays fitted the reference time. In general medicine, fewer than 10% did [@silveira2024, p. 47]. The same red can say "this person got stuck" in one place and "the reference does not suit these patients" in another.

In 2016, Débora Petry had asked the question that usually comes first. Was the board **really** in place? Out of the 12 hospitals in the first stage of a federal programme, she studied seven. One had the board in full, four in part, one unsatisfactorily and one not at all [@petry2016, p. 8]. Among the factors that got in the way were managers with little interest, staff shortages, manual control, undefined flows and resistance from professionals. In the hospital that went furthest, the doctors themselves fill in what each patient is waiting for, and a prescription cannot be closed until that is done [@petry2016, p. 100].

That detail is worth a chapter. The record was tied to an act that already happened every day. Nobody had to **remember** the board.

## Whoever picks the next card tends to pick the small one
A report that counts only what has finished gives a reason to close the quick items. There is a second reason, which needs no manager at all.

Christoph Matthies followed a software engineering class that used Scrum for four cycles and Kanban in the final week. Eighteen of the 22 people answered a survey. They liked it: they mentioned efficiency and autonomy. Among the drawbacks, they named two that matter here: the team worked only on small items, while the large ones were neglected, and the load was badly shared. The tool's records confirmed the second point [@matthies2018, p. 5].

It is one class, in one week, at the end of the project, when small fixes are what is left anyway. The mechanism, though, turns up on any board. Each person who finishes looks at the entry column and pulls something they can complete. The choice is sensible for the one who chooses and bad for the whole. The large item loses every comparison, one day after another.

The board does not solve this alone, and age helps. An item nobody has pulled for three weeks stands out in the entry column, if that column shows days too. The entry rule does the rest. At the council, it could say: "out of every three cards pulled, one is the oldest in the entry column". The proportion is the team's choice, and it should be in writing.

## What software research knows, and how firmly
Four Brazilian researchers gathered 20 studies of Kanban in software and combined the evidence with a method that gives less weight to weak studies. Four benefits came out with the most confidence: visibility of work, control of activities, flow and time to delivery. What conditions the result most is the culture of the organisation [@santos2018].

Two reservations. The first is the authors' own: the result calls for caution, because studies may have been left out and whoever summarises research may carry their own opinion into the summary. The second is this lesson's. "Kanban improves visibility" is almost a tautology: putting work on a board makes it visible. The hard question is what people do with what they now see.

The study by Nilay Oza and colleagues comes in exactly there. A team of eight worked for seven weeks, answering the same questionnaire at each iteration. At first, the board weighed heavily in communication. Later, as people got to know each other, they began to talk directly. One participant said that the board gave some structure and that the team preferred to ask out loud. Collaboration, meanwhile, plunged in the middle of the project, with no demonstrated link to the board [@oza2013, p. 126-128]. The authors treat all of this as propositions, and not as tested hypotheses.

The practical reading goes against a habit. If the board matters less because the team talks, that may be health. If it matters less because it is out of date, that is illness. Demanding that people fill it in, in both cases, treats only the second, and badly.

And the most quoted number? Sjøberg and colleagues analysed about 12,000 items from a company with ten teams that left Scrum for Kanban. Lead time fell by almost half, and the number of defects by 10% [@sjoberg2025]. It is the best comparative data we found, and it comes from **one** company, where the change came all at once, with no group staying on the old method. In interviews, people said that time boxes felt artificial there, because defects and support requests arrived without an appointment. Perhaps the result says less about two methods and more about which one suits work that refuses to be scheduled.

::: debate If everybody reports improvement, why so much caution?
**For trusting it.** The reports come from different countries, sectors and researchers, and they point the same way. The mechanism is plausible.

**For doubting it.** Whoever adopts a board tends to be in a crisis, and crises tend to pass by themselves: times would come down again even without the board. Teams for whom it did not work write no article. And other changes nearly always came along.

**This lesson's position.** Visibility can be taken as given, and it is cheap. Shorter times are a good hypothesis to test in your own team, with the start date written down and the earlier times kept.
:::

## Visible to whom? The transparency paradox
Ethan Bernstein studied the second largest mobile phone factory in the world, in China. The lines stood side by side, in the open, so that managers could see and learn. He ran a field experiment with lines that were given a little more privacy as a group. Their performance improved, and the improvement lasted [@bernstein2012].

The explanation came from people placed among the workers. They knew better and safer ways of doing the job, and hid them when a manager came by. Explaining something new to a passer-by costs more than pretending it does not exist. In the author's words, what the managers saw was a show [@nobel2013].

The same Toyota that gave us the card recommends visual control so that no problem stays hidden, and the business school's article recalls the contradiction [@nobel2013]. The two can live together if we separate what is on view. **The board shows the item. The curtain protects the person.** The state of a lamp can be public. "Davi did three repairs and Lia did five" changes what Davi will record tomorrow.

Signs that the board has become a shop window: cards moved five minutes before the meeting; no blocked item, ever; large items cut into pieces so that there is always a "done"; the final column full on Friday. Faced with them, ask what happens, in this team, to somebody who shows a delay.

The author does not generalise. He says that what worked there will not necessarily work elsewhere, and that the message is about the race to see everything having effects that nobody wanted [@nobel2013].

## Swapping the wall for a screen changes more than the place
Many teams begin with tape and paper and move to a program. The program keeps dates, serves people who work remotely and does this lesson's sums by itself. What gets lost is hard to notice beforehand.

Air traffic control is the most studied case. Each flight is represented by a strip of paper. Wendy MacKay spent four months with a team in Paris and compared eight control rooms in France and the Netherlands. Several attempts to automate the work had failed because the teams would not let go of the paper. Her conclusion is that not enough is known about what the strips do to remove them safely. Instead of replacing paper with a screen, she suggests keeping the strip and connecting it to the computer [@mackay1999].

An emergency department that replaced its whiteboard with an electronic one allowed the loss to be measured. Ann Bisantz and colleagues compared photographs of one with screens of the other. The categories of information were similar. What changed was the frequency: the notes that served to **coordinate** treatment appeared far more often on the handwritten board. Copying the fields of the old system was not enough to keep the way of working [@bisantz2010].

One explanation fits both cases, and it is ours. On paper, anybody can write anything in any corner. "Ring after 2 pm" fits. In the program, only what somebody foresaw fits. The free-text field exists, and it is three clicks away.

For those about to move, three cheap precautions. Photograph the wall for two weeks and list everything that people wrote **outside** the fields. Keep a visible place on the digital card for a free sentence. And leave a large screen on where the talk happens, because a board that each person opens alone loses the part in which everyone looks at the same spot.

## Showing the queue changes the people who work in it
If hiding does harm and exposing too much does too, what do experiments say about **queues** in plain view?

Masha Shunko, Julie Niederhoff and Yaroslav Rosokha set people to serve queues in a laboratory. Those who could not see the length of the queue well served more slowly. A single queue for everybody also made service slower than separate queues, partly because responsibility gets diluted. The way of paying people could reduce the effect or even reverse it [@shunko2018].

Hui Song, Anita Tucker and Karen Murrell saw something similar in an emergency department. When each physician began to have their own patients, instead of everybody drawing from a common queue, stays fell by 17% and waits by 9%. Interviews suggest that each one took more active care of their patients' path [@song2015].

Queueing theory alone would say the opposite: merging queues shortens waits. It assumes that the speed of those who serve does not depend on the design. People are not like that. For the board, the lesson is about names: a waiting column with an owner moves faster than everybody's column. The caution is clear as well. Somebody who speeds up because the queue is in view may be cutting short a conversation that the patient needed.

## Residents look too
Boston has an app through which people ask for repairs, street lighting included. Ryan Buell, Ethan Porter and Michael Norton made use of a change in it. People who received photographs of the work being done sent 60% more requests over the following 13 months, in more categories, than those who did not. In another study, residents who saw a website with the requests and the repairs came to trust the government 14% more. But when the site also showed the growing pile of unsolved requests, the gain disappeared [@buell2021].

For Tereza, there are two readings, and both can be defended. One: publish the photographs and keep the queue to yourself. The other: if trust exists only while the queue is hidden, it is fragile, and the resident of the square already knows that the light is out. The study measures trust, and not whether the government deserves it. The decision to show is ethical before it is about communication, and it works better when the published queue comes with an answer to "and what are you going to do about it?".

## The work that never becomes a card
Lúcia answers the telephone, calms residents, notices that three complaints are about the same lamp. None of this is on the board. At the end of the year, somebody compares cards and concludes that she produces less than Davi.

The board shows what has the shape of an item. Care slips through it, and prevention, and helping somebody who is learning, and the talk that avoided a request. The more prestige the board gains, the more whatever is outside seems not to exist. This observation is the lesson's, and the defence is modest: write one line under the board with what it does not show, and never use it to assess a person.

For the same reason, watch who **keeps** the wall up to date. If it is always the same person, the upkeep is their work, and it deserves time and a name.

## Tidying the board without erasing the history or stopping the team
Six months later, Tereza's board has 84 open cards. Forty-seven have not moved since the storms in March. They are what is left of two plans: a joint repair drive that lost its funding, and an inventory of lamp posts that stopped halfway.

Tereza wants to delete everything on Friday and start clean on Monday. Lúcia asks her not to. "Residents ring me with the number of their request." Davi has another worry: "I'll lose two days tidying a tool, with lights out in the street". And the old plan has an owner, Anselmo, who now works in another department and put it together with care.

Each of them is protecting something true: clarity, memory, time for repairs, and respect for earlier work.

| Way out | In favour | Against |
|---|---|---|
| Delete and start again | A clean board on Monday | A resident rings, and the request never existed |
| Everyone tidies their own | Nobody decides for anybody | Whoever has most cards has least time; a month later, the same ones are left |
| Close the old plan with a reason and a link, and open the new one beside it | The history stays, and the team does not stop | Two formats live side by side for a month |

The third one won. In the author's practice, it has four rules.

1. **Closing is not deleting.** Each card leaves with a reason and a path: "closed on 2 September; the funding for the drive ran out; the lamp post is in request 311". Whoever arrives with an old number finds the new one.
2. **Whatever is moving is left alone.** The 19 cards under repair or waiting finish the way they started. If Davi wants to move one of them to the new format, he does. The new rule applies to new cards.
3. **Give notice, in a few lines.** "On Monday, the stalled cards from two plans will be closed, with the reason written down. Those in progress do not change. New cards use the new template. If one of the closed ones still matters, say so by Friday, and it stays. Questions to Tereza."
4. **Closing to tidy up does not count as delivery.** It has a label of its own. Without one, September's chart would show more than 40 repairs in a day, and somebody would hold it against October.

Before the notice, Tereza rang Anselmo. "I'm going to close what is left of the inventory. What in there still matters?" He pointed out six lamp posts near a school. Six cards came back to life because of a five-minute call.

Care over the notice has an interesting piece of evidence behind it, from open source software. A program called Stale closes idle contributions by itself. A study of 20 large projects saw the good side: in the first months, the pile shrank, and whatever was reviewed moved faster. It also saw the other side: the number of active contributors **fell** considerably after adoption [@khatoonabadi2023]. The authors conclude that relying on the program alone may drive people away. We read the abstract. The study compares before and after, and something else may have changed at the same time. Our reading: a person who receives "closed due to inactivity" from a machine understands that nobody read what they wrote.

**The price of the choice.** For four weeks, there were two ways of writing a card on the same wall, and a trainee asked which one was right. It was confusing, and one answer dealt with it. Two days without repairing lights could not have been dealt with that way.

::: exercicio Forty old cards
You inherited a board with 40 stalled cards from a colleague who moved to another department. Write the notice, in up to six lines, the question you would ask her, and the sentence for this month's report.
:::
::: solucao
Notice: Tereza's is a fair measure. Question: "of what is left here, what would you not let die?". Report: "We completed 14 requests. We closed another 33 to tidy up, with no work done: 21 no longer made sense and 12 were merged into active requests. Seven went back into the queue".

**Marking, from 0 to 5.** The notice says what changes, what does not and by when to object (2). Consults whoever created the plan before closing it, without treating it as a mistake (1). Every closed card has a reason and a destination (1). The report separates tidying from delivery (1).
:::

**One step up.** A principal asks how 47 cards could die without anybody noticing, and agrees an expiry date for the next plan. A director recognises her own signature there: both plans lost their funding in her meetings, and nobody told the wall. Closing a plan out loud is a job for whoever opened it.

## When not to set up a board
- **One item at a time, from start to finish, by one person.** There is no wait to show.
- **Items that last minutes.** An emergency control room needs live dispatch. By the time the card is ready, the case is over.
- **When the queue is already known and nobody can act.** If by law the inspector comes only once a month, drawing the wait for six months produces discouragement. Take the fact to whoever changes the law.
- **To police people.** If the request is "I want to see what each of them is doing", the board will deliver what was asked for: a show.
- **When personal data are at risk.** The name of a patient, a pupil or somebody in debt does not go on a wall. Use a code and keep the key safe. If in doubt about data protection law, talk to the person in charge of it in your organisation.

# agora
## For Monday: one page beside the board
The board shows the items. This page, pinned beside it, shows the agreement. It is filled in for the fictional council; change the content and keep the questions.

| Question | Today's answer | When to review |
|---|---|---|
| What is an item? | One light that somebody asked to have repaired | If a request comes in that does not fit |
| When does it start? | At the first visit to the place | Every six months |
| When does it finish? | Light on and inspection passed | Every six months |
| What does each column wait for, and from whom? | Part: Renato, and when he is away Joana. Inspection: this week's inspector | When somebody changes |
| What has to be true to get in? | Part: model and date. Inspection: photo | When a card comes back |
| At what age does the team act? | 7 days. Lúcia rings | Every month, with the new list |
| What do we tell people who ask? | "About 8 in every 10 finish within 10 days" | Every month |
| What does this board not show? | Answering the telephone, preventive rounds, training | Every six months |
| What will it never be used for? | Comparing people | Never |

The last two rows protect the board the most. Write them on the first day, while nobody yet has a reason to disagree.

## The ten-minute talk, in words
Begin with the column nearest the end and its oldest card. Four questions, in the same order:

1. What has been in this column the longest?
2. What is it waiting for, and who can act?
3. Who does that today, and by what time?
4. Is any card in the wrong place?

A useful sentence for a manager who turns up: "today we are talking about the lamps; about people, we talk in private". Another, for somebody who sees their own name on a queue: "the card stopped here, and we want to know what was missing from our side".

## Exercises
::: exercicio 1. Basic: reading labels
A school office has these columns: "new", "under review", "pending", "finished". In which of them can an item be stuck without anybody knowing why? Suggest the smallest change.
:::
::: solucao
In "under review" and in "pending". The first mixes what is being reviewed with what is waiting its turn. The second says that something is missing, without saying what or from whom.

Smallest change: replace "pending" with two columns that have an owner, "needs a document from the family" and "needs the head's signature", and ask that "under review" hold only items somebody is working on now. "New" then keeps those waiting their turn. That makes five columns, and each asks for a different action.
:::

::: exercicio 2. Basic: which time is this?
A team records: request on 3 March, start on 10 March, waiting for a part from 12 to 20 March, finish on 22 March. Today is 25 March. Work out how long the resident waited, the cycle time under the guide with the start on 10 March, and the fraction of the cycle in which the item stood still. Does this item have an age?
:::
::: solucao
The resident waited from 3 to 22 March: 19 days. Cycle time runs from 10 to 22: 12 days. The wait for the part took 8 of the 12, or 67%. There is no age any more, because the item has finished.

Notice that 7 of the resident's 19 days came before the start and appear in none of the board's measures. If the report says "12 days", say whose 12 they are.
:::

::: exercicio 3. Intermediate: is the column worth what it costs?
A team is thinking of splitting "in review" into "technical review" and "text review". Today, when the column fills up, it always calls Ana, who does both. Use the partition theorem to decide. What would change the answer?
:::
::: solucao
If the action is the same for both parts, calling Ana, the split does not change the decision and is worth nothing. Since moving cards costs something, do not split.

It changes if the action comes to depend on the group: Ana does only the text and Bruno the technical part; or the team can get ahead with the text review by itself. It also changes if the split serves another decision, such as finding out whether to train somebody else. In that case, a two-week count gives the answer, with no permanent column.
:::

::: exercicio 4. Intermediate: the queue that warns
Use the model of the invented month. The inspector's capacity falls from 2 to 1 a day. On what day, counted from the change, will the item **leaving** have waited 5 days? How long will somebody **joining** on that same day wait? And if the team acts only when the report shows 5 days, how many items will be in the queue?
:::
::: solucao
The wait of those leaving is $1 + k/2$. It reaches 5 at $k = 8$. Whoever joins on that day waits $2 + 8 = 10$ days. The queue holds $2 + 8 = 10$ items.

If the rule were to act when the column passed 5 items, the team would act at $k = 4$, four days earlier and with 6 items instead of 10. To clear what has piled up, the inspector has to do more than 2 a day for a while; going back to 2 only stops the queue from growing.
:::

::: exercicio 5. Advanced: how many items before you promise?
How many finished jobs are needed for the **longest** of them to cover 85% of the next ones with at least 90% confidence? Derive the formula.
:::
::: solucao
The largest of $n$ values fails to cover a fraction $q$ of future ones exactly when all $n$ fell below the point that marks the fraction $q$. That has chance $q^n$. We want $1 - 0.85^n \ge 0.90$, or $0.85^n \le 0.10$. So $n \ge \ln 0.10 / \ln 0.85 \approx 14.2$: 15 jobs.

Three comments are worth marks. A promise made with the largest value is safe and long: in the lesson's list, 26 days. A single exceptional job sets it. And the sum assumes that the 15 and the next ones come from the same world.
:::

::: exercicio 6. Advanced: the average age that improves by itself
In the first week, the board has 10 items with an average age of 12 days. In the second, 20 new requests arrive, no item finishes, and the manager celebrates: "the average age has fallen". The new ones are 3 days old on average. Work out the new average and suggest two measures that do not fall for this trick.
:::
::: solucao
The 10 old ones are now at 19 days on average. The new average is $(10 \cdot 19 + 20 \cdot 3)/30 = 250/30 \approx 8.3$ days. It fell from 12 to 8.3 with nothing moving.

Better measures: the age of the oldest item, which is now seven days higher than it was; and the **number** of items beyond the action threshold, and not the fraction. The sum of the ages works too: it went from 120 to 250. A queue measure that improves when the queue grows should not go into a report.
:::

::: exercicio 7. Advanced: read the study as a reviewer would
A leaflet claims: "hospital cuts stays from 14.2 to 7.7 days with a Kanban board". You have the facts this lesson reported about the thesis. List three rival explanations, say which data would tell each one apart and write the sentence you would sign.
:::
::: solucao
(1) **The intake changed.** Referred patients may differ from those who came on their own. Data: severity and diagnosis on arrival, before and after. (2) **The pandemic shortened stays.** Data: stays over the same period in similar hospitals without a board. (3) **The fall was already under way.** Data: the monthly series for the two previous years.

A fourth, less often remembered: earlier discharge, with the patient coming back. Data: readmission within 30 days.

A sentence you can defend: "stays in this unit were shorter in the period with the board; other large changes happened alongside it, and the study does not allow us to say how much is due to it". There is an extra mark for noticing that the board can still be recommended: it is cheap, and it showed where the reference times do not fit.
:::

::: exercicio 8. Qualifying level: the enrolment office's perfect board
**The case, fictional.** A network of technical schools has an enrolment office with nine people. For ten months it has used a digital board with 14 columns. The director wants to take the model to six other offices and asks for an opinion. The data:

- average time of the requests finished this month: 4.1 days, against 6.3 ten months ago;
- open requests: 210, against 95 ten months ago;
- average age of the open ones: 17 days; there is no earlier figure;
- 62 of the open ones are in the column "awaiting family", which has no deadline and no owner;
- the column "awaiting family" was created eight months ago;
- the staff survey shows satisfaction of 8.1 out of 10;
- three people in the team have asked for a transfer; two mentioned "the screen in the director's office";
- the screen shows how many cards each person finished per day;
- demand for enrolment grew by 10% over the period.

Write an opinion of up to two pages: what the data allow you to say, what they do not, what you recommend and what would change your mind.
:::
::: solucao
**What the data allow.** The time of the finished ones fell by 35%, and the open pile more than doubled while demand grew by only 10%. Together, the two have a likely reading: the office finishes the quick requests and leaves the others. The average age of the open ones, four times the time of the finished, fits that. Thirty per cent of the open ones (62 of 210) are in a column with no clock and no owner, created shortly after the board. It is the sign the British auditors were looking for.

The screen per person supplies the motive. People who are counted by finished cards choose quick cards. The two mentions in the transfer requests point the same way.

**What the data do not allow.** Saying that the board made the service worse: there is no earlier age for the open ones, nor another office to compare. Saying that the team is cheating: "awaiting family" may be true of all 62. Trusting the 8.1: the score can live alongside fear of answering.

**Recommendation.** Do not copy it yet. Within six weeks: (1) switch off the count per person today, because that is cheap and reversible; (2) read the 62 cards one by one and give each an action, an owner and a date, or close it with a message to the family; (3) publish together the time of the finished ones, the age of the oldest and the number beyond 15 days; (4) cut the 14 columns down to those that change a decision, with the team choosing; (5) also count the time since the family first made contact.

**Another answer you can defend.** Take a minimal version to the other offices now, with no screen per person and with the age of the oldest on display, and use the comparison between offices as an experiment, with the order of entry drawn at random. It is faster and produces the missing evidence. The risk is spreading a defect that is not yet understood.

**What would change the opinion.** If reading the 62 shows that almost all are families who gave up, the problem is one of closing requests, and the board is doing better than it seems. If the earlier ages are recovered from the system and were already 17 days, the theory about the quick ones weakens.

**How to mark it.** Two marks for setting the finished and the open side by side; two for being suspicious of the column with no clock; two for linking the screen per person to behaviour without accusing the team; one for noticing the missing "before"; one for separating request from start; two for a recommendation with a deadline that can be reversed. Anyone who writes only "train the team in the method" gets two at most. Anyone who recommends copying because of the 4.1 days does not pass.
:::

## A research project that fits in one semester
**Question.** Does showing age on the card change what teams do with the oldest items?

**Method.** Ten teams that already use a digital board. In half of them, drawn at random, the age in days appears on the card for eight weeks. Then they swap. The position and the rules of the board do not change.

**Data.** From the tool's records: the age of each open item per day, and the interval between an item passing the threshold and the first recorded action. One weekly question to each person: "did you feel hurried because of the board?".

**Analysis.** Compare the same team with and without visible age. There is one main outcome, chosen beforehand: the median interval until the first action.

**Threats to validity.** People who saw the age for eight weeks may go on looking for it afterwards. Teams that agree to take part already care about the subject. And the recorded action may be an empty comment: read a sample blind, without knowing which phase it came from.

**Ethics.** Managers receive no data per person, and the invitation says so. With ten teams, a null result says little; agree beforehand that it will be published all the same.

# lembrar
## What is in dispute today
::: debate Is a board without a limit still Kanban?
For Hopp and Spearman, no. What makes a system pull is an explicit limit on the quantity in progress; the card, the board and the colour are means [@hopp2004]. The 2025 guide agrees on the essentials, since it requires the quantity to be controlled, and leaves the form open [@guide2025].

In the six start-ups of the São Carlos study, nobody used a formal limit; there were verbal agreements [@santos2022, p. 48]. In Brazilian hospitals, the name refers to a board of ages. By the strict definition, none of this is Kanban. By practice, it is what the name means to the people who use it every day.

This lesson's position: whoever wants the word may keep it. The question that matters is whether anybody refrains from starting something because of the board. If the answer is no, the team has a good informant and no brake, and it should know that.
:::

::: debate Does the board help because it informs or because it commits?
One explanation is cognitive: a drawing saves search and puts the implicit in view [@larkin1987]. Another is social: an item with a name and an age, in front of colleagues, creates a commitment. The experiments with visible queues and with dedicated patients point to the second [@shunko2018; @song2015].

The difference has consequences. If the effect is information, a board that each person reads at home works equally well. If it is commitment, the talk in front of it is the active part, and an electronic screen that nobody looks at together does nothing. The Finnish team, which began to talk and let go of the board, suggests that talk can even replace the wall [@oza2013]. None of these studies separated the two mechanisms.
:::

::: debate Is transparency a virtue?
The factory study shows a case in which hiding a little improved the work [@bernstein2012]. The Boston one shows a case in which revealing raised trust, up to the point where the queue appeared [@buell2021]. Together, they suggest that "transparent" is an incomplete word. What is missing is what, to whom, and what that person can do with what they see.
:::

## Open problems, and how to investigate them
::: aberto Which part of the reported gain belongs to the board?
The Brazilian synthesis gathers 20 studies and finds few contradictions, but its authors ask for caution and point to a lack of primary studies on several benefits and difficulties [@santos2018]. In this search we found no experiment that assigned teams at random.

*How to investigate:* a staged start, in random order, in an organisation that has already decided to adopt the board in many teams. *Data:* times and ages taken from the system, from twelve months earlier onwards. *Threat:* teams in the second stage hear about the board and get ahead of it.
:::

::: aberto Whom does the reference time suit?
In the hospital of the thesis, almost no stay in general medicine fitted into green, and most of those in trauma did [@silveira2024, p. 47]. An alarm that is always red stops being an alarm.

*How to investigate:* recalculate the colours with the local distribution for each group of patients and compare, blind, which cases the clinical team considers truly stuck. *Threat:* a local reference makes an old delay look normal; both have to be kept.
:::

::: aberto What happens when programs move some of the cards?
A 2026 report describes a board on which people and language agents post and take up tasks. Its authors, who work at the company that sells it, argue that the board serves machines for the same reasons: it outlasts the conversation, everybody can read it, the task waits for whoever can do it, and the reason for the block is written in prose [@hunt2026, p. 2]. They note one difference: a blocked person goes off to do something else, and a blocked agent does not.

The unanswered question is about trust. If a program moves the card to "done", who checked? *How to investigate:* draw at random cards moved by people and by agents, and check the real state of each, with the experiment from the earlier part. *Threat:* tasks given to agents tend to be of another kind.
:::

## What would make this lesson change its conclusion
The lesson defends three things: a column for each wait that calls for a different action, age in view, and the board kept away from the assessment of people. Each would fall before one piece of data.

- **Waiting columns.** If teams drawn at random with three plain columns had the same times and the same maximum age as those with split columns, the cost of updating would not pay for itself.
- **Age in view.** If showing age made people close old items on paper, without solving them, the measure would be producing the defect it was meant to reveal.
- **Away from assessment.** If the transparency paradox did not repeat itself in office work, the main reason for the rule would weaken. The ethical argument would remain, and it does not depend on productivity.

## What to take into a difficult conversation
Somebody will say: "we already have a board". Three questions show what it is.

1. Point to the oldest item. What is it waiting for, and from whom?
2. What was the last decision that changed because somebody looked at this?
3. What happens, here, to a person who leaves a delay in view?

If the first has no answer, columns are missing. If the second has none, talk is missing. If the third brings silence, the board is the least of the problems.
