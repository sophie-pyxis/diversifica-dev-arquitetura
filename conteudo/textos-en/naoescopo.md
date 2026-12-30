# ideia
## The world has three lists, and almost every document writes one
Ask a team what is in scope and it will show you a list. Everything not on it falls into a single bag. But that bag holds two different things: what was considered and refused, and what nobody thought about. Whoever reads the document has no way of telling one from the other.

::: definicao Out-of-scope item (this lesson's working definition)
It is something that (1) a reasonable person who knows the goal might **expect** to be done; (2) was **considered and refused** by someone who could refuse it; and comes in writing with (3) the **reason** and (4) the **condition** that would reopen the conversation.
:::

The first condition limits the list. What will not be done is infinite: the library system will not forecast the weather either. Only what somebody would expect goes on the list. The second separates refusal from forgetting. The third and the fourth are what turn a "no" into information other people can use.

A third set remains, the **undecided**. It is not a flaw in the document. It always exists, because nobody foresees every request. The flaw is not admitting that it exists. That is why the lesson's case ends with a line that looks self-evident and is almost never written: "whatever is on neither list has not been decided yet". The part "Watch it unfold" shows that this line does more work than the others.

```svg alt="Three columns: inside, with lending, returns and search; outside, with fines and e-books and the reason; and undecided, with a dashed border, with rooms, labels and a question mark" legenda="Look for the request from left to right. The dashed border marks the list that is never complete. Underneath, what to do in each case."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">where does an arriving request go?</text><rect x="10" y="44" width="120" height="150" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="70" y="68" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">inside</text><text x="70" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">lending</text><text x="70" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">returns</text><text x="70" y="156" font-size="15" text-anchor="middle" fill="#e6edf3">search</text><rect x="140" y="44" width="120" height="150" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="200" y="68" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">outside</text><text x="200" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">fines</text><text x="200" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">e-books</text><text x="200" y="156" font-size="15" text-anchor="middle" fill="#e6edf3">and the reason</text><rect x="270" y="44" width="120" height="150" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="330" y="68" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">undecided</text><text x="330" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">rooms</text><text x="330" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">labels</text><text x="330" y="156" font-size="15" text-anchor="middle" fill="#e6edf3">?</text><g font-size="15" text-anchor="middle"><text x="70" y="222" fill="#34d399">on its way</text><text x="200" y="222" fill="#fb8b8b">read the reason</text><text x="330" y="222" fill="#facc15">ask</text></g><text x="200" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">the third list exists, written or not</text></svg>
```

## Where the idea comes from
The practice has several origins, which reached the same place out of different needs.

**Requirements engineering** treated the matter as selection. Alan Davis borrowed the word triage from medicine: deciding which requirements a product should meet with the time and resources available, in a market that pushes to add features and shorten schedules [@davis2003]. His focus is on choosing well what goes in. Darlan Dalsasso's master's dissertation, at the State University of Londrina in Brazil, records the other side of the same literature: **inverse requirements**, statements of what the system or the project will not do, also called "out of scope", whose job is to make clear what is not part of it [@dalsasso2018, p. 39].

**Software architecture** arrived by another road. In Philippe Kruchten's classification there are decisions that ban: they state that something will not exist. They are the hardest to find later, because they leave no part in the system. The previous lesson, [aula:decisao], showed where they sit among the others.

**Design documents** in industry gave it the name "non-goals". Malte Ubl, describing the practice at Google, makes the distinction this lesson has adopted: a non-goal is not a negated goal, such as "the system should not crash". It is something that could reasonably be a goal and was chosen not to be one [@ubl]. The Kubernetes proposal template has a section with that name, and explains the reason in one line: listing what is out helps to focus the discussion and make progress [@kep]. The complete format of these documents is the subject of [aula:docdesenho].

**Standards bodies** use the boundary as a limit on power. In the W3C process, every working group is born with a document that states its scope and success criteria, and the tasks the group delegates may not go beyond it [@w3cprocess, section 4.3]. Here the list does more than save effort. It says how far those people have a mandate to decide on behalf of others.

Notice what changes from one origin to another. For Davis, scope is a **choice** under constraint. For architecture, it is a **decision** that has to outlive whoever took it. For the W3C, it is a **limit of authority**. A good out-of-scope item carries all three meanings, and the longest quarrels happen when two people use the same word in different senses.

## Four refusals that look the same
"That is out" can mean four things, and the person who heard it needs to know which.

| Type | What it says | Who can change it | At the Sunflower network |
|---|---|---|---|
| not now | we want it, and it does not fit this delivery | whoever sets priorities | search by cover image |
| something is missing | it depends on an outside fact | whoever controls the fact | e-books, with no contract |
| not us | another team or system looks after it | the owner on the other side | payroll |
| never, on principle | it goes against what the system is | whoever set the principle | selling reading histories |

Mixing the types creates two symmetrical mistakes. Writing "not now" for something that is "never" creates a hope that will be called in. Writing "never" for something that is "not now" shuts a door that someone will rightly break down. The third type has a trap of its own: "not us" is true only if it is **somebody**. A boundary between two teams, where each list says the matter belongs to the other, is a hole with two documents around it.

## Every boundary is a judgement
So far the boundary has looked technical: add up the weeks and see what fits. Werner Ulrich spent decades showing that it is more than that. In his approach, critical systems heuristics, every claim about a problem depends on **boundary judgements**: what is taken as relevant and what is left out. Facts, values and boundaries condition one another. Change the boundary, and the facts that matter change [@ulrich2005, p. 6].

He proposes twelve questions, in four groups: where motivation, power, knowledge and legitimacy come from. Each is asked in two ways, as things are and as they ought to be. Three of them change a conversation about scope [@ulrich2005, p. 11]:

- **Who benefits**, and who ought to benefit?
- **Who decides** what counts as an improvement?
- **Who speaks** for the people affected who do not take part?

Ulrich insists on a limit: no method reveals the *right* boundary. What can be done is to make it visible, so that it is discussed by those with the legitimacy to do so [@ulrich2005, p. 4]. This is the deepest reason for writing the outside list. A written exclusion can be challenged. A silent one can only be discovered, usually by whoever was excluded.

## The boundary is also the point where you decide to stop
There is a drier reason for scope to exist. Horst Rittel and Melvin Webber, studying city planning in the 1970s, observed that certain problems have no stopping rule. In an equation, you know when you have finished. In a public service, you can always improve a little more. The work does not end for a reason inside the problem: it ends because time, money or patience has run out [@rittel1973, p. 162].

A library system is like that. There is no moment when it is finished in the sense of the equation. **Scope is the stopping rule that the problem does not supply.** When nobody writes it, it appears all the same, at the worst moment: the date arrives, and whatever there was no time for becomes an exclusion, with no choice and no reason. Every delivery has an outside list. The question is whether it was written beforehand, by somebody, or afterwards, by the calendar.

The same idea protects against an exaggeration. If the stop comes from outside the problem, no scope list can present itself as "what the system needs". It is what was decided for these people, in this time. Another team, with the same problem, would stop somewhere else, and would not be wrong.

## Neighbours that get confused with it
**A constraint** is something you did not choose: the law, the budget, the date. It explains exclusions and is not one of them.

**A backlog** keeps what you intend to do. An out-of-scope item can live there if it is of the "not now" type. "Never" should not be there.

**An assumption** is what is taken as true. "The libraries have an internet connection" is an assumption; "we will not build the offline mode" is an exclusion. The two go together, because the exclusion is acceptable only while the assumption holds.

**A refused option** is a different way of reaching the same goal. "We will not use product X" explains how the work will be done, and its place is [aula:tradeoff]. "We will not do fines" says what will not be delivered.

# imagine
The bag gets the essential right: there is a limit that goodwill cannot negotiate, and what stays at home has to be said before the airport door.

It misleads on three points. The weight of a boot does not change once the coat is packed. In a project it does: fines become more expensive after returns have been built without thinking of them, and cheaper if the two come out together. The second point is that a bag closes once. The plan stays open for weeks, with people walking past and asking whether one more pair of socks would fit.

The third matters most. With the bag, the person who leaves the boots at home is the one who will have cold feet. In a project, whoever writes "stays at home" is rarely the one who will need the boots. The outside list is written by some and lived with by others, and the analogy has no room for that second person. The parts "Break it on purpose" and "To remember" come back to them.

# preveja
## Nobody notices what is missing from a list
The lesson claims that, without the second list, each person imagines their own. There is an earlier question: when reading the first list, does anyone notice that it is incomplete?

Baruch Fischhoff, Paul Slovic and Sarah Lichtenstein tested this in 1978, with a diagram that organised the causes of a car failing to start. The complete version had six branches, such as battery and fuel, and a seventh called "all other problems". Some groups received a pruned version, without three of the main branches. If they noticed the gap, they would have to raise "other" considerably. In one of the prunings, "other" should have risen to 0.468 of the total, judging by the answers of those who saw the complete diagram. It rose to 0.140. In the other pruning, it should have gone to 0.611 and went to 0.227 [@fischhoff1978, p. 335].

The second result matters most to people who write documents. The authors repeated the test **asking for attention to what was missing**. The estimate rose by about 50% and stayed well below the right value [@fischhoff1978, p. 336]. The third undoes the hope that experience solves it. Mechanics with many years in the trade, faced with the pruned diagram, also gave little to "other": 0.215, against the 0.441 that would be expected. Neither years of work nor declared confidence had any systematic relationship with noticing the omission [@fischhoff1978, p. 342].

::: limite The size of this evidence
The part with mechanics had 29 replies to 60 questionnaires sent. The material is a fault diagram, and not a project plan. What carries over is the mechanism: what is out of sight stays out of the sums. The sentence "please review and say if anything is missing" asks people for precisely what they do badly.
:::

The practical consequence is to change the question. Instead of "is it complete?", show a concrete exclusion and ask "were you counting on this?". It is the difference between asking someone to see a hole and putting a sign next to it.

## We read silence with optimism
Suppose someone has a piece of bad news and decides not to tell. Economic theory says that silence should give everything away. Whoever has the best news tells it; so, among those who are silent, the best case is now the second best; that person then has a reason to tell as well; and so on, until only the worst case stays silent, and everyone knows it.

Ginger Zhe Jin, Michael Luca and Daniel Martin took this into the laboratory. One person saw a secret number from 1 to 5 and chose between revealing it and leaving a blank. The other tried to guess it, and earned more the closer they came. Those who saw bad numbers stayed silent, as predicted. The true average of the numbers not revealed was 1.58. The average guess of those who received the silence was 2.02 [@jin2021, p. 16-18 of the 2015 text]. People knew something was there and underestimated how much. In the article published later, the authors conclude that many participants are not sceptical enough about what was left unsaid, when they receive no repeated feedback on their own mistakes [@jin2021].

A project gives very little feedback. The board that assumed fines were included discovers the mistake only at the end, once. The passage from the laboratory to the document is an inference of this lesson. In the experiment, the other person has an interest in hiding; in a project, they have almost always only forgotten to say. The effect on the reader may be similar, and the intention is not.

## Adding comes to mind before taking away
When someone asks for a plan to be improved, what kind of change appears? Gabrielle Adams and colleagues observed this in several situations. In one real case, a newly arrived university president asked for suggestions. Of the 651 replies that could be classified, only 70, or 11%, proposed removing something [@adams2021, p. 258].

The experiments suggest that the problem is one of recall, and not of taste. In one of them, people had to stabilise a structure of blocks, and removing a block was the cheapest solution. With no prompt, 41% removed one. With a reminder that removing was allowed, 61% did [@adams2021, p. 259]. A study with adults from Sweden and the United States, and also with children, repeated some of the tasks and confirmed the result in part: the tendency appeared, and varied with task, culture and age [@juvrud2024].

This explains why "what else is missing?" fills a meeting and "what can we stop doing?" empties it. The second question has to be on the agenda in writing, because it does not occur to people unaided.

## The price nobody mentions is what will not get done
Accepting fines costs four weeks. It also costs whatever those four weeks would have done. This second price, the opportunity cost, vanishes from the conversation regularly enough to have been measured.

The study that opened this line showed that people were less willing to buy a product when reminded that the money kept would serve for something else. Allegra Maguire, Emil Persson and Gustav Tinghög later brought together 39 experiments, with 14,005 participants. The effect exists and is robust, and it is **smaller than was thought**: Cohen's d of 0.22, against 0.45 to 0.85 in the original study [@maguire2023]. In practical terms, a reminder of the opportunity cost changes the decision of some people, and not of most. It is a cheap reminder with a small effect, and not a cure.

These are individual decisions, almost always about buying. A project makes it worse in a way the laboratory does not: whoever asks for the new feature is rarely the one who will go without the one that left. So the useful sentence is not "this costs four weeks". It is "this costs the catalogue search, and the people who use the search are at the desk". **Give the opportunity cost a name and a face**, because it does not show up unaided.

::: exemplo A question that fits into any scope meeting
"If we had half the weeks, what would go first?" Ask each person to write the answer before speaking. The item that appears in almost all of them is a candidate for the outside list now. The item that only one person protects deserves the question: "what do you know that we do not?".
:::

# rodar
## What silence says depends on how complete the other list is
The line "whatever is on neither list has not been decided yet" looks like an extra precaution. A calculation shows that it is necessary, and that it is **more** necessary in careful documents.

Consider someone who wants to know whether an item is in the plan and does not find it anywhere. Before reading, this person thought the item would be inside with probability $e$. Suppose that inside items sometimes do not appear by name, because the document takes them for granted. And that outside items are announced in the list of exclusions with probability $c$: call this completeness.

::: teorema The paradox of the almost complete list
If unlisted inside items always stay silent and outside items stay silent with probability $1-c$, the chance that the item is inside, given silence, is
$$ P(\text{inside} \mid \text{silence}) = \frac{e}{e + (1-e)(1-c)}. $$
It equals $e$ when $c = 0$, grows with $c$ and reaches 1 when $c = 1$.
:::

::: demonstracao
By Bayes' rule, the numerator is the chance of being inside and silent, $e \cdot 1$. The total chance of silence adds the two ways in which there can be silence: inside and silent, $e$, and outside and silent, $(1-e)(1-c)$. The division gives the formula. With $c = 0$, the denominator is $e + 1 - e = 1$, and the result is $e$. Raising $c$ lowers the second term of the denominator, and the fraction grows. With $c = 1$, that term disappears, and the fraction is 1.
:::

Work out one case by hand. The person expected 50%, and the outside list is 80% complete. The chance of an item being outside and forgotten is $0.5 \times 0.2 = 0.1$. The fraction is $0.5 / (0.5 + 0.1) = 83\%$. The table repeats the sum. The columns are what each person expected before reading.

| List complete to | Expected 30% | Expected 50% | Expected 80% |
|---|---|---|---|
| 0% | 30% | 50% | 80% |
| 50% | 46% | 67% | 89% |
| 80% | 68% | 83% | 95% |
| 95% | 90% | 95% | 99% |
| 100% | 100% | 100% | 100% |

Read it by rows. In the first, there is no outside list. Silence says nothing, and each person leaves with the expectation they brought: it is the lesson's sentence, "each person imagines their own", in the form of a sum. In the lower rows, the outside list is good. And whoever does not find the item concludes, reasonably, that it is inside: "if it were outside, they would have written it".

**An almost complete list of exclusions turns each thing forgotten into a promise.** Writing the list solves what is on it and makes worse what was left off it. The remedy is not to write more items until they run out, because they do not run out. It is to change the meaning of silence, with one sentence: "what does not appear here has not been decided; ask". It replaces the deduction with an action.

```svg alt="Three curves that start at 0.3, 0.5 and 0.8 when the outside list is empty and all climb to 1 when it is complete, with the steepest climb at the end" legenda="Each curve is a person with a different expectation before reading. Move to the right: all three end up believing the same thing, even when something was forgotten."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M56 36V206H380" fill="none" stroke="#94a3b8" stroke-width="2.5"/><polyline points="56,78 64,77 72,77 79,76 87,75 95,75 103,74 111,73 118,73 126,72 134,71 142,71 150,70 157,69 165,68 173,68 181,67 189,66 196,65 204,65 212,64 220,63 228,62 235,61 243,61 251,60 259,59 267,58 274,57 282,56 290,55 298,55 306,54 313,53 321,52 329,51 337,50 345,49 352,48 360,47 368,46" fill="none" stroke="#c084fc" stroke-width="4"/><polyline points="56,126 64,125 72,124 79,123 87,122 95,121 103,120 111,118 118,117 126,116 134,115 142,113 150,112 157,110 165,109 173,108 181,106 189,104 196,103 204,101 212,99 220,98 228,96 235,94 243,92 251,90 259,87 267,85 274,83 282,81 290,78 298,75 306,73 313,70 321,67 329,64 337,61 345,57 352,54 360,50 368,46" fill="none" stroke="#6aaeff" stroke-width="4"/><polyline points="56,158 64,157 72,156 79,155 87,154 95,153 103,152 111,151 118,150 126,149 134,148 142,147 150,145 157,144 165,142 173,141 181,139 189,138 196,136 204,134 212,132 220,130 228,128 235,126 243,123 251,121 259,118 267,115 274,112 282,109 290,105 298,101 306,97 313,92 321,87 329,82 337,76 345,70 352,63 360,55 368,46" fill="none" stroke="#34d399" stroke-width="4"/><g font-size="15" fill="#e6edf3" text-anchor="end"><text x="48" y="51">1</text><text x="48" y="83">0.8</text><text x="48" y="131">0.5</text><text x="48" y="163">0.3</text><text x="48" y="211">0</text></g><text x="60" y="22" font-size="15" fill="#e6edf3">chance it is inside, given silence</text><text x="58" y="225" font-size="15" fill="#94a3b8">empty list</text><text x="378" y="225" font-size="15" text-anchor="end" fill="#94a3b8">complete list</text><text x="216" y="252" font-size="15" text-anchor="middle" fill="#94a3b8">how much the outside list announces</text><text x="270" y="170" font-size="15" text-anchor="middle" fill="#facc15">here, silence sounds like yes</text><path d="M300 154L348 80" stroke="#facc15" stroke-width="2"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(346 83) rotate(-57)"/></svg>
```

The model belongs to the lesson, and it simplifies. It supposes that the reader reasons with care, when the previous part showed that people underestimate what is missing. Both things push the same way: reading silence as "yes".

## Which items deserve a line
If what will not be done is infinite, where do you stop? The same logic of expected cost answers. A line costs the time to write it plus the time of everyone who will read it. It avoids a surprise, which costs $D$, with the chance $e$ that someone is counting on that item. It is worth writing when $e\,D$ exceeds the cost of the line.

With invented numbers: ten minutes to write it, thirty people reading for twenty seconds each, another ten minutes. That is twenty in all. If finding out late that an item is missing costs three days of rework and conversation, 1,440 minutes, the line pays for itself from a chance of 1.4%. **The threshold is very low.** If a single person in seventy would count on it, write it.

The sums also give the order. Put first the lines with the highest $e\,D$: those that many people expect and those that hurt most when they are missing. And they show when a line is not enough. If almost everyone counts on the item, the chance that somebody does not read becomes the main problem, and the case calls for a conversation before the document.

One cost stays out of the sums, because they cannot measure it. Each extra line dilutes the attention given to the others. A list of sixty items that all look alike hides the five that matter as well as silence does. Group by subject, cut what nobody would expect and leave the five at the top.

## "Only 4 more" changes the deadline in a way that is not a sum
The plan in the part "Break it on purpose" went from 11 to 23 weeks by adding three requests. In real life, requests do not all arrive on the same day. They arrive **while** people work, and the extra work opens more time for new requests.

::: teorema The deadline with requests arriving
If the team does one week of work per week and accepts, on average, $\rho$ weeks of new work in each week that passes, with $0 \le \rho < 1$, a plan of $W$ weeks ends in
$$ T = \frac{W}{1 - \rho}. $$
If $\rho \ge 1$, it does not end.
:::

::: demonstracao
During the $W$ weeks of the original plan, $\rho W$ weeks of work arrive. While those are being done, $\rho^2 W$ arrive. The total is $W(1 + \rho + \rho^2 + \dots)$, a geometric sum, which equals $W/(1-\rho)$ when $\rho < 1$ and grows without limit when $\rho \ge 1$.
:::

| New work accepted per week | Deadline of the 11-week plan |
|---|---|
| none | 11.0 weeks |
| half a day (0.1) | 12.2 weeks |
| a day and a quarter (0.25) | 14.7 weeks |
| two and a half days (0.5) | 22.0 weeks |
| nearly four days (0.75) | 44.0 weeks |

Half a day a week hardly shows. Half of the week doubles the project. The curve deceives because its beginning is gentle, and it is at the beginning that the habit of accepting forms. Notice too what does not appear in the sums: the time to discuss each request. An outside list changes more than what is accepted. It stops the same request, refused in March, from taking up an hour again in April, in May and in June.

How much new work arrives in real projects? The number most often repeated comes from Capers Jones, a consultant with a long collection of client data. He speaks of rates of requirements change from less than 1% to more than 4% a month [@jones2011, p. 2]. Use it with care: the collection is not public, and the text does not describe how the cases were chosen. If the rate is of that order, compound growth does the rest. Over twelve months, 1% a month gives 13% more; 4% gives 60%.

## The condition for coming back can be calculated
The lesson asks for each refused item to come with the condition that would bring it back. Where do you get that condition when the only reason is "it did not fit"?

Give each item a size and a value, and look for the set of highest value that fits into the weeks. This is the knapsack problem. Anthony Bagnall and colleagues formulated it for choosing a product's next release and showed that, in its general form, it is NP-hard: no method is known that guarantees the best answer in reasonable time for any large list [@bagnall2001]. With six items there are 64 possible groups, and a spreadsheet can handle them all. The values are invented.

| Item | Weeks | Value |
|---|---|---|
| lending | 5 | 10 |
| returns | 3 | 7 |
| search | 3 | 5 |
| fines | 4 | 4 |
| e-books | 6 | 8 |
| rooms | 2 | 2 |

The best group for each number of weeks:

| Weeks | Value | Inside |
|---|---|---|
| 12 | 22 | lending, returns, search |
| 13 | 24 | lending, returns, search, rooms |
| 14 | 25 | lending, returns, e-books |
| 15 | 26 | lending, returns, search, fines |
| 16 | 27 | lending, returns, e-books, rooms |

Now go back to 12 weeks and force fines to come in. They take 4, and 8 are left. Lending and returns fit into the 8, and are worth $10 + 7 = 17$. Without fines, the plan was worth 22. They only pay off if they are worth more than the difference, $22 - 17 = 5$. The same sum for the three requests:

| Request | Worth | Best use of what is left | Comes in if worth over |
|---|---|---|---|
| fines | 4 | 8 weeks, value 17 | 22 - 17 = 5 |
| e-books | 8 | 6 weeks, value 12 | 22 - 12 = 10 |
| rooms | 2 | 10 weeks, value 17 | 22 - 17 = 5 |

The last table answers the question. Fines are worth 4 and would come in if they were worth more than 5. **That is a condition for reopening**: "they come back if the board shows they are worth more than search". They are almost at the boundary, so it is honest to tell the board it was close. E-books are worth 8 and would have to pass 10. Rooms are far off, with 2 against more than 5.

The middle table holds a surprise. With 13 weeks, rooms come in. With 14, they **leave**, and so does search, to make room for e-books. With 15, search comes back. With 16, it leaves again, and rooms reappear.

The outside list is not a queue. Whoever writes "rooms are next, if there is time left" is promising something the sums contradict: with a little more time they come in, with even more they lose their place. So the condition should describe **what has to be true**, and not a position in the waiting line.

Three warnings about this calculation. The values are opinions that look like numbers; change each by 20% and see whether the choice holds, as [aula:tradeoff] teaches. The items are rarely independent: returns may not work without part of the fines. And the knapsack maximises the sum of the values without asking **whose** value it is. Two items worth 5 are equal to the calculation, even if one serves a thousand people in a hurry and the other the ten who have no alternative.

# linhas
## Anatomy of a line that survives its first argument
The lesson's lines have an item and a reason. To last for months and serve someone who was not at the meeting, a line has to answer five questions.

| Field | Question it answers | Example from the Sunflower network |
|---|---|---|
| item | what might someone expect? | charging fines for late returns |
| reason | why not, in one fact? | the city's rule changes in July |
| condition | what has to be true to reopen it? | the new rule has been published |
| meanwhile | who goes without, and what covers the gap? | the desk keeps noting it in the old system |
| who answers | who can reopen the conversation? | the head of customer service |

The fourth field is the one most often forgotten and the one that prevents most quarrels. Refusing an item does not make the need go away. Someone will go on doing it by hand, in a spreadsheet or in the old system. If nobody writes down that cost, it turns up as a surprise in another person's life.

Weak lines fail in similar ways. Compare.

| Weak line | What is wrong with it | A line that works |
|---|---|---|
| "the system must not be slow" | it is a requirement backwards | "reports with more than a year of data stay in the old system" |
| "integrations: out" | nobody knows which were expected | "there will be no data exchange with the university library" |
| "fines: out for lack of time" | the reason fits everything and does not say what would change it | "fines: the rule changes in July; doing them now means doing them twice" |
| "accessibility: version 2" | it is not optional, as you will see below | no line works here |
| "to be defined" | it is not a refusal | move it to the undecided list, with a date and an owner |

A test you can run at once: give the line to someone from another area and ask "what would you do if you needed this?". If the person knows whom to turn to and with which argument, the line is ready.

## Why the reason changes the refusal
The lesson says that a bare "no" becomes a dispute. There is research on this, from studies of justice in organisations. John Shaw, Eric Wild and Jason Colquitt brought together 54 independent samples and found strong effects of explanations, both on the sense of justice and on the reactions of those who heard them: co-operating, retaliating, withdrawing. The effect was greater when the outcome was unfavourable, which is precisely the case of someone who hears that their request was left out [@shaw2003].

There is an uncomfortable detail in the same study. The authors compare two kinds of explanation. In a **justification**, the person owns the choice and says why it was right. In an **excuse**, they say they had no choice. Excuses worked better [@shaw2003]. Whoever reads this in a hurry concludes that it pays to say "the rules do not allow it", even when they do.

Do not do that, for one ethical reason and one practical one. The ethical one is that it is a lie about who decided, and it takes away the other person's chance to challenge. The practical one is in the list itself: the condition for reopening depends on the true reason. If the written reason is "no contract" and the contract is signed, the person comes back, and rightly. What the study allows is more modest. **If the outside obstacle is real, say so clearly. If the choice was yours, own it and explain the criterion**, knowing that it will hurt a little more.

We read only the abstract of this article, and the samples come from varied contexts, and not from software projects. The exact size of the effect in a scope meeting is unknown.

## No list closes: that is why someone needs the final word
A contract that foresaw everything would make conversation unnecessary. Oliver Hart received the economics prize in memory of Alfred Nobel, in 2016, for taking seriously the fact that this does not exist. The parties are often unable to describe realistically, in advance, everything that may happen. The central idea of his work is that a contract unable to say *what* to do in each future situation must say **who has the right to decide** when the parties cannot agree [@nobel2016, p. 3].

Replace "contract" with "scope document" and the teaching holds. The two lists cover what was imagined. For the rest, the text needs a name. In the library's case, the last line sends it to the meeting, and the meeting has someone who decides. Without that, the undecided is settled by whoever has their hands on the keyboard, or by whoever insists most.

The same reasoning warns of a risk. Whoever has the right to decide what is not written gains power with each thing that goes unwritten. A supplier who knows that changes will be charged separately has little interest in pointing out what is missing from the list. Nor does a client who can say "that was implied". **Ambiguity tends to have an owner.**

## Out of the delivery is not the same as out of the design
So far, an item has either come in or stayed out. For whoever designs the system, there is a third answer. Fines will not be built now, and the design can **leave the door ready** for them: storing the date a book is due back, which nobody uses today, and without which the fines of July would have nothing to work from.

There is popular advice against this, "you are not going to need it". Michael Waterman, in his thesis on architecture in agile teams, describes it as part of keeping the design simple: do not prepare what might be needed or what can be deferred, because over-engineering wastes work and leaves the system harder to understand and to change [@waterman2014, p. 157, 242]. The advice is good as a default. The question is when to make an exception, and it has a sum.

::: exemplo When it is worth leaving the door ready
Preparing now costs $a$ weeks. If the item comes back, the preparation saves $s$ weeks. The chance that it comes back is $p$. Preparing pays, on average, when $p\,s > a$, that is, when $p > a/s$.

Storing the due date costs 0.2 week and, if fines come back, saves 3 weeks of rebuilding dates by hand. It pays from a 7% chance upwards. Preparing a generic fines calculation, with configurable rules, costs 2 weeks and would save the same 3. It pays only above 67%, and the rule has not even been published.
:::

The difference between the two cases is a criterion you can learn to spot: **keep the data that will not come back, and do not build the function that can wait.** A date that was not stored in March does not exist in July. A calculation that was not written in March can be written in July, by people who know more. The decision about the door deserves a sentence in the item's own line: "out; the design stores the due date, and nothing beyond that".

The opposite mistake happens too. "Since we are preparing for it anyway" is a common way of bringing in through the window what was refused at the door. If the preparation costs a large share of the item, it is the item, under another name.

## A boundary between two teams is checked from both sides
An exclusion of the "not us" type is a claim about someone else's work. It is complete only when that person agrees. The way to check is to put the two lists side by side.

| Matter | Team A's list | Team B's list | What it means |
|---|---|---|---|
| reader registration | inside | outside: it is A's | agreed |
| late notice | inside | inside | work done twice, and two notices for the same person |
| password change | outside: it is B's | outside: it is A's | a hole |
| out-of-date address | does not appear | does not appear | nobody thought of it |

The first two rows are settled with one message. The third is dangerous because **each document, read alone, is perfect**. Only the comparison shows the hole. The fourth is not found by comparing lists, because the silence on both sides agrees. For that one, you need to follow a real person through the whole service and ask, at each step, who looks after this.

Half an hour with the two lists on the table, before starting, is the cheapest meeting of the project. Repeat it when either of them changes.

## What silence is worth in Brazilian law
The sentence "silence becomes a promise" has a legal version, and it is more balanced than the saying "silence gives consent". Brazil's Civil Code says that silence amounts to agreement when circumstances or custom allow it **and** an express declaration of will is not required (art. 111). In a standard-form contract, the kind one side writes and the other accepts as a whole, an ambiguous or contradictory clause is read in favour of whoever accepted it (art. 423) [@codigocivil].

Read by someone who writes scope, the two rules point to the same care. Custom counts: if loading the old data was included in every previous project, keeping quiet about it now is risky. And whoever drafts the text carries the weight of ambiguity in certain relationships.

In public procurement, scope has a numerical limit. Law 14,133, of 2021, allows the public administration to change a contract by its own decision, and obliges the contractor to accept additions or cuts of up to 25% of the updated initial value, for works, services and purchases (art. 125). And it forbids such changes to **transfigure the object** of the contract (art. 126) [@lei14133]. These are two different brakes, one on quantity and one on nature. A private team would do well to copy the second: ask, at each change, whether the project is still the same one.

That rigidity has a cost, and there is Brazilian research on it. Joanna Bistene, at the Pontifical Catholic University of Rio de Janeiro, studied the contracting of software by the federal administration under the earlier law and described the conflict: the rule asks for requirements to be defined early, and requirements evolve [@bistene2016, p. 6]. Among 38 civil servants who replied, half agreed, and another 16% strongly agreed, that the contract would run better if there were policies for dealing with change without a formal amendment [@bistene2016, p. 107]. Those are 38 replies to 142 invitations [@bistene2016, p. 81], and the law has changed since. The underlying problem remains: a scope that does not say how it changes forces people to choose between breaking the text and delivering what nobody needs any more.

None of this is legal advice. Before using one of these rules in a contract, call the qualified person.

## An outside list written by the State
There is a Brazilian rule that does, on a national scale, what this lesson recommends for a project. Normative Instruction SGD/ME 94, of 2022, governs the technology contracts of much of the federal government. Before saying how to contract, it says **what may not be contracted**: more than one technology solution in a single contract, and the management itself of technology processes and of information security (art. 3). Technical support for that management is allowed, under the exclusive supervision of civil servants [@in94].

Read it as someone who studies exclusions. The line has an item, it has an exception and it makes clear where the boundary runs between supporting and deciding. What it does not carry, next to it, is the reason; that has to be looked for elsewhere. The type is "never, on principle": whoever governs cannot hand the act of governing to someone else.

Another article looks at day-to-day work. It is forbidden to ask people who work for the contracted company for tasks **outside the scope of the object** of the contract (art. 5, item IV) [@in94]. The rule reveals something management books say little about. Scope protects the budget and it also protects **people**. "Since you are here, could you have a look at this?" tends to be said to someone who is in no position to refuse. An outside list gives that person a sentence that is not their own, and is therefore safer to say.

This holds for teams with no public contract. If the person who receives the informal requests is the newest one, or the one from the contractor, the list is not complete until it says to whom they should pass them on.

## Who can say no, and what happens when that person disappears
Agile methods give a name to whoever answers for the boundary: the *Product Owner*. What happens when that person exists on paper and rarely appears?

Ana Paula Lima studied this for her master's degree at the University of São Paulo, in three projects of a single organisation. Two had nobody in the role. The third had someone appointed by the client, seldom present. Without that person at hand, between 35% and 47% of their tasks ended up with whoever looks after the team's process [@lima2022, p. 61]. And the arrangement that weighed most on the developers was that of the third project: the person existed, did not think through every scenario, and that caused rework [@lima2022, p. 66].

The author treats this finding as a hypothesis, and rightly, since these are three cases from one place. But the mechanism is plausible and will be familiar to many teams. **A vacant role makes it clear that somebody has to decide; a role held by someone absent makes everybody wait.** Another observation in the study points the same way: some tasks were done by nobody, among them communicating expectations at the beginning, during and at the end of each cycle [@lima2022, p. 62]. That is precisely the conversation the outside list demands.

Hence a rule for the fifth field of the line, "who answers": write a name and also **how quickly that person answers**. If they cannot answer within a week, name whoever decides in their absence.

## What cannot be left out
Not everything that could be refused may be refused. There is a floor, and it comes from outside the project.

The most common case in Brazil is accessibility. Law 13,146, of 2015, makes accessibility mandatory on websites kept by companies with a head office or commercial representation in the country and by government bodies (art. 63) [@lbi]. Writing "accessibility: version 2" in a project document does not create an exception to the law. It creates evidence that somebody knew.

The same logic applies to the protection of personal data, to the safety of those who use the system and to the sector's duties of keeping and recording. The practical criterion is to ask, for each exclusion: **if someone is harmed by this absence, does our list serve as an explanation or as an accusation?** If the answer is the second, the item does not belong on the outside list. It is a constraint, and what can be negotiated is the rest.

# quebre
## Trilogy: the project that had no baseline
In the early 2000s, the FBI tried to modernise its computers and its case system in a programme called Trilogy. The case system part, the Virtual Case File, was still not in place after three years. The inspector general of the United States Department of Justice published an audit in 2005, which describes calmly what happened to the scope.

The first cause it names is poorly defined requirements, which evolved while the project was under way. There were legitimate reasons to change: after the attacks of September 2001, the idea of adapting the old system no longer served, and a case of internal espionage raised the security demands. But during the first years there was no firm baseline for the project. One of the managers told the auditors that the scope had grown by about 80% since the start. As the baseline did not exist, no final cost and schedule were set either [@oig2005].

The contract completes the picture. According to the audit, it did not require specific completion milestones, had no critical decision points and carried no penalty for delay. The people interviewed said that weak statements of work were a main cause of the problems [@oig2005].

The case is used as a lesson about "scope that swells", and that reading is short. What was missing was not somebody to say no. **What was missing was the baseline against which a no would make sense.** Eighty per cent more than what? You can measure growth only from a written point. The report, in fact, lists eight factors, among them changes of leadership, the lack of an enterprise architecture and unrealistic schedules. Blaming everything on scope means choosing one cause among several because it makes a good slide.

## Healthcare.gov: the outside list written by the date
The second case shows the stopping rule arriving by way of the calendar. On 1 October 2013, the government of the United States opened the website where people would compare and buy health plans. The date was fixed. The audit office of the Congress, the GAO, reconstructed what happened.

The statement of work of 2011 said the system would offer **all** the capability needed [@gao2015, p. 16]. Two years later, at the opening, whole parts were not ready. People could not compare plans before creating an account and handing over their data. Small businesses could not buy through the module. Payment to the insurers depended on a manual process [@gao2015, p. 16-17].

Every large project delivers less than it dreamt of. What matters is how anybody knew what was inside. The GAO took a sample of 37 requirements in the enrolment module that had already been developed. Nine had been approved beforehand. Eight, after they had gone into development. **Twenty were never approved.** Of 67 requirements in another system, none was [@gao2015, p. 22]. The staff explained that they could not follow the process because of the hurry. For the GAO, without approval there was no way to ensure that the agency and the contractors understood the same thing.

Read this with the definition at the start of the lesson. A requirement without approval is neither inside nor outside: it is on the third list, and somebody is building it. When the date arrived, the choice of what would stay out was made by whatever was not ready.

One detail has consequences for people. Comparing before signing up was the part that best protected those who were still deciding, and it would have spared the system some load. That second half is our deduction, and not the report's. An outside list written months earlier would have forced somebody to defend that exclusion aloud.

The report also limits the lesson. It points to servers without enough capacity, coding errors and incomplete tests, alongside the requirements. And the GAO is an audit office: it looks for processes not followed, and finds them. A requirement approved in time can be a bad one all the same.

## What was going to stay out for ever, and came in
Outside lists get things wrong too. One of the best examples is public and good-humoured. During the project for version 3 of Python, the community wrote a document made only of what would **not** change, PEP 3099. It has a short reason, or an address for the discussion, next to each item. And it suggests that anyone who wants to reopen one of them should go outside and enjoy the day [@pep3099].

Two lines of that document say that there would be no alternative binding operator such as `:=`, and that `zip` would not gain a parameter to stop it from ending at the shortest sequence. Both exist in today's Python, and we tested them to confirm it:

| What the list refused | What happens today |
|---|---|
| the `:=` operator | it stores a result and uses it on the same line |
| the warning in `zip` | with `strict` switched on, two sequences of different lengths give an error |

The `:=` operator arrived in version 3.8 [@pep572]. The `strict` parameter of `zip` arrived in 3.10 [@pep618]. The second does exactly what the list said would not be done.

Did the list fail? There are two arguments. The first says it did not: the title speaks of Python 3000, the transition to version 3.0, and none of this went into that delivery. It did its job for years, sparing a team of volunteers from having the same discussions again. The second is a real flaw, visible from close up. The lines say "there will be no" without saying *for how long*, or what would change the answer. We searched the text of the two later proposals for a mention of PEP 3099 and found none. The old refusal did not help those who reopened the matter, except as a discussion to be dug up.

**"Never" is a deadline that almost nobody has the authority to set.** Prefer "not in this delivery" and write what would change it.

## What stayed out with a condition, and came back well
The Go language offers the contrast. It was released without generic types, and their absence had been among the most common requests since 2009. The project's questions page explains why they were left out at first: they did not seem essential to the goals of the time, and they bring a cost in complexity to the type system and to execution. The criterion for coming back is there too, told in the past tense: it took time to reach a design whose value was in proportion to the complexity [@gofaq].

The road was not short. A first attempt, acknowledged as flawed, dates from 2010; others came over the following decade; the proposal that led to the current design was published in January 2021 [@goproposta], and version 1.18 brought the feature [@gofaq].

```svg alt="Two doors: the one on the left, closed and red, with the words there will be none; the one on the right, ajar and green, with the words not yet and the condition for coming back" legenda="Compare the text under each door. Both refuse. Only the one on the right tells whoever asks what is worth working on."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="100" y="32" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">there will be none</text><text x="300" y="32" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">not yet</text><rect x="63" y="54" width="74" height="120" fill="#0f1419" stroke="#fb8b8b" stroke-width="4"/><rect x="68" y="59" width="64" height="112" fill="#43262a"/><circle cx="119" cy="118" r="4" fill="#facc15"/><rect x="263" y="54" width="74" height="120" fill="#0f1419" stroke="#34d399" stroke-width="4"/><path d="M263 54L309 68V186L263 174z" fill="#1f5a48" stroke="#34d399" stroke-width="3"/><circle cx="299" cy="126" r="4" fill="#facc15"/><path d="M200 40V276" stroke="#334155" stroke-width="2"/><rect x="24" y="174" width="152" height="6" fill="#64748b"/><rect x="224" y="186" width="152" height="6" fill="#64748b"/><g font-size="15" text-anchor="middle"><text x="100" y="212" fill="#e6edf3">no word on how long</text><text x="100" y="234" fill="#e6edf3">or what would change it</text><text x="100" y="264" fill="#fb8b8b">who returns, insists</text><text x="300" y="212" fill="#e6edf3">too costly today;</text><text x="300" y="234" fill="#e6edf3">back if worth the cost</text><text x="300" y="264" fill="#34d399">who returns, designs</text></g></svg>
```

Compare the two stories. PEP 3099 answers "what not". The Go text answers "why not, and what would have to be true". In the second case, those who asked knew what to work on: not on insisting, but on finding a better design. **A criterion for coming back turns a dispute into a design problem.** Two cases from programming languages do not prove a rule, and the second is quoted only because it ended well. What they show is that the difference between the two texts fits into one sentence.

## What research knows about scope that grows
The expression *scope creep* appears in every project management course. The evidence behind it is more modest than the certainty with which it is taught.

**A deep case study.** Elizabeth Bjarnason, Krzysztof Wnuk and Björn Regnell investigated a large software company that accepted more than it could do. They interviewed nine people and validated the results with six others [@bjarnason2012, p. 1]. The cause with the greatest impact was the continuous flow of requirements through several channels; the second, the lack of a clear view of the overall goal [@bjarnason2012, p. 13-14]. The effects include quality problems, delays and discouragement over work thrown away: "descoping" had become an everyday word in the company [@bjarnason2012, p. 9]. It is a single company, and the impact numbers come from six people. What the study gives is a mechanism, and not a frequency.

The most useful finding goes against common advice. Detailing requirements too much, too early, also appeared as a cause, because the effort spent on specifying something that later leaves is missed elsewhere. The authors conclude that specifying too little and too much can both lead to the same excess, and leave open how to find the balance [@bjarnason2012, p. 14]. The outside list helps here for a reason of cost: refusing with one line is far cheaper than specifying and refusing later.

**A large opinion survey.** Bakhtawar Komal and colleagues gathered 250 answers from software companies in Pakistan and found a negative association between factors of scope growth and project success [@komal2020, p. 1, 13]. The sample is not probabilistic, cause and effect were measured at the same moment by the opinion of the same people, and the authors acknowledge that the model explains a small part of the variation [@komal2020, p. 17]. Whoever lived through a bad project tends to remember everything as worse, scope included. It is association, and not cause.

**A dissertation that heard the whole team.** Geleta Kera, at Addis Ababa University, consulted the 56 project people of a technology company in Ethiopia. Dealing with scope change was the difficulty most often ticked. And the most cited source of change was "clients see the outcome and want change", ahead of errors in collecting requirements [@kera2022, p. 62, 64]. Poor definition of the scope was the least cited of all, although those who answered were among those who defined it.

This last finding changes the tone of the lesson. If the main source of change is people **seeing** what they asked for and understanding better what they need, then not every entry into the plan is a leak. Part of it is learning, and refusing to learn is a way of delivering the wrong thing on time.

## Taking away later hurts more than refusing before
Medicine studies a sister problem under a name of its own, de-implementation: how to get a health system to stop offering a test or treatment that does not help. Wynne Norton and David Chambers show that stopping is not the reverse of starting. Obstacles appear that adoption does not have. Patients are afraid of going without the test, and many people believe that more care is always better care. The professional may be seen as someone who is withholding something necessary. There is also fear of lawsuits, and revenue at stake [@norton2020].

The authors separate four actions: **remove** it altogether, **replace** it with something else, **reduce** its frequency and **restrict** it to those who do benefit [@norton2020]. All four serve, as they stand, for a scope item. "Outside" seems to have a single form. Fines can go, can be exchanged for a notice, can apply only to books reserved by someone else or only in some libraries. Many negotiations stuck at yes or no come loose when somebody asks which of the four.

The comparison has another consequence, about timing. A feature refused before it exists has against it the person who asked. A feature withdrawn later has against it those who grew used to it, whoever wrote the manual and whoever built a career looking after it. **The "no" grows more expensive with each day it is put off**, which is one more reason to write the list early. The parallel is ours: a useless test causes harm, and a badly thought-out fine causes irritation. The feelings around the loss are alike; the consequences are not.

## Who pays for the written line
**The boundary follows the map of power.** In projects, the items left out are rarely the board's. They tend to belong to those who are not in the room: the translation, the screen reader, the person with no internet, the customer service team that will have to type everything twice. Ulrich's question, who speaks for those who are affected and do not take part, is the cheapest defence [@ulrich2005, p. 11]. Before closing the list, read each line and say aloud the name of the group that will feel the gap.

**"That is out of scope" can become a shield.** The sentence ends the conversation and saves people from thinking. When someone points out a risk and hears it, the risk goes on existing, now without an owner. A risk is not a request: it deserves an answer of its own, even if the solution does not fit.

**"Later" is often a polite "no".** If no "not now" item has ever come back in two years, the category is lying. Change its name to "no" and give people back the right to look for another solution.

**A long list has the flaw shown by the earlier calculation.** The more complete it looks, the more each absence is read as "yes". Ten lines with the sentence about the undecided protect more than a hundred without it.

## Taking out what had already been drawn
Turning down a new request is one conversation. Taking out something that has already appeared in a presentation is another, because someone was already counting on it.

The Sunflower network's first design had a chart of the demand for books over the next ten years, district by district. Igor made it in an afternoon, and Selma, from the board, showed it at the town hall. The new system, however, will have only a few months of data when the chart goes live. The old system counted loans in another way, and the two series do not join up.

"That is a guess," says Igor. "It is the only sheet the mayor understood," answers Selma. Both are right. She has to defend the budget before someone who has three minutes. He knows that the number will travel with nobody beside it to explain. Notice that Igor is criticising a drawing of his own: it helps to say "I did this too early" instead of "you asked for this".

| route | gains | loses |
|---|---|---|
| keep it, with a warning underneath | Selma delivers what she showed | the warning vanishes in the first copy, and building work may be decided on a guess |
| take it out and say nothing | the screen is honest | Selma finds out in the meeting |
| replace it with one year, as a range, and write what would bring the ten back | a number that can be defended | the feeling of control that ten years gave |

They took the third. The line went to the outside list:

**Demand over ten years.** Reason: the new system has a few months of data, and the old count is different. It comes back when there are two complete years, and only as far as the measured error fits the decision. Meanwhile, the one-year estimate holds, as a range. Who reopens it: Selma, with Igor.

Why two years? With only one, a fall in January may be the holidays or a trend, and nothing in the data separates them. Two is still little. It is the minimum for seeing a month repeat itself. This is the lesson's criterion, and not a rule of statistics. In the author's practice, **taking out a chart is also an architecture decision**, and deserves a reason and a condition like any other.

### "They will think we do not know"
That is Selma's fear, and it is reasonable. Anne Marthe van der Bles and colleagues ran five experiments, with 5,780 people in all, on telling the public that a number is uncertain. People noticed the uncertainty. Trust in the number and in whoever gave it fell a little, and mostly when the uncertainty came in words rather than in figures [@vanderbles2020]. "Between 38,000 and 46,000 loans" risks less than "about 42,000, though it may vary a good deal". The study dealt with facts and news. A council deciding on funding may react in another way.

Igor does not hand over only the refusal. He sits down with Selma and asks what the mayor decided when he looked at the old sheet. It was one thing: whether to open the library on Saturdays. For that, one year is enough. The new sheet answers the question, and the person who corrects the earlier one is Selma, with a sentence ready: "that projection went too far for the data we have. This one I can defend". Igor goes with her and says that he made the first.

::: exercicio Take out an item that was already promised
Choose something that appears in a plan of yours and that the data does not support. Write the line for the outside list, with five fields, and the message to the person who was counting on it most.
:::
::: solucao
The line gives the item, the reason, the condition, what covers the gap and who reopens it. The message says first what changes for the person, then the reason, and ends with what they can use now.

**Marking, from 0 to 5.** The condition describes a fact that can be checked, and not "when possible" (1). The message arrives before the meeting, and in private (1). Whoever wrote the original item includes themselves (1). There is a substitute that serves the same decision (1). The reason is the true one (1).
:::

**One step up.** A principal asks which decision each chart changes, and proposes removing those that change none. A director accepts taking less to the meeting and protects the person who said "we do not know": if the next Igor learns that admitting it is costly, she will receive more handsome charts and fewer warnings.

## When not to use it
- **In exploration.** If the work is to find out what to do, set the time and the question, and leave the content open. An outside list in a two-week prototype is ceremony.
- **In place of a difficult conversation.** If the board thinks fines are included, do not let it find out by reading. Tell people first and write afterwards.
- **To win a technical argument.** "We will not use that database" is a decision with alternatives, and deserves to be treated as one.
- **When nothing limits you.** If the item fits, is useful and nobody objects, do it.

# agora
## A completed template, for you to copy
This is the scope section of the Sunflower network with everything the lesson has added. The names and numbers are fictional.

::: exemplo Scope of the lending system replacement, version 3
**Goal.** To lend and return books without depending on the old system, whose support ends in December.

**Capacity.** 12 team weeks. **Inside (11):** lending, 5; returns, 3; catalogue search, 3. The week left over is for surprises and is not for sale.

**Outside this delivery:**

- **Late fines.** Reason: the city's rule changes in July. Comes back when the rule is published. Meanwhile, the desk notes them in the old system. Who reopens it: head of customer service.
- **E-books.** Reason: there is no contract with publishers. Comes back when there is a signed contract and 6 weeks. Meanwhile, the consortium's current service stays in use. Who reopens it: collections director.
- **University library data.** Reason: the university looks after it; confirmed with them on 3 March. We will not bring it back.

**Never, on principle:** handing over or selling anyone's reading history.

**Undecided.** Whatever does not appear above has not been decided. Write to the coordinator; the answer comes out of Thursday's meeting and goes back into this document.

**Who feels the gap.** People who read with a screen reader were consulted: the new search replaces the old one only when it works with one.
:::

## What to say when the request arrives
Refusing in writing is half of the task. The other half is the conversation. This sequence fits into two minutes and follows what the earlier parts showed.

1. **Understand the need before the request.** "What can you not do today?" Sometimes the answer is already in the plan, under another name.
2. **Show the price in the total.** "It is 4 weeks. We would go from 11 to 15, and we have 12."
3. **Offer the swap or the date.** "What would leave so that it can come in? Or which date would move?" Whoever asks often knows a priority you do not.
4. **Give the true reason and the condition.** "It stays out because the rule changes in July. Once the rule is published, we reopen it."
5. **Say what covers the gap.** "Until then, the desk carries on as it does today."
6. **Write it in front of the person.** If they do not recognise their own request in the line, the line is wrong.

## Follow the list, and not only the plan
The outside list also tells a story over time. Krzysztof Wnuk, Björn Regnell and Lena Karlsson created a chart in which each feature is a horizontal line, coloured while it is in scope and blank when it leaves. Used in three projects at a large company, it helped to direct the investigation towards the reasons behind the decisions [@wnuk2009]. You do not need the chart to begin. Once a month, look at three numbers:

- **How many items left after they had been started.** That is work thrown away, and a sign that the refusal is arriving late.
- **How many "not now" items came back.** If it is always zero, the category has become a polite way of saying never.
- **How many repeated requests the list answered by itself.** That is its gain. If nobody consults it, it is in the wrong place.

## Exercises
::: exercicio 1. Refusal or requirement?
Classify each sentence as an out-of-scope item, a requirement backwards, a constraint, a refused option or undecided: (a) "the system must not lose loans"; (b) "there will be no mobile app; the site works on a phone"; (c) "the law requires us to keep the records"; (d) "we will not send notices by text message, but by email"; (e) "report by neighbourhood: check with the board".
:::

::: solucao
(a) A requirement backwards: nobody would expect a system that loses loans on purpose. (b) Out of scope, and a good one: someone would expect an app, and the sentence says what covers the gap. The reason and the condition are missing. (c) A constraint. (d) A refused option: the goal of notifying people still stands, and the means has changed. If people without email get no notice, there is also a hidden exclusion, which has to be written. (e) Undecided. It needs a date and an owner so as not to become silence.
:::

::: exercicio 2. Read the silence
A document announces, in your experience of the team, 80% of what was left out. You expected, with a 50% chance, that label printing was included, and it does not appear. (a) What is the chance that it is inside? (b) The team improves and starts to announce 95%. Does the chance rise or fall? (c) What do you do in both cases, and what does it cost?
:::

::: solucao
(a) $0.5 / (0.5 + 0.5 \times 0.2) = 0.5/0.6 \approx 83\%$. (b) It rises: $0.5/(0.5 + 0.5 \times 0.05) \approx 95\%$. The better the team writes, the more convincing the silence becomes.

(c) You ask, in both cases. It costs one message. Even at 95%, there is 1 chance in 20 of finding out at the end that nobody will do the labels. The calculation also supposes that inside items may be missing from the document. If the team lists **everything** that is inside, silence means something else: outside or forgotten. That is why the sentence about the undecided is worth more than any deduction.
:::

::: exercicio 3. The flow that fits
A plan has 18 weeks. The board promises delivery in 24. (a) How much new work per week can the team accept, on average? (b) In the first four weeks, 2 weeks of new work came in. If the pace continues, when does it end? (c) Write the sentence you would say to the board.
:::

::: solucao
(a) From $24 = 18/(1-\rho)$ we get $1 - \rho = 0.75$, so $\rho = 0.25$: a day and a quarter per week. (b) The pace is $2/4 = 0.5$. The deadline would go to $18/0.5 = 36$ weeks. (c) For example: "At the current pace of requests, we finish in week 36, and not in week 24. To keep the date, we can accept up to a day and a quarter of new work per week. Who chooses what goes into that space?".

Four weeks are few for estimating a pace, and requests tend to arrive together around demonstrations. Say that too. An early warning, with its caveat, is worth more than certainty in week 20.
:::

::: exercicio 4. Qualifying exam: the enrolment portal
An education department, fictional, is about to launch a school enrolment portal in 16 weeks, before term starts. The plan has 15. You arrive to close the scope. This is what is on the table:

- **Waiting list** (4 weeks). The head of the department wants it. The lawyers say the priority rule is in dispute.
- **Screen reader version** (3 weeks). The current document says "version 2". The supplier assures you that "nobody complained in the pilot".
- **Service without internet.** It is on no list at all. The head of a rural school says that a third of the families have no connection. Nobody has measured it.
- **Mobile app** (8 weeks). The deputy mayor announced it in an interview.
- **Integration with health, to check vaccinations** (estimates of 2 and of 9 weeks). The health team says it is education's job. Education's document says it is health's.

The plan also has a "dashboard of indicators" (3 weeks) and "enrolment, transfer and receipt" (12). Write the outside list, the inside list and what still has to be found out. Justify it in up to 250 words. There is more than one defensible answer.
:::

::: solucao
**Screen reader.** Not negotiable: there is a legal duty, and "nobody complained" describes those who managed to reach the pilot. It comes in, with 3 weeks. The sums now require something to leave: 15 + 3 = 18, for 16.

**Dashboard of indicators.** The natural candidate to leave, with 3 weeks. Back to 15. Who feels the gap: the department itself, which can use an exported spreadsheet. Cutting the dashboard is a defensible answer; reducing it to a report is another. A weak one is cutting the screen reader, or accepting 18 and hoping for a miracle.

**Waiting list.** Outside, of the "something is missing" type. Condition: the priority rule has been settled. Programming a rule in dispute would mean settling the dispute through code, and that is not for the team to do. Meanwhile, the school records families in order of arrival, with date and time, which serves any future rule.

**No internet.** This is the trap: it sits in the silence. It cannot be decided yet, and that has to be said in writing. Find out within a week how many families there are, school by school. A cheap way out is service in person with the same screen, used by school staff. "A third" is one person's word, and she is the only one who knows that place.

**App.** Outside, "not now". The portal that works on a phone covers the need. The hard part is the announcement: someone has to speak to the deputy mayor before he reads it. The document does not do that.

**Vaccinations.** Two documents say "not us". Before estimating, arrange a conversation with both teams. The distance between 2 and 9 weeks says that each person imagined a different integration. Outside for now, with an owner and a date for the conversation, and the paper certificate covering the gap.

**Marking criteria (10 points).** Treats accessibility as a floor, and not as an item to prioritise (2). Notices the item that is on no list (2). Makes the sums fit into 16 weeks or says which date moves (2). Gives a reason, a condition and cover for each exclusion (2). Notices the hole between the two departments (1). Remembers that the announcement calls for a conversation, and not for a line (1). Points are lost for settling the legal dispute in place of those who should settle it.
:::

## A research project that fits into four months
**Question.** Does an outside list with the sentence about the undecided reduce the difference between what people assume and what is planned?

**Method.** Ask 90 people, from different areas, to read the description of a fictional project. Assign one of three versions at random: only what is inside; inside and outside; inside, outside and the sentence. Then show twelve items and ask, for each, whether it will be delivered, with how much confidence, and what the person would do if they needed it.

**Measures.** Correct answers per item, separating listed and unlisted. Confidence in the mistakes. The proportion who answer "I would ask". The prediction of this lesson's model is risky, and good for that reason: on **unlisted** items, the second version should produce *more* wrong certainty than the first.

**Threats.** Reading a text for ten minutes is not living with a project. Participants lose nothing by being wrong. The description may suggest the answers; test it first with five people. Register the hypothesis before collecting, and work out the sample from a pilot, because 90 may be too few.

# lembrar
## Closing the scope or embracing change
There is an old debate behind this lesson. One tradition says: define well, freeze, control the changes. Another replies: nobody knows what they need before seeing it, so deliver a little, learn and change.

The Trilogy case feeds the first. Without a baseline, growth of 80% went by with nobody able to say when it had become too much. The research in Ethiopia feeds the second: the largest source of change was seeing the outcome. The Swedish study sits in the middle. The company was moving to agile practices, and those who answered thought that the excess was still there and had become more manageable, with a single queue of priorities and teams that brought several functions together [@bjarnason2012, p. 13, 15].

The two traditions agree more than they admit. Neither argues that change should come in quietly. The difference lies in **how often the list reopens**: by formal amendment, once a year, or by meeting, every two weeks. An outside list serves both. In the first, it is part of the contract. In the second, it is what stops each cycle from starting the previous one's discussion again.

The choice between the two depends on the price of changing, and not on temperament. Where changing is cheap, reopen all the time. Where there is a contract, equipment, a law or another team resting on what was said, reopen on set dates and with a reason.

## The rival theory: sometimes ambiguity does the work
This whole lesson supposes that clarity is good. There is a tradition that disagrees, and it has arguments.

Eric Eisenberg argued in 1984 that clarity is not a sensible standard for measuring communication in organisations. People have multiple goals, which often collide, and they communicate in ways that do not always reduce ambiguity and still work. For him, strategic ambiguity does three things: it allows unity among people who disagree, it makes change possible and it **preserves privileged positions** [@eisenberg1984]. The third item is not praise. It is the part that hasty defenders of the idea forget to quote.

Ib Gulbrandsen found something similar when he followed the communication department of a large private company. The written strategy was clear on paper and treated as ambiguous from day to day, and that gave each person room to find their place without blocking the work. He also records the cost: part of the team did not feel that the strategy was theirs. And he warns that the company had money and room to fail [@gulbrandsen2019, p. 19-21 of the manuscript].

Carry this into the Sunflower network's meeting room. The board wants to end fines; the city wants to charge them. If the first line of the document says "the system will never have fines", the project may die at the first meeting. "Fines are not part of this delivery" lets both sides sign, each with its own hope. That is strategic ambiguity, and it may be the right thing to do.

The two sides fit together when you ask **what** it is wise to be vague about. A proposal, which is the lesson's and not the authors':

| May stay open | Has to be clear |
|---|---|
| why each side supports the project | what will be delivered and when |
| what will happen in two years' time | what will **not** be delivered now |
| which vision of the future will prevail | who goes without, and what covers the gap |

The criterion behind the table is who bears the mistake. If the vagueness leaves two boards in peace, and nobody makes a bad decision because of it, it is doing its job. If somebody is going to plan the year, let a person go or switch off a system counting on what will not come, it is a false promise, even though nobody has lied. **Be vague about the reasons, if you must. Never about the gap.** And when the ambiguity is deliberate, at least two people should know it and have set the date for undoing it.

## What is still open
::: aberto Does an outside list improve a project's outcome?
In this search we did not find a study that isolated the effect of writing exclusions. What exists is the recommendation of those who use them [@ubl; @kep], a plausible mechanism, from psychology [@fischhoff1978; @jin2021], and studies of scope that do not measure this practice. **How to investigate:** the experiment in the part "Your turn" measures understanding. To measure outcomes, you would have to follow similar projects with and without the list. **Threat:** teams that write good lists probably do other things well. **What would change the conclusion:** if understanding improved and the deadline did not, the list would serve honesty, and not efficiency. It would still be worth it, for another reason.
:::

::: aberto How do you tell learning from a leak?
The studies count scope changes as if they were of a single kind. A change that corrects a misunderstanding and one that accommodates whoever shouted loudest go into the same column. **How to investigate:** ask, for each accepted change, for the sentence "what do we know today that we did not know?", and compare the fate of those that have an answer with that of those that do not. **Threat:** people learn quickly to write a good answer.
:::

::: aberto Who is left out by the outside list?
Ulrich's criticism is decades old, and in this search we did not find a measurement of which groups lose most when scope gets tight in software projects. **How to investigate:** collect public documents from government projects, classify each exclusion by the group it affects and check how many came back. **Threat:** the most serious exclusions are the ones nobody wrote down, and they do not appear in the sample.
:::

## What to take from this lesson
**Write three things: what is inside, what is outside and what to do with the rest.** The third is the one almost everyone forgets.

**Only what somebody would expect goes on the outside list.** If nobody was counting on it, the line is noise.

**True reason, condition and cover.** The reason allows a challenge, the condition allows a return, and the cover says who lives with the gap until then.

**An almost complete list makes silence look like a "yes".** Say what the silence means.

**"Only 4 more" is compared with the total, and not with 4.** And work that arrives every week stretches the deadline more than the sum suggests.

**Some things cannot be left out.** The law, safety and the dignity of those who use the system are the floor, and choice begins above it.

**Read the list through the eyes of whoever is not in the room.** They are the person who will live with it.
