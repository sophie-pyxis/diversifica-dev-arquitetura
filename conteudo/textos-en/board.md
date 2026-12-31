# ideia
## A forum exists when a choice does not fit inside one team
A team that decides and lives with the consequences needs no forum. The trouble starts when the people who choose and the people who pay are different. Five areas can create five customer records, each one reasonable to those who made it, and the bill lands on whoever serves the customer who has moved house. Economists call this effect on third parties an **externality**. The forum is one way of putting those who choose and those who feel it in the same room.

::: definicao Architecture forum
A group with a known membership and with **authority** to decide a declared class of technical choices that go beyond one team. It is described by seven fields: what it takes, how far its authority goes, what a request must bring, who takes part, which rule closes the decision, how soon it answers and with what exits. An eighth field, the **appeal**, says where disagreement is taken.
:::

This definition by fields belongs to the lesson. It gathers what the literature tends to keep apart. Oliver and colleagues, in a review of committee work, note that "committee" and "board" have similar meanings: people appointed for a particular function or business [@oliver2018, p. 2]. Kotusev and colleagues describe architecture governance bodies as groups of architects who make significant planning decisions and grant approvals [@kotusev2023]. Reiter, in a dissertation on four German companies, puts the weight elsewhere: the architecture board represents the stakeholders and looks after consistency between the parts, reuse, compliance and openness about reasons [@reiter2019, p. 60].

The three descriptions do not contradict one another, and the difference between them is practical. If the forum is made of specialists, it tends to decide well about technique and badly about who loses. If it is made of representatives, the reverse happens. Membership is already an architecture decision.

| Common name | What sets it apart | Question that reveals the confusion |
|---|---|---|
| Architecture forum | Decides a class of choices that crosses teams | Who can say no, and with what effect? |
| Community of practice | Learns and proposes, with voluntary membership | What happens if nobody follows the proposal? |
| Portfolio committee | Decides what to spend on and in what order | Does it discuss the design or the budget? |
| Change committee | Releases deliveries to production | Does it see the choice or only the finished package? |
| Advisory group | Gives an opinion to whoever decides | Whose name is on the decision? |

All four companies studied by Reiter had an architecture board and an executive board; three had a community of practice; three, a product portfolio board; two, a centre of excellence [@reiter2019, p. 62]. Forums hardly ever live alone. Much of the delay comes from a request that visits three of them while nobody knows which one closes the matter.

TOGAF gives the architecture board a chapter of its own, in the volume on capability and governance. The official text asks for registration before reading, and it did not open for us in this research. This lesson therefore attributes to TOGAF no rule about membership or quorum. The points of the cycle where the forum appears are in [aula:prelim], [aula:faseg] and [aula:faseh].

## The signature can sit with the forum and the choice with someone else
In 1997 Philippe Aghion and Jean Tirole separated two things that the organisation chart blends. **Formal authority** is the right to decide. **Real authority** is effective control over the decision. The second depends on who holds the information [@aghion1997, pp. 1-2].

The reasoning fits into one scene. The chair of the forum may refuse any proposal. The day before the meeting, however, eleven proposals of twenty pages arrived. She did not read nine of them. Faced with a proposal she does not understand, refusing at random would be worse than accepting the suggestion of those who studied the case. So she approves. Aghion and Tirole show that this is rational: a poorly informed principal rubber-stamps the subordinate's proposal for fear of picking something worse, and with too many activities under her formal authority she loses control and unwillingly endorses many poor projects [@aghion1997, p. 3].

```svg alt="Two situations with the same signature. When the forum has read and understood, the forum chooses. When it had no time to read, the forum signs and the team was the one that chose" legenda="Compare the filled boxes. The signature is the same in both rows, and the choice has moved. Formal authority is signing; real authority is choosing."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="10" y="16" width="380" height="100" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="24" y="42" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">The forum read and understood</text><rect x="24" y="56" width="140" height="44" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="94" y="83" font-size="15" fill="#e6edf3" text-anchor="middle">forum signs</text><path d="M168 78L213.0 78.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(213.0 78.0) rotate(0)"/><rect x="226" y="56" width="150" height="44" rx="8" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="301" y="83" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">forum chooses</text><rect x="10" y="134" width="380" height="100" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="24" y="160" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">The forum had no time to read</text><rect x="24" y="174" width="140" height="44" rx="8" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="94" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">forum signs</text><path d="M168 196L213.0 196.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(213.0 196.0) rotate(0)"/><rect x="226" y="174" width="150" height="44" rx="8" fill="#facc15" stroke="none" stroke-width="2"/><text x="301" y="201" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">team chooses</text></svg>
```

The consequence runs against common sense. Those who want more control usually lengthen the list of what must pass through the forum. In the model, a longer list divides the same attention among more items, and real control **shrinks**. The forum that decides everything is the one that chooses least.

The authors point to other factors that move real authority to the proposer even when formal authority stays above: urgency, a reputation for not interfering in what matters little, good performance measurement and several superiors who must agree before they intervene [@aghion1997, p. 3]. Each has an everyday version in a forum. The request that arrives with a deadline of tomorrow has already been decided by whoever brought it.

::: exemplo A case documented outside companies
Sharma, Savarimuthu and Stanger studied twenty years of messages from the community that decides changes to the Python programming language. The project leader had the final word and could go against everyone. In most proposals, the authors report, he ratified a position the community had already reached; in a single recorded case, he decided against the majority [@sharma2021]. Formal authority belonged to one person. Real authority belonged, almost always, to those in the discussion.
:::

A rubber stamp therefore has two readings. It can be neglect: nobody read. It can be trust: the discussion took place earlier, in everyone's sight, and the forum confirmed it. In one of the companies studied by Reiter, the architecture board decided nothing in the meeting, because principles and decisions came ready from the communities [@reiter2019, p. 64]. A high approval rate does not tell the two apart. What does is whether an earlier discussion was recorded.

## Authority belongs where information and interest point the same way
The limit of authority answers the question "who decides what without asking anyone". Aghion and Tirole's model helps you to choose it, because it shows what is won and what is lost.

Delegating for real, with no power to reverse, raises **initiative**: people who know they will not be overruled invest more in studying the problem. The cost is **loss of control**: they will pick what they prefer, which is not always what the organisation would have preferred [@aghion1997, p. 3]. The weight of each side depends on **congruence**, the chance that the team's best option is also good for the whole.

| The request | Who knows more | Interests aligned? | Where to put authority |
|---|---|---|---|
| Internal library of one service | The team | Yes | With the team |
| Format of a message read by eight teams | Shared out | In part | With the forum, including the readers |
| Supplier on a five-year contract | Shared out | Little: the cost of leaving falls on someone else | With the forum, plus finance and legal |
| A change that touches personal data | Those who know the rule | Possible conflict with the deadline | Outside the team and outside the forum |

The last row deserves attention. There are choices in which not even the forum has authority: it receives the opinion of whoever answers for the risk and lives with it. The division between those who operate, those who challenge and those who audit is in [aula:tresLinhas], and how far each choice can be undone is in [aula:reversivel].

Cost, such a common criterion, is a crude substitute. Tamborim's single customer record cost 30,000, less than the 50,000 limit, and still had to go to the forum, because it crossed five areas. Money measures the size of the expense for whoever asked. What matters is the size of the effect on those who did not ask. The "Line by line" part below shows how to draw a money limit from an explicit sum, and how much it moves when the forum is slow.

## A meeting can decide a great deal and resolve little
In 1972 Cohen, March and Olsen proposed looking at some organisations as **organised anarchies**: ill-defined preferences, processes that even the members do not understand and participation that changes from one week to the next. They used universities as their example and said that the description fits any organisation in part, part of the time [@cohen1972, p. 1].

The image that became famous is the garbage can. Each opportunity to decide is a can into which people throw problems and solutions as they turn up. A problem looks for a meeting where it fits; a solution looks for a problem to justify it; a person looks for a decision to take part in. The model describes three ways in which a decision comes out [@cohen1972, p. 8]:

- **By resolution:** the group works on the problem until it has enough energy to solve it.
- **By oversight:** the decision comes out quickly, without anyone noticing the problems attached to it.
- **By flight:** the problems leave that decision and attach themselves to another; now it can be made, and nothing has been solved.

In the article's simulations, 12.3 of the 20 problems on average ended unsolved, although almost every choice was made [@cohen1972, p. 9]. Of the choices made, 40% solved problems; under light load it was 55%, and under moderate load, 30% [@cohen1972, p. 9]. Deciding and solving are separate accounts.

::: debate Has the model stood the test of time?
The 1972 program drew harsh criticism. Bendor, Moe and Shotts noted, among other points, that in the original code problems and people moved in blocks, so that the text described one mechanism and the program ran another. Fioretti and Lomi report this critique and rebuilt the model with independent agents. Of the eight original conclusions, five were confirmed, among them that most decisions come out by oversight; three did not hold [@fioretti2008].

What remains is a plausible mechanism, reproduced in a second implementation. What is missing is direct measurement: both works are simulations, and neither observed an architecture forum.
:::

Translate this into the minutes. "Let us look deeper" is a flight: the problem leaves this meeting and looks for another. "Approved", when nobody has mentioned the four areas affected, is an oversight. The three lines on the tag, what, who and when, are there to stop either of them from passing for a resolution.

## Deciding and advising are different services
A forum can be **deliberative**, when the decision is its own, or **consultative**, when it gives an opinion and someone else decides. Mixing the two is the most common source of the question "but was that approved or not?".

There is Brazilian evidence on this. In a 2018 dissertation at the Catholic University of Brasília, Adriana Salgueiro read the founding acts of 24 technology committees in ministries and other bodies of the federal administration. Half declared themselves deliberative. Another 12.5% were consultative, and 8.3% called themselves steering and consultative at once. In 29.2% of the cases, seven committees, the act did not say what their nature was [@salgueiro2018, p. 114].

The omission had a legal effect. The same dissertation quotes a 2014 federal rule on technology procurement under which, if the committee was not deliberative, approvals fell to the highest authority of the body [@salgueiro2018, p. 88]. Those who left the word out could not tell whose signature was needed. We did not check whether that rule is still in force; it appears here as history.

Being consultative is not being lesser. In a study with fifteen architects in a European software company, 53% of the teams said they decided in a **consultative** style: one person decides after hearing the others. The reason given was to avoid deadlock and decide in time without losing the team's opinion. In the same study, most saw the architecture steering groups in a good light, and consulting them was largely voluntary [@dasanayake2017]. It is one company and fifteen interviews. The clue is still a good one: a forum that helps to reduce the complexity of the problem gets sought out.

# imagine
## The workshop gets the tag right and hides whoever is not at the counter
The comparison is right about the essential point: whoever leaves the bicycle wants to go home with an answer they can use. It misleads in three ways.

**At the workshop there is only one owner.** The bicycle belongs to the person who brought it, and the repair does not disturb the neighbour. In the forum, one team's request changes other people's lives, and many of them do not even know the bicycle has come in. A complete tag would have a fourth line: who loses from this decision, and whether that person was heard.

**The workshop knows bicycles.** The person repairing knows more than the person asking. In the forum it is often the other way round: the team studied the case for three weeks and the group has twenty minutes. The forum's job is to bring what the team had no way of knowing, such as the change another area is planning for March.

**The workshop does not fight over who goes first.** On an agenda, order is power. Further down we will see a case in which the order of the votes picks the winner, with the same people and the same preferences.

# preveja
## Meetings tend to repeat what everyone already knows
Imagine that the forum has all the information it needs, only scattered. Three facts are known to everyone and favour option A. Three others, which together show that B is better, each sit in one person's head. Social psychologists call this situation a **hidden profile**. What do you think happens in the conversation?

```svg alt="Three people in the meeting. All three know facts A, B and C. Each one knows a further fact that the others do not have" legenda="Count the blue ones: three facts repeated nine times. The yellow ones are three facts, and each depends on one person speaking."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><rect x="12" y="12" width="120" height="140" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="72" y="34" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Sales</text><rect x="22" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="37" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">A</text><rect x="57" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="72" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">B</text><rect x="92" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="107" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">C</text><circle cx="72" cy="114" r="20" fill="#facc15"/><text x="72" y="120" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><rect x="140" y="12" width="120" height="140" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="34" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Data</text><rect x="150" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="165" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">A</text><rect x="185" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="200" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">B</text><rect x="220" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="235" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">C</text><circle cx="200" cy="114" r="20" fill="#facc15"/><text x="200" y="120" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><rect x="268" y="12" width="120" height="140" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="328" y="34" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Risk</text><rect x="278" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="293" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">A</text><rect x="313" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="328" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">B</text><rect x="348" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="363" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">C</text><circle cx="328" cy="114" r="20" fill="#facc15"/><text x="328" y="120" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><rect x="12" y="170" width="16" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="36" y="184" font-size="15" fill="#e6edf3" text-anchor="start">what all three already know</text><circle cx="20" cy="208" r="8" fill="#facc15"/><text x="36" y="213" font-size="15" fill="#e6edf3" text-anchor="start">what only one of them knows</text></svg>
```

The common prediction is that discussion will bring the facts out. The typical result is different. Groups discuss what was already shared more than what only one person knows, and so confirm the worse option [@nicholson2021, p. 2]. A meta-analysis by Lu, Yuan and McLeod gathered 65 studies carried out over 25 years. As Nicholson and colleagues report it, the share of exclusive information that was actually pooled had a correlation of 0.56 with the quality of the decision [@nicholson2021, p. 2]. That is a large correlation for the field. These are, however, laboratory tasks built to have a right answer, which a real forum rarely has.

The same article reports an experiment that changes one small rule. When participants knew their colleagues' preferences before the discussion, 28% found the best option; without that information, 61% did. In face-to-face groups, those who exchanged facts first and preferences afterwards got it right 40% of the time, against 7% for those who did the reverse [@nicholson2021, pp. 3-4].

::: exemplo An agenda rule that follows from this
On the request page, the first part holds facts only, and each area adds in writing one fact that the others probably do not know. The recommendation comes in the last section. In the meeting, the most senior person speaks last. This is the lesson's application. The studies tested the order of facts and preferences, and not this form.
:::

## Specialists disagree more than they expect
Another optimistic prediction: two experienced reviewers, with the same proposal and the same instructions, will arrive at similar scores. Pier and colleagues reproduced the project review process of the National Institutes of Health in the United States. There were 43 reviewers and 25 real applications. The coefficient that measures agreement between scores came out at zero, with a 95% interval from 0 to 0.14 [@pier2018]. Two scores for the same application were as alike as scores for different applications.

Take care when carrying the number over. The sample held only applications of good quality, all of them funded sooner or later, and the authors themselves say that agreement might be higher with more varied ones. Health research is not architecture either. The lesson that survives is about method: if your forum has never asked two people to assess the same request separately, it does not know whether the result depends on the request or on who was in the room.

## "The forum gets harsher near lunchtime" is a story to distrust
One of the most retold studies on decisions in series analysed 1,112 rulings on requests linked to parole in Israel, made by eight judges. The share of favourable answers fell from about 65% to almost zero during each session and returned to 65% after the break [@danziger2011]. It became a conference anecdote: decisions would depend on how hungry the decider is.

In 2016 Andreas Glöckner simulated a perfectly rational judge, neither hungry nor tired. Favourable rulings took longer, 7.4 minutes against 5.2. A judge who avoids starting a long case shortly before the break leaves the favourable ones for the next session. With five minutes left, 12% of the favourable cases would still fit, against 46% of the unfavourable ones. The simulation produced a drop similar in size to the one observed [@glockner2016]. The article concludes that the effect was overestimated, and not that it is zero.

For a forum, the corrected version is more useful than the original. The end of the agenda differs from the beginning because **the items left for the end are different**. Before blaming fatigue, look at who sets the order and which requests always wait for next time.

## More approval looks like more safety
The fourth prediction is the most expensive. After an incident, the usual reaction is to add an approval. The 2019 DORA report separated two processes for releasing changes: one light and clear, the other heavy, with approval by a committee or by a senior manager outside the team. People working with the heavy process were 2.6 times more likely to be in the group with the worst delivery performance, and the research found no evidence of fewer failures [@dora2019, p. 50]. Those who clearly understood how to get a change approved were 1.8 times more likely to be in the elite group [@dora2019, p. 52].

The result is about releasing code, and not about choosing architecture. Its limits are in the "Break it on purpose" part.

# rodar
## Requiring more votes trades one error for the other
A forum makes mistakes in two ways: it approves a bad proposal or refuses a good one. In 1984 Raaj Sah and Joseph Stiglitz proposed that the way people are organised changes how individual errors add up, even when each person's ability stays the same [@sah1984]. In 1988 they included committees and asked what the best size and level of consensus would be [@sah1988].

The idea can be rebuilt with a sum. Suppose that each person, alone, approves a good proposal with chance $p_b$ and a bad one with chance $p_r$, and that nobody copies anyone else. If the forum has $n$ people and requires $k$ votes, the chance of approval is

$$ A(n,k,p) = \sum_{j=k}^{n} \binom{n}{j} p^{j} (1-p)^{n-j} $$

The sum goes through every way of having at least $k$ votes in favour. The table uses five people, $p_b = 0.8$ and $p_r = 0.3$. The numbers are invented.

| Votes required | Approves the good one | Approves the bad one |
|---|---|---|
| 1 of 5 | 100.0% | 83.2% |
| 2 of 5 | 99.3% | 47.2% |
| 3 of 5 | 94.2% | 16.3% |
| 4 of 5 | 73.7% | 3.1% |
| 5 of 5 | 32.8% | 0.2% |

Redo the middle row for the good proposal. Three votes can come from 10 trios, four votes from 5 groups of four, and five from a single group: $10 \cdot 0.8^3 \cdot 0.2^2 + 5 \cdot 0.8^4 \cdot 0.2 + 0.8^5 = 0.205 + 0.410 + 0.328 = 0.942$.

Each error still needs a price. Suppose that 60% of proposals are good. In the first case, refusing a good one loses 20 and approving a bad one loses 100. In the second, the two values change places. The expected loss per proposal comes out like this.

| Votes required | Approving the bad one costs five times as much | Refusing the good one costs five times as much |
|---|---|---|
| 1 of 5 | 33.3 | 6.7 |
| 2 of 5 | 19.0 | **4.2** |
| 3 of 5 | 7.2 | 4.8 |
| 4 of 5 | **4.4** | 16.0 |
| 5 of 5 | 8.2 | 40.4 |

To check one value, take 4 votes in the first case: $0.6 \cdot 0.263 \cdot 20 + 0.4 \cdot 0.031 \cdot 100 = 3.2 + 1.2 = 4.4$. Bold marks the smallest loss in each column.

```svg alt="Bars for five voting rules. From 1 to 5 votes required, good ideas refused rise from zero to 67 per cent and bad ideas approved fall from 83 to zero" legenda="Read from left to right. Requiring more votes trades one error for the other. No rule brings both to zero."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">errors in %</text><rect x="34" y="195.9535" width="24" height="0.0465" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="62" y="67.03999999999999" width="24" height="128.96" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="60" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">1/5</text><rect x="106" y="194.915" width="24" height="1.085" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="134" y="122.83999999999999" width="24" height="73.16000000000001" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="132" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">2/5</text><rect x="178" y="187.01" width="24" height="8.99" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="206" y="170.735" width="24" height="25.265" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="204" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">3/5</text><rect x="250" y="155.235" width="24" height="40.765" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="278" y="191.195" width="24" height="4.805000000000001" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="276" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">4/5</text><rect x="322" y="91.83999999999999" width="24" height="104.16000000000001" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="350" y="195.69" width="24" height="0.31000000000000005" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="348" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">5/5</text><path d="M20 196H388" stroke="#a9b7c6" stroke-width="2"/><rect x="150" y="30" width="14" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="170" y="43" font-size="15" fill="#e6edf3" text-anchor="start">good idea refused</text><rect x="150" y="54" width="14" height="14" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="170" y="67" font-size="15" fill="#e6edf3" text-anchor="start">bad idea approved</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">votes required to approve</text></svg>
```

Notice three things. A simple majority, 3 of 5, does better than one person alone **on both errors**: it approves 94.2% of the good ones, against 80%, and 16.3% of the bad ones, against 30%. Unanimity almost removes the bad proposal and refuses two out of every three good ones. And the best rule depends on what hurts more: with a bad proposal costing five times as much, 4 of 5; with a good proposal worth five times as much, 2 of 5.

The theory has support in the field, in another trade. Felipe Csaszar examined more than 150,000 stock-buying decisions in 609 funds. Raising the consensus required for approval came with more good opportunities missed, fewer bad choices and fewer projects approved [@csaszar2012]. In 2026 he and John Eklund took the sum to the appetite for risk: a group that requires unanimity behaves as if it were more averse to risk than its members; one in which a single person can approve, as if it liked risk more [@csaszar2026].

::: teorema A single rule is wasteful
If a forum receives two types of proposal, one in which the costly error is approving and another in which the costly error is refusing, then a single voting rule cannot be the best for both, except when the best rules coincide.
:::

::: demonstracao With the lesson's numbers
Call $L_k$ the expected loss with $k$ votes. In the first case the smallest value is $L_4 = 4.4$; in the second, $L_2 = 4.2$. Both minima are unique. If the rule is $k = 4$ for everyone, the second type loses $16.0$ instead of $4.2$. If it is $k = 2$, the first loses $19.0$ instead of $4.4$. If it is $k = 3$, both sit above the minimum, with $7.2$ and $4.8$. So no single $k$ reaches the smallest value for both types. The general statement follows from the same argument: a common rule reaches both minima only if it belongs to both sets of best rules. $\blacksquare$
:::

The statement is the lesson's own, prompted by the authors' question about the best level of consensus. The application is direct. Signing a supplier for five years calls for more people to be convinced. Letting a team try an idea for three weeks calls for one person willing to say yes.

## The sum depends on people thinking separately
The gain from a majority comes from **independence**. Marie-Jean de Condorcet had already seen it in 1785: if each person is right more often than wrong, and if votes are independent, the majority is right more often than one person alone, and it improves as the group grows. The Stanford philosophy encyclopedia, in explaining the theorem, warns that these conditions are highly idealised [@list2022].

Suppose that, with chance $c$, the whole group follows the first voice, and with chance $1-c$ each person thinks alone. The chance of approval becomes

$$ A_c = c\,p + (1-c)\,A(n,k,p) $$

With $c = 0.5$, the forum of five approves 87.1% of the good ones instead of 94.2%, and 23.2% of the bad ones instead of 16.3%. Half the gain has gone, and five people's hours are still being paid for. Inviting more people does not fix it: with $c = 1$, a full auditorium is worth one person.

That is why a written vote or opinion **before** the conversation is more than paperwork. It buys independence. In the review by Oliver and colleagues, formal consensus methods generally did better than informal conversation, and the likely reasons include individual judgements made in confidence [@oliver2018, p. 7]. The authors warn that the exact reason is not known.

## An overloaded forum loses the choice and may even gain from it
Now the model by Aghion and Tirole, with plain forms for the costs. The forum puts in effort $E$ to understand the proposal; the team puts in effort $e$ to find a good one. The forum's gain from its favourite option is $B$, and $\alpha$ is congruence: the part of that gain it receives when the team's favourite goes ahead. With the forum in charge, each side chooses the effort that balances gain and cost [@aghion1997, pp. 8-10]:

$$ (1-\alpha e)\,B = c_F\,E \qquad (1-E)\,b = e $$

The first equation says that the forum reads less when it trusts the team. The second says that the team studies less when it expects to be overruled. The symbol $c_F$ is the cost of reading: it rises as the agenda swells. The quadratic cost is the lesson's choice, so that the sum fits into a few lines.

To get numbers, set $B = 1$ and $b = 0.8$, and suppose that the team receives 0.6 of its gain when the forum's favourite goes ahead. These values are invented. The **rubber stamp** is the chance that the forum has not understood and the team has found an option: $(1-E)\,e$.

| Congruence $\alpha$ | Cost of reading $c_F$ | The forum reads ($E$) | The team proposes ($e$) | Rubber stamp | Forum's gain if it keeps | Forum's gain if it delegates |
|---|---|---|---|---|---|---|
| 0.2 | 1.5 | 0.63 | 0.30 | 0.11 | **0.35** | 0.17 |
| 0.2 | 3 | 0.30 | 0.56 | 0.40 | **0.24** | 0.16 |
| 0.2 | 9 | 0.10 | 0.72 | 0.66 | **0.19** | 0.16 |
| 0.6 | 1.5 | 0.51 | 0.39 | 0.19 | 0.43 | **0.45** |
| 0.6 | 3 | 0.21 | 0.63 | 0.50 | 0.44 | **0.47** |
| 0.6 | 9 | 0.06 | 0.75 | 0.71 | 0.47 | **0.48** |

Check the first row in the two equations. With $E = 0.63$, the team's effort is $(1 - 0.63) \cdot 0.8 = 0.30$. With $e = 0.30$, the forum's effort is $(1 - 0.2 \cdot 0.30)/1.5 = 0.63$. The two values hold each other up. The rubber stamp is $0.37 \cdot 0.30 = 0.11$. The gain is what the forum receives from the option that goes ahead, minus the cost of reading, $c_F E^2/2$. Bold marks the better choice in each row.

Look at the rubber stamp column: the team found an option and the forum signed without understanding it. When reading becomes six times as expensive, it goes from 0.11 to 0.66 in the first three rows. The last two columns show what that means. With low congruence, 0.2, keeping the final word pays better, even with a full forum. With congruence of 0.6, delegating pays better in all three rows, and the difference is small.

There is one detail that common sense does not predict. In the last three rows, the forum that keeps the decision ends up **better off** when reading becomes expensive: from 0.43 to 0.47. Overload stops it from interfering, and the team starts to study more. Aghion and Tirole call the effect of overload ambiguous [@aghion1997, p. 11]. Anyone who improves "because there was no time" is receiving a message: that authority should belong to the team, in writing.

::: limite What the model leaves out
One proposal at a time, one principal, one team, known gains and nobody outside who is harmed. If the team's choice hurts a third area, the forum's $\alpha$ has to include that harm, and it does so only if the area is represented. The model helps you to ask the question. It does not calculate your organisation's limit of authority.
:::

## The calendar charges before the meeting begins
Many forums are slow without being busy. If a forum meets every $T$ working days and requests arrive on any day with equal chance, the average wait for the next meeting is $T/2$. If a share $q$ of the requests is sent back at the meeting for lack of information and returns at the next one, each return costs another $T$. The average number of returns is $q/(1-q)$, so

$$ W = \frac{T}{2} + \frac{q}{1-q}\,T $$

With a fortnightly meeting, $T = 10$ working days, and 40% of returns, the average wait is $5 + 6.7 = 11.7$ days. Meeting every week brings it down to 5.8. Keeping the fortnight and doing triage the same day, so that nobody is sent back at the meeting, brings it down to 5.0. Daily triage beats the weekly meeting and takes fewer hours from the whole group. The sum assumes that triage removes the returns and that the agenda has room for every request. When it does not, a queue forms, and the subject becomes that of [aula:little]. The deadline for each type of decision is in [aula:relogiodecisao].

# linhas
## A Brazilian decree has already written down what a forum's charter needs
People who set up a forum usually start with the invitations. Brazil's federal administration was made to start somewhere else. Decree no. 12,002, of 22 April 2024, has a whole chapter on *colegiados*, the legal name for committees, commissions and councils. It applies to the federal government, and not to companies. Read as a checklist, it serves any forum, because each item was born of a known defect.

**Before creating one.** The file has to say why the matter calls for a collegiate body rather than a single authority; why it should be permanent, if it has no end date; and which existing bodies already deal with similar matters (art. 37, I to III). The text also rejects a very common reason: the mere need for occasional meetings to debate or coordinate does not justify creating a body (art. 38, § 1) [@decreto12002].

**On creating it.** The act states powers; membership and who chairs; **the quorum for meeting and the quorum for approval**; frequency and how to call an extraordinary meeting; whether members may join by video; who runs the secretariat; standing orders, where applicable; reports; and the closing date, if temporary (art. 38) [@decreto12002].

**While waiting.** Once consent is requested from a body that will take part or be affected, fifteen working days of silence count as agreement (art. 36, § 6) [@decreto12002]. It is a **default option** with a deadline, written into law.

**When it stops.** A permanent body with no recorded meeting for a year must be closed or, if it is essential, brought back to work through the necessary measures (art. 44) [@decreto12002]. The rule foresees its own uselessness.

The decree separates purposes: to advise, coordinate, monitor, draft proposals, regulate internal matters and deliberate (art. 34). And it makes clear that, if the body was created to propose, the result is received as a suggestion (art. 38, § 2) [@decreto12002]. That is the distinction between advice and decision that was missing from seven of Salgueiro's 24 committees.

## The banking regulator asks for records and independence
For the risk committee of financial institutions, Resolution CMN no. 4,557, of 2017, from Brazil's National Monetary Council, makes demands of another kind. The committee has to keep records of its deliberations and decisions (art. 45, § 1, VI) and have at least three members (§ 2), and its standing orders must state the maximum number of members, the working rules, the minimum frequency, how it accounts for itself and the length of the mandate, where there is one (§ 3). Most members may not have been employees of the institution in the previous six months, nor take part in executive decisions (§ 5) [@cmn4557].

An architecture forum is not a risk committee, and these rules do not apply to it. The contrast teaches two things. The regulator wants a declared **maximum**, something hardly any forum states. And it cares about people with no direct interest in the result, which a forum made only of team leaders will never have.

## Seven fields, one page
With the two rules and the evidence from the earlier parts, Tamborim's charter looks like this. The values are invented.

| Field | What Tamborim wrote | Where the demand comes from |
|---|---|---|
| Purpose | Decide choices that affect more than one area or tie the company down for more than a year. It does not discuss priorities or budget | Decree, arts. 34 and 38, I |
| Authority | Up to one area and 50,000 pounds, the team decides and records. Personal data or a sector rule: opinion from whoever answers for the risk, beforehand | Real authority; three lines |
| Input | One page: facts, two options compared, who is affected, cost of waiting. Recommendation last | Hidden profile |
| Membership | Six seats: three teams, data, operations and customer service. Ceiling of eight. One-year mandate, half replaced every six months | Committee review; decree; resolution |
| Decision rule | Consensus by objection. Failing that, the chair decides and writes down why. Contract longer than a year: 5 of 6 | Votes and errors |
| Deadline | Triage within 1 working day. Decision within 5. Once the deadline passes, the team's proposal stands, unless it touches a rule | Default option |
| Exit | Approved, approved with a condition, refused with an alternative or returned with a clear request. Always with a person responsible and a review date | Minutes that can be carried out |
| Appeal and end | Disagreement goes to the technology director, once, in writing. With no meeting for six months, the forum closes | Decree, art. 44 |

```svg alt="The one-page request enters triage, which answers within one working day. From triage it goes back with what is missing, stays with the team or moves on to a decision within five working days, and leaves with what, who and when" legenda="Follow the yellow dot. There are three ways out, and each has a deadline. No box is called under review."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="10" y="14" width="170" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="38" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Request</text><text x="95" y="59" font-size="15" fill="#a9b7c6" text-anchor="middle">one page</text><rect x="10" y="104" width="170" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="95" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Triage</text><text x="95" y="149" font-size="15" fill="#a9b7c6" text-anchor="middle">within 1 day</text><rect x="10" y="194" width="170" height="56" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="95" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Decision</text><text x="95" y="239" font-size="15" fill="#a9b7c6" text-anchor="middle">within 5 days</text><path d="M95 72L95.0 93.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(95.0 93.0) rotate(90)"/><path d="M95 162L95.0 183.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(95.0 183.0) rotate(90)"/><rect x="236" y="14" width="154" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="313" y="38" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Returned</text><text x="313" y="59" font-size="15" fill="#a9b7c6" text-anchor="middle">says what is missing</text><rect x="236" y="104" width="154" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="313" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Stays with team</text><text x="313" y="149" font-size="15" fill="#a9b7c6" text-anchor="middle">and is recorded</text><rect x="236" y="194" width="154" height="56" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="313" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Leaves with 3 lines</text><text x="313" y="239" font-size="15" fill="#a9b7c6" text-anchor="middle">what, who, when</text><path d="M182 122L228.1 68.8" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(228.1 68.8) rotate(-49)"/><path d="M182 136L225.0 136.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(225.0 136.0) rotate(0)"/><path d="M182 222L225.0 222.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(225.0 222.0) rotate(0)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M95 72V222H234"/></circle></svg>
```

**Six seats, and not twenty.** The review by Oliver and colleagues indicates that groups of six to twelve people tend to do better than smaller or larger ones. Below six, reliability falls quickly; above ten or twelve, the gain from each extra person shrinks [@oliver2018, p. 6]. The same review recommends choosing the chair for facilitation skills and a general background rather than for specialist knowledge [@oliver2018, p. 1], and admits that there is little rigorous evidence on what makes an effective chair [@oliver2018, p. 7]. The evidence comes from health, companies and psychology. In this search we found no study that tests the best size for an architecture forum.

**Once the deadline passes, the team's proposal stands.** This line is the most debated. It moves real authority, on purpose, to whoever is ready. The exception for rules exists because silence cannot approve what the law requires someone to assess.

## Fourteen paths, six read: one request from start to finish
The charter says a request leaves approved, approved with a condition, refused or returned. What is missing is the text that explains the answer: the **opinion**. The case below is fictional, with invented numbers, and the practices it shows are the author's own. They are work experience, and not research. Where there is a study, it is cited.

**The request.** In August 2027, Rui brings Free Exchange: a customer buys in one Tamborim shop and exchanges the item in any other, or online. The design has 11 decisions and 14 exchange paths, from an exchange with a receipt in the same city to the return of a present. Noor has until Thursday to write the opinion. Estela, the technology director, wants to announce it on Monday, at the meeting with the shops.

**What happened during the reading.** Noor opened six paths. The other eight were in a folder she could not access. She noticed on Tuesday and assumed someone would open it. By Thursday, nobody had.

| Way out | What gets better | What gets worse |
|---|---|---|
| Approve with reservations | The announcement goes out on Monday | The eight unread paths start to count as read |
| Refuse and ask for everything again | Nobody can say that Noor let something through | A good design goes back in the queue, and Rui hears that he got it wrong |
| Say "not yet", with what is missing and what can already move | The yes is the size of the reading | The announcement waits, and Estela has to explain why |

**In the room.** Noor chose the third and began with what was good: "The direction is right. Exchanging in any shop is what we want, and the way it identifies the purchase settles customer service's biggest worry". Only then came the rest: "I read six of the fourteen paths. I tested nothing. Four points hold back the yes".

Estela asked what everyone was thinking: "If those six are good, aren't the others likely to be good too?". Noor replied: "Perhaps. I don't know, and the opinion says so". Rui was silent. He had heard "not yet" and stopped there.

**What was put in writing.** Four points, each with who closes it and by when; the list of the eight paths by name; and permission for Rui to begin rehearsing the six that had been read.

**What nobody foresaw.** Noor read the eight the following week. Seven were fine. The eighth, the exchange of a present without a receipt, recorded every exchange as a new sale. In a rehearsal shop, 171 sales and 41 exchanges became 212 sales. The defect would have touched sales commission and stock. The announcement went out nine days later than planned.

**Who gained and who lost.** The sales staff gained, since their commission would have been corrected downwards the month after, and so did customer service. Estela lost the stage at the meeting. Rui lost a week, and got back something a hurried approval would not have given him: the design now had two names under it. Noor also had a part in the delay. She knew on Tuesday that access was missing and said so on Thursday. She told the meeting this before anyone asked.

**A sign that it is time to change.** If the four points become twelve in the second round, the problem lies in what was agreed for the review, and not in the design.

```svg alt="Fourteen squares. Six carry an open eye, in green; eight carry a crossed-out eye with a dashed outline" legenda="Each square is one path for an exchange. The dot travels only over what was read. Without the lower part, the minutes would show six and the room would remember fourteen."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Fourteen paths, six read</text><g transform="translate(24 42)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="56" y="60" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">6 · read by Noor</text><rect x="24" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(37 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="83" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(96 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="142" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(155 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="201" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(214 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="260" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(273 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="319" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(332 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="24" y="138" font-size="15" fill="#a9b7c6" text-anchor="start">the yes reaches this far</text><g transform="translate(24 158)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="56" y="176" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">8 · nobody has read</text><rect x="24" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(31 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="68" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(75 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="112" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(119 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="156" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(163 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="200" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(207 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="244" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(251 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="288" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(295 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="332" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(339 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="24" y="254" font-size="15" fill="#a9b7c6" text-anchor="start">here the opinion says: not read</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M24 122H378"/></circle></svg>
```

## The opinion says what is good, what holds it back, what can move and what nobody read
In the author's practice, an opinion has four parts, in this order.

1. **The direction.** Right or wrong, and why. Whoever did the work needs to hear this before the rest.
2. **What holds back the yes.** A short list. Each item says who closes it and by when.
3. **What can already move.** The work that does not depend on the items in part 2.
4. **What was not read or tested.** By name, and not by percentage.

Wording corrections, taste and suggestions go in a footer, kept apart. They hold nothing back.

**Why the fourth part exists.** People who read an opinion hardly ever ask what is missing from it. Fischhoff, Slovic and Lichtenstein showed people lists of causes of a problem from which whole branches had been removed. They barely noticed the gap [@fischhoff1978]. We read the abstract, and the study dealt with causes of failure, and not with opinions. The mechanism applies to forum minutes: six months later, nobody remembers that eight paths were left out, because the minutes do not mention them.

Partial reading is also the usual state of things, and not one person's slip. Nasif Imtiaz and Laurie Williams measured how much of the change in widely used open-source packages had been reviewed by a second person. Across 24,610 updates, 52.5% had been reviewed only in part, and only 11% in full [@imtiaz2023, p. 8 and 9 of the manuscript]. These are packages, and not architecture designs. The authors warn that the measure may be below the true figure in one of the four collections. The question it leaves suits a forum: **of everything we approved, how much did anyone read?**

**Auditors already have words for this.** The Brazilian standard NBC TA 705 deals with an auditor who could not obtain enough evidence. If what went unseen could matter but is confined to one place, the opinion is **qualified**. If it could matter and reach the whole, the auditor **disclaims** an opinion [@nbcta705, items 7 and 9]. The standard also forbids putting, in the same report, a disclaimer on the whole and a clean opinion on a piece of the same thing [@nbcta705, item 15]. The worry is the one in our case: praise for the piece would be read as praise for the whole. The comparison is ours. An architecture opinion is not an audit, and here a yes in parts is allowed, as long as each part has a name.

**The price.** Writing this way takes longer than "approved with reservations". It also exposes the writer: saying "I did not read it" costs a little pride on the day.

**When not to use it.** For a small choice that can be undone in an afternoon, one line is enough. And when the direction is wrong, do not hunt for praise to open with. Say it is wrong and show the fact.

::: exemplo Noor's opinion, filled in
**Request:** Free Exchange, version 3, of 12 August 2027. **Answer:** not yet.

**The direction.** Right. Identifying the purchase by the order number avoids keeping the customer's identity document.

**What holds back the yes.**
- The exchange path does not say who pays for transport between shops. Closed by: Lia, by 20 August.
- There is no limit in days for online exchanges. Closed by: legal, by 20 August.
- The shop does not know what to do if the system goes down halfway. Closed by: Rui, by 23 August.
- Eight paths were not read. Closed by: Noor, by 25 August; Rui opens the access today.

**What can already move.** Rehearsing the six paths that were read, in two shops, with no real customers.

**What was not read or tested.** Present without a receipt; purchase in two shops; split payment; faulty product; exchange after the deadline; company purchase; order placed by telephone; refund. No path was tested.

**Footer.** Two different screen names for the same thing. It holds nothing back.
:::

::: exemplo The opinion, blank, to copy
**Request, version and date:** ____ **Answer:** yes, yes with a condition, not yet or no.

**The direction** (right or wrong, and the fact that shows it): ____

**What holds back the yes** (item, who closes it, by when): ____

**What can already move:** ____

**What was not read or tested, by name:** ____

**Footer** (wording, taste, suggestions; holds nothing back): ____
:::

**In one sentence:** the yes covers what was read, and the opinion says where the reading stopped.

## Eleven decisions ask for eleven answers, and not for one
Free Exchange arrived as a package. A package invites the room to say yes or no to everything, and the most disputed point ends up ruling the other ten. The author's practice is to give **one position to each numbered decision**.

| Position | What it means | How many, in Free Exchange |
|---|---|---|
| Accepted | It can be built | 5 |
| Accepted with a condition | It can be built once the condition is met, by someone and by a date | 3 |
| A direction | Everyone agrees on the course; it comes back when the work starts | 2 |
| A general rule | It covers other projects; another table decides | 1 |

The last two rows change a meeting the most. "Serve customers through an app in the future" was a direction. Without that word, somebody would have started building in September. And decision 9, "every receipt becomes digital", covered the whole company. It left Rui's request and got a design and a discussion of its own. **A local project does not change everybody's rule through the back door.**

```svg alt="Four trays with blocks: five accepted, three with a condition, two that are a direction and one that is a general rule" legenda="Each block is one numbered decision. Only the first two trays allow anyone to build: eight of eleven."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Eleven decisions, four trays</text><rect x="14" y="44" width="372" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(24 59)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="58" y="67" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">accepted</text><text x="58" y="87" font-size="15" fill="#e6edf3" text-anchor="start">can be built</text><rect x="226" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="239" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">1</text><rect x="256" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="269" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">2</text><rect x="286" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="299" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4</text><rect x="316" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="329" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">6</text><rect x="346" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="359" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">10</text><rect x="14" y="106" width="372" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(24 121)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="58" y="129" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">with a condition</text><text x="58" y="149" font-size="15" fill="#e6edf3" text-anchor="start">someone checks, by a date</text><rect x="286" y="111" width="26" height="23" rx="5" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="299" y="128" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">3</text><rect x="316" y="111" width="26" height="23" rx="5" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="329" y="128" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">5</text><rect x="346" y="111" width="26" height="23" rx="5" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="359" y="128" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">8</text><rect x="14" y="168" width="372" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 183)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4" /><path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5" /></g><text x="58" y="191" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">a direction</text><text x="58" y="211" font-size="15" fill="#e6edf3" text-anchor="start">returns when work starts</text><rect x="316" y="173" width="26" height="23" rx="5" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="329" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7</text><rect x="346" y="173" width="26" height="23" rx="5" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="359" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">11</text><rect x="14" y="230" width="372" height="54" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(24 245)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="58" y="253" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">a general rule</text><text x="58" y="273" font-size="15" fill="#e6edf3" text-anchor="start">goes to another table</text><rect x="346" y="235" width="26" height="23" rx="5" fill="#0f1419" stroke="#c084fc" stroke-width="2"/><text x="359" y="252" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">9</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M14 50V284"/></circle></svg>
```

The answers to a change of version, which look similar, are in [aula:versaodesign]. There the question is whether the agreement still stands. Here it is what, inside the package, was in fact decided.

**The price.** Eleven positions take more of the writer's time, and the room needs to receive the decisions already numbered. **When not to use it:** if the request contains a single choice, the table is decoration.

## "Not yet" is an answer when it carries the fact that wakes it
That same month, Davi brought another request: a program that builds each shop's online window by itself. The design was good. The need was uncertain, because shops asked for changes by message and someone on the team made them by hand. Lia read it and said: "What we have copes. Show us when it stops coping".

Davi could insist, and spend the room's trust. He could archive it in silence, and within a year someone would start again from zero. The third way out is the author's practice: **on hold**, written on the first line of the design, with four things.

- **The date and the reason.** 26 August 2027; the manual work still copes.
- **The fact that wakes it.** Thirty requests in a month, or a promotion that goes out wrong because the window was late.
- **What is counted meanwhile.** Each request: which shop, how long it took, what went wrong.
- **Who looks at the count, and when.** Davi, on the first Tuesday of the month.

```svg alt="States of an idea: proposed, on hold, back to the table when the fact happens, or archived when the count shows it is not needed" legenda="Follow the dot: the idea stays in the middle box while someone counts. The bell is the agreed fact. With no count, only the lower path would be left."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">The life of an idea on hold</text><rect x="14" y="60" width="116" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(22 74)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="50" y="91" font-size="15" fill="#e6edf3" text-anchor="start">proposed</text><rect x="214" y="60" width="172" height="76" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(224 70)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="254" y="88" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">on hold</text><text x="224" y="111" font-size="15" fill="#e6edf3" text-anchor="start">count the requests</text><text x="224" y="129" font-size="15" fill="#a9b7c6" text-anchor="start">every month</text><path d="M130 86H204" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#a9b7c6" transform="translate(213 86) rotate(0)"/><text x="170" y="76" font-size="15" fill="#a9b7c6" text-anchor="middle">not yet</text><path d="M340 136V196" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#34d399" transform="translate(340 205) rotate(90)"/><g transform="translate(306 156)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="298" y="174" font-size="15" fill="#34d399" text-anchor="end">30 in a month</text><rect x="224" y="206" width="162" height="46" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="305" y="235" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">back to the table</text><path d="M224 136V152H72V196" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M-9 -5L0 0L-9 5z" fill="#a9b7c6" transform="translate(72 205) rotate(90)"/><rect x="14" y="206" width="130" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="79" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">archived</text><text x="14" y="274" font-size="15" fill="#a9b7c6" text-anchor="start">the count says: not needed</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M130 86H208"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M340 136V200"/></circle></svg>
```

In five months, 37 requests came in. The busiest month had 11, and four took more than a day. The design stayed on hold. One part of it, the calendar of promotions, was used by the campaigns team. Davi wrote on the page: "I expected to be right, and for now I am not". That sentence did more for his next request than approval would have done.

| A fact that wakes somebody | A fact nobody will notice |
|---|---|
| Thirty requests in a month | "If volume grows" |
| A promotion that goes out wrong | "When we are mature enough" |
| The supplier announces the end of support | "Further down the line" |

**What research says in favour.** Henning Piezunka and Linus Dahlander studied 70,159 organisations that received ideas from 1,336,154 people who were new there. Being turned down could **increase** the wish to propose again, above all when it came with an explanation [@piezunka2019]. We read the abstract. These were strangers writing over the internet, and not colleagues in a room. The reading it allows is modest: silence and "we'll see" teach little, and a written reason keeps the conversation open.

**When not to use it.** If the answer is no, say no. The test is a question: if the fact happens tomorrow, will the forum approve? When nobody can say yes, "on hold" is a no that is afraid. And a risk that hurts people does not wait for a count.

**The price.** Somebody counts, every month, something that may never be needed. If nobody agrees to count, the hold is already a drawer. The record of ideas that were set aside is in [aula:repositorio].

## Consensus is the absence of an unanswered objection
"We decided by consensus" can mean three different rules: everyone prefers the option; nobody has a serious objection; nobody could stand to go on arguing. The group that defines the internet's standards, the IETF, wrote a document to separate them, RFC 7282.

The text proposes changing the question. Instead of "does everyone agree with A?", which collects preferences, the chair asks who **cannot live** with A, and why. An objection has to be examined on its merits. It does not have to be accommodated: the group may understand the problem and conclude that the cost is worth paying. This is **rough consensus** [@rfc7282]. Counting heads, the text warns, can make an important minority point disappear.

The document names two false kinds of consensus. In **capitulation**, the person with a real technical objection gives up out of fatigue. In **horse-trading**, two people withdraw objections to each other's proposals and leave with two problems instead of one [@rfc7282]. Both appear in the minutes as unanimity.

::: exemplo A well-recorded objection
*Request 27, change the messaging supplier.* Objection from Noor, operations: the new option keeps messages for no more than seven days, and a fraud investigation has already needed thirty. Answer: upheld. Condition of approval: a daily copy in our own storage before the change, responsible Davi, by 30 April 2027. Noor agrees that the condition solves it. A fictional case.
:::

## Whoever sets the order may choose the result
When there are three or more options and the forum votes on them two at a time, order stops being a detail. Three people assess three designs for the customer record:

| Person | 1st choice | 2nd | 3rd |
|---|---|---|---|
| Lia | A | B | C |
| Davi | B | C | A |
| Noor | C | A | B |

A beats B by 2 to 1, with Lia and Noor. B beats C, with Lia and Davi. C beats A, with Davi and Noor. The majority goes round in a circle, although each person is perfectly coherent. This is **Condorcet's paradox** [@list2022].

```svg alt="Three options in a triangle. A beats B, B beats C and C beats A, each time by two votes to one" legenda="Follow the arrows: they return to the start. There is no option the group prefers, and whoever sets the order of the agenda chooses where the circle stops."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M224 72L292.4 157.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(292.4 157.0) rotate(51)"/><path d="M286 200L127.0 200.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(127.0 200.0) rotate(180)"/><path d="M102 164L170.4 79.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(170.4 79.0) rotate(-51)"/><circle cx="200" cy="46" r="30" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="200" y="53" font-size="22" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="318" cy="190" r="30" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="318" y="197" font-size="22" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><circle cx="82" cy="190" r="30" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="82" y="197" font-size="22" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><text x="278" y="112" font-size="15" fill="#6aaeff" text-anchor="start">beats</text><text x="204" y="226" font-size="15" fill="#facc15" text-anchor="middle">beats</text><text x="122" y="112" font-size="15" fill="#34d399" text-anchor="end">beats</text><text x="200" y="140" font-size="15" fill="#a9b7c6" text-anchor="middle">always 2 to 1</text></svg>
```

::: teorema In the circle, whoever enters last wins
Take three options in a majority cycle. If two are put to the vote first and the winner meets the third, then the third option always wins.
:::

::: demonstracao In three steps
Call $X$ and $Y$ the two options in the first vote and $Z$ the third. Because there is a cycle, one of the two beats the other; name the winner $X$, so that $X$ beats $Y$. In a cycle of three, each option beats exactly one of the others and loses to exactly one. $X$ has already beaten $Y$, so it loses to $Z$. The second vote is between $X$ and $Z$, and $Z$ wins. As the choice of $Z$ was free, whoever sets the order can make any of the three win. $\blacksquare$
:::

The proof is the lesson's own, and the phenomenon is old. It does not say that cycles are frequent, nor that every vote is manipulated. It says that, if a forum votes on three options in pairs, the chair holds a power that the charter does not mention. Two defences cost little: publish the order in advance, with the reason, and ask each person to write down the full list of preferences. With the lists in hand the cycle becomes visible, and the group finds out that it needs one more criterion rather than one more vote.

## The money limit comes from a sum that moves with delay
Where did Tamborim's 50,000 come from? Almost always, from habit. It is possible to estimate a value and, above all, to see what moves it.

Taking a request to the forum costs waiting and meeting hours. In return, it avoids part of the errors. Let $S$ be the size of the decision in pounds, $C$ the cost of a week of waiting, $w$ the weeks, $H$ the cost of the meeting and $g$ the fraction of the value that the forum saves by making fewer mistakes. The forum pays for itself when

$$ g\,S > C\,w + H \quad\Longrightarrow\quad S^{*} = \frac{C\,w + H}{g} $$

Use the 3-of-5 majority from the "Watch it unfold" part: approval of good proposals goes from 80% to 94.2%, and of bad ones falls from 30% to 16.3%. Suppose that approving a bad one loses the whole value, that refusing a good one loses half, that 60% of proposals are good, that a week of waiting costs 1,500 pounds and the meeting, 600.

Start with $g$. Of the bad proposals, 40% of the total, the forum avoids $30\% - 16.3\% = 13.7\%$, and each would lose the whole value: $0.4 \cdot 0.137 = 0.055$. Of the good ones, 60% of the total, it saves $94.2\% - 80\% = 14.2\%$, and each would lose half: $0.6 \cdot 0.142 \cdot 0.5 = 0.043$. Added up, $g$ is close to 0.097. The sums below use the values before rounding.

| Forum | Cost of consulting | Fraction saved | Cut-off |
|---|---|---|---|
| Fortnightly | $2 \cdot 1{,}500 + 600 = 3{,}600$ pounds | 0.0974 | 36,964 pounds |
| Answer in 1 week | $1{,}500 + 600 = 2{,}100$ pounds | 0.0974 | 21,562 pounds |
| Fortnightly, and half the time the group copies the first voice | 3,600 pounds | 0.0487 | 73,928 pounds |

The first row says that, with these numbers, only what exceeds 37,000 pounds is worth taking to the fortnightly forum. The second brings the less expected part: **the faster the forum, the lower the limit can be**, because consulting it costs less. The slow forum ought to receive fewer things, and in practice it tends to receive more. The third shows the price of a group that copies the first voice: the cut-off doubles.

Read the formula as a ruler for comparing rules. The values of $g$ and $C$ are fragile estimates, the sum ignores harm to other areas, and it treats a decision that is undone in a day the same as one that lasts five years. Reach and reversibility still come before money.

## People take a no better when they were able to speak
The charter has fields for result, person responsible and date. It remains to explain why "refused with an alternative" is worth more than "refused". Research on **justice in organisations** separates the fairness of the result, called distributive, from the fairness of the process, called procedural. In the pioneering studies on disputes, people were willing to give up the decision as long as they kept control over presenting their own case, with time to do it. This is the **voice effect**, one of the most replicated results in the field [@colquitt2001, p. 426].

Colquitt and colleagues gathered 183 studies. Fairness of process had a correlation of 0.40 with satisfaction with the result, 0.48 with commitment to the organisation and 0.56 with the assessment of whoever decided. Fairness of result was more closely linked to satisfaction with the result itself: 0.52 [@colquitt2001, p. 434]. In other words, whoever loses remains unhappy about what was lost, and may still trust the person who decided.

These are correlations between perceptions, nearly always measured by questionnaire. They do not prove that listening makes people comply. There is an ethical risk too: pretending to listen so that the "no" hurts less. Voice is honest only when it could have changed the decision. That is why the charter asks the minutes to record the objection and the answer, and not merely that "everyone was heard".

## The alternative without a vote: whoever asked decides, after consulting
There is a proposal more radical than lowering the limit. In the **advice process**, described by Andrew Harmel-Law in 2021, anyone may take an architecture decision, on one condition: beforehand, they must consult those who will be meaningfully affected and those who know the subject. The advice is not binding, and it has to be recorded, including what was turned down and why. The forum still exists, weekly and open, only nobody votes in it: people advise and point out who else should be heard [@harmellaw2021].

Read with this lesson's models, the design makes three bets. It hands formal authority to those who already had the real one. It swaps the vote, which needs independence, for the search for exclusive information, which is where groups fail. And it keeps the voice of those affected without giving them a veto.

The author himself lists how it fails. The most treacherous case is apparent success, in which a small group of the usual people decides and advises while the rest watch. Another is the decision that never went through advice or into a record [@harmellaw2021]. The text is an account of professional experience: it claims to have seen better and faster decisions, and offers no measurement or comparison group. Tamborim could use advice for everything that is reversible and keep forum decisions for long contracts and exceptions. Both forms fit into the same charter, as long as it says which applies to what.

# quebre
## Four diseases of forums, each with its sign
| Disease | What you see | What lies beneath | First test |
|---|---|---|---|
| Bottleneck | Long waits, teams going round it | Limit too low or meetings too far apart | How many requests affected a single area? |
| Rubber stamp | Almost everything approved unchanged | Nobody reads, or the discussion has already taken place | Ask someone to explain the request without looking at the page |
| Registry of exceptions | Waivers that never expire | Approving is cheaper than reviewing | Age of the oldest exception |
| Distant forum | Correct decisions that nobody can carry out | Those who decide do not live with the result | Who in the meeting will operate this? |

The table is the lesson's own arrangement. The cases that follow show the diseases in places with a public record.

## Three thousand exceptions, and a third with no review in ten years
In February 2003 the space shuttle Columbia broke up on re-entry, and the seven people on board died. The board that investigated the accident gave a chapter to its organisational causes. Much of it speaks of technical governance in terms that any forum will recognise.

NASA kept a list of critical items. Of the 4,222 components in the gravest category, whose failure could cost the vehicle and the crew, 3,233 were flying with a **waiver**, an authorisation to proceed despite not meeting the requirement. More than 36% of those waivers had not been reviewed for ten years [@caib2003, p. 189]. A 1988 report, quoted by the board, already called the process subjective, with few formal and consistent criteria for approval or rejection [@caib2003, p. 188].

Each waiver, on the day it was given, may have been reasonable. Nobody was looking at the whole set. The same happens to architecture exceptions without a date: they stop being exceptions and become the true standard, the one nobody wrote.

The board pointed to the structural cause. The same programme answered for schedule, cost, safety, technical requirements and waivers to those requirements [@caib2003, p. 192]. The safety area, with no analytical capacity of its own, was left between rubber-stamping the engineering analyses and trying to win a meeting in which the other side almost always had more information [@caib2003, p. 187]. This is the real authority of Aghion and Tirole, described by people investigating a disaster. The recommendation was to create an independent technical authority, the only one with the power to grant waivers [@caib2003, p. 193].

::: limite What cannot be concluded from Columbia
The case shows that unreviewed exceptions coexisted with a grave accident, and the board described them as the symptom of a weak process. It does not prove that the waivers caused the loss of the vehicle, whose physical cause was a piece of insulating foam striking the wing. Nor does it prove that every organisation needs a central body. Hardly any information system has the combination of danger, cost and impossibility of testing beforehand that justifies that design.
:::

## The Brazilian study that found an effect, and the repeat that was not independent
What has been measured about technology committees? In Brazil, two works answer with the same design.

Gelson Heindrickson and Carlos Denner Santos Jr. heard 189 people from 57 federal organisations and measured perceptions of the work of the IT committee, of solution managers and of the portfolio process. The committee's **direct** effect on the effectiveness of governance was small, 0.07, and not significant. The effect that passes through the portfolio process was 0.08, and the total, 0.15 [@heindrickson2014, p. 312]. The authors' reading: improving the committee pays only when there is a process that turns the decision into investment.

Two years later, Leonel Santos's dissertation at the University of Brasília reached a similar picture with 137 civil servants. Direct effect of the committee on effectiveness: −0.03, with a p-value of 0.98. From the committee to the portfolio: 0.26. From the portfolio to effectiveness: 0.39. The indirect path gives $0.256 \times 0.393 \approx 0.10$ [@santos2016, pp. 48-49].

It looks like a confirmation, and in part it is. Except that the dissertation's supervisor is a co-author of the first article, the questionnaire measures perception in both cases, and everything was asked of the same people at the same moment. Those who like the governance tend to give high marks to the committee, the portfolio and the result, and that alone creates correlation. Heindrickson and Santos Jr. write that the results should not be read as cause [@heindrickson2014, p. 316]. The sample had many people from a single body, the federal audit court; they repeated the analysis without that group and obtained similar results [@heindrickson2014, p. 313].

What remains is a good hypothesis, cheap to test in your own company: **the forum is worth what happens after it**. If the decision changes no priority, budget or code, the quality of the meeting shows up nowhere. Keeping the record of decisions alive is the subject of [aula:archops].

## The number most quoted against committees is about something else
The result in the 2019 DORA report appears in many presentations as "architecture committees make delivery worse". The report does not say that. It measures processes for **approving changes** to software that is ready to go live [@dora2019, pp. 48-52].

| Question of method | The report's own answer |
|---|---|
| Who answered? | Almost 1,000 people, recruited through lists, networks and referrals, by snowball |
| Does the sample represent the industry? | Probably only organisations already familiar with DevOps, the authors say |
| Is it causal? | Cross-sectional design: everything was measured at the same moment |
| How was it measured? | Agreement scales answered by the person concerned |
| How firm is the relationship? | The one between approval and delivery performance is among those with $p < 0.05$; most of the others have $p < 0.001$ |

The answers are on pages 7, 77 and 78 of the report [@dora2019]. There is also the reverse direction. Companies that suffer failures create committees, and then the committee would be a consequence of poor performance. The data do not separate the two stories.

Nor do the authors ask for the end of the committee. They write that it still has a role in coordinating teams, helping to improve the process and weighing business trade-offs that call for a decision at a higher level [@dora2019, p. 51]. That is almost the definition of a good architecture forum.

## Almost half the time for a hundredth of the result
The British government has the best measured case of a money limit that we found. From 2010, departments had to ask for central authorisation to spend on technology, and the assessment fell to the Government Digital Service, GDS. Digital spending above 100,000 pounds came under the control. The service reported having avoided 1.3 billion pounds over five years [@nao2017, p. 10].

The country's audit body, the National Audit Office, opened the accounts. Requests of up to 1 million pounds took 47% of the time of the team that assessed them and produced 1% of the savings claimed in 2015-16. In an earlier assessment, less than half the savings, 41%, looked sustainable over the longer term. And 40% of the programmes arriving at the full business case stage had never been seen by GDS before: the request came when the decision had already been taken [@nao2017, p. 36].

The three numbers tell three diseases at once. The low limit created the **bottleneck**. The late request turned the assessment into a **rubber stamp**, or into a fight. And the savings claimed measured what the forum wanted to show, rather than what lasted.

There is another side, which the same report records. The controls helped to make spending more visible and to bring more flexibility to long contracts with few suppliers. The way out being tested in 2017 was to change the unit of analysis: to look at each department's 18-month plan rather than at each purchase, and to make more use of review between departments [@nao2017, p. 36]. Notice that the proposal was not to abolish the forum. It was to have it look at fewer things, earlier.

::: limite What the 1% figure does not prove
It measures claimed savings, and a control also exists to avoid risk, which does not show up in pounds. Part of the value may lie in the request nobody made because they knew it would be refused. The auditor had no way of measuring that. Even so, the sum it did is within any forum's reach: minutes spent and effect obtained, by size band.
:::

## Medicine assessed its own forum, and the result was modest
Hospitals have a cousin of the architecture forum. In a **tumour board**, specialists from several fields discuss cancer cases and recommend treatment. The practice is so well accepted that the accreditation of cancer programmes in the United States requires it. Nancy Keating and colleagues asked what hardly anyone asks: do patients do better where one exists?

They surveyed 138 medical centres in the veterans' health system and matched the existence of a board with 27 measures of care, use and survival. Three out of four centres had at least one. The presence of a board was associated with seven of the 27 measures, some in the direction opposite to the one expected. After the statistical correction for so many comparisons, **one** was left [@keating2012].

The authors' reading is careful: there may be no effect, or the effect may depend on how the board works and who takes part. The study measured existence, not quality; and centres with a board may differ from the others in ways nobody recorded. For us, the lesson is humility. If a forum with decades of tradition, in a field used to measuring, shows so little for merely existing, the sentence "we have an architecture forum" does not describe a result. What is done in it is what needs proof.

## The request starts being decided in the corridor
Paul Milgrom and John Roberts, economists, studied a cost that no minutes record. Wherever an authority can decide in someone's favour, people spend time and ingenuity trying to influence it. These are **influence costs**. They appear in three forms: the effort of persuading; the worse decisions, taken with hidden or distorted information; and the rigid rules an organisation creates to protect itself, which would be unnecessary if nobody tried to influence it [@milgrom1990, pp. 80-83].

This changes how several scenes read. The slide with one good option and two ridiculous ones is influence. The conversation with the chair on the eve of the meeting may be consultation or influence, and those outside cannot tell which. The answer "let us require a twelve-page form" is the third cost: the defence that charges everyone for the abuse of a few.

The authors note that limiting communication with whoever decides reduces influence, and that the price is losing useful information [@milgrom1990, pp. 82-83]. There is no point without a cost. What Tamborim's charter tries is cheap: prior consultation is allowed and **recorded on the request page**, with name and date. Talking beforehand stops being suspicious, and stops being secret.

In Brazil, Yves Netto followed for four months the meetings of a strategic technology committee in a public organisation in the state of Rio Grande do Sul. His conclusion is that the power of areas inside the organisation may moderate the link between what the IT policy sets out and the alignment the committee manages to produce [@netto2017]. We read the abstract of the work. It is a single case, and the author proposes hypotheses for testing. It helps us to remember that the charter hands out votes, while budget, information and urgency hand out something else.

## Four ways to spoil a good opinion
**The opening praise nobody believes.** "Congratulations on the excellent work, however" warns that the important part comes next. The direction has to be a fact: what is right, and which problem it solves.

**The list that grows every round.** Four points in August, seven in September, twelve in October. Whoever receives it concludes that the forum is looking for reasons. In the author's practice, the second round checks the points from the first and looks at what changed. A new point about something that did not change obliges the forum to admit: "this was already there, and we did not see it".

**The "I did not read it" that becomes a shield.** Someone who declares, in every opinion, that they read half is saying something else: the authority, the deadline or the size of the requests is wrong. If the same sentence appears three times running, take the matter to the charter.

**The "not yet" used against people with less power.** Compare the requests on hold with the approved ones. If those that wait always come from the same teams, the waking fact has stopped being a criterion.

## Decentralising has a bill to pay as well
The case most often cited in favour of decentralising is a financial company that adopted Spotify's model of teams. Salameh and Bass found one architect serving every team. He himself said that too many responsibilities were delaying decisions. The change shared the role among technical leads and created a small virtual group for cases that crossed teams. People reported more autonomy and more exchange of knowledge [@salameh2020].

The study is honest about its own size: one team, two technical groups, nine weeks of observation and six interviews, with the researchers taking part in the change. It also records the cost. Priorities were now set before anyone looked at the effect on the architecture, because screening the requests was not part of the new process [@salameh2020]. Decentralising cleared the queue and opened a blind spot.

Notice what the two cases have in common. On Columbia, somebody with independent power was missing. In the financial company, there was too much dependence on one person. "Centralise or decentralise" is an incomplete question; it still has to say **which decision**, with **what possible harm** and with **what chance of going back**.

## Who loses from a forum
Forums hand out power, and that rarely appears in the charter.

**Those who speak less.** In small groups, members with higher status have more influence, and participation is uneven, the review by Oliver and colleagues reports [@oliver2018, p. 8]. In the study by Dasanayake and colleagues, some people attend architecture meetings and never give an opinion, and some try to impose their own way [@dasanayake2017]. An agenda that accepts only the live voice favours those who improvise well in the language of the meeting. A written opinion, with time to prepare it, is an adjustment that helps the whole group.

**Those who do the work without the title.** In a survey of 54 professionals published in 2026, 38 of the teams had no formal architect, and 21 respondents said that an architect frequently took part in decisions, although only 16 had someone with the title [@borowa2026]. Informal architects exist. A forum that invites job titles only leaves out those who know the system, and sometimes uses that person's work without saying the name.

**Those who receive the verdict from afar.** Reiter asked three groups whether they would recommend the work of enterprise architecture. The index, which runs from −100 to 100, was 100 among managers, 91 among the enterprise architects themselves and −29 among the teams [@reiter2019, p. 141]. There are 21 people in all, in four companies, so the exact number is worth little. The direction is worth a question: if you assess your forum by asking the people who sit on it, you already know the answer.

**Those who spend hours on paper.** An Australian research group asked for authorisation for the same study, on samples already in the archive, from the ethics committees and research offices of several hospitals. The number of documents required ranged from 5 to 22, and the answer took from 9 to 136 days [@desmit2016]. The risk to the people studied was the same. What varied was the committee. When two forums in the same company ask for different forms, the difference is measuring the company, and not the request.

# agora
## On Monday: the forum seen through ten requests
Before writing a new charter, look at the last ten requests of the forum you have. One person can do this in an afternoon.

1. For each request, note how many areas it affected, when it came in, when it left and with what result.
2. Mark those that had a person responsible and a review date. Divide by the total. This is the **rate of decisions that can be carried out**.
3. Mark those that affected a single area. They are candidates for leaving the agenda.
4. Split the wait into two parts: before the first answer and after it. The first is triage; the second, decision.
5. List the exceptions granted and the expiry date of each. Any without a date joins the next agenda.
6. Ask two people whose requests were refused what they did afterwards.

Step 6 is usually the most revealing. If the answer is "we did it anyway", the forum's authority is formal and nothing more.

### A 75-minute meeting
This script comes from the author's own practice, adapted to Tamborim. It is experience, with no study comparing lengths. She sends the agenda a week ahead. Tamborim promises to decide within 5 working days, so it sends it two working days ahead. Nobody should be reading a request for the first time in the room.

| Minutes | What happens | What comes out |
|---|---|---|
| 10 | What was decided last time, and what happened next | Decisions that did not move, with a name |
| 40 | Two requests, 20 minutes each: 5 for facts, 10 for options and objections, 5 to write the decision | Outcome, person responsible and date |
| 15 | Risks, exceptions about to expire and the cost of what was already approved | What to review, and who reviews it |
| 10 | Reading aloud: approved, stopped and why, next | The minutes, sent within 24 hours |

If the 20 minutes end without agreement, the charter's rule applies: the chair decides and writes down why, except for a contract longer than a year, which needs 5 votes out of 6. If a fact is missing, the item leaves with the tie-breaking criterion and a date. The first block is the most tempting to cut, and it is the only one that shows whether the forum changes anything.

::: exemplo Lia's item, from the inside
**Minute 0.** Lia usually chairs. The payment method request is hers, so she hands the chair to Noor: "on this one, I am a party".

**Minute 5.** Noor closes the facts and starts with those who feel the effect: "who cannot live with option 2?". Customer service had already written its answer: it would not be able to see a refund.

**Minute 14.** Lia tries to go back to option 1. "Is there a new fact?" asks Noor. There is none.

**Minute 15.** Noor dictates and Davi writes: approved, with a refunds screen for customer service before the switch. Responsible: Lia. Review: 1 June 2027. Customer service confirms aloud that the condition solves it.
:::

### Whom to invite, and who chairs
The six seats are fixed. The rest changes with the agenda, and the invitation says which question the person is coming to answer. A guest stays for their own item and then leaves.

| If the agenda brings | Invite | To answer |
|---|---|---|
| Personal data or a contract | Legal | Does the law allow it? On what condition? |
| A change customers will notice | Product | What is lost by waiting a month? |
| A cost that grows with use | Finance | Who pays when it doubles? |
| An exception to renew | Whoever lives with it | What has changed since last time? |

Whoever chairs does not defend their own proposal. Research helps to say why, and puts a brake on the rule. Randall Peterson separated two things that fit inside the word "directing": arguing for a favourite solution, and looking after the path to the decision. Looking after the path was a strong predictor of the quality of the process and of the outcome. Arguing for the solution was linked to far fewer outcomes, and less coherently. The author thinks the harm it may do is overstated [@peterson1997]. We read the abstract. So Tamborim's rule rests more on a conflict than on a measured harm. Whoever chairs controls the time and the order, and the "Line by line" part showed that the order can choose the result.

### When the person who created the forum asks for an exception
Minutes of Tamborim's forum, 9 June, item added on the spot. The text is fictional.

*Request:* a three-year contract with an AI customer service assistant. *Brought by:* Estela, technology director. *Request page:* none. *Note:* announced yesterday at an event run by the supplier.

It was Estela who created the forum. She defended the charter when nobody wanted another meeting, and gave up her own room for it. Now she is on her feet, in a hurry: "Everyone, only this once. The discount expires on Friday. You know I never ask."

It's true, she never has. The six seats look at Lia, who chairs. By the charter, a contract of more than a year needs the page, the opinions and five votes out of six. By the charter, too, anyone who disagrees with the forum appeals to the technology director. **The appeal against Estela is Estela.** Nobody had noticed the hole, because nobody had imagined this scene.

**Why yes is on the tip of everyone's tongue.** Dominic Abrams, Georgina Randsley de Moura and Giovanni Travaglino gave the name **transgression credit** to a pattern seen in five experiments with 623 people: a group forgives a serious breach by its own leader more readily than the same breach by another member or by a rival leader. The credit appears only when the person seems to act in the group's interest [@abrams2013]. A later study found a limit: it disappears when the breach has a racist connotation [@abrams2014]. These are sports teams, laboratory groups and students, and we read the first in its abstract only.

Estela fits the forgivable case. She gains nothing from the contract, and believes it will relieve customer service. That is why the room wants to help. And it is why the precedent weighs more: the next person will remember that the rule bent, and not that the reason was good.

**What Lia could do at 10.12.** Voting now pleases, and swaps five opinions for an impression. Refusing for lack of a page is correct, and turns her into a gatekeeper in front of the person who holds the forum up. Pretending it wasn't a matter for the forum would be the worst: the charter would then apply only to people of lower rank.

Lia handed the chair to Noor and spoke as the person who looks after the rule:

"Estela, this is the kind of request you asked us for this room to handle. I can give you the shortest deadline the charter allows. If the page arrives today by five, legal, data and customer service will answer by noon on Thursday, and we vote at two. That fits before Friday. What I can't do is vote without reading. And I propose a new line: when the request comes from the technology director, the appeal goes to the finance director."

Estela didn't like the second part. She thought about it, and said the line was fair.

On Thursday, customer service's opinion brought something the event hadn't shown: the assistant couldn't pass a conversation on to a person. The forum approved it by five to one, for **one** year, with that handover as a condition.

**The price.** The discount was for three years, and half of it was lost. Estela had to correct the announcement in public. The vote against was Davi's, who thought two days too short for customer data, and was partly right. And Lia spent two weeks not knowing whether she still had the support of the person who protected her most.

::: exercicio The request that comes from above
The person who sponsors your forum asks, in the middle of a meeting, to skip a rule. Write what you say there, in up to five sentences. Then write the line you would add to the charter so that the scene doesn't depend on the courage of whoever chairs.
:::
::: solucao
On the spot: "I understand the urgency and I want this to move. The rule you're asking to skip is the one that hears the people who will run it. The shortest deadline we have is 48 hours, and I'll start today. If 48 hours won't do, you can decide outside the forum, under your own name, and we'll record that we didn't assess it. Which of the two do you prefer?" In the charter: "Urgent request: an answer in two working days, with the same opinions. It applies to every rank. Whoever brought the request doesn't judge its appeal."

**Marking, from 0 to 5.** Treats the urgency as real (1). Says what the rule is for, and not only that it exists (1). Offers a fast path that keeps the protection (1). If there is a decision outside, it carries a name and a record (1). The line in the charter is the same for everyone and settles the appeal (1).
:::

**One step up.** A principal writes the urgent path in a calm month, and tests the charter with the question "and if it is the person who created us?". A director pays attention to her own "only this once". Estela had set up the forum for other people's decisions, and the choice that took her on stage was made over dinner, without her calling it a decision. The support that helps a forum most is being seen to lose a vote in it.

### What never reaches the room
The charter says what comes in. To say what stays out, the course uses the five levels of decision, an **original model by Sophie Pyxis**, the author of the course, published in the [adr_hub](https://github.com/sophie-pyxis/adr_hub) project. Reach gives the level, and a costly undoing moves it up one step. The whole table is in [aula:adr]. Seen from the door of the room, it looks like this:

| Level | Example at Tamborim | What the forum does |
|---|---|---|
| 1 operational | The button colour; the alerts queue | Nothing: the team decides and records |
| 2 component | The format of the message between the basket and the shop window of the online shop | Nothing: the system's technical lead decides |
| 3 platform | The single customer record, used by five areas | Decides |
| 4 strategic | Changing the till system in every shop | Prepares the options; signs with business management |
| 5 principle | How long to keep customers' data | Prepares; signs with the business and legal |

Rui took the message format to triage, to be on the safe side. "Who else changes together?" asked Noor. Only his own system. The item left within a minute, and the technical lead decided that afternoon. Sending things up to be safe looks prudent, and it spends the 20 minutes the customer record would need. The opposite path exists too. On the day accounting starts to read that message, the same choice becomes level 3 and comes in.

Note the level of each request at triage. If levels 1 and 2 turn up every week, either the rule has not been understood or the teams are afraid to decide. Those are different problems. Ask before you rewrite the charter.

**When not to have a forum.** With one or two teams that talk every day, a recorded conversation decides better. If nobody can make the decisions stick, start by getting that support; a forum without it becomes theatre. If almost every request repeats the same question, write the rule and test it automatically, as in [aula:fitness]. And if the point is to hear opinions, a written consultation will do: see [aula:assincrono].

### The same Thursday, seen from three chairs
Eight unread paths, an announcement in the diary and a person who worked well. Each role has a part, and the damage usually comes from whoever does the other's part.

| | What she does | What she asks | What she does not do for the other |
|---|---|---|---|
| **Principal** (Noor) | Reads, says where she stopped, gives each decision a position, signs the opinion | "What did I not see that could change the answer?" | Does not negotiate the date of the announcement or promise the hours of Rui's team |
| **Manager** (Ondina, who leads Rui's team) | Opens the access the same day, clears two days in Rui's diary, talks to him alone before the meeting | "What has to leave the queue for this to fit?" | Does not rewrite the opinion or ask for the list to shrink |
| **Director** (Estela) | Decides whether to announce, in which words, with her own name on the risk | "What did nobody read?" | Does not turn "not yet" into "yes with reservations" in the corridor |

```svg alt="Three lanes. The principal signs the opinion, the manager signs the diary and the director signs the announcement" legenda="Read each lane's sentence aloud. If someone speaks the sentence of the lane next door, one of the three signatures has gone."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Three chairs, three signatures</text><text x="200" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">the same Thursday</text><rect x="14" y="64" width="372" height="60" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(26 78) scale(1.33)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="72" y="89" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Principal</text><text x="376" y="89" font-size="15" fill="#e6edf3" text-anchor="end">signs the opinion</text><text x="72" y="111" font-size="15" fill="#a9b7c6" text-anchor="start">not yet; I read 6 of 14</text><rect x="14" y="134" width="372" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(26 148) scale(1.33)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="72" y="159" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Manager</text><text x="376" y="159" font-size="15" fill="#e6edf3" text-anchor="end">signs the diary</text><text x="72" y="181" font-size="15" fill="#a9b7c6" text-anchor="start">two days clear, access today</text><rect x="14" y="204" width="372" height="60" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(26 218) scale(1.33)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="72" y="229" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">Director</text><text x="376" y="229" font-size="15" fill="#e6edf3" text-anchor="end">signs the announcement</text><text x="72" y="251" font-size="15" fill="#a9b7c6" text-anchor="start">I announce, or wait, in my name</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M20 64V264"/></circle></svg>
```

Notice the director's row. She may announce even with a "not yet". In that case the decision is hers, and it is written down: "announced without eight paths being read". What cannot happen is the announcement going out over Noor's signature. When the principal gives way on the date and the director gives way on the text, nobody knows any more who decided.

Ondina's part hardly ever appears in the minutes. She was the one who told Rui, on Wednesday: "Tomorrow you will hear 'not yet'. The first sentence will say the direction is right. Wait for it".

### What AI prepares and what a person signs
Reading fourteen paths is long work, and an AI assistant helps. It also makes this lesson's problem worse, because it writes "the design is complete" as fluently as if it had not skipped a third of it.

| Stage | The assistant | The person | How it is checked |
|---|---|---|---|
| Before reading | Lists everything there is to read: paths, decisions, attachments | Confirms the list with whoever drew the design | The count matches the folder: 14 of 14 |
| Reading | Compares each path with the 11 decisions and points out contradictions, with the place of each one | Opens the place and decides whether it is a contradiction | Two findings at random, opened at the source |
| Second opinion | Receives the problem and the limits, **without the design**, and proposes its own | Looks only at where the two differ | The difference becomes a question for Rui, and not a correction |
| Opinion | Drafts parts 2 and 4 | Writes part 1 and the answer, and signs | Each item has someone who understands it without rereading the draft |

The fourth part of the opinion gains a third column: **read by a person, by a machine only, by nobody**. In Noor's case, the eight paths could have been in the second column by Wednesday. That would be better than nothing, and it would still be "not yet". The one who answers for a mistake in commission is a person, and that person needs to have looked.

No customer data goes into the conversation with the assistant. To find the defect in the present, the drawing of the path and an invented example are enough.

### Next week, in 130 minutes
```svg alt="Five bars: Monday 20 minutes, Tuesday 30, Wednesday 25, Thursday 40 and Friday 15" legenda="Length is time. Thursday is the longest, because it is the only one with other people in the room."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">130 minutes, from what exists to what changes</text><text x="14" y="67" font-size="15" fill="#a9b7c6" text-anchor="start">Mon</text><g transform="translate(50 50)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><rect x="82" y="46" width="64.0" height="32" rx="5" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="114.0" y="67" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">20</text><text x="154.0" y="67" font-size="15" fill="#e6edf3" text-anchor="start">read five opinions</text><text x="14" y="111" font-size="15" fill="#a9b7c6" text-anchor="start">Tue</text><g transform="translate(50 94)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><rect x="82" y="90" width="96.0" height="32" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="130.0" y="111" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">30</text><text x="186.0" y="111" font-size="15" fill="#e6edf3" text-anchor="start">rewrite one</text><text x="14" y="155" font-size="15" fill="#a9b7c6" text-anchor="start">Wed</text><g transform="translate(50 138)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><rect x="82" y="134" width="80.0" height="32" rx="5" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="122.0" y="155" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">25</text><text x="170.0" y="155" font-size="15" fill="#e6edf3" text-anchor="start">parked ideas</text><text x="14" y="199" font-size="15" fill="#a9b7c6" text-anchor="start">Thu</text><g transform="translate(50 182)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><rect x="82" y="178" width="128.0" height="32" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="146.0" y="199" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">40</text><text x="218.0" y="199" font-size="15" fill="#e6edf3" text-anchor="start">one numbered request</text><text x="14" y="243" font-size="15" fill="#a9b7c6" text-anchor="start">Fri</text><g transform="translate(50 226)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 13a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -6" /><path d="M15 9a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -10" /><path d="M9 5a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -14" /><path d="M4 20h14" /></g><rect x="82" y="222" width="48.0" height="32" rx="5" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><text x="106.0" y="243" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="138.0" y="243" font-size="15" fill="#e6edf3" text-anchor="start">count the directions</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M80 46V254"/></circle></svg>
```

1. **Monday, 20 minutes.** Open the forum's last five opinions or approvals. In each, look for what was not read. Note how many say so.
2. **Tuesday, 30 minutes.** Choose one and rewrite it on the blank form. Show it to whoever made the request and ask: "would this have helped?".
3. **Wednesday, 25 minutes.** List the parked ideas. For each, write the fact that wakes it, or write "no".
4. **Thursday, 40 minutes.** Take one request with its decisions numbered and give each a position.
5. **Friday, 15 minutes.** Count: how many positions were "a direction"? Tell whoever thought they could already build.

::: exercicio Write the "not yet"
A radio station's archive, fictional, wants to publish old interviews on the internet. Zoraide's design has nine screens and five decisions. You read four screens and liked the search by subject. Decision 3 says anyone can download the audio, and nobody has checked whether the people interviewed gave permission. Decision 5 says every page of the station will use the same short address. The board wants to open on Friday. Write the opinion in up to twelve lines. Then, in two sentences, say what the manager and the director do with it.
:::
::: solucao
**Answer: not yet.** *Direction:* right; the search by subject finds an interview without knowing the speaker's name. *Holding back the yes:* permission to download the audio, with legal, by Wednesday; the five unread screens, with me, by Thursday. *Can already move:* the search, with three test interviews that already have permission. *Not read or tested:* the five screens, by name. *Positions:* 1, 2 and 4 accepted; 3 accepted with a condition, which is the permission; 5 is a general rule and goes to whoever looks after the whole site.

The manager makes time for legal and talks to Zoraide beforehand. The director decides whether to open on Friday with only what has permission, and signs that choice.

**Marking, from 0 to 5.** Opens with a good fact, and not with praise (1). Each item that holds back has someone to close it and a date (1). Says by name what was not read (1). Takes decision 5 out of the package (1). Does not let the manager or the director play the part of whoever signs the opinion (1).
:::

## Exercises

::: exercicio 1. Whose decision is it?
Use Tamborim's charter. Give the path of each request: (a) changing a service's test library, at no cost; (b) signing a maps service used by one team for three years, 40,000 pounds; (c) changing the format of a message read by six teams, costing 5,000; (d) keeping customers' exact location for two years, costing 2,000.
:::

::: solucao
(a) It stays with the team, which records it. (b) It goes to the forum: it fits the money and a single area, but it ties the company down for more than a year, which is the purpose written in the charter. (c) It goes to the forum: six teams feel the effect, and the low price does not change that. (d) Before the forum, it needs an opinion from whoever answers for personal data; the forum has no authority to waive the law. If the opinion is negative, there is nothing to vote on.
:::

::: exercicio 2. The calendar's bill
A forum meets every 20 working days and sends back half the requests for lack of information. Work out the average wait before the decision. Compare two changes: meeting every 10 days, or keeping the 20 and doing daily triage that removes the returns.
:::

::: solucao
Today: $W = 20/2 + \frac{0.5}{0.5} \times 20 = 10 + 20 = 30$ working days. With a meeting every 10 days: $5 + 10 = 15$. With daily triage and a meeting every 20: $10 + 0 = 10$. Triage wins, and it uses one person for a few minutes a day instead of doubling the group's meetings. The caveat: triage removes the returns only if whoever does it can say what is missing, and if there is a published criterion.
:::

::: exercicio 3. The right rule for each type
With the table in the "Watch it unfold" part, how many votes out of five would you ask for in (a) a three-week, reversible experiment, in which losing a good idea costs 100 and approving a bad one costs 20; (b) a five-year contract, with the costs swapped? Then work out the loss if both use 3 of 5.
:::

::: solucao
(a) 2 of 5, with an expected loss of 4.2. (b) 4 of 5, with 4.4. With 3 of 5 for everything, the losses are 4.8 and 7.2. The experiment hardly suffers: 0.6 more. The contract suffers more: 2.8 more. If the forum wants a single rule for the sake of simplicity, 3 of 5 is an acceptable middle ground, and the exception most worth writing is the one for long contracts.
:::

::: exercicio 4. The power of whoever sets the agenda
Four options, voted on two at a time in sequence, with the winner meeting the next one. By majority, A beats B, B beats C, C beats A, and D loses to all of them. Can the chair make D win? And B?
:::

::: solucao
D does not win: at some point it meets an option, and it loses to any of them. B wins if it never meets A, that is, if A has already gone. A loses only to C. One possible order: A against C (C wins), C against B (B wins), B against D (B wins). Order works no miracles, because an option that loses to all of them goes on losing. It chooses **among those in the circle**. An honest way out: withdraw D, which nobody defends against the others, show the group the cycle and ask for a criterion to decide between A, B and C.
:::

::: exercicio 5. The money limit
Repeat the sum for the limit supposing that the forum answers in half a week, that a week of waiting costs 4,000 and that the meeting costs 600. Then suppose that half the time the group follows the first voice.
:::

::: solucao
The fraction saved is $g = 0.4 \times 0.13692 + 0.5 \times 0.6 \times 0.14208 = 0.0974$. The cost of taking it there is $4,000 \times 0.5 + 600 = 2,600$. So $S^{*} \approx 26,700$ pounds. With half copying, $g$ falls by half and the cut-off doubles: about 53,400. The same forum ought to decide half as many things if it cannot get people to think before they hear the first opinion.
:::

::: exercicio 6. The British government's limit
Use the National Audit Office figures: digital spending above 100,000 pounds is assessed; requests of up to 1 million take 47% of the time and bring 1% of the savings. A colleague proposes raising the limit to 1 million. How much time does the team gain? What would you ask before accepting? What would you change if you could not touch the limit?
:::

::: solucao
The team frees 47% of its time and gives up 1% of the claimed savings. Per hour of assessment, large requests yield $\frac{99/53}{1/47} \approx 88$ times as much. The sum favours the change by a wide margin. Questions before accepting: did any small request create a long-term dependence or touch personal data? How many never existed because the control did? Will someone split a 3 million project into four of 750,000? That last one calls for an adding-up rule: requests with the same goal within twelve months count together. Without touching the limit, prior assessment of the small ones can give way to recording and sampling: all are recorded, and 5% are examined afterwards.
:::

::: exercicio 7. The effects the team did not see
Tamborim's online shop team decided to add an AI assistant to answer customers' questions, with access to the order history. One area, 12,000 pounds a year, and it can be switched off in a day. The team recorded the choice and moved on. Point out three effects, in different subjects, that the page does not mention. Does the request's path change?
:::

::: solucao
**Personal data.** The history holds names, addresses and purchases, and now travels through a supplier. **Cost per use.** The 12,000 assume the traffic of the trial; spending grows with every conversation, and a promotion can multiply it. A ceiling is missing, with someone to watch it. **Attack surface.** Anyone can write to the assistant and try to make it show another person's order. A limit on what it can read is missing.

The path changes. The charter asks for an opinion, beforehand, from whoever answers for the risk when there is personal data. And the history serves other areas, so the reach is not a single one.

Full marks go to those who notice that the team was not careless. Integration, data, cloud, AI, security and cost tend to have people of their own, and each group sees its part. The forum earns its keep in what lies **between** them. In the author's own practice, this exercise, done with a real decision, quickly shows which point of view is missing from the table.
:::

::: exercicio 8. A qualifying question
The credit co-operative Aroeira do Vale, fictional, has 14 teams and a fortnightly forum of eleven people. Data for one half-year, invented: 60 requests; 52 approved, of which 45 unchanged; median wait of 9 working days and ninth decile of 41; 31 requests affected a single area. An internal survey says that 8 out of 10 forum members consider it "essential"; among the teams, 3 out of 10. There were two serious incidents in the half-year. One came from a local decision that did not go through the forum. The other, from an exception approved three years ago and never reviewed. The technology director wants to abolish the forum. The risk director wants everything to go through it. Write a recommendation of up to two pages, with what you know, what you do not know and how you would find out.
:::

::: solucao
**There is no single answer.** A strong one separates the facts from the readings.

*What the data show.* 31 of 60 requests, 52%, did not need to be there. Approval without change is 45 out of 60, or 75%, and that fits two stories: nobody read, or the discussion took place earlier. The tail, 41 days, is a different problem from the median. The two surveys measure the satisfaction of audiences with opposite interests.

*What the incidents do not show.* One case on each side proves nothing about which rule is safer. The first incident suggests that the "single area" criterion failed for that request or did not exist. The second is about exceptions without a date, and neither abolishing nor enlarging the forum would have prevented it.

*Defensible recommendation A.* Keep the forum with a new charter: authority by reach and reversibility, triage within a day, six to eight seats, exceptions with an expiry date and a review of the old ones within 90 days. Stopping criterion: if in six months fewer than a quarter of the requests leave different from how they came in, the forum becomes consultative.

*Defensible recommendation B.* Replace the forum with decisions by the team, with compulsory consultation of those affected, plus a small body only for long contracts and exceptions. It requires the 14 teams to know how to find out who is affected, and the first incident shows that perhaps they do not.

*To find out more.* Draw 15 requests approved unchanged at random and ask those who took part what was discussed beforehand. Have two people reclassify the 60 separately and measure agreement. List every live exception, with its age.

*Marking criteria (10 points).* Tell data from interpretation (2). Explain both readings of the high approval rate (2). Treat the incidents without generalising (2). Propose a rule by type of decision, with a reason (2). Say what would change your mind and by when (1). Name who loses from the proposal (1). Marks are lost for using the DORA report as proof that the forum should close.
:::

## A research project that fits into one semester
**Question.** Does asking for facts and individual assessments in writing, before the meeting, change what the forum decides?

**Method.** In an organisation with at least 40 requests a half-year, assign each request at random to one of two procedures: the current one, or a new one in which each person records two facts and a score before seeing anyone else's. The draw is by request, so that the same group goes through both.

**Data.** How many facts quoted in the minutes were not in the request; the spread of individual scores; whether the request left different from how it came in; total time spent; and, six months later, whether the decision still stood.

**Threats to validity.** The group learns and carries the new habit into requests under the old procedure, which hides the effect. Forty requests detect only large differences. "Left different" does not mean "left better". And there is the ethical question: people need to know that they are in a study, and the individual score cannot turn into a performance assessment.

# lembrar
## What is firm, what is reasonable and what is still unknown
| Claim | Support | How far to trust it |
|---|---|---|
| Voting rules trade one type of error for another | Mathematical deduction and a test with 609 funds | High, if votes are independent |
| Groups spend too long on what they already know | 65 experiments gathered in a meta-analysis | High in the laboratory, likely in meetings |
| An overloaded forum becomes a rubber stamp | Economic model and case reports | Medium: the mechanism is clear, measurement is rare |
| Heavy external approval makes software delivery worse | Cross-sectional questionnaire survey | Medium as association, low as cause |
| An IT committee improves governance | Two Brazilian studies of perception, with one author in common | Low to medium, and only with the portfolio in between |
| An architecture forum improves the architecture | We found no study that measures this; its medical cousin, once measured, showed little | Open |

The last row is uncomfortable, and it is the most important. The practice of keeping a forum rests on good analogies, with commissions, councils and teams, and on accounts of experience. Say so when you propose one.

::: debate One central authority, or decisions close to the work?
**In favour of the centre**, the Columbia board asked for a single technical authority over requirements and waivers, independent of schedule and cost [@caib2003, p. 193]. The argument holds when the error is irreversible, hits people who did not choose it and builds up without anyone seeing.

**In favour of the edge**, Salameh and Bass report that dependence on one architect became a bottleneck and reduced the teams' autonomy [@salameh2020]. Reiter describes enterprise architects moving from directing and controlling to supporting and enabling, and a limit that no reorganisation solved by itself: too few people to serve every team [@reiter2019, p. 140].

**Where both sides agree.** Both criticise the same figure, a body that answers for everything and has neither the time nor the information for anything. Columbia had mixed authority. The financial company had concentrated authority. This lesson's position: centralise the **rule** and the record of exceptions; distribute the **decision** as far as reach and reversibility allow. It is our synthesis, and it may fail where teams have no way of seeing who is affected.
:::

## Open problems
::: aberto Which forum structure works, and where?
From 96 interviews in 47 organisations in Australia and New Zealand, Kotusev and colleagues built a theory of how enterprise architecture functions are organised. The governance bodies were left out of scope, by declared choice [@kotusev2023]. The path suggested here is to use the same kind of collection to link a company's properties to its type of forum. **Data:** charters, agendas and minutes, and not the memories of those who take part. **Threat:** companies willing to show their minutes are the ones proud of them. **What would change this lesson's conclusion:** performance depending on the type of forum, and little on authority, deadline and exits.
:::

::: aberto Does training the deciders work better than redesigning the meeting?
Borowa, Almeida and Wiese ran an experiment with 16 students and 20 professionals discussing their own systems. A workshop on reducing bias significantly lowered anchoring, which is holding on to the first idea, and optimism. Professionals showed more bias than students, and gained more from the workshop [@borowa2025]. The authors suppose that attachment to one's own system explains part of this. It is still unknown how long the effect lasts and whether it survives a real forum, with hierarchy and deadlines. **Method:** assign forums at random to receive the workshop, the facts-first agenda or both, and compare over two quarters.
:::

::: aberto Is an AI assistant at the table one more vote?
Csaszar and Eklund propose studying the role given to AI in the decision structure: gatekeeper, when its no blocks the proposal, or spotter, when its yes carries it forward [@csaszar2026]. This lesson's sum already warns of the main risk. If five people consult the same assistant before voting, independence falls, and the fifth vote comes to be worth little. **A question that fits a master's degree:** does the spread of individual scores shrink when everyone consults the same tool, and does accuracy follow? **Threat:** choosing cases with a known answer, which may already be in the data the model was trained on.
:::

## Three questions to take to the next forum
**Who has read it?** If nobody apart from the author can explain the request, the real decision has already been taken somewhere else.

**Who is not here and will feel it?** The forum exists because of that person. If they have not spoken, its reason for being has not been met.

**Which of last year's decisions has changed something?** The two Brazilian studies, with all their limits, point the same way: the committee is worth the path that comes after it. A decision that never reached the budget, the plan or the software was a good conversation.
